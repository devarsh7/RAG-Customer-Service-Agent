from sentence_transformers import CrossEncoder

# Strong, fast reranker
MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"
cross_encoder = CrossEncoder(MODEL_NAME)


def rerank(query: str, chunks: list[str], top_n: int = 3):
    """
    Reranks retrieved chunks using a cross-encoder.

    Returns:
        top_chunks: List[str]
        top_scores: List[float]
    """

    if not chunks:
        return [], []

    pairs = [(query, chunk) for chunk in chunks]
    scores = cross_encoder.predict(pairs)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    top_chunks = [item[0] for item in ranked[:top_n]]
    top_scores = [float(item[1]) for item in ranked[:top_n]]

    return top_chunks, top_scores
def confidence_level(top_score: float, score_gap: float):
    # Cross-encoder calibrated thresholds

    if top_score >= 0.70:
        return "high"

    if top_score >= 0.55:
        return "medium"

    if top_score >= 0.40:
        return "low"

    return "least"




CONFIDENCE_EXPLANATIONS = {
    "high": "Answer is based on a clear and direct match from the document.",
    "medium": "The document is relevant, but additional details are required to confirm.",
    "low": "The document may relate to the question, but important details are missing.",
    "least": "The document does not support this question sufficiently."
}

