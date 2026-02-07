from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from pinecone import Pinecone
import os

INDEX_NAME = "customer-support-rag"

def ingest_pdf(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    pc = Pinecone(
        api_key=os.getenv("PINECONE_API_KEY")
    )
    index = pc.Index(INDEX_NAME)

    vectors = []
    for i, chunk in enumerate(chunks):
        vector = embeddings.embed_query(chunk.page_content)
        vectors.append(
            (
                f"chunk-{i}",
                vector,
                {"text": chunk.page_content}
            )
        )

    index.upsert(vectors=vectors)
    return f"✅ Ingested {len(chunks)} chunks"
