def find_missing_facts(facts: dict) -> list[str]:
    return [k for k, v in facts.items() if v is None]
