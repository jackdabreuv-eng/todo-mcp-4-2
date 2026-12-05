import asyncio
import json
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _parse_content(result, expect_list: bool = False) -> object:
    parsed_items = []
    for item in result.content:
        text = getattr(item, "text", None)
        if text is not None:
            parsed_items.append(json.loads(text))
    if not parsed_items:
        raise ValueError("Conteudo vazio")
    if expect_list:
        if len(parsed_items) == 1 and isinstance(parsed_items[0], list):
            return parsed_items[0]
        return parsed_items
    return parsed_items[0]


async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=["servidor_mcp.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]
            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})
            return {
                "tools": nomes,
                "criar_resultado": _parse_content(criar, expect_list=False),
                "listar_resultado": _parse_content(listar, expect_list=True),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
