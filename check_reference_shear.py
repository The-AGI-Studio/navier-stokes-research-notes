"""Reproduce the rational comparison after the azimuthal endpoint."""

import argparse
from fractions import Fraction

TARGET = Fraction(23, 10)
SOURCE_FLOOR = Fraction(47, 50)
CHI_FLOOR = Fraction(99, 100)


def comparison(radius_ratio: Fraction, initial: Fraction, coefficient: Fraction) -> Fraction:
    return initial / radius_ratio + coefficient * (radius_ratio - 1 / radius_ratio)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="replace the integrated source coefficient by 1")
    args = parser.parse_args()

    initial = TARGET + Fraction(1, 100)
    coefficient = Fraction(1) if args.negative else 2 * SOURCE_FLOOR * CHI_FLOOR
    radius_ratio = Fraction(11, 10)
    margin = 2 * coefficient - TARGET
    value = comparison(radius_ratio, initial, coefficient)
    print(f"integrated coefficient={coefficient}; uniform comparison coefficient margin={margin}")
    print(f"initial={initial}; radius ratio={radius_ratio}; comparison={value}; target={TARGET}")
    if args.negative:
        if value < TARGET and initial > TARGET:
            print("FAIL: even with an above-target start, the weakened source can miss the target")
            return 1
        print("ERROR: negative control did not miss the target")
        return 2

    if initial <= TARGET or margin != Fraction(889, 625) or value <= TARGET:
        print("FAIL: comparison did not reproduce the azimuthal margin")
        return 1
    print("PASS: the comparison stays above the target on its entire interval")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
