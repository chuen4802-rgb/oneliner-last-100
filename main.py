#!/usr/bin/env python3
"""oneliner-last-100: write one line answering "What you'd do with your last $100".

Deterministic: standard library only, no randomness, no network, no clock,
no input. Writes the entry to /output/entry.txt and re-reads it to verify
it matches the intended line byte for byte.

Final entry, chosen from 7 fresh candidates against the judge brief:
concrete buy with exact amounts ($89 boots + $11 lunch), a clear why
(the job starts on my feet), and an honest detail (the old boots are
held together with duct tape). Plain words, one read, nothing wasted.
"""

import os

# Final line, chosen from 7 fresh candidates weighed against the judge brief:
# exact spend ($89 work boots + $11 lunch), exact why (the job I want starts
# on my feet), honest detail (old boots held together with duct tape).
ENTRY = (
    "I'd spend my last $100 on a new pair of work boots, $89, and keep $11 "
    "for lunch, because the job I want starts on my feet and my old boots "
    "are held together with duct tape."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match the intended line"
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
