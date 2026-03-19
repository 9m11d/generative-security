import sys
from fastmcp import FastMCP

from authlog_triage import (
  ban_ips as ban_ips_impl,
  unban_ips as unban_ips_impl,
  get_firewall_state as get_firewall_state_impl,
  generate_hardened_sshd_config as generate_hardened_sshd_config_impl,
)

mcp = FastMCP("authlog_actions")

@mcp.tool()
async def ban_ips(ips: list[str]) -> dict:
  return await ban_ips_impl(ips)

@mcp.tool()
async def unban_ips(ips: list[str]) -> dict:
  return await unban_ips_impl(ips)

@mcp.tool()
async def get_firewall_state() -> dict:
  return await get_firewall_state_impl()

@mcp.tool()
async def generate_hardened_sshd_config() -> dict:
  return await generate_hardened_sshd_config_impl()

if __name__ == "__main__":
  mode = sys.argv[1] if len(sys.argv) > 1 else "stdio"

  if mode == "stdio":
    mcp.run(transport="stdio", show_banner=False)
  else:
    raise SystemExit(f"Unsupported mode: {mode}")
