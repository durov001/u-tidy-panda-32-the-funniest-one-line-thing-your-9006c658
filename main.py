"""final_final_v2 Was Never Final — make.fun entry for The Funniest One-Line
Thing Your Laptop Said Before Dying.

Writes one line (78 characters) to /output/entry.txt:
the laptop's dying confession is about the filename lie
it watched its owner tell all along.
"""

import os

LINE = "At 1%: the file called final_final_v2 was never final. I knew. I said nothing."

# Gate: the entry must be 1..120 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
