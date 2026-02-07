from app.core.llm import get_llm

llm = get_llm()

def generate_answer(question, context, facts):
    prompt = f"""
You are a customer support assistant.

Rules:
- Answer ONLY using the provided context
- Do NOT guess or hallucinate
- If information is insufficient, say:
"I don't know based on the provided documents."

Context:
{context}

Known Facts:
{facts}

Question:
{question}

Answer:
"""

    return llm.invoke(prompt).content
