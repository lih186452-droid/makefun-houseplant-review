from pathlib import Path


def main():
    line = "Rating: Needs Improvement. You water me only before guests arrive, move me for photos, and still call me 'that plant.' The neighbor wiped my leaves once; she is promoted, you are on leave."
    assert 1 <= len(line) <= 200 and line.strip()
    assert line.splitlines() == [line]
    assert len(line) == 188, "Reviewed entry length changed"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
