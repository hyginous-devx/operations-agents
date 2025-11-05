import asyncio
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langchain.agents import AgentType, initialize_agent

# Load openAI key from .env file
load_dotenv()

# Initialize the OpenAI chat model
model = ChatOllama(model="qwen3")


async def main():
    # Create MCP client with OpenSearch connection details
    client = MultiServerMCPClient({
        "opensearch": {
            "url": "http://localhost:9200/_plugins/_ml/mcp",
            "transport": "streamable_http",
            "headers": {
                "Content-Type": "application/json"
            }
        }
    })
    # Get available tools from the MCP server
    tools = await client.get_tools()

    # Initialize LangChain agent with tools and model
    agent = initialize_agent(
        tools=tools,
        llm=model,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=True,
    )

    # Execute agent with query to list products
    await agent.ainvoke({"List all the products"})


if __name__ == "__main__":
    asyncio.run(main())