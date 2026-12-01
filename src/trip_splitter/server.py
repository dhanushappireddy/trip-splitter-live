from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name} use this mcp server!"

def main():
    mcp.run()

if __name__ == "__main__":
    main()