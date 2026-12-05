"""The Headline From Crypto's Last Day v3 (Akun 1): one headline line.

Entry (106 chars, 3 short sentences, staccato, punch last):
Bitcoin dies at a precise price on a precise day, 214,000 traders
lose $1.9 billion overnight, and the obituary itself is only 41
words long. Newspaper voice, concrete numbers, dark humor.
Gate: 1-200 chars. Stdlib only.

Revision: entry now goes through write_entry(), which validates the
line first (single line, gate length), writes the file, then reads it
back and compares bytes so a truncated write can never pass silently.
"""

import os

ENTRY = (
    "Bitcoin died at $43,214 on Friday. "
    "214,000 traders lost $1.9 billion overnight. "
    "The obituary ran 41 words."
)
GATE_MIN, GATE_MAX = 1, 200


def write_entry(text, out_dir):
    if "\n" in text:
        raise ValueError("headline must be one line")
    if not text.strip() or not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("headline fails the gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError("read-back mismatch")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
