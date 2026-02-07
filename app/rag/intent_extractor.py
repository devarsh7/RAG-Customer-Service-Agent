# rag_adaptive/intent_extractor.py

from app.core.llm import get_llm
import json

llm = get_llm()

INTENT_PROMPT = """
You are a customer support expert reading a customer question.

Extract the POLICY INTENT behind the question.

Return ONLY JSON:

{
  "intent": "...",
  "needs": ["..."],
  "entities": ["..."]
}

Possible intents examples:
- warranty_coverage
- eligibility_check
- reimbursement_request
- claim_process
- trip_interruption
- towing_assistance
- rental_benefit
- general_information
"""

def extract_intent(question: str) -> dict:
    prompt = INTENT_PROMPT + f"\n\nCustomer Question:\n{question}"

    res = llm.invoke(prompt).content

    try:
        return json.loads(res)
    except:
        return {
            "intent": "general_information",
            "needs": [],
            "entities": []
        }
