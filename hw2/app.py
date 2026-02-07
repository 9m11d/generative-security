import os
import argparse
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_classic import hub
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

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
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY, please export")
  if not os.getenv("GOOGLE_MODEL"):
    raise RuntimeError("Missing GOOGLE_MODEL please export")

  llm = ChatGoogleGenerativeAI(model=os.getenv("GOOGLE_MODEL"))

  def _per_notebook_persist_direcotry(notebook: str) -> str:
    return f"./rag_data/notebooks/{notebook}/.chromadb"

  retriever = Chroma(
    persist_directory=_per_notebook_persist_direcotry(notebook),
    embedding_function=GoogleGenerativeAIEmbeddings(
      model="models/gemini-embedding-001",
      task_type="retrieval_query"
    )
  ).as_retriever()

  prompt = hub.pull("rlm/rag-prompt")
  def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

  rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
  )


  print(f"Welcome to my notebook RAG application. Ask me a question and I will answer it from the documents in {notebook} shown below")
  # Iterate over documents and dump metadata
  document_data_sources = set()
  for doc_metadata in retriever.vectorstore.get()['metadatas']:
      document_data_sources.add(doc_metadata['source']) 
  for doc in document_data_sources:
      print(f"  {doc}")

  while True:
      line = input("llm>> ")
      if line:
          result = rag_chain.invoke(line)
          print(result)
      else:
          break


def main() -> int:
  """
  Parses arguments and dispatches based on subcommand
  """
  parser = argparse.ArgumentParser(description="PLaceholder")
  subparser = parser.add_subparsers(dest="cmd", required=True)

  load_pdf_cmd = subparser.add_parser("load-pdf", help="Load a pdf into a notebook")
  load_pdf_cmd.add_argument("--notebook", required=True)
  load_pdf_cmd.add_argument("pdf_path")
  load_md_cmd = subparser.add_parser("load-md", help="Load a md file into a notebook")
  load_md_cmd.add_argument("--notebook", required=True)
  load_md_cmd.add_argument("md_path")
  load_yt_cmd = subparser.add_parser("load-yt", help="Load a youtube video (transcript) into a notebook")
  load_yt_cmd.add_argument("--notebook", required=True)
  load_yt_cmd.add_argument("video_id")

  query_cmd = subparser.add_parser("query", help="Query a notebook")
  query_cmd.add_argument("--notebook", required=True)

  args = parser.parse_args()

  if args.cmd == "load-pdf":
    notebook = args.notebook
    pdf_path = Path(args.pdf_path).expanduser().resolve()
    if not pdf_path.exists():
      raise FileNotFoundError(f"PDF not found: {pdf_path}")
    loaders.load_pdf(notebook=notebook, pdf_path=str(pdf_path))
    print(f"Loaded PDF into notebook {args.notebook}")
    return 0

  if args.cmd == "load-md":
    notebook = args.notebook
    md_path = Path(args.md_path).expanduser().resolve()
    if not md_path.exists():
      raise FileNotFoundError(f"PDF not found: {md_path}")
    loaders.load_md(notebook=notebook, md_path=str(md_path))
    print(f"Loaded markdown file into notebook {args.notebook}")
    return 0

  if args.cmd == "load-yt":
    notebook = args.notebook
    video_id = args.video_id
    loaders.load_youtube(notebook=notebook, video_id=video_id)
    print(f"Loaded video transcript into notebook {args.notebook}")

  if args.cmd == "query":
    run_query_loop(args.notebook)
    return 0

  return 0

if __name__ == "__main__":
  main()
