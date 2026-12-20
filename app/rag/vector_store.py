import os
import time
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env", override=True)

CHROMA_PERSIST_DIR = str(ROOT / os.getenv("CHROMA_PERSIST_DIR", "chroma_db").lstrip("./"))
COLLECTION_NAME = "research_docs"


def get_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
    )


def get_vector_store() -> Chroma:
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_PERSIST_DIR,
    )


def ingest_pdfs(pdf_paths: list[str]) -> int:
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    all_docs = []

    for path in pdf_paths:
        p = Path(path)
        if not p.exists():
            print(f"Warning: {path} not found, skipping.")
            continue
        loader = PyPDFLoader(str(p))
        pages = loader.load()
        chunks = splitter.split_documents(pages)
        all_docs.extend(chunks)

    if not all_docs:
        return 0

    store = get_vector_store()

    # Free tier: 100 embed requests/min — process in batches of 80 with a pause
    batch_size = 80
    for i in range(0, len(all_docs), batch_size):
        batch = all_docs[i: i + batch_size]
        store.add_documents(batch)
        print(f"Ingested {min(i + batch_size, len(all_docs))}/{len(all_docs)} chunks...")
        if i + batch_size < len(all_docs):
            print("Rate limit pause (65s)...")
            time.sleep(65)

    return len(all_docs)


def query_vector_store(query: str, k: int = 5) -> str:
    store = get_vector_store()
    docs = store.similarity_search(query, k=k)
    if not docs:
        return "No relevant documents found in the knowledge base."
    return "\n\n---\n\n".join(
        f"[Source: {d.metadata.get('source', 'unknown')}, p.{d.metadata.get('page', '?')}]\n{d.page_content}"
        for d in docs
    )


def ingest_data_dir() -> int:
    data_dir = ROOT / os.getenv("PDF_DATA_DIR", "data").lstrip("./")
    pdf_files = list(data_dir.glob("*.pdf"))
    if not pdf_files:
        return 0
    return ingest_pdfs([str(f) for f in pdf_files])
