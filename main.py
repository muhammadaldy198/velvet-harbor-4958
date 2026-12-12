from pathlib import Path

LINE = "By the end of 2027 humans ship better everyday apps, because the agent photo app auto-deletes the blurry duplicates and one of them was your mother's open eyes."


def main():
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 180
    assert LINE.count(".") == 1 and LINE.endswith("open eyes.")
    assert "2027" in LINE and "everyday apps" in LINE
    assert "agent photo app auto-deletes" in LINE
    assert "mother's open eyes" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
