#!/usr/bin/env bash
set -euo pipefail
: "${NORMATO_SANDBOX_KEY:?Defina NORMATO_SANDBOX_KEY (prefixo sbx_*)}"

curl -fsS -X POST "https://sandbox.normato.io/v1/fiscal/reforma/simular" \
  -H "Authorization: Bearer ${NORMATO_SANDBOX_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "receita_bruta_mensal_centavos": 8000000,
    "ano_referencia": 2027,
    "regime_atual": "simples_nacional",
    "insumos_creditaveis_mensal_centavos": 2000000
  }'
