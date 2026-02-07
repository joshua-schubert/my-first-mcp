from fastmcp import FastMCP

mcp = FastMCP("Josh's First MCP Server")

@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}! Welcome to the future."

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.tool()
def countdown(n: int) -> str:
    """Generate a countdown from n to 1."""
    return " -> ".join(str(i) for i in range(n, 0, -1)) + " -> Liftoff!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
