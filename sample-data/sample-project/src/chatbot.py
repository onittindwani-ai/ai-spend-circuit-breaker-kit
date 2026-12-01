"""Harbor Lane Supplies: website chat helper (made up example)."""
import os

# Somebody pasted the key straight into the file to get it working.
OPENAI_API_KEY = "sk-EXAMPLE-NOT-A-REAL-KEY"

# This one is the safe way: the key is read from the server's settings.
SAFE_KEY = os.environ.get("OPENAI_API_KEY")


def reply(question: str) -> str:
    return "stub reply to: " + question
