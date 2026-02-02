import sys, ipaddress
from urllib.parse import urlparse
from typing import Dict, Any

from fastmcp import FastMCP

mcp = FastMCP("customutils")

def _is_ip_literal(host: str) -> bool:
  """
  Checks if host is a literal IP address, and returns True if so.

  Args:
    host (str): host part of a url
  Returns:
    bool: True if host is a literal IP
  """
  try:
    ipaddress.ip_address(host)
    return True
  except ValueError:
    return False


def _ip_is_disallowed(ip: ipaddress._BaseAddress) -> bool:
  """
  Checks IP address against a number of disallowed "types"

  Disallowed:
    - privae IP
    - loopback IP
    - link local IP
    - multicast IP
    - reseved IP
    - unspecified IP

  Args:
    ipaddress._BaseAddress: an ip address
  Returns:
    bool: True if  checks pass.
  """
  return (
    ip.is_private
    or ip.is_loopback
    or ip.is_link_local
    or ip.is_multicast
    or ip.is_reserved
    or ip.is_unspecified
  )

@mcp.tool()
async def is_safe_url(url: str) -> Dict[str, Any]:
  """
  Validate whether a URL is safe BEFORE fetch. Always run this tool before any fetch tools that take a url.

  Validation Policy:
    - Allows only http/https schemes
    - Does NOT allow empty host
    - Does NOT allow localhost
    - Does NOT allow literal IPs that are private/loopback/local/etc.

  Returns JSON:
    dict: { "ok": bool, "reason": str }
  """
  url = (url or "").strip()
  if not url:
    return {"ok": False, "reason": "empty url"}

  parsed = urlparse(url)
  scheme = (parsed.scheme or "").strip().lower()
  host = (parsed.hostname or "").strip().lower()

  # only allow http/https
  if scheme not in ("http", "https"):
    return {"ok": False, "reason": f"disallowed scheme: {scheme or '(none)'}"}

  # disallow missing hostname
  if not host:
    return {"ok": False, "reason": "missing hostname"}

  # disallow localhost
  if host in ("localhost",):
    return {"ok": False, "reason": "localhost is disallowed"}

  # enforce strict checks on literal IPs (i.e. no private/loopback/local/etc)
  if _is_ip_literal(host):
    ip = ipaddress.ip_address(host)
    if _ip_is_disallowed(ip):
      return {"ok": False, "reason": f"disallowed ip literal: {host}"}

  # else, valid url
  return {"ok": True, "reason": "ok"}


if __name__ == "__main__":
  if sys.argv[1] == 'stdio':
    mcp.run(transport="stdio")
  else:
    mcp.run(transport="http", host="0.0.0.0", port=8080)
