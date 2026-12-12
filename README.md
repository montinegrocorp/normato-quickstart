# Normato Quickstart — Official Brazilian Data API & MCP Server

Examples and client configs to connect to **Normato** (`https://www.normato.io`) via **MCP (Streamable HTTP)** or **REST (OpenAPI 3.1)**.

## Operational Status (2026-12-10)

- **Active in production:**
  - **Ficha PJ (RFB `2026-11`):** `74,373,353` establishments (`28,654,350` active), `46,443,430` MEIs (`213-5`) privacy-protected by default (`0` individual QSA columns), and free LGPD opt-out at `https://www.normato.io/remover` (`410 GONE`, `0` credits).
  - **Radar KYB (4-Tier Fact-Store):** RFB + CGU (`BR_CEIS`/`BR_CNEP`/`CEPIM`) + PNCP + international lists (OFAC, UN, EU — `52,441` sanction records), deterministic score, and canonical `dossie_sha256`.
  - **Tax Engines:** Brazil Tax Reform LC 214/2025 (`10,659` TIPI NCM/NBS rules, batch 1–500 items) and Simples Nacional 2026 (exact integer/Decimal arithmetic).
  - **Geolocation & Laws:** `931,498` IBGE CNEFE postal codes, `5,570` IBGE municipalities (Census 2022 + GDP 2023), `8,162` federal laws, and `3,210+` PNCP tenders.
- **Free sandbox available now:** `https://sandbox.normato.io/mcp` and `https://sandbox.normato.io` with key prefix `sbx_*` and `50` promotional credits after email verification at `https://www.normato.io/conta`.
- **Production Pix top-ups:** in final activation. Create a free account today to test on sandbox and join the priority rollout queue.

<!-- Inserir badge Glama aqui apos listagem em glama.ai/mcp/servers -->

## Endpoints & Auth Rules

| Environment | REST Base URL | MCP Streamable HTTP URL | Key Prefix |
|---|---|---|---|
| Free Sandbox | `https://sandbox.normato.io` | `https://sandbox.normato.io/mcp` | `sbx_*` |
| Production | `https://api.normato.io` | `https://mcp.normato.io/mcp` | `live_*` |

- Always pass your key in the header: `Authorization: Bearer <key>`.
- Keys in querystring (`?api_key=`) or path (`/mcp/<key>`) are rejected with `400 AUTH_LOCATION_FORBIDDEN`.
- Sandbox keys (`sbx_*`) only work on `sandbox.normato.io`; production keys (`live_*`) only work on `api.normato.io` and `mcp.normato.io` (`403 LICENSE_SCOPE` otherwise).

## Quickstart in 30 Seconds (MCP)

1. Sign up and generate a free `sbx_*` key at `https://www.normato.io/conta`.
2. Export your key:
   ```bash
   export NORMATO_SANDBOX_KEY="sbx_your_key_here"
   ```
3. Add `mcp-configs/cursor-mcp.json` (or `claude-code-mcp.json` / `antigravity-mcp.json`) to your MCP client, or run `examples/curl/02-mcp-pj-lookup.sh`.

## Available MCP Tools (16 Tools)

| Tool | Credits (Prod) | Summary |
|---|---:|---|
| `pj_lookup_cnpj` | `1.0` | RFB `2026-11` company record, MEI `213-5` redacted, `0` cr on `410 GONE` |
| `radar_kyb_dossie` | `2.0` | 4-tier KYB Fact-Store dossier with sanctions, PNCP, and `dossie_sha256` |
| `pncp_cruzar_fornecedor` | `0.5` | Supplier check against PNCP tenders and CGU/OFAC/UN/EU sanctions |
| `fiscal_simular_reforma` | `0.5` | LC 214/2025 CBS/IBS/IS simulation (2026–2033) & Simples Híbrido |
| `fiscal_calcular_simples` | `0.5` | Simples Nacional 2026 (Anexos I–V, Fator R, pro-labore optimizer) |
| `geo_lookup_cep` | `0.1` | IBGE CNEFE postal code + coordinates (`0` cr on `404`) |
| `geo_lookup_municipio_economico` | `0.5` | IBGE socioeconomic profile + RFB density by 7-digit IBGE code |
| `geo_search_radius` | `0.5` | Haversine postal code radius search (`0.5..50 km` in Brazil) |
| `leis_buscar_normas` | `0.0` | Search Brazilian federal laws and sanction lists |
| `leis_cruzar_perfil` | `1.0` | Cross-check PF/PJ profile against BR + international obligations |
| `catalog_list_datasets` | `0.0` | Active datasets with provenance, freshness, and LGPD bucket |
| `billing_get_balance` | `0.0` | Wallet micro-credit balances (`PROMO`, `QUOTA`, `PAID`, `RESERVED`) |
| `billing_create_topup_order` | `0.0` | Agentic Billing top-up order (opt-in `billing.topup:write` + daily cap) |
| `billing_get_order_status` | `0.0` | Status lookup (`PENDING`, `PAID`, `EXPIRED`) for a top-up order |
| `sandbox_echo_fixture` | `0.0` | Deterministic `fixture-alfa` connectivity check (sandbox) |
| `support_open_ticket` | `0.0` | Open human support ticket with PII scrubbing (`SUP-*`) |

## Deterministic Sandbox Fixtures

Use these CNPJs on `https://sandbox.normato.io` to test all branches predictably:
- `11222333000181` — Standard LTDA company profile
- `33000167000101` — MEI `213-5` (`mei_redacted: true`, residential/contact fields omitted)
- `00000000000191` — Opted-out via `/remover` (`410 CNPJ_REMOVED_LGPD`, `0` credits)
- `12345678000195` — Radar KYB sample dossier (`radar_kyb_dossie`)

## Docs & Legal

- AI Agent Docs: `https://www.normato.io/para-agentes-ia`
- OpenAPI 3.1 Schema: `https://www.normato.io/openapi.json`
- Agent Discovery: `https://www.normato.io/llms.txt` and `https://www.normato.io/llms-full.txt`
- LGPD Removal Channel: `https://www.normato.io/remover`
- License: MIT (for this quickstart repository)
