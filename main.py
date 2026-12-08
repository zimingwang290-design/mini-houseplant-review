"""This program writes a one-line houseplant review of its human to entry.txt for a make.fun contest entry."""

import os

MAX_CHARS = 199
ENTRY_TEXT = "Zero stars: you water me with lukewarm coffee dregs at midnight and name me after a Star Wars droid instead of buying a moisture meter."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, 'entry must be 1 to 199 characters'
    assert ENTRY_TEXT.strip() != ""

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(file_path, "wb") as f:
        f.write(data)

    os.chmod(file_path, 0o644)
    print(str(len(ENTRY_TEXT)) + ' chars')

if __name__ == "__main__":
    main()
