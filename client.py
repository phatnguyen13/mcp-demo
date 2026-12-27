import asyncio, json, sys
from mcp import Client, StdioServerParameters

# tap.py sits in the middle and records the raw traffic
room = StdioServerParameters(
    command=sys.executable, args=["tap.py", "server.py"])

async def main():
    async with Client(room) as client:
        menu = await client.list_tools()
        for tool in menu.tools:
            print(tool.name, "-", tool.description)

        # the AI reads that menu and picks a tool + arguments
        if len(sys.argv) > 1:
            name, args = sys.argv[1], json.loads(sys.argv[2])
            result = await client.call_tool(name, args)
            print(result.content[0].text)

asyncio.run(main())
