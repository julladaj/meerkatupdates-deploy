#!/usr/bin/env bash
#
# deploy.sh — build Meerkat Updates and deploy it behind nginx on Ubuntu.
#
# Run this ON the Ubuntu VM, as root (or with sudo):
#
#   sudo DOMAIN=meerkatupdates.com EMAIL=you@example.com ./deploy/deploy.sh
#
# Options:
#   --tls      Force TLS (requires EMAIL to be set to a real address)
#   --no-tls   Serve plain HTTP only (no Let's Encrypt)
#   --help     Show this help
#
# Environment:
#   DOMAIN       Domain name (default: meerkatupdates.com)
#   EMAIL        Email for Let's Encrypt (enables TLS automatically when set)
#   HUGO_VERSION Hugo version to install if missing (default: 0.172.3)
#
# What it does (idempotent, safe to re-run):
#   1. Installs nginx + rsync (+ certbot when TLS is on).
#   2. Installs Hugo extended if missing.
#   3. Builds the site: hugo --gc --minify  ->  ./public
#   4. Syncs ./public to /var/www/meerkatupdates
#   5. Writes and enables the nginx server config (HTTP/2, gzip, caching).
#   6. With TLS: gets a Let's Encrypt certificate (webroot), enables HTTPS
#      with an HTTP->HTTPS redirect, and installs a renewal hook that
#      reloads nginx. Renewal itself is handled by certbot's timer.

set -euo pipefail

DOMAIN="${DOMAIN:-meerkatupdates.com}"
EMAIL="${EMAIL:-}"
HUGO_VERSION="${HUGO_VERSION:-0.172.3}"
WEB_ROOT="/var/www/meerkatupdates"
SITE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NGINX_SITE="meerkatupdates"
NGINX_AVAIL="/etc/nginx/sites-available/${NGINX_SITE}"
NGINX_ENABLED="/etc/nginx/sites-enabled/${NGINX_SITE}"

TLS_MODE="auto" # auto | on | off

log() { printf '==> %s\n' "$*"; }
die() { printf 'error: %s\n' "$*" >&2; exit 1; }

usage() {
  cat <<'USAGE'
Usage: sudo DOMAIN=<domain> EMAIL=<email> ./deploy/deploy.sh [--tls | --no-tls]

Builds the Hugo site and serves it from /var/www/meerkatupdates via nginx.
With TLS (EMAIL set or --tls), obtains a Let's Encrypt certificate and
redirects HTTP to HTTPS. See the README for details.
USAGE
}

while [ $# -gt 0 ]; do
  case "$1" in
    --tls)     TLS_MODE="on" ;;
    --no-tls)  TLS_MODE="off" ;;
    --help|-h) usage; exit 0 ;;
    *) die "Unknown option: $1 (try --help)" ;;
  esac
  shift
done

if [ "$TLS_MODE" = "auto" ]; then
  if [ -n "$EMAIL" ]; then TLS_MODE="on"; else TLS_MODE="off"; fi
fi
if [ "$TLS_MODE" = "on" ] && { [ -z "$EMAIL" ] || [ "$EMAIL" = "you@example.com" ]; }; then
  die "TLS requested but EMAIL is not set to a real address. Set EMAIL=you@example.com or use --no-tls."
fi

[ "$(id -u)" -eq 0 ] || die "Please run as root: sudo $0"
command -v apt-get >/dev/null 2>&1 || die "This script targets Ubuntu/Debian (apt-get not found)."

export DEBIAN_FRONTEND=noninteractive

# --- 1. packages -------------------------------------------------------------
PKGS=(nginx rsync ca-certificates curl)
[ "$TLS_MODE" = "on" ] && PKGS+=(certbot)
log "Installing packages: ${PKGS[*]}"
apt-get update -qq
apt-get install -y -qq --no-install-recommends "${PKGS[@]}"

# --- 2. Hugo -----------------------------------------------------------------
install_hugo() {
  if [ -x /usr/local/bin/hugo ] && /usr/local/bin/hugo version 2>/dev/null | grep -qF "v${HUGO_VERSION}"; then
    log "Hugo v${HUGO_VERSION} already installed."
    return
  fi
  local arch
  case "$(uname -m)" in
    x86_64|amd64)  arch="amd64" ;;
    aarch64|arm64) arch="arm64" ;;
    armv7l)        arch="arm" ;;
    *) die "Unsupported architecture: $(uname -m)" ;;
  esac
  log "Installing Hugo extended v${HUGO_VERSION} (linux-${arch}) ..."
  curl -fsSL "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_extended_${HUGO_VERSION}_linux-${arch}.tar.gz" \
    | tar -xz -C /usr/local/bin hugo
  chmod 0755 /usr/local/bin/hugo
}
install_hugo
HUGO_BIN="/usr/local/bin/hugo"

# This VM's default umask is 0077, which would create 0600 files that
# nginx (www-data) cannot read; use 022 for the build/publish steps.
umask 022

# --- 3. build ------------------------------------------------------------------
log "Building the site ..."
cd "$SITE_DIR"
"$HUGO_BIN" --gc --minify

# --- 4. publish files -----------------------------------------------------------
log "Syncing public/ -> ${WEB_ROOT}/"
mkdir -p "$WEB_ROOT"
rsync -a --delete "${SITE_DIR}/public/" "${WEB_ROOT}/"
# Normalize modes/ownership so files created under any umask stay readable
# by nginx (www-data) and by the openbot user.
chown -R openbot:openbot "${WEB_ROOT}" 2>/dev/null || true
find "${WEB_ROOT}" -type d -exec chmod 755 {} +
find "${WEB_ROOT}" -type f -exec chmod 644 {} +

# --- 5. nginx config -------------------------------------------------------------
# Shared location/gzip block used by every server block.
emit_common() {
  cat <<'NGINX'
    # Fingerprinted static assets: cache hard for a year.
    location ~* \.(css|js|svg|png|jpe?g|webp|avif|woff2|ico)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
        access_log off;
        try_files $uri =404;
    }

    # Feeds and sitemap: short cache so updates show up quickly.
    location ~* \.xml$ {
        expires 1h;
        add_header Cache-Control "public, max-age=3600";
    }

    gzip on;
    gzip_vary on;
    gzip_comp_level 6;
    gzip_min_length 256;
    gzip_proxied any;
    gzip_types text/plain text/css text/xml application/xml application/json
               application/rss+xml application/javascript text/javascript
               image/svg+xml;
    # text/html is compressed by nginx automatically when gzip is on.
NGINX
}

# write_conf <yes|no> — writes the full server config; "yes" adds the HTTPS
# server block (certificate paths must already exist for nginx -t to pass).
write_conf() {
  local with_tls="$1"
  {
    echo "# Meerkat Updates — managed by deploy/deploy.sh"
    if [ "$with_tls" = "yes" ]; then
      cat <<EOF
# HTTP: ACME challenges, then redirect everything else to HTTPS.
server {
    listen 80;
    listen [::]:80;
    server_name ${DOMAIN} www.${DOMAIN};

    location ^~ /.well-known/acme-challenge/ {
        default_type "text/plain";
        try_files \$uri =404;
    }

    location / {
        return 301 https://\$host\$request_uri;
    }
}

# HTTPS. HTTP/2 is enabled via the listen flag, which works on the nginx
# versions shipped with Ubuntu 22.04 and 24.04 (the newer standalone
# "http2 on" directive needs nginx >= 1.25.1).
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name ${DOMAIN} www.${DOMAIN};

    ssl_certificate     /etc/letsencrypt/live/${DOMAIN}/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/${DOMAIN}/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 1d;
    ssl_session_tickets off;
    # Uncomment once HTTPS is confirmed working for every URL:
    # add_header Strict-Transport-Security "max-age=31536000" always;

    root ${WEB_ROOT};
    index index.html;

    location / {
        try_files \$uri \$uri/ =404;
    }

EOF
      emit_common
      echo "}"
    else
      cat <<EOF
server {
    listen 80;
    listen [::]:80;
    server_name ${DOMAIN} www.${DOMAIN};

    root ${WEB_ROOT};
    index index.html;

    # Let's Encrypt HTTP-01 challenges (used if TLS is enabled later).
    location ^~ /.well-known/acme-challenge/ {
        default_type "text/plain";
        try_files \$uri =404;
    }

    location / {
        try_files \$uri \$uri/ =404;
    }

EOF
      emit_common
      echo "}"
    fi
  } > "$NGINX_AVAIL"
}

reload_nginx() {
  if systemctl is-active --quiet nginx; then
    systemctl reload nginx
  else
    systemctl restart nginx
  fi
}

log "Writing nginx config (HTTP only) ..."
write_conf "no"
ln -sfn "$NGINX_AVAIL" "$NGINX_ENABLED"
rm -f /etc/nginx/sites-enabled/default
nginx -t
systemctl enable nginx >/dev/null 2>&1 || true
reload_nginx

# --- 6. TLS ---------------------------------------------------------------------
if [ "$TLS_MODE" = "on" ]; then
  if [ -d "/etc/letsencrypt/live/${DOMAIN}" ]; then
    log "Certificate for ${DOMAIN} already present; skipping issuance."
  else
    log "Requesting Let's Encrypt certificate for ${DOMAIN} (webroot) ..."
    certbot certonly --webroot -w "$WEB_ROOT" \
      -d "$DOMAIN" -d "www.$DOMAIN" \
      --non-interactive --agree-tos -m "$EMAIL"
  fi
  log "Enabling HTTPS ..."
  write_conf "yes"
  nginx -t
  reload_nginx

  mkdir -p /etc/letsencrypt/renewal-hooks/deploy
  cat > /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh <<'HOOK'
#!/bin/sh
systemctl reload nginx
HOOK
  chmod +x /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
fi

# --- firewall (best effort) -------------------------------------------------------
if command -v ufw >/dev/null 2>&1 && ufw status 2>/dev/null | grep -q "Status: active"; then
  log "ufw is active: allowing 'Nginx Full'"
  ufw allow 'Nginx Full' >/dev/null
fi

# --- summary -----------------------------------------------------------------------
SCHEME="http"
[ "$TLS_MODE" = "on" ] && SCHEME="https"
log "Done."
cat <<EOF

  Site URL:   ${SCHEME}://${DOMAIN}/
  Web root:   ${WEB_ROOT}
  Nginx conf: ${NGINX_AVAIL}
  Check:      curl -I ${SCHEME}://${DOMAIN}/

  Notes:
  - DNS must point ${DOMAIN} and www.${DOMAIN} at this server before TLS works.
  - Re-run this script any time to redeploy; it is idempotent.
  - Brotli: Ubuntu's nginx has no brotli module, so gzip is used.
    See README.md for brotli/Caddy options.
EOF