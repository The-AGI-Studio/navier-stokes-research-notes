"""Check the two pointwise examples from the swirl moment note."""

import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-large-edit-positive", action="store_true")
    args = parser.parse_args()

    decay = Fraction(1, 40)
    h = decay / 1000
    q = (decay - h) / (1 - decay)

    def angular_factor(relative_edit):
        return (q - relative_edit) / (1 + relative_edit)

    unedited = angular_factor(0)
    large_edit = angular_factor(2 * decay)
    assert unedited == Fraction(333, 13000) > 0
    assert large_edit == Fraction(-317, 13650) < 0
    print(f"Angular factors: {unedited} and {large_edit}.")
    if args.require_large_edit_positive and large_edit <= 0:
        raise SystemExit("The larger edit makes the angular factor negative.")


if __name__ == "__main__":
    main()
