from langchain_community.chat_models import ChatOllama

llm = ChatOllama(
    model="mistral",
    temperature=0
)

SYSTEM_PROMPT = """
You are a customer support assistant.

Answer ONLY using the information provided in the context.
If the answer is not found in the context, say:
"I don't know based on the provided documents."

Do not guess. Do not add extra information.
"""

def generate_answer(question: str, context_chunks: list[str]):
    context = "\n\n".join(context_chunks)

    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)
    return response.content
