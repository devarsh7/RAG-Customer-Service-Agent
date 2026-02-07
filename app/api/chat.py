from fastapi import APIRouter
from app.core.llm import get_llm
from app.core.vector_db import get_pinecone_index
from app.rag.fact_extractor import extract_facts
from app.rag.query_builder import build_query
from app.rag.retriever import retrieve_chunks
from app.rag.qa import generate_answer
from app.rag.reranker import CONFIDENCE_EXPLANATIONS, confidence_level, rerank
from app.rag.probing import generate_probing_questions
from app.rag.query_rewriter import rewrite_query
from app.rag.query_translator import translate_to_doc_language
from app.rag.required_facts import detect_required_facts

router = APIRouter()
llm = get_llm()
MAX_CONTEXT_CHARS = 3000


@router.get("/test-llm")
def test_llm():
    llm = get_llm()
    response = llm.invoke("Say hello in one short sentence.")
    return {"response": response.content}

@router.get("/test-vector-db")
def test_vector_db():
    index = get_pinecone_index()
    stats = index.describe_index_stats()

    return {
        "status": "connected",
        "dimension": stats["dimension"],
        "namespaces": list(stats.get("namespaces", {}).keys())
    }
SYSTEM_PROMPT = """
You are a professional customer support assistant.

Rules:
- Answer ONLY using the provided context.
- Use clear, polite, and natural customer-support language.
- Do NOT use outside knowledge.
- Do NOT guess or assume.
- If the context does not contain the answer, say exactly:
"I don't know based on the provided documents."
"""

@router.post("/ask")
def ask_question(question: str):

    # STEP 1 — Extract facts from user question
    facts = extract_facts(question, context="")

    # STEP 2 — Ask LLM what facts are still required
    required = detect_required_facts(question, facts)

    missing = [field for field in required if not facts.get(field)]

    # STEP 3 — If facts missing → ask probing question BEFORE RAG
    if missing:
        field = missing[0].replace("_", " ")

        return {
            "question": question,
            "answer": f"I can certainly check that for you. Could you please provide the {field} of the vehicle?",
            "confidence": "collecting_info",
            "sources": []
        }

    # STEP 4 — Now we have enough info → build better query
    built_query = " ".join([str(v) for v in facts.values() if v])

    raw_chunks = retrieve_chunks(built_query)
    chunks, scores = rerank(built_query, raw_chunks, top_n=3)

    if not chunks:
        return {
            "question": question,
            "answer": "I am sorry I don't know based on the provided information. Can you provide more details?",
            "confidence": "least",
            "sources": []
        }

    # STEP 5 — Determine confidence
    top_score = scores[0]
    confidence = confidence_level(top_score, 0)

    # STEP 6 — Build context
    context = "\n\n".join(chunks)

    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

Question:
{question}

Answer only using the context.
"""

    response = llm.invoke(prompt)

    sources = [chunk[:300] + "..." for chunk in chunks]

    return {
        "question": question,
        "answer": response.content,
        "confidence": confidence,
        "confidence_explanation": CONFIDENCE_EXPLANATIONS[confidence],
        "sources": sources
    }
