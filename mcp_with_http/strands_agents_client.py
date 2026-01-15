from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    return f"Helloooooooooo, {name}!"

@mcp.tool
def weather(location: str):
    """ Get weather """ # Dummy implementation
    return "raining at {}"

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)