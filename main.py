import os

TEXT = (
    "Sorry, my 8-year-old renamed my 7am alarm 'Saturday' and I believed "
    "it with my whole heart. Running in, deeply betrayed."
)


MAX_CHARS = 180
MAX_WORDS_EXCLUSIVE = 25


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS
    assert len(TEXT.split()) < MAX_WORDS_EXCLUSIVE
    assert TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
