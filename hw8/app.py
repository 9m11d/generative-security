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
  print(f"[INFO] Write mode: {bool(args.write)}")

  if not os.path.isfile(args.path):
    raise RuntimeError(f"Path is not a file: {args.path}")

  with open(args.path, "r", encoding="utf-8") as f:
    source = f.read()

  # lines_noeol for snippet extraction
  # lines (retains newlines) for writeback
  lines_noeol = source.splitlines()
  lines = source.splitlines(keepends=True)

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

  insertions: list[tuple[int, list[str], str]] = []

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
      end_i = min(start_i + 80, len(lines_noeol))
    else:
      end_i = min(end, len(lines_noeol))

    snippet = "\n".join(lines_noeol[start_i:end_i])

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

    print(f"[NODE] {name}")

    try:
      response = llm.invoke([HumanMessage(content=prompt)])
    except Exception as exc:
      print(f"[ERROR] LLM request failed for {name}: {exc}")
      print("\n" + "-" * 60 + "\n")
      continue

    doc = (response.content or "").strip()
    # no response, send error
    if not doc:
      print(f"[ERROR] Empty response for {name}")
      print("\n" + "-" * 60 + "\n")
      continue

    # not in write mode, just print docstrings
    if not args.write:
      print('"""')
      print(doc)
      print('"""')
      print("\n" + "-" * 60 + "\n")
      continue

    # no body, send error
    if not hasattr(node, "body") or not node.body:
      print(f"[ERROR] Cannot insert docstring for {name}: empty body")
      print("\n" + "-" * 60 + "\n")
      continue

    # identify start of code block
    first_code_statement = node.body[0]
    insert_at = getattr(first_code_statement, "lineno", None)
    if insert_at is None:
      print(f"[ERROR] Cannot insert docstring for {name}: missing body lineno")
      print("\n" + "-" * 60 + "\n")
      continue
    insert_idx = insert_at - 1

    # identify indent level
    indent_cols = getattr(first_code_statement, "col_offset", 0)
    indent = " " * indent_cols

    # build docstring lines
    doc_lines: list[str] = []
    doc_lines.append(f'{indent}"""\n')
    for line in doc.splitlines():
      doc_lines.append(f"{indent}{line.rstrip()}\n")
    doc_lines.append(f'{indent}"""\n')

    # store to be inserted
    insertions.append((insert_idx, doc_lines, name))
    #print("\n" + "-" * 60 + "\n")

  if not args.write:
    return

  if not insertions:
    print("[INFO] No docstrings to write")
    return

  insertions.sort(key=lambda t: t[0], reverse=True)

  # insert docstring lines and write updated file
  for insert_idx, doc_lines, name in insertions:
    lines[insert_idx:insert_idx] = doc_lines
    print(f"[WRITE] Inserted docstring for {name}")
  updated = "".join(lines)

  with open(args.path, "w", encoding="utf-8") as f:
    f.write(updated)

  print(f"\n[INFO] Updated file written: {args.path}")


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
  generate_parser.add_argument(
    "--write",
    action="store_true",
    help="Write generated docstrings into the file in place."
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
