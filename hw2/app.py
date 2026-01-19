import argparse
from pathlib import Path

def main() -> int:
  p = argparse.ArgumentParser(description="PLaceholder")
  sub_comm = p.add_subparsers(dest="cmd", required=True)

  load_pdf_cmd = sub_comm.add_parser("load-pdf", help="Load a pdf into a notebook")
  load_pdf_cmd.add_argument("--notebook", required=True)
  load_pdf_cmd.add_argument("pdf_path")

  args = p.parse_args()

  if args.cmd == "load-pdf":
    pdf_path = Path(args.pdf_path).expanduser().resolve()
    if not pdf_path.exists():
      raise FileNotFoundError(f"PDF not found: {pdf_path}")
    # call loader function
    print(f"Loaded PDF into notebook {args.notebook}")
    return 0

  return 0
