// Run with: NORMATO_SANDBOX_KEY=sbx_... npx tsx examples/typescript/quickstart.ts
// (or node --experimental-strip-types examples/typescript/quickstart.ts on Node 22.6+)

const MCP_URL = process.env.NORMATO_MCP_URL ?? "https://sandbox.normato.io/mcp";
const API_KEY = process.env.NORMATO_SANDBOX_KEY?.trim();

if (!API_KEY) {
  console.error("Defina NORMATO_SANDBOX_KEY (prefixo sbx_*) antes de executar.");
  process.exit(1);
}

interface JsonRpcResponse {
  jsonrpc: "2.0";
  id: number | string | null;
  result?: Record<string, unknown>;
  error?: { code: number; message: string };
}

async function callMcp(
  method: string,
  params: Record<string, unknown>,
  id = 1
): Promise<JsonRpcResponse> {
  const res = await fetch(MCP_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
      Accept: "application/json",
      "User-Agent": "normato-quickstart-ts/0.8.0",
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`HTTP ${res.status}: ${text}`);
  }
  return (await res.json()) as JsonRpcResponse;
}

async function main() {
  const init = await callMcp(
    "initialize",
    {
      protocolVersion: "2025-03-26",
      capabilities: {},
      clientInfo: { name: "normato-quickstart-ts", version: "0.8.0" },
    },
    1
  );
  console.log("Servidor MCP:", init.result);

  const kyb = await callMcp(
    "tools/call",
    {
      name: "radar_kyb_dossie",
      arguments: { cnpj: "12345678000195" },
    },
    2
  );
  console.log("Dossie Radar KYB:", JSON.stringify(kyb.result, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
