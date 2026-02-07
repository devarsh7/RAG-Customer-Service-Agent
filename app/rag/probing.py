def generate_probing_questions(llm, question: str, context: str) -> list[str]:
    """
    Generates up to 2 probing questions based ONLY on missing information
    from the provided context.
    """

    prompt = f"""
You are a senior customer support agent.

Your task:
- DO NOT answer the user's question.
- DO NOT assume facts.
- Identify what information is missing to answer the question
  based strictly on the provided context.
- Ask at most TWO short clarification questions.
- If nothing is missing, return "NONE".

Context:
{context}

Customer Question:
{question}

Output format:
- Question 1
- Question 2
"""

    response = llm.invoke(prompt).content.strip()

    if response.upper() == "NONE":
        return []

    questions = [
        q.strip("- ").strip()
        for q in response.split("\n")
        if q.strip()
    ]

    return questions[:2]
