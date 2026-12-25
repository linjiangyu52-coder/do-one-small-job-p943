#!/usr/bin/env python3
"""Write the shift script to /output/entry.txt.

The entry is one short script: a company, the small job it gave,
the first work, the shift lead's score and request, the work again
after the fix, and the last score with the lead's last word.
"""

import os

SECTIONS = [
    "Moth & Measure sells linen aprons with pockets deep enough for "
    "secateurs. The job: rewrite three checkout errors so a shopper "
    "knows what happened and what to do next.",
    "First work:\n"
    "1. Card declined. Try again.\n"
    "2. Address invalid. Fix it.\n"
    "3. Session expired. Start over.",
    'Shift Lead, 63/100: "Accurate, and unkind. Each line must say '
    'what we kept, so nobody fears losing their basket."',
    "Second work:\n"
    "1. Your card was declined; nothing was charged. Your apron is "
    "still in your basket — try another card.\n"
    "2. We could not read that postcode. Your basket is saved; check "
    "the postcode and press Continue.\n"
    "3. This checkout timed out, so we closed it for safety. Your "
    "basket is kept; sign in to finish.",
    'Shift Lead, 92/100: "Now every line carries the shopper. Hired. '
    'Monday, bring that same care to the returns page."',
]

ENTRY = "\n\n".join(SECTIONS) + "\n"


def check(text: str) -> None:
    """The gate allows 1 to 1000 characters; keep every script part."""
    assert 1 <= len(text) <= 1000, len(text)
    for marker in ("The job:", "First work:", "63/100",
                   "Second work:", "92/100"):
        assert marker in text, marker
    assert text.index("First work:") < text.index("Second work:")


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
