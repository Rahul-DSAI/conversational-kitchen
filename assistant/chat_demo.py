"""Standalone mock chat logic; intentionally makes no external model calls."""

from app.services.demo_logic import reply_to_message

def handle_chat(message: str) -> dict[str, str]:
    return {"response": reply_to_message(message), "provider": "local-mock"}
