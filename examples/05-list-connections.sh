#!/usr/bin/env bash
# Список сохранённых подключений.
set -euo pipefail
BASE=${BASE:-http://localhost:18001}
curl -sS "${BASE}/api/schema/connections" | jq .
