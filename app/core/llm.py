""""
from langchain_openai import ChatOpenAI
"""
from app.core.config import settings
from langchain_community.chat_models import ChatOllama

"""def get_llm():
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,  # critical for non-hallucination
        openai_api_key=settings.OPENAI_API_KEY
    )"""

_llm = None

"""def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatOllama(
            model="mistral",
            temperature=0
        )
    return _llm
    """
def get_llm():
    return ChatOllama(
        model="mistral",
        temperature=0,
        num_predict=300
    )
