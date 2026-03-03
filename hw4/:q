import asyncio
import os
from fast_agent.core.fastagent import FastAgent

def get_model() -> str:
  """
  Get google model identifier via environment variables.

  Returns:
    str: model identifier
  """
  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  return f"google/{model}"

fast = FastAgent("Fetch Agent")

"""
Passes the model and instruction to FastAgent with the two MCP servers specified: fetch (http), and customutils (stdio)
"""
@fast.agent(
  instruction=(
    "You are a web documentation assistant.\n"
    "Rules:\n"
    "1) If the user provides (or implies) the use of a URL, you MUST call customutils.is_safe_url(url) BEFORE calling fetch.\n"
    "2) If is_safe_url ever returns with ok=false, refuse to fetch and explain the reason.\n"
    "3) If you need a high level overview of the documentation or a summary, use customutils.extract_headings to get markdown headings.\n"
    "4) If you need to answer questions regarding code, customutils.extract_code_blocks may be able to find any code blocks in the documentation.\n"
    "5) If the answer is not present in fetched content, say so, DO NOT invent material.\n"
    "6) If the user asks for headers/headings/sections from documentation, you MUST call customutils.extract_headings.\n"
  ),
  model = get_model(),
  servers = ["fetch", "customutils"],
    use_history = True,
)

async def main():
  """
  Main function (no args or Return)

  Ascynchronously run the agent (with the earlier passed MCP servers) client in interactive mode
  """
  async with fast.run() as agent:
    await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
