"""Check the endpoint conversion of a supplied coefficient-norm bound."""

import argparse
from fractions import Fraction


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="lower the synthetic scale from 60 to 59")
    args = parser.parse_args()

    # For n >= 1, both 1/(n+1)^2 and n/(n+1)^2 are <= 1/4.
    ratio = Fraction(4, 20)
    endpoint_factor = Fraction(1, 4) * ratio / (1 - ratio)
    tolerance = Fraction(1, 60)

    # K is hypothetical. The preprint does not supply a value for this input.
    coefficient_bound_constant = Fraction(16)
    scale = 59 if args.negative else 60
    endpoint_bound = endpoint_factor * coefficient_bound_constant / scale
    minimum_scale = endpoint_factor * coefficient_bound_constant / tolerance
    print(f"endpoint factor={endpoint_factor}; hypothetical K={coefficient_bound_constant}")
    print(f"scale={scale}; required scale >= {minimum_scale}; endpoint bound={endpoint_bound}")
    if endpoint_factor != Fraction(1, 16):
        print("ERROR: coefficient-to-endpoint factor did not match")
        return 2
    if endpoint_bound > tolerance:
        print("FAIL: the upper bound exceeds the 1/60 allowance")
        return 1
    print("PASS: the supplied bound gives both endpoint tolerances")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
