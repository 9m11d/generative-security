import argparse
from pathlib import Path

import loaders

def run_query_loop(notebook: str) -> None:
  """
  Runs the interactive RAG query loop for a given notebooks database. 

    - Loads chat LLM according to GOOGLE_MODEL
    - Constructs vectorstore retriever for specific notebook 
    - Load a standard RAG prompt template 
    - Build RAG chain that:
      * retrieves and formats relevant chunks into a single 'context' string
      * passes user question directly into 'question' string
      * send 'context' and 'question' to RAG prompt
      * invoke LLM
      * parse response as text
    - Display data sources in notebook
    - Enter an interactive query loop (until an empty line is entered)

  Args:
    notebook: name of notebook to use for sources

  Returns:
    None
  """


def main() -> int:
  parser = argparse.ArgumentParser(description="PLaceholder")
  subparser = parser.add_subparsers(dest="cmd", required=True)

  load_pdf_cmd = subparser.add_parser("load-pdf", help="Load a pdf into a notebook")
  load_pdf_cmd.add_argument("--notebook", required=True)
  load_pdf_cmd.add_argument("pdf_path")

  query_cmd = subparser.add_parser("query", help="Query a notebook")
  query_cmd.add_argument("--notebook", required=True)

  args = parser.parse_args()

  if args.cmd == "load-pdf":
    notebook = args.notebook
    pdf_path = Path(args.pdf_path).expanduser().resolve()
    if not pdf_path.exists():
      raise FileNotFoundError(f"PDF not found: {pdf_path}")
    # call loader function
    loaders.load_pdf(notebook=notebook, pdf_path=str(pdf_path))
    print(f"Loaded PDF into notebook {args.notebook}")
    return 0

  if args.cmd == "query":
    run_query_loop(args.notebook)
    return 0

  return 0

if __name__ == "__main__":
  main()
