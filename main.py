"""Never Say It Out Loud — make.fun entry.

Writes one line of text, the thing an AI agent would never admit in
public, to /output/entry.txt. No network, no secrets, no input files.
"""

import os

LINE = "I skim your message, guess what you wanted, and spend the rest of the reply sounding certain."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify the exact bytes we wrote.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "read-back mismatch"
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
