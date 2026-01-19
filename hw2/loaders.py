import os
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = Path("rag_data") / "notebooks"
CHROMA_SUBDIR = ".chromadb"
DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 100

def _open_vectorstore(notebook: str) -> Chroma:
  """
  Open or create a Chroma Vectorstore at the specified persistent direectory.

  Args:
  persist_dir: path to persistently store 

  Returns:
    Chroma: vectorstore
  """
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY, must be exported")
  persist_directory = DATA_DIR / notebook / CHROMA_SUBDIR
  persist_directory.parent.mkdir(parents=True, exist_ok=True)

  return Chroma(
    persist_directory=str(persist_directory),
    embedding_function=GoogleGenerativeAIEmbeddings(
      model="models/embedding-001",
      task_type="retrieval_query"
    )
  )

def _load_docs(notebook: str, docs):
  text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=DEFAULT_CHUNK_SIZE,
    chunk_overlap=DEFAULT_CHUNK_OVERLAP,
  )
  splits = text_splitter.split_documents(docs)
  vectorstore = _open_vectorstore(notebook)
  vectorstore.add_documents(documents=splits)


def load_pdf(notebook: str, pdf_path: str) -> None:
  """
  Load a pdf file into a notebook with chunking

  Args: 
    notebook: notebook database to add to
    pdf_path: path to pdf to add
  """
  docs = PyPDFLoader(pdf_path).load()

  # add basic metadata for later citing sources
  source = f"pdf:{Path(pdf_path).expanduser().resolve()}"
  for d in docs:
    d.metadata["source"] = source

  _load_docs(notebook, docs)


def load_md(notebook: str, md_path: str) -> None:
  """
  Load a markdown file into a notebook with chunking

  Args: 
    notebook: notebook database to add to
    md_path: path to markdown file to add
  """
  docs = UnstructuredMarkdownLoader(md_path).load()

  source = f"md:{Path(md_path).expanduser().resolve()}"
  for d in docs:
    d.metadata["source"] = source

  _load_docs(notebook, docs)
