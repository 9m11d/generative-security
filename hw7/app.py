import os
import subprocess

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool


# -------------------------
# tools
# -------------------------

@tool
def execute_command(command: str) -> str:
  """execute a shell command in the current directory"""
  result = subprocess.run(
    command,
    shell=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
  )
  if result.returncode == 0:
    return result.stdout.strip()
  return f"Error (exit {result.returncode}):\n{result.stderr.strip()}"

# -------------------------
# main
# -------------------------

SYSTEM = """Your goal is to generate configuration files (using the filesystem tools) and launch applications (using the execute command tool). 

Supported apps:
- docker-compose
- caddy
- systemd-user

Rules:
- If asked to start/launch, run the correct command with execute_command.
- Be concise and accurate.
"""


def main():
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY")

  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  llm = ChatGoogleGenerativeAI(model=model)

  tools = [execute_command]
  llm = llm.bind_tools(tools)

  messages = [SystemMessage(content=SYSTEM)]

  # main chat loop
  while True:
    user_input = input("hw7>> ").strip()
    if not user_input:
      break

    messages.append(HumanMessage(content=user_input))
    response = llm.invoke(messages)
    messages.append(response)

    # if llm response was a tool call, call those tools and add results as ToolMessage
    if response.tool_calls:
      for call in response.tool_calls:
        tool_fn = {t.name: t for t in tools}[call["name"]]
        result = tool_fn.invoke(call["args"])

        messages.append(
          ToolMessage(
            content=result,
            tool_call_id=call["id"],
          )
        )

      final_response = llm.invoke(messages)
      messages.append(final_response)
      print(final_response.content)
    else:
      print(response.content)


if __name__ == "__main__":
  main()
