from app.core.llm import get_llm

llm = get_llm()

REWRITE_PROMPT = """
You convert customer questions into warranty-document style language.

Customer Question:
{question}

Rewrite this into a question that would closely match warranty booklet language.
Only return the rewritten query.
"""

def rewrite_query(question: str) -> str:
    prompt = REWRITE_PROMPT.format(question=question)
    response = llm.invoke(prompt)
    return response.content.strip()
