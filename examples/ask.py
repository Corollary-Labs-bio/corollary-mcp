#!/usr/bin/env python3
"""Call the Corollary MCP server from Python, with no dependencies.

    python examples/ask.py                                   # list the tools
    python examples/ask.py search_scientific_ai query="phage annotation" limit=5
    python examples/ask.py get_scientific_ai_details ref=esmfold2
    python examples/ask.py --json compare_scientific_ai_for_task task=molecular-docking

No key is needed. --json prints the structured result instead of the text.
"""

import json
import sys
import urllib.request

URL = "https://corollary-labs.com/mcp"


def rpc(method, params=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    request = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "corollary-mcp-example"})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read().decode("utf-8")
    if "text/event-stream" in response.headers.get("Content-Type", ""):
        raw = next(line[5:] for line in raw.splitlines() if line.startswith("data:"))
    answer = json.loads(raw)
    if "error" in answer:
        raise SystemExit(f"{answer['error'].get('code')}: {answer['error'].get('message')}")
    return answer["result"]


def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    if not argv:
        for tool in rpc("tools/list")["tools"]:
            arguments = ", ".join(tool["inputSchema"].get("properties", {})) or "no arguments"
            print(f"{tool['name']}  ({arguments})\n    {tool['title']}\n")
        return
    name, arguments = argv[0], {}
    for pair in argv[1:]:
        key, sep, value = pair.partition("=")
        if not sep:
            raise SystemExit(f'Arguments are written name=value; got "{pair}".')
        arguments[key] = int(value) if key == "limit" and value.isdigit() else value
    result = rpc("tools/call", {"name": name, "arguments": arguments})
    if result.get("isError"):
        raise SystemExit(result["content"][0]["text"])
    print(json.dumps(result.get("structuredContent"), indent=2, ensure_ascii=False) if as_json else result["content"][0]["text"])


if __name__ == "__main__":
    main(sys.argv[1:])
