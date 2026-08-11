#!/usr/bin/env bash
# ============================================================================
# ixigo AEO Console — isolated VPS deploy (safe on a shared server)
#
# GUARANTEES (by design, this script):
#   • Does NOT install or touch nginx / apache / any web server
#   • Does NOT use port 80 or 443, and does NOT change the firewall (ufw/iptables)
#   • Binds the app to 127.0.0.1 on a FREE high port (auto-detected)
#   • Public access is via an OUTBOUND Cloudflare tunnel (no inbound ports opened)
#   • Everything lives under /opt/aeo with its own venv + uniquely-named services
#   • Fully reversible (see UNINSTALL note at the bottom)
#
# USAGE (run ON the VPS, from the copied source dir, as root or with sudo):
#   sudo bash deploy/vps_deploy.sh
# ============================================================================
set -euo pipefail

APP_DIR=/opt/aeo
APP_USER=aeo
SVC_APP=aeo
SVC_TUN=aeo-tunnel          # named to avoid clashing with any existing 'cloudflared'
SRC="$(cd "$(dirname "$0")/.." && pwd)"   # source = parent of deploy/

say(){ printf "\n\033[1;36m==> %s\033[0m\n" "$*"; }
die(){ printf "\n\033[1;31mERROR: %s\033[0m\n" "$*" >&2; exit 1; }
[ "$(id -u)" = "0" ] || die "Run as root or with sudo."

# ---------------------------------------------------------------------------
say "1/8  Read-only inspection (nothing changed yet)"
echo "OS: $(. /etc/os-release 2>/dev/null; echo "${PRETTY_NAME:-unknown}")"
echo "Existing web servers:"; (command -v nginx && echo "  nginx present — LEFT UNTOUCHED") || echo "  no nginx"
(command -v apache2 && echo "  apache present — LEFT UNTOUCHED") || echo "  no apache"
echo "Ports currently in use (listening):"; ss -tlnH 2>/dev/null | awk '{print $4}' | sed 's/.*://' | sort -un | tr '\n' ' '; echo

# ---------------------------------------------------------------------------
say "2/8  Pick a FREE high port for the app (127.0.0.1 only)"
PORT=""
for p in $(seq 8520 8560); do
  if ! ss -tlnH "( sport = :$p )" | grep -q .; then PORT=$p; break; fi
done
[ -n "$PORT" ] || die "No free port found in 8520-8560."
echo "Chosen port: $PORT  (localhost-only; not exposed publicly)"

# ---------------------------------------------------------------------------
say "3/8  System deps (Python venv only — no web server, no firewall changes)"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3-venv python3-pip curl rsync >/dev/null
echo "installed: python3-venv, python3-pip, curl, rsync"

# ---------------------------------------------------------------------------
say "4/8  Service user + isolated app dir"
id -u "$APP_USER" &>/dev/null || useradd -r -m -s /usr/sbin/nologin "$APP_USER"
mkdir -p "$APP_DIR"
# stop our own services first (if a prior deploy is running) so their files
# aren't held open during the sync — prevents "cannot delete" noise on re-runs
systemctl stop ${SVC_APP}.service ${SVC_TUN}.service 2>/dev/null || true
# copy source in, but never any venv / caches (the venv is built in place, step 5,
# and must survive re-runs — excluding it also avoids the delete errors)
rsync -a --delete --exclude '.venv' --exclude 'venv' --exclude '__pycache__' --exclude '.git' "$SRC"/ "$APP_DIR"/
[ -f "$APP_DIR/ixigo_aeo_v2.py" ] || die "ixigo_aeo_v2.py not found in $APP_DIR (did the source copy up correctly?)"

# .env with API keys
if [ ! -f "$APP_DIR/.env" ]; then
  echo "!! No .env found. Create $APP_DIR/.env with your 4 API keys, then re-run."
  cat > "$APP_DIR/.env" <<'ENVX'
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GEMINI_API_KEY=
PERPLEXITY_API_KEY=
SERPAPI_KEY=
ENVX
  chmod 600 "$APP_DIR/.env"
  die "Edit $APP_DIR/.env (added a template) and re-run this script."
fi
chmod 600 "$APP_DIR/.env"

# ---------------------------------------------------------------------------
say "5/8  Python venv + dependencies (isolated — no system-wide pip)"
python3 -m venv "$APP_DIR/venv"
"$APP_DIR/venv/bin/pip" install --upgrade pip -q
"$APP_DIR/venv/bin/pip" install -q -r "$APP_DIR/requirements-deploy.txt"
chown -R "$APP_USER":"$APP_USER" "$APP_DIR"

# ---------------------------------------------------------------------------
say "6/8  cloudflared (static binary to /usr/local/bin — additive only)"
if ! command -v cloudflared &>/dev/null; then
  ARCH=amd64; case "$(uname -m)" in aarch64|arm64) ARCH=arm64;; esac
  curl -fsSL "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-${ARCH}" \
    -o /usr/local/bin/cloudflared
  chmod +x /usr/local/bin/cloudflared
fi
echo "cloudflared: $(command -v cloudflared)"

# ---------------------------------------------------------------------------
say "7/8  systemd services (uniquely named; won't collide with existing units)"
cat > /etc/systemd/system/${SVC_APP}.service <<UNIT
[Unit]
Description=ixigo AEO Console (Streamlit)
After=network.target
[Service]
Type=simple
User=$APP_USER
WorkingDirectory=$APP_DIR
EnvironmentFile=$APP_DIR/.env
# view-only public deploy: hides the run controls so visitors can't trigger
# costly live analyses. Remove this line if you want the run button available.
Environment=AEO_DEMO_MODE=1
ExecStart=$APP_DIR/venv/bin/streamlit run ixigo_aeo_v2.py --server.port $PORT --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
Restart=always
RestartSec=3
[Install]
WantedBy=multi-user.target
UNIT

cat > /etc/systemd/system/${SVC_TUN}.service <<UNIT
[Unit]
Description=Cloudflare tunnel for ixigo AEO
After=network.target ${SVC_APP}.service
Requires=${SVC_APP}.service
[Service]
Type=simple
User=$APP_USER
ExecStart=/usr/local/bin/cloudflared tunnel --no-autoupdate --url http://127.0.0.1:$PORT
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
UNIT

systemctl daemon-reload
systemctl enable --now ${SVC_APP}.service
systemctl enable --now ${SVC_TUN}.service

# ---------------------------------------------------------------------------
say "8/8  Your public demo link"
echo "waiting for the tunnel to come up..."
URL=""
for i in $(seq 1 45); do
  URL=$(journalctl -u ${SVC_TUN}.service --no-pager 2>/dev/null | grep -oE 'https://[a-z0-9-]+\.trycloudflare\.com' | tail -1 || true)
  [ -n "$URL" ] && break; sleep 2
done
echo "-------------------------------------------------------------"
if [ -n "$URL" ]; then echo "  DEMO LINK:  $URL"; else
  echo "  Tunnel URL not captured yet. Run:"
  echo "    journalctl -u ${SVC_TUN}.service -n 30 --no-pager | grep trycloudflare"
fi
echo "-------------------------------------------------------------"
echo "App status : systemctl status ${SVC_APP} --no-pager"
echo "Tunnel log : journalctl -u ${SVC_TUN} -f"
echo
echo "UNINSTALL (removes everything, touches nothing else):"
echo "  sudo systemctl disable --now ${SVC_APP} ${SVC_TUN}"
echo "  sudo rm /etc/systemd/system/${SVC_APP}.service /etc/systemd/system/${SVC_TUN}.service"
echo "  sudo systemctl daemon-reload; sudo rm -rf $APP_DIR; sudo userdel -r $APP_USER"
