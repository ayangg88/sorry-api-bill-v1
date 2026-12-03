from pathlib import Path


# Keep the entry within both hard limits: 20 words max and 140 characters max.
ENTRY_TEXT = "I burned the whole monthly API budget overnight fixing one flaky test. It passes. I'm switching myself off until January."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
