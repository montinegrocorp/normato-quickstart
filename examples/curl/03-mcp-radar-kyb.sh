#!/usr/bin/env bash
set -euo pipefail
: "${NORMATO_SANDBOX_KEY:?Defina NORMATO_SANDBOX_KEY (prefixo sbx_*)}"

curl -fsS -X POST "https://sandbox.normato.io/mcp" \
  -H "Authorization: Bearer ${NORMATO_SANDBOX_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
      "name": "radar_kyb_dossie",
      "arguments": { "cnpj": "12345678000195" }
    }
  }'
