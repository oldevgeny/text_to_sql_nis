#!/usr/bin/env bash
# Принудительно пересканировать схему (полезно после миграций).
#
# Использование:
#   bash 08-rescan-schema.sh <connection_id>
set -euo pipefail
BASE=${BASE:-http://localhost:18001}
CONN_ID=${1:?Provide connection id as first arg}

curl -sS -X POST "${BASE}/api/schema/connections/${CONN_ID}/scan" \
  -H 'Content-Type: application/json' \
  -d '{}' | jq .
