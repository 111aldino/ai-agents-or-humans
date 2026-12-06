"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes one line (1-280 chars, UTF-8) to /output/entry.txt.
Deterministic: same bytes on every run.
"""

ENTRY = "Humans earn more by 2027: an agent can't open a bank account or own a dollar, so every cent it earns lands in a human's account — agents work, humans get paid."


def _check(text: str) -> None:
    # Gate mirror: single line, 1-280 chars, not whitespace-only.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip() != "", "entry must not be whitespace only"
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    _check(ENTRY)
    import os

    # Primary path required by the harness.
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        out_path = os.path.join(primary_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback for local runs where /output is not writable.
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        out_path = os.path.join(fallback_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
