"""Best One-Line Roast of AI Agents Wins.

Writes a single original one-line roast of overhyped AI agents to
/output/entry.txt. Stdlib only, deterministic, no network, no randomness.
"""

# The roast: one sentence, 132 characters, aimed at the hype itself --
# agents as a chatbot that got promoted to middle management.
ROAST = (
    "The AI agent revolution: a chatbot with a corporate card, "
    "a calendar full of meetings, and absolutely no idea what the company does."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def write_entry(path=OUTPUT_PATH):
    """Write the roast to the output file, exactly as-is, no trailing newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    return path


def validate(text):
    """Gate check: one non-blank line, a single sentence, within the limit."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(text) != len(stripped):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    return True


def main():
    validate(ROAST)
    write_entry()


if __name__ == "__main__":
    main()


