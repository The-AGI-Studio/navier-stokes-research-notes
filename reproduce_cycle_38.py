"""Check Cycle 38's rational budgets and a synthetic angular sign failure."""

from argparse import ArgumentParser
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    scale = Fraction(1, 20)
    old_discrepancy = 54
    transported_discrepancy = 2 * old_discrepancy
    angular_weight = Fraction(1, 2)
    baseline_error = (1 + angular_weight) * transported_discrepancy
    require(1 / (1 - Fraction(3, 20)) < 2, "The exponential comparison is too small.")
    require(1 / (1 - scale) < 2, "The unedited equilibrium ratio exceeds its cap.")
    require(transported_discrepancy * scale**28 < 1, "The derivative bound exceeds one.")

    coefficient_cap = 324
    height_cap = 60 * coefficient_cap
    accumulated_cap = 2 * coefficient_cap
    edit_error = 2 * ((1 + angular_weight) * accumulated_cap + 3 * height_cap)
    total_error = baseline_error + edit_error
    require((baseline_error, height_cap, accumulated_cap) == (162, 19440, 648),
            "A coefficient differs from the reported bound.")
    require((edit_error, total_error) == (118584, 118746),
            "The edit or total error differs from the reported bound.")
    require(height_cap * scale**28 < Fraction(1, 2), "The edit can erase the denominator.")
    require(total_error * scale**7 < Fraction(1, 1000),
            "The combined error exhausts the rounding allowance.")
    floor = Fraction(999, 1000) - Fraction(1, 1000)
    require(floor == Fraction(499, 500), "The normalized floor differs from the report.")
    print(f"PASS: baseline {baseline_error}, edit {edit_error}, combined {total_error}")
    print(f"PASS: pointwise height {height_cap}, integrated edit {accumulated_cap}")
    print(f"PASS: normalized error < 1/1000, Q_s > ({floor}) lambda")

    h = scale / 1000
    r0 = 1 / (1 - scale)
    integrated_edit = scale / 4

    def source(relative_edit):
        return -1 + (1 - h) * (r0 + integrated_edit) / (1 + relative_edit)

    clean, oversized = source(0), source(2 * scale)
    require(clean > 0 and oversized < 0, "The synthetic sign comparison lost its control.")
    print(f"PASS: synthetic angular factors {clean} and {oversized}")
    if args.failing_control:
        require(oversized > 0, "The oversized synthetic edit makes Q_s negative.")


if __name__ == "__main__":
    main()
