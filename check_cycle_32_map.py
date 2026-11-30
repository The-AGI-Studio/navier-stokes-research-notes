"""Check the declared Cycle 32 table inventory and corresponding local files."""

import argparse
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    report = (root / "cycle-32.md").read_text(encoding="utf-8")
    row_pattern = re.compile(
        r"^\| \[(\d{2}) · [^\n]+?\]\((cycle-\d{2}\.md)\) \| ([^|\n]+) \| ([^|\n]+) \|$",
        re.MULTILINE,
    )
    rows = row_pattern.findall(report)
    if args.failing_control:
        rows = [row for row in rows if row[0] != "31"]

    expected = [(f"{number:02}", f"cycle-{number:02}.md") for number in range(1, 32)]
    if [(number, path) for number, path, _, _ in rows] != expected:
        print(f"Expected Cycles 01–31 once in order. Found {len(rows)} rows.")
        return 1
    for _, path, statement, remaining in rows:
        if not (root / path).is_file() or not statement.strip() or not remaining.strip():
            print(f"Missing report, statement or remaining step for {path}.")
            return 1

    print("31 ordered rows, all with a report, a statement and a remaining step.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
