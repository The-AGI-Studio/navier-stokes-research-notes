"""Exact arithmetic for the azimuthal derivative bound in Proposition B.3."""

import argparse
from fractions import Fraction
from math import factorial

LOWER_ENDPOINT = Fraction(99, 50)
UPPER_ENDPOINT = Fraction(2)
PAPER_THRESHOLD = Fraction(-9, 50)
SHEAR_TARGET = Fraction(23, 10)


def derivative_sum(t, degree):
    return sum((-t) ** n / factorial(n) ** 2 for n in range(degree + 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="test the out-of-range point t=1.9")
    args = parser.parse_args()

    if args.negative:
        point = Fraction(19, 10)
        lower_bound = derivative_sum(point, 5)
        print(f"t={point}: g(t) > {lower_bound}; required g(t) < {PAPER_THRESHOLD}")
        if lower_bound > PAPER_THRESHOLD:
            print("FAIL: the paper's derivative threshold cannot be extended to this point")
            return 1
        print("ERROR: negative control was inconclusive")
        return 2

    # For n >= 1 the ratio t/(n+1)^2 is at most this value.
    tail_ratio = UPPER_ENDPOINT / 4
    # In Q'(t), the first two terms sum to <= 0 on this interval.
    polynomial_slope = -(LOWER_ENDPOINT ** 2) / 12 + UPPER_ENDPOINT ** 3 / 144
    upper_bound = derivative_sum(LOWER_ENDPOINT, 4)
    linear_shear_floor = 2 - 2 * upper_bound
    shear_margin = linear_shear_floor - SHEAR_TARGET
    print(f"tail ratio <= {tail_ratio}; Q' <= {polynomial_slope}")
    print(f"g < {upper_bound}; paper threshold {PAPER_THRESHOLD}")
    print(f"linear shear > {linear_shear_floor}; margin over {SHEAR_TARGET}: {shear_margin}")
    if not (
        0 < tail_ratio < 1
        and polynomial_slope < 0
        and upper_bound == Fraction(-75535511, 400000000) < PAPER_THRESHOLD
        and shear_margin > Fraction(3, 50)
    ):
        print("FAIL: the reproduced bound or transfer margin did not match")
        return 1
    print("PASS: derivative enclosure and shear margin")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
