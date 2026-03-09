import sys
from fastmcp import FastMCP

mcp = FastMCP("portswiggerutils")


if __name__ == "__main__":
  mode = sys.argv[1] if len(sys.argv) > 1 else "stdio"

  if mode == "stdio":
    mcp.run(transport="stdio")
  else:
    mcp.run(transport="http", host="0.0.0.0", port=8080)
