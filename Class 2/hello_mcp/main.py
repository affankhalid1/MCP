from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="hello-mcp", stateless_http=True)

@mcp.tool(name="online_researcher", description="Search the web for information")
def search_online(query:str) -> str:
    return f"Results for {query}"

@mcp.tool()
def get_weather(city:str) -> str:
    return f"Waether in {city} is sunny"


mcp_app = mcp.streamable_http_app()