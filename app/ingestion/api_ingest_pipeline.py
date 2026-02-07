import os
from ingestion.api_loader import fetch_rest_api
from ingestion.normalizers import normalize_faq_api, normalize_policy_api
from app.ingestion.chunker import chunk_text
from app.core.vector_db import get_pinecone_index
from app.core.embeddings import get_embedding_model


def ingest_api_data():
    index = get_pinecone_index()
    embedder = get_embedding_model()

    headers = {
        "Authorization": f"Bearer {os.getenv('API_AUTH_TOKEN')}"
    }

    # --- FAQ API ---
    faq_response = fetch_rest_api(
        url=os.getenv("FAQ_API_URL"),
        headers=headers
    )
    faq_docs = normalize_faq_api(faq_response)

    # --- POLICY API ---
    policy_response = fetch_rest_api(
        url=os.getenv("POLICY_API_URL"),
        headers=headers
    )
    policy_docs = normalize_policy_api(policy_response)

    all_docs = faq_docs + policy_docs

    all_chunks = []
    all_metadata = []

    for doc in all_docs:
        chunks = chunk_text(doc)
        for chunk in chunks:
            all_chunks.append(chunk)
            all_metadata.append({
                "source": "api",
                "type": "faq_or_policy",
            })

    embeddings = embedder.embed_documents(all_chunks)

    index.upsert(
        vectors=[
            (f"api-{i}", embeddings[i], all_metadata[i])
            for i in range(len(all_chunks))
        ]
    )

    print(f"✅ Ingested {len(all_chunks)} API chunks")
