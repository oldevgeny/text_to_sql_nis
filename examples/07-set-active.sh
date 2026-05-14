#!/usr/bin/env bash
# Активировать подключение по id.
#
# Использование:
#   bash 07-set-active.sh <connection_id>
set -euo pipefail
BASE=${BASE:-http://localhost:18001}
CONN_ID=${1:?Provide connection id as first arg}

curl -sS -X POST "${BASE}/api/schema/connections/${CONN_ID}/activate" \
  -H 'Content-Type: application/json' \
  -d '{}' | jq .
