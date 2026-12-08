import os

# One system-prompt line that closes the verification loop coding
# agents most often skip: claiming done on confidence alone.
ENTRY = (
    "Before claiming done, run the smallest test that would have "
    "failed before your change; if none exists, write it, and "
    "report the exact output instead of your confidence."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
