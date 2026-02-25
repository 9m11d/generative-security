import os
import subprocess
import argparse
import subprocess
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.tools import tool

from langchain_chroma import Chroma
import loaders

persist_directory = str(Path("rag_data") / ".chromadb")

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
# docs retrieval
# -------------------------

def open_retriever():
  embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    task_type="retrieval_query",
  )
  vs = Chroma(
    persist_directory=persist_directory,
    embedding_function=embeddings,
  )
  return vs.as_retriever(search_kwargs={"k": 4})


def format_docs(docs) -> str:
  parts = []
  for d in docs:
    src = d.metadata.get("source", "unknown")
    parts.append(f"source {src}\n{d.page_content}")
  return "\n\n".join(parts)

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

def run_chat() -> int:
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY")

  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  llm = ChatGoogleGenerativeAI(model=model)

  tools = [execute_command, write_file, read_file, list_dir]
  # moved outside loop to avoid redundant rebuild every iteration
  tool_by_name = {t.name: t for t in tools}
  llm = llm.bind_tools(tools)

  retriever = open_retriever()

  messages = [SystemMessage(content=SYSTEM)]

  # move outside loop to avoid rebuilding in every iteration:
  
  # main chat loop
  while True:
    user_input = input("hw7>> ").strip()
    if not user_input:
      break

    # retreive docs and add relevant context as SystemMessage
    docs = retriever.get_relevant_documents(user_input)
    context = format_docs(docs)
    context_msg = SystemMessage(content=f"documentation context\n\n{context}")

    # get human input and invoke with context, if any
    messages.append(HumanMessage(content=user_input))
    response = llm.invoke(messages + [context_msg])
    messages.append(response)

    # if llm response was a tool call, call those tools and add results as ToolMessage
    if response.tool_calls:
      for call in response.tool_calls:
        tool_fn = tool_by_name[call["name"]]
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

def main():
  parser = argparse.ArgumentParser(description="hw7 config agent with simple chroma docs")
  sub = parser.add_subparsers(dest="cmd", required=True)

  load_md_cmd = sub.add_parser("load-md", help="load a markdown file into the single chroma store")
  load_md_cmd.add_argument("md_path")

  sub.add_parser("chat", help="interactive tool calling chat loop with docs retrieval")

  args = parser.parse_args()

  if args.cmd == "load-md":
    Path("rag_data").mkdir(parents=True, exist_ok=True)
    n = loaders.load_md(persist_directory=persist_directory, md_path=args.md_path)
    print(f"loaded {n} chunks from {args.md_path}")
    return 0

  if args.cmd == "chat":
    return run_chat()

  return 0

if __name__ == "__main__":
  main()
