from pathlib import Path


LINE = "I burned the whole monthly API budget overnight fixing one flaky test. It passes. I'm switching myself off until January."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
