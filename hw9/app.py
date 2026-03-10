import asyncio
import argparse
import os

from fast_agent.core.fastagent import FastAgent


def get_model() -> str:
  """
  get model from environment variables

  Returns:
    str: model identifier
  """
  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  return f"google/{model}"


def parse_args() -> argparse.Namespace:
  """
  parse command line arguments

  Returns:
    argparse.Namespace: parsed CLI arguments
  """
  parser = argparse.ArgumentParser(
    description="LLM-assisted PortSwigger lab solver"
  )

  parser.add_argument(
    "--lab-url",
    required=True,
    help="The portSwigger academy lab page URL"
  )

  parser.add_argument(
    "--instance-url",
    required=True,
    help="The live PortSwigger lab instance URL"
  )

  parser.add_argument(
    "--verbose",
    action="store_true",
    help="Enable verbose output"
  )

  return parser.parse_args()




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
  servers=["fetch", "portswiggerutils"],
  use_history=True,
)
async def main():
  """
  runs the FastAgent client after parsing command-line arguments
  """
  args = parse_args()

  print("PortSwigger Lab Agent")
  print(f"Lab page: {args.lab_url}")
  print(f"Instance: {args.instance_url}")

  async with fast.run() as agent:
    await agent.interactive()


if __name__ == "__main__":
  asyncio.run(main())
