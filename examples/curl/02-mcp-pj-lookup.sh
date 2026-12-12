#!/usr/bin/env bash
set -euo pipefail
: "${NORMATO_SANDBOX_KEY:?Defina NORMATO_SANDBOX_KEY (prefixo sbx_*)}"

curl -fsS -X POST "https://sandbox.normato.io/mcp" \
  -H "Authorization: Bearer ${NORMATO_SANDBOX_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
      "name": "pj_lookup_cnpj",
      "arguments": { "cnpj": "33000167000101" }
    }
  }'
