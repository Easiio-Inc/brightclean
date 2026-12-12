#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PORT="${BRIGHTCLEAN_WP_PORT:-8091}"
HOST="${BRIGHTCLEAN_WP_HOST:-$(hostname -I | awk '{print $1}')}"
cd "$ROOT/brightclean-wp-theme"
printf 'Starting BrightClean WordPress at http://%s:%s/\n' "$HOST" "$PORT"
exec npx @wp-playground/cli@latest server \
  --auto-mount \
  --mount "$ROOT/brightclean-backend-console:/wordpress/wp-content/plugins/brightclean-backend-console" \
  --blueprint "$ROOT/blueprint.json" \
  --login \
  --port "$PORT" \
  --site-url "http://$HOST:$PORT"
