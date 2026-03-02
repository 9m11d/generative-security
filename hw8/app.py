import argparse
import os
import sys
import ast

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage


def get_gemini_config() -> tuple[str, str]:
  """
  Retrieve Gemini API configuration from environment 

  Returns
  -------
  tuple[str, str]: A tuple of (api_key, model_name).

  Raises
  ------
  RuntimeError
      If the required API key is not set.
  """
  api_key = os.getenv("GOOGLE_API_KEY")
  if not api_key:
    raise RuntimeError(
      "GOOGLE_API_KEY environment variable not set. "
      "Export your Gemini API key before running this application."
    )

  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  return api_key, model


def handle_generate(args: argparse.Namespace) -> None:
  """
  Handles the 'generate' subcommand

  Parameters
  ----------
  argparse.Namespace: Parsed command-line arguments
  """
  api_key, model = get_gemini_config()
  llm = ChatGoogleGenerativeAI(model=model)

  print(f"[INFO] Docstring generation requested for path: {args.path}")
  print(f"[INFO] Using Gemini model: {model}")

  if not os.path.isfile(args.path):
    raise RuntimeError(f"Path is not a file: {args.path}")

  with open(args.path, "r", encoding="utf-8") as f:
    source = f.read()

  lines = source.splitlines()

  # generate AST from source
  tree = ast.parse(source)

  defs = [
    node
    for node in tree.body
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
  ]

  print(f"[INFO] Found {len(defs)} top-level definitions\n")

  for node in defs:
    name = node.name
    status = (
      "HAS_DOCSTRING"
      if ast.get_docstring(node) is not None
      else "MISSING_DOCSTRING"
    )
    print(f"{type(node).__name__}: {name} -> {status}")

  print("\n" + "=" * 60 + "\n")

  # for each node, get LLM to generate a docstring
  for node in defs:
    if ast.get_docstring(node) is not None:
      continue

    name = node.name
    start = getattr(node, "lineno", None)
    end = getattr(node, "end_lineno", None)

    if start is None:
      raise RuntimeError(f"AST node missing lineno for {name}")

    start_i = start - 1

    # end_lineno is inclusive when present
    if end is None:
      end_i = min(start_i + 80, len(lines))
    else:
      end_i = min(end, len(lines))

    snippet = "\n".join(lines[start_i:end_i])

    prompt = f"""
Generate a Python docstring for the below definition

RULES:
- Output only the docstring
- Do not invent or extrapolate on behavior
- Use exact parameter names from the signature
- Include Parameters and Returns in the docstring when applicable
- Output only the docstring content WITHOUT triple quotes

CODE:
{snippet}
"""

    print(f"[GEN] {name}")

    try:
      response = llm.invoke([HumanMessage(content=prompt)])
    except Exception as exc:
      print(f"[ERROR] LLM request failed for {name}: {exc}")
      print("\n" + "-" * 60 + "\n")
      continue

    doc = (response.content or "").strip()
    if not doc:
      print(f"[ERROR] Empty response for {name}")
      print("\n" + "-" * 60 + "\n")
      continue

    print('"""')
    print(doc)
    print('"""')
    print("\n" + "-" * 60 + "\n")

def handle_check(args: argparse.Namespace) -> None:
  """
  Handles the 'check' subcommand

  Parameters
  ----------
  argparse.Namespace: Parsed command-line arguments
  """
  print(f"[INFO] Docstring check requested for path: {args.path}")


def build_parser() -> argparse.ArgumentParser:
  """
  Construct the top-level argument parser.

  Returns
  -------
  argparse.ArgumentParser: CLI argument parser
  """
  parser = argparse.ArgumentParser(
    description="Automatic Python docstring generator using Gemini."
  )

  subparsers = parser.add_subparsers(dest="command", required=True)

  generate_parser = subparsers.add_parser(
    "generate",
    help="Generate docstrings for a Python file or directory."
  )
  generate_parser.add_argument(
    "--path",
    required=True,
    help="Path to a Python file or directory."
  )
  generate_parser.set_defaults(func=handle_generate)

  check_parser = subparsers.add_parser(
    "check",
    help="Check for missing docstrings in a Python file or directory."
  )
  check_parser.add_argument(
    "--path",
    required=True,
    help="Path to a Python file or directory."
  )
  check_parser.set_defaults(func=handle_check)

  return parser


def main() -> None:
  parser = build_parser()
  args = parser.parse_args()

  try:
    args.func(args)
  except RuntimeError as exc:
    print(f"[ERROR] {exc}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
  main()
