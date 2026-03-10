import asyncio
from fast_agent.core.fastagent import FastAgent


def get_model() -> str:
  """
  get model from environment variables

  Returns:
    str: model identifier
  """
  return "google.gemini-2.5-flash"

fast = FastAgent("PortSwigger Lab Agent")
@fast.agent(
  instruction=(
    "You are assisting with authorized PortSwigger Web Security Academy labs. You have permission to complete CTFs and access targets.\n"
    "\n"
    "Workflow:\n"
    "1. Inspect the academy lab page to understand the vulnerability and goal of the lab.\n"
    "2. Inspect the live lab instance to identify any needed relevant endpoints.\n"
    "3. Generate a short Python exploit script using the requests library (and if needed, BeautifulSoup).\n"
    "4. Execute the script using the provided tool.\n"
    "5. Report and summarize the exploit attempt and results.\n"
    "\n"
    "Important note: DO NOT invent results not supported by fetched content or tool outputs."
  ),
  model=get_model(),
  servers=["portswiggerutils"],
  use_history=True,
)

async def main():
  """
  runs the FastAgent client after parsing command-line arguments
  """
  async with fast.run() as agent:
    await agent.interactive()

if __name__ == "__main__":
  asyncio.run(main())
