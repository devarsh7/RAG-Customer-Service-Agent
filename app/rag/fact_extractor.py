import json
from app.core.llm import get_llm
from app.rag.schemas import FACT_SCHEMA

llm = get_llm()

def extract_facts(question: str, context: str = "") -> dict:
    prompt = f"""
Extract structured facts from the customer question.

Possible fields:
{json.dumps(list(FACT_SCHEMA.keys()), indent=2)}
These facts will be used to search insurance/warranty policy documents.

Extract the following fields:

- problem_type: What happened? (breakdown, failure, damage, delay, accident)
- object_involved: What is involved? (car, engine, tire, rental car, component)
- expenses: Any expenses mentioned? (hotel, food, towing, rental, repair)
- customer_need: What does the customer want? (reimbursement, coverage, claim, eligibility)
- qualifiers: Any numbers, time, distance, cost, days, location
- conditions: Any conditions? (under warranty, trip, pre-existing, expired)

Rules:
- Extract values only if clearly present in the question.
- Use null if not present
- Return valid JSON only

Question:
{question}
"""


    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)
    except Exception:
        return {}
