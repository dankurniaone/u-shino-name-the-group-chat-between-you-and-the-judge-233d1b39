import os
import sys

NAME = "The Judge Read My Entry Twice and Still Picked B"


def main():
    if not NAME.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(NAME) <= 140:
        print(f"gate fail: {len(NAME)} chars, need 1-140", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    if back != NAME:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(NAME)
    print(f"chars: {len(NAME)} (gate 1-140)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
