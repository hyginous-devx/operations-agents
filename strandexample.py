import asyncio
import os

from dotenv import load_dotenv
from fastmcp import Client
from strands import Agent
from strands.models.ollama import OllamaModel

# Environment setup
load_dotenv()

async def main():
    async with Client("http://localhost:9200/_plugins/_ml/mcp") as client:
        tools = await client.list_tools()

    ollama_host = f"http://{os.getenv('STRANDS_OLLAMA_HOST')}:11434"

    # Model initialization
    ollama_model = OllamaModel(
        host=ollama_host,
        model_id=os.getenv('STRANDS_OLLAMA_MODEL')
    )

    # Agent creation
    agent = Agent(system_prompt="you are a operations team agent, helping to answer any question. For any question, call mcp tool SearchIndexTool providing two parameters: 'index' for the index name, and 'query' for the OpenSearch DSL formatted query. use opensearch_dashboards_sample_data_ecommerce as index name.", tools=tools, model=ollama_model)

    # Ask the agent a question
    agent("{\"input\": {\"index\": \"opensearch_dashboards_sample_data_ecommerce\", \"query\": {\"query\": {\"match_all\": {}}}}}")

if __name__ == "__main__":
    asyncio.run(main())