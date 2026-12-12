"""Normato MCP Streamable HTTP quickstart (stdlib only, zero external deps)."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any

MCP_URL = os.environ.get("NORMATO_MCP_URL", "https://sandbox.normato.io/mcp")


def mcp_request(api_key: str, method: str, params: dict[str, Any], rpc_id: int = 1) -> dict[str, Any]:
    body = json.dumps(
        {"jsonrpc": "2.0", "id": rpc_id, "method": method, "params": params}
    ).encode("utf-8")
    req = urllib.request.Request(
        MCP_URL,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "normato-quickstart-python/0.8.0",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    api_key = os.environ.get("NORMATO_SANDBOX_KEY", "").strip()
    if not api_key:
        print("Defina NORMATO_SANDBOX_KEY (prefixo sbx_*) antes de executar.", file=sys.stderr)
        return 1

    try:
        tools = mcp_request(api_key, "tools/list", {}, rpc_id=1)
        tool_names = [t["name"] for t in tools.get("result", {}).get("tools", [])]
        print(f"Tools disponiveis ({len(tool_names)}): {', '.join(tool_names)}")

        pj = mcp_request(
            api_key,
            "tools/call",
            {"name": "pj_lookup_cnpj", "arguments": {"cnpj": "33000167000101"}},
            rpc_id=2,
        )
        print("\nResultado pj_lookup_cnpj (MEI 213-5 sandbox):")
        print(json.dumps(pj.get("result", {}), indent=2, ensure_ascii=False))

        cep = mcp_request(
            api_key,
            "tools/call",
            {"name": "geo_lookup_cep", "arguments": {"cep": "01310100"}},
            rpc_id=3,
        )
        print("\nResultado geo_lookup_cep (01310-100):")
        print(json.dumps(cep.get("result", {}), indent=2, ensure_ascii=False))
        return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
