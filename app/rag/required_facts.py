import json
from app.core.llm import get_llm

llm = get_llm()

def detect_required_facts(question: str, extracted_facts: dict) -> list[str]:
    """
    Ask LLM what information is REQUIRED before checking the warranty docs.
    """

    prompt = f"""
You are a senior customer support agent.

A customer asked:
"{question}"

We have already extracted these facts from the question:
{json.dumps(extracted_facts, indent=2)}

Your task:
Determine what information is STILL REQUIRED before checking warranty documents.

Rules:
- Think like a warranty support agent.
- Only return fields that are absolutely required before answering.
- If nothing else is required, return an empty list.

Common examples of required facts:
- mileage
- distance_from_home
- repair_already_done
- expense_amount
- vehicle_age
- issue_description
- purchase_date
- vehicle_model
- vehicle_year
- cerified_dealership
- certified_pre_owned 

Return ONLY a valid JSON list.
Example:
["mileage"]
"""

    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)
    except Exception:
        return []
