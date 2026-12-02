import asyncio

from fastmcp import Client


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp") as client:
        tools = await client.list_tools()

        print("Available Tools:")
        for tool in tools:
            print(tool.name)

        result = await client.call_tool("add", {"a": 10, "b": 20})
        print("Result:", result.data)


if __name__ == "__main__":
    asyncio.run(main())
