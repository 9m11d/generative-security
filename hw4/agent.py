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

@fast.agent(
    instruction = f"You are a code documentation assistant.  Attempt to answer the user's question for a givn url with code documentation via retrieving content from the web.",
    model = get_model(),
    servers = ["fetch"],
    use_history = True,
)

async def main():
    async with fast.run() as agent:
        await agent.interactive()

if __name__ == "__main__":
    asyncio.run(main())
