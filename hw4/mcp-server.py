import sys, ipaddress, re
from urllib.parse import urlparse
from typing import Dict, Any, List

from fastmcp import FastMCP
mcp = FastMCP("customutils")

# match markdown headers
# multiline mode; capture 1-6 leading '#' with one space after and newline; capture any header text with optionsal spaces after
HEADING_RE = re.compile(r"(?m)^(#{1,6})\s+(.+?)\s*$")

# match markdown code blocks 
# match opening backticks; optionally match language identifier followed by newline; capture code block over multiple lines; match closing newline and backticks
# re.DOTALL allows . in code block capture to include newline carachters. 
CODE_BLOCK_RE = re.compile( r"```([a-zA-Z0-9_+-]*)\n(.*?)\n```", re.DOTALL,)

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

@mcp.tool()
async def extract_code_blocks(markdown: str) -> Dict[str, Any]:
  """
  Extract markdown code blocks from a markdown string.
  Notes:
    - If a code block's language can not be detected, the value "language": "language undetected" is used instead of just an empty string.

  Args:
    markdown (str): markdown text (which is returned from the fetch MCP tool).

  Returns JSON:
    dict: { "code_blocks": [ { "language": "example-language 1", "code": "example code 1" }, { "language": "example-language 2", "code": "example code 2" }, ... ] }
  """
  markdown = markdown or ""
  code_blocks: List[Dict[str, str]] = []

  for m in CODE_BLOCK_RE.finditer(markdown):
    language = m.group(1).strip()
    code = m.group(2).rstrip()

    if not language:
      language = "language undetected"

    code_blocks.append({
      "language": language,
      "code": code,
    })

  return {
    "code_blocks": code_blocks
  }

@mcp.tool()
async def extract_headings(markdown: str) -> Dict[str, Any]:
  """
  Extract markdown headings from a markdown styled string.

  Args:
    markdown (str): markdown text (which is returned from the fetch MCP tool).

  Returns JSON:
    dict: { "headings": [ "## example heading 1", "### example heading 2", ... ] }
  """
  markdown = markdown or ""
  headings: List[str] = []

  for m in HEADING_RE.finditer(markdown):
    hashes = m.group(1)
    text = m.group(2).strip()
    if text:
      headings.append(f"{hashes} {text}")

  return {
    "headings": headings
  }

if __name__ == "__main__":
  mode = sys.argv[1] if len(sys.argv[1]) > 1 else "stdio"
  if mode == 'stdio':
    mcp.run(transport="stdio")
  else:
    mcp.run(transport="http", host="0.0.0.0", port=8080)
