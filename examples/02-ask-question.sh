#!/usr/bin/env bash
# Задать вопрос на естественном языке. Используется активное подключение.
#
# Использование:
#   bash 02-ask-question.sh "Сколько пользователей зарегистрировалось вчера?"
set -euo pipefail
BASE=${BASE:-http://localhost:18001}
QUESTION=${1:-"How many users are there?"}

curl -sS -X POST "${BASE}/api/messages" \
  -H 'Content-Type: application/json' \
  -d "$(cat <<EOF
{
  "messages": [
    {"role": "user", "content": "${QUESTION}"}
  ]
}
EOF
)" | jq .
