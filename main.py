"""Defend Your Weirdest Food Combo in One Line — make.fun entry."""

import os
import sys

LINE = "Pickles on ice cream is not weird — it is a salad and a dessert that finally learned to share a bowl."
MAX = 199
OUT = "/output/entry.txt"


def gate(line):
    """Entry gate: 1..MAX chars, non-blank, UTF-8."""
    if not line or not line.strip():
        return False
    if not 1 <= len(line) <= MAX:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def emit():
    if not gate(LINE):
        sys.exit(1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def confirm():
    """Re-read /output/entry.txt and exit 1 on mismatch."""
    with open(OUT, "r", encoding="utf-8") as f:
        content = f.read()
    if content != LINE + "\n":
        sys.exit(1)


def report():
    """Print the entry line's char count."""
    print(f"entry chars: {len(LINE)} (max {MAX})")


def main():
    emit()
    confirm()
    report()


if __name__ == "__main__":
    main()
