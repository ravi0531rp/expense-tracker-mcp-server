import json
import random
from fastmcp import FastMCP

mcp = FastMCP(name = "Simple MCP")

@mcp.tool
def roll_dice(n_dice : int = 1) -> list[int]:
    """Roll a specified number of dice and return the results."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b

@mcp.resource("info://server")
def server_info() -> str:
    """Return information about the server."""

    info = {
        "name": mcp.name,
        "version": "1.0",
        "description": "A demo server showcasing FastMCP capabilities.",
        "tools": list(mcp.tools.keys()),
        "resources": list(mcp.resources.keys())
    }

    return json.dumps(info, indent=4)
    
def run_mcp():
    mcp.run(transport="http", host="0.0.0.0", port=8000)


if __name__ == "__main__":
    # mcp.run() # for local
    run_mcp()