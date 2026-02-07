from app.core.llm import get_llm

llm = get_llm()

def translate_to_doc_language(question: str) -> str:
    prompt = f"""
You convert customer questions into SHORT warranty-manual search keywords.

IMPORTANT RULES:
- Output ONLY keywords and short phrases
- NO sentences
- NO explanations
- Use terms that appear in car warranty/service booklets
- Separate phrases by commas

Example:
Customer: Hotel stay after breakdown far from home
Output: trip interruption, lodging, distance from home, reimbursement, covered repair

Customer Question:
{question}

Search Keywords:
"""
    res = llm.invoke(prompt)
    return res.content.strip()
