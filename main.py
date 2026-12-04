#!/usr/bin/env python3
"""Print one line in a WiFi router's voice and save it for the judge."""

from pathlib import Path

LINE = (
    "I cut out on the last number of your $40 million lottery ticket — "
    "win, and you'd replace me with fiber."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
