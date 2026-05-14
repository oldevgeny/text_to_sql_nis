#!/usr/bin/env bash
# Health-check.
set -euo pipefail
BASE=${BASE:-http://localhost:18001}
curl -sS -i "${BASE}/health"
echo
