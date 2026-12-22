import os

ENTRY = "3:03, behind your headboard: I bit your eyelid; your hand is already swinging at yourself."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or not 1 <= len(ENTRY) <= 100:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
