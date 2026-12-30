import os

ENTRY = (
    "I did stop at 07:42, Dan, for Mrs. Lee, who waved exactly like you, "
    "put her groceries on your seat, and told me you only wave like that "
    "when you want the next bus."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    # "Mrs." abbreviation plus the final period: still one sentence.
    assert ENTRY.count(".") == 2 and ENTRY.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
