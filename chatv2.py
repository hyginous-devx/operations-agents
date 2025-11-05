import asyncio

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# Load openAI key from .env file
load_dotenv()

async def main():
    # Create MCP client with OpenSearch connection details
    client = MultiServerMCPClient({
        "opensearch": {
            "url": "http://localhost:9200/_plugins/_ml/mcp/sse?append_to_base_url=true",
            "transport": "sse",
            "headers": {
                "Content-Type": "application/json",
                "Accept-Encoding": "identity",  # Disable compression for SSE
            }
        }
    })

    tools = await client.get_tools()

    # Initialize LangChain agent with tools and model
    agent = create_agent(
        model="ollama:qwen3:8b",
        tools=tools,
        system_prompt="You are a helpful assistant",
    )

    # Execute agent with query to list products
    await agent.ainvoke({"input": "List all the orders"})


if __name__ == "__main__":
    asyncio.run(main())