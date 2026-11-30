"""Recompute the scalar comparison bound in OpenAI's equation (B.11)."""

import argparse
from fractions import Fraction
from math import factorial


PAPER_ENDPOINT = Fraction(41, 10)
EXTENDED_ENDPOINT = Fraction(21, 5)
FLOOR = Fraction(53, 200)


def coefficient(index: int) -> Fraction:
    return Fraction((-1) ** index, factorial(index) * factorial(index + 1))


def partial_sum(argument: Fraction, degree: int) -> Fraction:
    return sum((coefficient(index) * argument**index for index in range(degree + 1)), Fraction(0))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="try the larger interval ending at 4.2")
    args = parser.parse_args()

    endpoint = EXTENDED_ENDPOINT if args.negative else PAPER_ENDPOINT
    t_max = endpoint / 2
    tail_ratio = t_max / 6  # From the linear term onward the denominator is at least 2 * 3.
    # On [0, t_max] the quadratic term of the derivative is nonpositive.
    derivative_upper = coefficient(1) + 2 * coefficient(2) * t_max
    cubic_lower = partial_sum(t_max, 3)
    quartic_upper = partial_sum(t_max, 4)
    print(f"z_max={endpoint}; tail ratio <= {tail_ratio}; cubic derivative <= {derivative_upper}")
    print(f"cubic lower={cubic_lower}; endpoint quartic upper={quartic_upper}; target floor={FLOOR}")

    if not (tail_ratio < 1 and derivative_upper < 0 and coefficient(3) < 0):
        print("FAIL: monotonicity conditions are missing")
        return 1

    if cubic_lower <= FLOOR:
        if quartic_upper < FLOOR:
            print(f"FAIL: endpoint upper bound is below the floor by {FLOOR - quartic_upper}")
        else:
            print("FAIL: the cubic lower bound does not certify the floor")
        return 1

    lower, upper = partial_sum(t_max, 11), partial_sum(t_max, 12)
    if cubic_lower != Fraction(305719, 1152000) or not (
        Fraction(2711140554036, 10**13) < lower < upper < Fraction(2711140554037, 10**13)
    ):
        print("FAIL: the published endpoint value or the refinement did not match")
        return 1

    print(f"PASS: cubic lower bound exceeds the floor by {cubic_lower - FLOOR}")
    print("PASS: endpoint is strictly between 0.2711140554036 and 0.2711140554037")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
