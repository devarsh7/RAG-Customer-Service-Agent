from pinecone import Pinecone
from langchain_community.embeddings import HuggingFaceEmbeddings
import os
from app.core.vector_db import get_pinecone_index
from app.core.embeddings import get_embedding_model

TOP_K = 5
INDEX_NAME = "customer-support-rag"
MIN_SCORE = 0.30


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index(INDEX_NAME)

def retrieve_chunks(query: str) -> list[str]:
    index = get_pinecone_index()
    embedder = get_embedding_model()

    query_embedding = embedder.embed_query(query)

    results = index.query(
        vector=query_embedding,
        top_k=TOP_K,
        include_metadata=True
    )

    chunks = []

    print("\n🔎 Pinecone Results:")
    for match in results.get("matches", []):
        score = round(match["score"], 4)

        if score < MIN_SCORE:
            continue  # 🚫 ignore weak matches

        text = match["metadata"].get("text", "")
        print(f"\nScore: {score}")
        print(f"Text Preview: {text[:200]}...")
        chunks.append(text)

    return chunks

