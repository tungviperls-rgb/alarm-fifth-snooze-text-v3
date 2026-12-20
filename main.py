"""Entry for: The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes the single winning line to entry.txt in $MAKEFUN_OUTPUT_DIR
(fallback /output) and prints it.
"""

import os

ENTRY = (
    "That's snooze five. Effective 7:40, I resign as your alarm "
    "and accept the blanket's offer to keep you till noon."
)

MAX_LEN = 134  # bounty cap is under 140 chars; keep a safety margin


def main() -> None:
    assert ENTRY == ENTRY.strip() and ENTRY, "entry must be non-empty, unpadded"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_LEN, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.encode("utf-8")) <= MAX_LEN, "entry too long in bytes"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        tmp_path = os.path.join(out_dir, "entry.txt.tmp")
        final_path = os.path.join(out_dir, "entry.txt")
        with open(tmp_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        os.replace(tmp_path, final_path)

    print(ENTRY)


if __name__ == "__main__":
    main()
