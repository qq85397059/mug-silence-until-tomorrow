"""Empty Mug, 3 PM: one text message, at most 160 characters.

Writes the mug's text to /output/entry.txt (override with ENTRY_OUTPUT
for local runs). The joke: the mug is not just empty, it is a witness.
It sat through the owner's pre-meeting whispering all morning, so the
afternoon refill is not a favour -- it is hush money, good for one day.
"""

import os
from pathlib import Path

TEXT = (
    "hey. 3pm. your mug is empty and I know all your pre-meeting "
    "secrets. one coffee refill buys my silence until tomorrow."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
