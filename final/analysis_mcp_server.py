import sys
from fastmcp import FastMCP

from authlog_triage import (
  analyze_auth_log as analyze_auth_log_impl,
  check_ip_reputation as check_ip_reputation_impl,
)

mcp = FastMCP("authlog_analysis")

@mcp.tool()
async def analyze_auth_log(file_path: str) -> dict:
  return await analyze_auth_log_impl(file_path)

@mcp.tool()
async def check_ip_reputation(ip: str) -> dict:
  return await check_ip_reputation_impl(ip)

if __name__ == "__main__":
  mode = sys.argv[1] if len(sys.argv) > 1 else "stdio"

  if mode == "stdio":
    mcp.run(transport="stdio", show_banner=False)
  else:
    raise SystemExit(f"Unsupported mode: {mode}")
