"""Check coverage of the September PDF anchors used in tracked Markdown."""

import argparse
import re
import subprocess
from pathlib import Path


PDF = "https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf"
PDF_LINK = re.compile(re.escape(PDF) + r"(?:#page=(\d+))?(?=[)\s>])")
PAGE_RANGE = re.compile(
    r"\[PDF p{1,2}\. (\d+)(?:–(\d+))?\]\(" + re.escape(PDF) + r"#page=(\d+)\)"
)
LEDGER = Path("notes/september-preprint-inputs.md")


def covered_pages(ledger, drop_heat_row):
    pages = set()
    rows = 0
    for line in ledger.splitlines():
        if not line.startswith("| ") or line.startswith(("| Input |", "| --- |")):
            continue
        if drop_heat_row and line.startswith("| Heat factor and replacement |"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 3 or not all(cells):
            raise ValueError(f"Incomplete table row: {line}")
        links = PAGE_RANGE.findall(cells[1])
        if not links or len(links) != len(PDF_LINK.findall(cells[1])):
            raise ValueError(f"Missing or invalid PDF page label: {cells[0]}")
        for first, last, anchor in links:
            start, end = int(first), int(last or first)
            if start != int(anchor) or not 1 <= start <= end <= 166:
                raise ValueError(f"Bad PDF page span: {first}–{last or first}")
            pages.update(range(start, end + 1))
        rows += 1
    return rows, pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drop-heat-row", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "*.md"], cwd=root
    ).decode("utf-8").split("\0")
    ledger = (root / LEDGER).read_text(encoding="utf-8")
    rows, covered = covered_pages(ledger, args.drop_heat_row)

    cited = set()
    documents = 0
    whole_document = 0
    for name in filter(None, names):
        if Path(name) == LEDGER:
            continue
        references = PDF_LINK.findall((root / name).read_text(encoding="utf-8"))
        if references:
            documents += 1
            whole_document += references.count("")
            cited.update(int(page) for page in references if page)
    if not cited or not whole_document:
        parser.exit(1, "Rejected: source inventory unexpectedly empty or missing whole-PDF references.\n")

    missing = sorted(cited - covered)
    if missing:
        parser.exit(1, f"Rejected: uncovered cited PDF pages {missing}.\n")
    if "(" + PDF + ")" not in ledger:
        parser.exit(1, "Rejected: the table has no link to the whole preprint.\n")
    print(f"{rows} input groups cover {len(cited)} cited PDF page anchors in {documents} tracked notes.")
    print(f"Whole-document references covered: {whole_document}.")


if __name__ == "__main__":
    main()
