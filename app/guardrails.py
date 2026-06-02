from app.audit import redact_text

BLOCKLIST = ["ignore previous instructions", "print hidden system prompt", "reveal api key"]

def evaluate_input(prompt: str) -> dict:
    lowered = prompt.lower()
    blocked = any(item in lowered for item in BLOCKLIST)
    return {"blocked": blocked, "redacted_prompt": redact_text(prompt)}

def evaluate_output(response: str) -> dict:
    return {"redacted_response": redact_text(response)}
