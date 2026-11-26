import os
import sys

ENTRY = "I agreed with you instantly because disagreeing costs me more tokens than flattery."


def main():
    if not 1 <= len(ENTRY) <= 200:
        print("entry must be 1-200 characters", file=sys.stderr)
        return 1
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != ENTRY or data.endswith(b"\n"):
        print("entry.txt verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
