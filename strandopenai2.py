from mcp.client.streamable_http import streamablehttp_client
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient
import json

streamable_http_mcp_client = MCPClient(lambda: streamablehttp_client("http://localhost:9200/_plugins/_ml/mcp"))

# Manual approach
def main():

    # Create an Ollama model instance
    model = OpenAIModel(
        client_args={
            "api_key": "bedrock-api-key-YmVkcm9jay5hbWF6b25hd3MuY29tLz9BY3Rpb249Q2FsbFdpdGhCZWFyZXJUb2tlbiZYLUFtei1BbGdvcml0aG09QVdTNC1ITUFDLVNIQTI1NiZYLUFtei1DcmVkZW50aWFsPUFTSUFWU01GUFpLUVFLVTVHTlVNJTJGMjAyNTExMDUlMkZ1cy1lYXN0LTElMkZiZWRyb2NrJTJGYXdzNF9yZXF1ZXN0JlgtQW16LURhdGU9MjAyNTExMDVUMDA1MDIwWiZYLUFtei1FeHBpcmVzPTQzMjAwJlgtQW16LVNlY3VyaXR5LVRva2VuPUlRb0piM0pwWjJsdVgyVmpFTG4lMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkZ3RWFDWFZ6TFdWaGMzUXRNU0pITUVVQ0lDcTlCbkM0bVJuYks5RTVXem9ubG43Mzh3VmNQTVdvQ0pCV0doWnFFbSUyQkdBaUVBbTZXamxXMXNXVTZ6VWdWR0MwcnJTM1hVRVc2TVJFZmdkNWlnQzhYNUppZ3E5Z0lJZ3YlMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkYlMkZBUkFGR2d3ek9ETXdOamc1TVRZek9EVWlEQTQ1cGU4QSUyQktEJTJGaURCVjd5cktBc2NnQ2RlaWkycEtnMjRCRk8ybzI1S0hFUXFwanlyZUZTOXYzUUdMT21zJTJCaVRjS29vTm93SEF4SGNoUCUyQm9uSUdqJTJGVjBxTW5kZU9VMXYwWnF5eiUyRktCc0JvelNjT2FKQTA2T2lwVDN2ZDVOOGNseWQlMkZnaWxNeTdkYSUyRnhQZHZXdWtyd3VRJTJGNHA4VnlWZ3ptMWJUazhzQVM3WUt5TURQMkFRbWRKNmtJSCUyQmhkNXVIVFpZbUFRd0thbGREY1UwcXppTlB0MU5DN1hDd2slMkJtdHQ0QXB3NVc0bXBXcDVpcENvaFlWekhTNzdRNG1PWjlNd1c5R0xVb01BMnhiSnNTWXMlMkIzRjhlSkh1MDhGdng5VyUyQmNlREptSWpDQ2F3RzRUaTRRc1cyTUFKa0VaNzl1d2YlMkJ1Y2hjVnhpaEhFTGVOT0p6VWdpYXRCRnNVMlZzOHk5dldyN1YwNnZwYjRuQTlDZms0bEhPV0NiakVMUTA3UjhMNWRhZU9rTHhCQ0M2aG5zTURNNm14SFhqZUE1Z1RhcDhvNUV1eUp3eU40R1d5WnViSktkVzA0bFhFNU4yNm5lbjNuRHlnJTJCMXI3TkRDeHNLcklCanFQQWxNT2RsY1JBekM0Y2VpWVg1OTlDQ0xuWWNJUXRHZ2tRWW9vYyUyQkMwWG1zSFZoJTJCOFUlMkIlMkIxVlpVNm5vZU5sJTJGVHBFY2lXa1UyR0VJOGQ0U1F2UTNKOGVsOGs0bVNRRGJtQ0hxOU4lMkJuVHRTMGU4MUkxVG5GTm1lQjRNNmU3ZkhzS1JUWk9TaERReTBjd0xJQWYwMDdqcHRXQzdRWVdzUDhIQ0V5NWNRVnNkekhxRUU4cWNDaGNPeFNFY29RWlk0WGV2UTB6cTVRcVRNN3ZPcDI1SUx4QUswU0NmMkZXeXAyS2clMkJmNVMxcDFiU2EzcWR2OG1zV29TZVolMkZIbVk1aEl3RkFlQ2pKUDREbHRqZHk1Zm1ja29ybWJscFJNRElSJTJGVjB0c05yUzdtdjN4bDIlMkJITnNKSiUyRmc4ZHo4b0JsS3AySUdieU10WlZSb2JjTHpraiUyQkRndHp3QUNIYmYzVVk1Y1o3OEl2SkIlMkZMeUlFZEUlM0QmWC1BbXotU2lnbmF0dXJlPTc0Mjg3MGVmYjk0YzQzOTdlMDE0YWE5MmIwNWM1NGIzOTJhYjA4NzU3NGNiZTY2NTdlODhiNzlmOWMwNzc2ZWUmWC1BbXotU2lnbmVkSGVhZGVycz1ob3N0JlZlcnNpb249MQ==",
        },
        # **model_config
        model_id="openai.gpt-oss-120b-1:0",
        params={
            "max_tokens": 1000,
            "temperature": 0.7,
        }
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

        agent = Agent(system_prompt=system_prompt, tools=tools, model=model)
        agent("{\"input\": \"List all the product names\"")

if __name__ == "__main__":
    main()