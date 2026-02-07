def normalize_faq_api(api_response: dict) -> list[str]:
    """
    Converts FAQ JSON → clean text
    """
    docs = []

    for faq in api_response.get("faqs", []):
        text = f"""
        Question: {faq['question']}
        Answer: {faq['answer']}
        Category: {faq.get('category', 'General')}
        """
        docs.append(text.strip())

    return docs


def normalize_policy_api(api_response: dict) -> list[str]:
    """
    Converts warranty/policy rules → factual statements
    """
    docs = []

    for rule in api_response.get("policies", []):
        text = f"""
        Policy Name: {rule['title']}
        Coverage: {rule['coverage']}
        Exclusions: {rule.get('exclusions', 'None')}
        Conditions: {rule.get('conditions', 'N/A')}
        """
        docs.append(text.strip())

    return docs
