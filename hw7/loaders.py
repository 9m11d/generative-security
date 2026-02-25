from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


default_chunk_size = 1000
default_chunk_overlap = 100


def open_vectorstore(persist_directory: str) -> Chroma:
  embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    task_type="retrieval_query",
  )
  return Chroma(
    persist_directory=persist_directory,
    embedding_function=embeddings,
  )


def load_md(persist_directory: str, md_path: str) -> int:
  p = Path(md_path).expanduser().resolve()
  text = p.read_text(encoding="utf-8", errors="replace")

  doc = Document(
    page_content=text,
    metadata={
      "source": f"md:{p}",
      "doc_type": "md",
    },
  )

  splitter = RecursiveCharacterTextSplitter(
    chunk_size=default_chunk_size,
    chunk_overlap=default_chunk_overlap,
  )
  splits = splitter.split_documents([doc])

  vs = open_vectorstore(persist_directory)
  vs.add_documents(splits)
  return len(splits)
