#!/usr/bin/env bash
# ============================================================================
# Conscious Chemist AEO Console — isolated VPS deploy
#
# Runs ALONGSIDE any existing deploy (e.g. ixigo) with zero conflict:
#   • Its own dir  /opt/aeo-cc, its own services  aeo-cc / aeo-cc-tunnel
#   • Its own free port (8530-8560), bound to 127.0.0.1 only
#   • AEO_BRAND=conscious_chemist  → loads the Conscious Chemist config + its
#     own data file (conscious_chemist_aeo_data.json)
#   • Public access via an OUTBOUND Cloudflare tunnel (no inbound ports opened)
#   • Does NOT touch nginx/apache, ports 80/443, or the firewall
#   • Fully reversible (see UNINSTALL at the bottom)
#
# USAGE (run ON the VPS, from the copied source dir, as root/sudo):
#   sudo bash deploy/vps_deploy_conscious_chemist.sh
# ============================================================================
set -euo pipefail

APP_DIR=/opt/aeo-cc
APP_USER=aeo                       # reuse the same isolated service user
SVC_APP=aeo-cc
SVC_TUN=aeo-cc-tunnel
AEO_BRAND=conscious_chemist        # <-- selects the brand config in the app
SRC="$(cd "$(dirname "$0")/.." && pwd)"

say(){ printf "\n\033[1;36m==> %s\033[0m\n" "$*"; }
die(){ printf "\n\033[1;31mERROR: %s\033[0m\n" "$*" >&2; exit 1; }
[ "$(id -u)" = "0" ] || die "Run as root or with sudo."

say "1/8  Read-only inspection (nothing changed yet)"
echo "OS: $(. /etc/os-release 2>/dev/null; echo "${PRETTY_NAME:-unknown}")"
(command -v nginx >/dev/null && echo "nginx present — LEFT UNTOUCHED") || echo "no nginx"
(command -v apache2 >/dev/null && echo "apache present — LEFT UNTOUCHED") || echo "no apache"
echo "Ports in use:"; ss -tlnH 2>/dev/null | awk '{print $4}' | sed 's/.*://' | sort -un | tr '\n' ' '; echo

say "2/8  Pick a FREE high port (8530-8560, localhost only)"
PORT=""
for p in $(seq 8530 8560); do
  if ! ss -tlnH "( sport = :$p )" | grep -q .; then PORT=$p; break; fi
done
[ -n "$PORT" ] || die "No free port found in 8530-8560."
echo "Chosen port: $PORT"

say "3/8  System deps (Python venv only)"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3-venv python3-pip curl rsync >/dev/null
echo "installed: python3-venv, python3-pip, curl, rsync"

say "4/8  Isolated app dir + code sync"
id -u "$APP_USER" &>/dev/null || useradd -r -m -s /usr/sbin/nologin "$APP_USER"
mkdir -p "$APP_DIR"
systemctl stop ${SVC_APP}.service ${SVC_TUN}.service 2>/dev/null || true
rsync -a --delete --exclude '.venv' --exclude 'venv' --exclude '__pycache__' --exclude '.git' "$SRC"/ "$APP_DIR"/
[ -f "$APP_DIR/ixigo_aeo_v2.py" ] || die "app not found in $APP_DIR (did the source copy up?)"
[ -f "$APP_DIR/brand_config.py" ] || die "brand_config.py missing — re-sync the source."
[ -f "$APP_DIR/conscious_chemist_aeo_data.json" ] || echo "WARN: no conscious_chemist_aeo_data.json — dashboard will show 'No data yet' until a run is present."

# .env — reuse the SAME file as the ixigo deploy (keys are identical for all
# brands), so there's a single file to maintain. Falls back to a local one only
# if the shared ixigo .env doesn't exist.
if [ -f /opt/aeo/.env ]; then
  ENV_FILE=/opt/aeo/.env
  echo "using shared .env: /opt/aeo/.env (same keys as ixigo)"
elif [ -f "$APP_DIR/.env" ]; then
  ENV_FILE="$APP_DIR/.env"
  echo "using local .env: $APP_DIR/.env"
else
  cat > "$APP_DIR/.env" <<'ENVX'
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GEMINI_API_KEY=
PERPLEXITY_API_KEY=
SERPAPI_KEY=
ENVX
  chmod 600 "$APP_DIR/.env"
  die "No shared /opt/aeo/.env found. Edit $APP_DIR/.env with your 5 keys and re-run."
fi
echo "ENV_FILE=$ENV_FILE"

say "5/8  Python venv + deps (shared with the ixigo deploy if present)"
if [ -x /opt/aeo/venv/bin/streamlit ]; then
  VENV=/opt/aeo/venv
  echo "reusing shared venv: $VENV"
else
  VENV="$APP_DIR/venv"
  python3 -m venv "$VENV"
  echo "built own venv: $VENV"
fi
# idempotent — ensures required deps (incl. pandas/openpyxl) are present & current
"$VENV/bin/pip" install --upgrade pip -q
"$VENV/bin/pip" install -q -r "$APP_DIR/requirements-deploy.txt"
chown -R "$APP_USER":"$APP_USER" "$APP_DIR"
# only take ownership of a venv we built ourselves (leave the shared one alone)
[ "$VENV" = "$APP_DIR/venv" ] && chown -R "$APP_USER":"$APP_USER" "$VENV"

say "6/8  cloudflared (additive)"
if ! command -v cloudflared &>/dev/null; then
  ARCH=amd64; case "$(uname -m)" in aarch64|arm64) ARCH=arm64;; esac
  curl -fsSL "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-${ARCH}" -o /usr/local/bin/cloudflared
  chmod +x /usr/local/bin/cloudflared
fi
echo "cloudflared: $(command -v cloudflared)"

say "7/8  systemd services (aeo-cc / aeo-cc-tunnel)"
cat > /etc/systemd/system/${SVC_APP}.service <<UNIT
[Unit]
Description=Conscious Chemist AEO Console (Streamlit)
After=network.target
[Service]
Type=simple
User=$APP_USER
WorkingDirectory=$APP_DIR
EnvironmentFile=$ENV_FILE
Environment=AEO_BRAND=$AEO_BRAND
Environment=AEO_DEMO_MODE=1
ExecStart=$VENV/bin/streamlit run ixigo_aeo_v2.py --server.port $PORT --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
Restart=always
RestartSec=3
[Install]
WantedBy=multi-user.target
UNIT

cat > /etc/systemd/system/${SVC_TUN}.service <<UNIT
[Unit]
Description=Cloudflare tunnel for Conscious Chemist AEO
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

say "8/8  Your public link"
URL=""
for i in $(seq 1 45); do
  URL=$(journalctl -u ${SVC_TUN}.service --no-pager 2>/dev/null | grep -oE 'https://[a-z0-9-]+\.trycloudflare\.com' | tail -1 || true)
  [ -n "$URL" ] && break; sleep 2
done
echo "-------------------------------------------------------------"
if [ -n "$URL" ]; then echo "  CONSCIOUS CHEMIST LINK:  $URL"; else
  echo "  Tunnel URL not captured yet — run:"
  echo "    journalctl -u ${SVC_TUN}.service -n 30 --no-pager | grep trycloudflare"
fi
echo "-------------------------------------------------------------"
echo "App status : systemctl status ${SVC_APP} --no-pager"
echo "Tunnel log : journalctl -u ${SVC_TUN} -f"
echo "NOTE: the trycloudflare URL changes on every tunnel restart — re-read it after any restart."
echo
echo "UNINSTALL (removes only Conscious Chemist; ixigo untouched):"
echo "  sudo systemctl disable --now ${SVC_APP} ${SVC_TUN}"
echo "  sudo rm /etc/systemd/system/${SVC_APP}.service /etc/systemd/system/${SVC_TUN}.service"
echo "  sudo systemctl daemon-reload; sudo rm -rf $APP_DIR"
