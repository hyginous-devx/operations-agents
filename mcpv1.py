import asyncio, logging
from fastmcp import Client


async def main():
    async with Client("http://localhost:9200/_plugins/_ml/mcp") as client:
        for t in await client.list_tools():
            print(t.name)
        r = await client.call_tool("ListIndexTool", {"index": "opensearch_dashboards_sample_data_ecommerce", "query": {}}
)
        print("result: ", r)

if __name__ == "__main__":
    asyncio.run(main())
