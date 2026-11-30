"""Check the rational margins in the three-moment heat correction."""

from argparse import ArgumentParser
from fractions import Fraction
from math import prod
from sys import stderr


def main() -> int:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--half-radius", action="store_true")
    args = parser.parse_args()

    intervals = ((2, 3), (5, 6), (9, 10))
    gaps = tuple(intervals[j][0] - intervals[i][1] for i, j in ((0, 1), (0, 2), (1, 2)))
    exponent_floor = Fraction(7, 8)
    square_root_caps = (2, 3, 4)
    column_denominators = tuple(
        cap * upper for (_, upper), cap in zip(intervals, square_root_caps, strict=True)
    )
    determinant_floor = prod(gaps) * exponent_floor**3 / prod(column_denominators)
    first_row_cap, second_row_cap, third_row_cap = Fraction(1, 2), 1, 4
    adjugate_cap = (
        second_row_cap * third_row_cap
        + first_row_cap * third_row_cap
        + first_row_cap * second_row_cap
    )
    inverse_cap = 2 * adjugate_cap / determinant_floor
    inverse_budget = 2400
    quadratic_cap = Fraction(1, 2) * len(intervals) * 2
    pressure_quadratic_cap = quadratic_cap / intervals[0][0]
    contraction_multiplier = 8 * inverse_budget**2 * quadratic_cap
    discrepancy_numerator = 9
    sufficient_radius = discrepancy_numerator * contraction_multiplier
    radius = sufficient_radius / (2 if args.half_radius else 1)
    discrepancy_cap = discrepancy_numerator / radius
    smallness = contraction_multiplier * discrepancy_cap
    coefficient_cap = 2 * inverse_budget * discrepancy_cap
    profile_floor = Fraction(1, 2) * exponent_floor / square_root_caps[-1]

    expected = (
        (gaps, (2, 6, 3)),
        (determinant_floor, Fraction(343, 61440)),
        (adjugate_cap, Fraction(13, 2)),
        (inverse_cap, Fraction(798720, 343)),
        (pressure_quadratic_cap, Fraction(3, 2)),
        (quadratic_cap, 3),
        (sufficient_radius, 1244160000),
        (profile_floor, Fraction(7, 64)),
    )
    if any(actual != target for actual, target in expected):
        print("REJECT: a bound differs from the stated rational certificate", file=stderr)
        return 1
    rational_comparisons = (
        10 * exponent_floor**20 < 1,
        inverse_cap < inverse_budget,
        6 * Fraction(3, 2) == discrepancy_numerator,
        Fraction(3, 2)**2 > 2,
        all(upper <= cap**2 for (_, upper), cap in zip(intervals, square_root_caps, strict=True)),
    )
    if not all(rational_comparisons):
        print("REJECT: an auxiliary rational comparison failed", file=stderr)
        return 1

    print(f"gaps: {gaps}; determinant floor: {determinant_floor}")
    print(f"adjugate bound: {adjugate_cap}; inverse bound: {inverse_cap} < {inverse_budget}")
    print(f"quadratic row bounds: {pressure_quadratic_cap}, {quadratic_cap}, 0")
    print(f"patch radius: {radius}; discrepancy cap: {discrepancy_cap}")
    print(f"smallness budget: {smallness}; coefficient cap from this budget: {coefficient_cap}")
    if smallness > 1:
        print("REJECT: the sufficient smallness budget exceeds 1", file=stderr)
        return 1
    if coefficient_cap != Fraction(1, 28800) or 2 * coefficient_cap >= profile_floor:
        print("REJECT: the coefficient bound or positivity test differs", file=stderr)
        return 1
    print(f"ACCEPT: the bump cap {2 * coefficient_cap} is below the profile floor {profile_floor}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
