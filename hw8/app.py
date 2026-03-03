import argparse
import os
import sys
import ast

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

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
  model = os.getenv("GOOGLE_MODEL", "gemini-2.5-flash")
  return model

def load_source(path: str) -> str:
  """
  Load file contents

  Parameters
  ----------
  path: str

  Returns
  -------
  str
  """
  if not os.path.isfile(path):
    raise RuntimeError(f"Path is not a file: {path}")

  with open(path, "r", encoding="utf-8") as f:
    return f.read()


def parse_top_level_defs(source: str) -> list[ast.AST]:
  """
  Parse AST and return all top-level defs (functions, classes, etc)

  Parameters
  ----------
  source: str

  Returns
  -------
  list[ast.AST]
  """
  tree = ast.parse(source)
  return [
    node
    for node in tree.body
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
  ]


def get_missing_defs(defs: list[ast.AST]) -> list[ast.AST]:
  """
  Return all nodes with missing docstrings

  Parameters
  ----------
  defs: list[ast.AST]

  Returns
  -------
  list[ast.AST]
  """
  return [node for node in defs if ast.get_docstring(node) is None]

def handle_generate(args: argparse.Namespace) -> None:
  """
  Handles the 'generate' subcommand

  Parameters
  ----------
  argparse.Namespace: Parsed command-line arguments
  """
  model = get_gemini_config()
  llm = ChatGoogleGenerativeAI(model=model)

  valid_formats = {"google", "sphinx", "numpy", "epytext"}
  fmt = (args.format or "sphinx").strip().lower()
  if fmt not in valid_formats:
    raise RuntimeError(f"Invalid --format: {args.format}")

  print(f"[INFO] Docstring generation requested for path: {args.path}")
  print(f"[INFO] Using Gemini model {model} to generate docstrings")
  print(f"[INFO] Docstring format: {fmt}")
  print(f"[INFO] Write mode: {bool(args.write)}")

  if not os.path.isfile(args.path):
    raise RuntimeError(f"Path is not a file: {args.path}")

  source = load_source(args.path)

  # lines_noeol for snippet extraction
  # lines (retains newlines) for writeback
  lines_noeol = source.splitlines()
  lines = source.splitlines(keepends=True)

  #tree = ast.parse(source)

  defs = parse_top_level_defs(source)

  print(f"[INFO] Found {len(defs)} top-level definitions")

  if not args.write:
    print("\n" + "=" * 60 + "\n")

  insertions: list[tuple[int, list[str], str]] = []
  missing = get_missing_defs(defs)

  for node in missing:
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
Generate a {fmt} styled Python docstring for the below definition

RULES:
- Output only the docstring
- Do not invent or extrapolate on behavior
- Use exact parameter names from the signature
- Include Parameters and Returns in the docstring when applicable
- Output only the docstring content WITHOUT triple quotes

CODE:
{snippet}
"""

    if not args.write:
      print(f"[{type(node).__name__}:  {name}]")
    else:
      print(f"[INFO] Generating docstring for {name}")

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

    # in case LLM ignores RULE not to include """
    if doc.startswith('"""') and doc.endswith('"""'):
      doc = doc[3:-3].strip()
    if doc.startswith("'''") and doc.endswith("'''"):
      doc = doc[3:-3].strip()

    # no body, send error
    if not hasattr(node, "body") or not node.body:
      print(f"[ERROR] Cannot insert docstring for {name}: empty body")
      print("\n" + "-" * 60 + "\n")
      continue

    # not in write mode, just print docstrings
    if not args.write:
      print('"""')
      print(doc)
      print('"""')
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
  updated = "".join(lines)

  with open(args.path, "w", encoding="utf-8") as f:
    f.write(updated)

  print(f"[WRITE] Updated file: {args.path}")


def handle_check(args: argparse.Namespace) -> None:
  """
  Handles the 'check' subcommand

  Parameters
  ----------
  argparse.Namespace: Parsed command-line arguments
  """
  print(f"[INFO] Docstring check requested for path: {args.path}")

  source = load_source(args.path)
  defs = parse_top_level_defs(source)
  missing = get_missing_defs(defs)

  print(f"[INFO] Found {len(defs)} top-level definitions")
  print(f"[INFO] Missing docstrings: {len(missing)}\n")

  for node in missing:
    print(f"{type(node).__name__}: {node.name}")

  if missing:
    sys.exit(1)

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
  generate_parser.add_argument(
    "--format",
    default="sphinx",
    help="Docstring format: google, sphinx, numpy, epytext"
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
