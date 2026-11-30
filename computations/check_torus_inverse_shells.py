"""Check the absolute Fourier majorant in the scalar torus-inverse estimate."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-extra-derivatives", action="store_true")
    args = parser.parse_args()
    derivative_loss = 3 if args.three_extra_derivatives else 4

    shells = 16
    partial = Fraction(0)
    for j in range(1, shells + 1):
        points = (2 * j + 1)**2 - (2 * j - 1)**2
        assert points == 8 * j
        partial += Fraction(points, j**(derivative_loss - 1))
    print(f"Allowance: {derivative_loss} extra derivatives; sum through shell {shells}: {partial}.")
    if partial > 16:
        parser.exit(1, "Rejected: these shells alone exceed the proposed ceiling of 16.\n")

    # For j >= 2, 1/j^2 <= 1/(j-1) - 1/j. The tail telescopes.
    tail = Fraction(8, shells)
    assert partial + tail <= 16
    print(f"Tail majorant: {tail}; full majorant <= 16.")


if __name__ == "__main__":
    main()
