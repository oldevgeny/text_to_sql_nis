#!/usr/bin/env bash
# Прямое выполнение SQL (только SELECT, гард-рейл блокирует write-операции).
set -euo pipefail
BASE=${BASE:-http://localhost:18001}

curl -sS -X POST "${BASE}/api/sql" \
  -H 'Content-Type: application/json' \
  -d '{
    "sql": "SELECT current_database(), current_user, now()"
  }' | jq .
