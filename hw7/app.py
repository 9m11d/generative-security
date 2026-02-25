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

@tool
def write_file(path: str, content: str) -> str:
  """write or overwrite a text file"""
  p = Path(path)
  p.parent.mkdir(parents=True, exist_ok=True)
  p.write_text(content, encoding="utf-8")
  return f"Wrote {path}"

@tool
def read_file(path: str) -> str:
  """read a text file"""
  return Path(path).read_text(encoding="utf-8")

@tool
def list_dir(path: str = ".") -> str:
  """list directory contents"""
  p = Path(path)
  lines = []
  for child in sorted(p.iterdir()):
    tag = "[DIR]" if child.is_dir() else "[FILE]"
    lines.append(f"{tag} {child.name}")
  return "\n".join(lines)

# -------------------------
# main
# -------------------------

SYSTEM = """Your goal is to generate configuration files (using the filesystem tools) and launch applications (using the execute command tool). 

Supported apps:
- docker-compose
- caddy
- systemd-user

Rules:
- If asked to generate config, create the correct file with write_file.
- If asked to start/launch, run the correct command with execute_command.
- You may inspect files using read_file or list_dir.
- Be concise.
"""

def main():
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY")

  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  llm = ChatGoogleGenerativeAI(model=model)

  tools = [execute_command, write_file, read_file, list_dir]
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
