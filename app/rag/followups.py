FOLLOWUP_QUESTIONS = {
    "service_type": "What type of service was performed?",
    "repair_type": "What kind of repair was done?",
    "timing": "When was the repair carried out?",
    "location": "Where was the repair done?",
    "authorized_service": "Was the service done at an authorized center?",
    "emergency": "Was this repair done due to an emergency?",
    "towing_required": "Did the situation require towing?",
    "country": "Which country was the vehicle serviced in?"
}

def generate_followups(missing_fields: list[str]) -> list[str]:
    return [FOLLOWUP_QUESTIONS[f] for f in missing_fields if f in FOLLOWUP_QUESTIONS]
