import os
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_DIR = Path("rag_data") / "notebooks"
CHROMA_SUBDIR = ".chromadb"
DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 100

def _open_vectorstore(persist_dir: Path) -> Chroma:
  """
  Open or create a Chroma Vectorstore at the specified persistent direectory.

  Args:
  persist_dir: path to persistently store 

  Returns:
    Chroma: vectorstore
  """
  if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY, must be exported")

  return Chroma(
    persist_directory=str(persist_dir),
    embedding_function=GoogleGenerativeAIEmbeddings(
      model="models/embedding-001",
      task_type="retrieval_query"
    ),
  )


