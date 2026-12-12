from main import LINE


def test_gate():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.encode("utf-8")) == len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("open eyes.")
    assert LINE.count(".") == 1
    assert "2027" in LINE and "everyday apps" in LINE
    assert "agent photo app auto-deletes" in LINE
    assert "mother's open eyes" in LINE


if __name__ == "__main__":
    test_gate()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode())}")
