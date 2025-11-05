import asyncio

from fastmcp import Client
from ollama import chat, ChatResponse


async def main():
    async with Client("http://localhost:9200/_plugins/_ml/mcp") as client:
        tools = await client.list_tools()
        tool = tools[0]
        for t in tools:
            print( t.name )
            if t.name == "SearchIndexTool":
                print( t.name )
                tool = t

        messages = [{'role': 'user', 'content': ''}]

        # Initialize LangChain agent with tools and model
        response: ChatResponse = chat(
            model='qwen3',
            messages=messages,
            tools=[tool],  # Python SDK supports passing tools as functions
            stream=True
        )

        print(response)

if __name__ == "__main__":
    asyncio.run(main())
