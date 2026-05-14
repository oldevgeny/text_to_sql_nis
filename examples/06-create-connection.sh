#!/usr/bin/env bash
# Создать новое подключение.
set -euo pipefail
BASE=${BASE:-http://localhost:18001}

curl -sS -X POST "${BASE}/api/schema/connections" \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "my-staging",
    "host": "localhost",
    "port": 5433,
    "database": "testdb",
    "username": "testuser",
    "password": "testpass",
    "ssl_mode": "disable"
  }' | jq .
