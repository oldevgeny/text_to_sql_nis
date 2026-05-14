#!/usr/bin/env bash
# Follow-up: первый вопрос задаёт контекст, второй уточняет.
# Агент переиспользует найденные таблицы из предыдущего вызова.
set -euo pipefail
BASE=${BASE:-http://localhost:18001}

curl -sS -X POST "${BASE}/api/messages" \
  -H 'Content-Type: application/json' \
  -d '{
    "messages": [
      {"role": "user", "content": "Top-10 categories by revenue last month"},
      {"role": "assistant", "content": "(prior answer with table)"},
      {"role": "user", "content": "Now break down each top-3 by sub-categories"}
    ]
  }' | jq .
