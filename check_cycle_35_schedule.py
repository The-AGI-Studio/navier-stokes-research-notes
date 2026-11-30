"""Check the Cycle 35 schedule inventory and a synthetic correction budget."""

import argparse
import re
from fractions import Fraction
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    report = Path(__file__).with_name("cycle-35.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| S(\d{2}) · ([^|]+) \| ([^|\n]+) \| ([^|\n]+) \|$", report, re.MULTILINE)
    if [int(number) for number, *_ in rows] != list(range(1, 19)):
        print("Schedule rows S01 through S18 must occur once in order.")
        return 1
    if any("#page=" not in source or not statement.strip() for _, _, statement, source in rows):
        print("Each schedule row needs a condition and a PDF page link.")
        return 1

    decay = Fraction(1, 16)
    discrepancy = Fraction(1, 256)
    inverse_norm = 1
    quadratic_norm = 1
    bump_height = 1
    bump_slope = 3 if args.failing_control else 2

    contraction = 8 * inverse_norm**2 * quadratic_norm * discrepancy
    height_budget = 4 * bump_height * inverse_norm * discrepancy
    slope_budget = 8 * bump_slope * inverse_norm * discrepancy
    print("18 ordered schedule rows with PDF page links.")
    print(f"Control budgets: contraction {contraction}, height {height_budget}, slope {slope_budget} <= {decay}.")
    if not (contraction <= 1 and height_budget <= 1 and slope_budget <= decay):
        print("The synthetic correction fails the decay requirement.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
