#!/usr/bin/env bash
# One-time bootstrap for deploying the ixigo AEO Console on a fresh Ubuntu VPS.
# Run as a sudo-capable user. Review each step; it is intentionally explicit.
set -euo pipefail

APP_DIR=/opt/aeo                      # where the repo will live
DOMAIN=aeo.example.com                # <-- change to your domain
APP_USER=aeo                          # service account

echo "==> System packages"
sudo apt update
sudo apt install -y python3-venv python3-pip nginx git apache2-utils

echo "==> Service user + dirs"
id -u "$APP_USER" &>/dev/null || sudo useradd -r -m -s /usr/sbin/nologin "$APP_USER"
sudo mkdir -p "$APP_DIR"

echo "==> Get the code into $APP_DIR (git clone, scp, or rsync your repo here)."
echo "    Expected layout: $APP_DIR/All_Industries/ixigo_aeo_v2.py"
# Example: sudo git clone <your-repo-url> "$APP_DIR"

echo "==> Python venv + dependencies"
sudo python3 -m venv "$APP_DIR/venv"
sudo "$APP_DIR/venv/bin/pip" install --upgrade pip
sudo "$APP_DIR/venv/bin/pip" install -r "$APP_DIR/All_Industries/requirements-deploy.txt"

echo "==> Create $APP_DIR/All_Industries/.env with your API keys (chmod 600):"
cat <<'ENVX'
    OPENAI_API_KEY=...
    ANTHROPIC_API_KEY=...
    GEMINI_API_KEY=...
    PERPLEXITY_API_KEY=...
    SERPAPI_KEY=...          # required for Dynamic (Google Trends) prompts
ENVX
echo "    sudo chmod 600 $APP_DIR/All_Industries/.env"

echo "==> Ownership"
sudo chown -R "$APP_USER":"$APP_USER" "$APP_DIR"

echo "==> systemd service"
sudo cp "$APP_DIR/All_Industries/deploy/aeo.service" /etc/systemd/system/aeo.service
sudo systemctl daemon-reload
sudo systemctl enable --now aeo
sudo systemctl status aeo --no-pager || true

echo "==> nginx reverse proxy"
sudo cp "$APP_DIR/All_Industries/deploy/nginx-aeo.conf" /etc/nginx/sites-available/aeo
sudo sed -i "s/aeo.example.com/$DOMAIN/" /etc/nginx/sites-available/aeo
sudo ln -sf /etc/nginx/sites-available/aeo /etc/nginx/sites-enabled/aeo
sudo rm -f /etc/nginx/sites-enabled/default
# set a login (edit user as you like)
sudo htpasswd -c /etc/nginx/.htpasswd ixigo
sudo nginx -t && sudo systemctl reload nginx

echo "==> Firewall"
sudo ufw allow 'Nginx Full' || true
sudo ufw allow OpenSSH || true
# NOTE: do NOT open 8520 — the app binds to 127.0.0.1 and is only reached via nginx.

echo "==> HTTPS (Let's Encrypt)"
echo "    sudo apt install -y certbot python3-certbot-nginx"
echo "    sudo certbot --nginx -d $DOMAIN"

echo "==> Done. App: https://$DOMAIN   Logs: journalctl -u aeo -f"
