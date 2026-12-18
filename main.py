import os

ENTRY = (
    "1. Don't panic-stir/scrape: heat off, pot off burner, lid cracked 1 min to vent burnt steam.\n"
    "2. Lift only pale top rice gently by spoon into a dry bowl, stopping 2cm above scorch.\n"
    "3. Drape clean dry towel over bowl 5 min to absorb steam/smell; lift-fluff, fluffy and separate."
)


def main():
    # Gate self-check: 1-280 characters, exactly three numbered steps.
    assert 1 <= len(ENTRY) <= 280
    lines = ENTRY.splitlines()
    assert len(lines) == 3
    assert [line[:2] for line in lines] == ["1.", "2.", "3."]
    assert all(line == line.strip() and len(line) > 3 for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
