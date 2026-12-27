import os

TEXT = (
    "I set it to the dog's birthday, then the dog died, so now every login "
    "is a memorial service I keep failing."
)


def main():
    out = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 140
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
