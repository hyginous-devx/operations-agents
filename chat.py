import asyncio
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_community.llms import Ollama
from langchain.agents import AgentExecutor, create_react_agent

# Load openAI key from .env file
load_dotenv()

# Initialize the OpenAI chat model
model = Ollama(model="qwen3")


async def main():
    # Create MCP client with OpenSearch connection details
    async with MultiServerMCPClient({
        "opensearch": {
            "url": "http://localhost:9200/_plugins/_ml/mcp/sse?append_to_base_url=true",
            "transport": "sse",
            "headers": {
                "Content-Type": "application/json",
                "Accept-Encoding": "identity",  # Disable compression for SSE
            }
        }
    }) as client:
        # Get available tools from the MCP server
        tools = client.get_tools()

        # Initialize LangChain agent with tools and model
        agent = initialize_agent(
            tools=tools,
            llm=model,
            agent=AgentType.OPENAI_FUNCTIONS,
            verbose=True,
        )

        # Execute agent with query to list products
        await agent.ainvoke({"input": "List all the products"})


if __name__ == "__main__":
    asyncio.run(main())