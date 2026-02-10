# app/memory/session_memory.py

from typing import Dict

# Simple in-memory store (per session)
SESSION_MEMORY: Dict[str, Dict] = {}


def get_facts(session_id: str) -> Dict:
    """Return stored facts for a session."""
    return SESSION_MEMORY.get(session_id, {})


def update_facts(session_id: str, new_facts: Dict):
    """Update stored facts for a session."""
    if session_id not in SESSION_MEMORY:
        SESSION_MEMORY[session_id] = {}

    SESSION_MEMORY[session_id].update(new_facts)
