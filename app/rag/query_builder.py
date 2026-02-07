def build_query(intent_data: dict) -> str:
    """
    Converts extracted facts into a string query for vector search.
    """
    parts = []

    if "intent" in intent_data and intent_data["intent"]:
        parts.append(intent_data["intent"])

    if "needs" in intent_data and intent_data["needs"]:
        parts += intent_data["needs"]

    if "entities" in intent_data and intent_data["entities"]:
        parts += intent_data["entities"]

    return " ".join(parts)