import argparse
import os
import sys
import ast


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

  print(f"[INFO] Docstring generation requested for path: {args.path}")
  print(f"[INFO] Using Gemini model: {model}")

  if not os.path.isfile(args.path):
    raise RuntimeError(f"Path is not a file: {args.path}")

  with open(args.path, "r", encoding="utf-8") as f:
    source = f.read()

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
  """
  Main: parses args and calls correct handler based on subcommand.
  """
  parser = build_parser()
  args = parser.parse_args()

  try:
    args.func(args)
  except RuntimeError as exc:
    print(f"[ERROR] {exc}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
  main()
