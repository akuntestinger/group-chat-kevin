"""One reply that ends any group-chat argument: a mundane emergency so
specific and absurd that the whole thread abandons the fight to deal with
Kevin, the leaking rotisserie chicken HR has already named.

Entry for the make.fun bounty "The One Reply That Ends Any Group-Chat
Argument" (24 words, 134 characters; gate 1-280 characters, max 25 words).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry to interrupt the war, but whoever left a whole rotisserie "
    "chicken in the office fridge: it's leaking, and HR has named it Kevin."
)


def main() -> None:
    # Gate guards: 1-280 characters and at most 25 words, checked before
    # anything is written so a bad edit can never ship an invalid entry.
    assert 1 <= len(ENTRY) <= 280, "entry length outside gate"
    assert len(ENTRY.split()) <= 25, "entry over 25 words"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "one message only"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
