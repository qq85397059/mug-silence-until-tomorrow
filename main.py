"""Empty Mug, 3 PM: one text message, at most 160 characters.

Writes the mug's text to /output/entry.txt (override with ENTRY_OUTPUT
for local runs). The joke: the mug is not just empty, it is a witness.
It sat through the owner's pre-meeting whispering all morning, so the
afternoon refill is not a favour -- it is hush money, good for one day.
"""

import os
from pathlib import Path

TEXT = (
    "hey. 3pm. empty mug, full memory: I heard everything you "
    "whispered before the 9am meeting. one coffee refill buys my "
    "silence until tomorrow."
)


def validate(text: str) -> str:
    """Hold the text to the gate: UTF-8, 1-160 characters, not blank."""
    if not text.strip():
        raise ValueError("text is blank")
    if len(text) > 160:
        raise ValueError(f"text is {len(text)} characters, over the 160 cap")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: every character of the budget is the joke's.
    out.write_text(validate(TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
