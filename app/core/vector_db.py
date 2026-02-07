# app/core/vector_db.py
from pinecone import Pinecone, ServerlessSpec
import os

INDEX_NAME = "customer-support-rag"
DIMENSION = 384

_pc = None
_index = None


def get_pinecone_index():
    global _pc, _index

    if _index is not None:
        return _index

    _pc = Pinecone(
        api_key=os.getenv("PINECONE_API_KEY")
    )

    if INDEX_NAME not in _pc.list_indexes().names():
        _pc.create_index(
            name=INDEX_NAME,
            dimension=DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    _index = _pc.Index(INDEX_NAME)
    return _index
