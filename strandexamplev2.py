from mcp.client.streamable_http import streamablehttp_client
from strands import Agent
from strands.models.ollama import OllamaModel
from strands.tools.mcp import MCPClient
import json

streamable_http_mcp_client = MCPClient(lambda: streamablehttp_client("http://localhost:9200/_plugins/_ml/mcp"))

# Manual approach
def main():

    # Create an Ollama model instance
    ollama_model = OllamaModel(
        host="http://localhost:11434",  # Ollama server address
        model_id="qwen3:0.6b"               # Specify which model to use
    )

    with streamable_http_mcp_client:
        tools = streamable_http_mcp_client.list_tools_sync()
        #tool = tools[0]
        #for t in tools:
        #    print( t._agent_tool_name )
        #    if t._agent_tool_name == "SearchIndexTool":
        #        print( t._agent_tool_name )
        #        tool = t

        data = {'input': {'index': 'opensearch_dashboards_sample_data_ecommerce', 'query': {'query': {'match_all': {}}}}}
        json_string = json.dumps(data)

        system_prompt = f"""You are an expert query dsl generator. Your task is to provide a query dsl based on the input natural language question. 
            Follow below steps 
            1. Fetch all the available MCP tools
            2. List all the indexes using ListIndexTool mcp tool
            3. Get the relevant index based on input natural language question, output to index_name variable
            4. Convert the input natural language question to Opensearch query DSL with below format ${json_string}
            5. Search with above generated query DSL using SearchIndexTool mcp tool"""

        agent = Agent(system_prompt=system_prompt, tools=tools, model=ollama_model)
        agent("{\"input\": \"List all the product names\"")

if __name__ == "__main__":
    main()