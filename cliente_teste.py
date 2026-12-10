import asyncio
import json
import atexit
import logging
import os
import sys

logging.disable(logging.CRITICAL)
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def _parse_item(raw: str) -> object:
    try:
        return json.loads(raw)
    except Exception:
        return raw

def _parse_content(result, expect_list: bool = False) -> object:
    items = []
    for item in getattr(result, "content", []) or []:
        text = getattr(item, "text", None)
        if text is not None:
            items.append(_parse_item(text))
    if not items and getattr(result, "structuredContent", None) is not None:
        items.append(result.structuredContent)
    if expect_list:
        if len(items) == 1 and isinstance(items[0], list):
            return items[0]
        return items
    return items[0] if items else None

async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=["servidor_mcp.py"])
    errlog = open(os.devnull, 'w', encoding='utf-8')
    atexit.register(errlog.close)
    async with stdio_client(params, errlog=errlog) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]
            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})
            return {"tools": nomes, "criar_resultado": _parse_content(criar, expect_list=False), "listar_resultado": _parse_content(listar, expect_list=True)}

if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
