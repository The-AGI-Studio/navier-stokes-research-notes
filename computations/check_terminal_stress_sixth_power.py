"""Check exact coefficients for the terminal heat-profile stress comparison."""

from argparse import ArgumentParser
from fractions import Fraction
from sys import stderr


def main() -> int:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--omit-boundary", action="store_true")
    args = parser.parse_args()

    smooth_step_floor = Fraction(1, 2) * 8
    angular_floor = 2 * smooth_step_floor
    axial_coefficient = Fraction(3, 4)
    physical_ratio = axial_coefficient / angular_floor
    rescaled_ratio = 2 * physical_ratio
    amplitude_ratio = 2 * rescaled_ratio
    minimum_shear = 1 - 2 * Fraction(1, 20000)

    distance = Fraction(1, 4)
    outer_radius = 64  # X_b, the rescaled squared radius
    cubic_cap = distance**3
    sixth_cap = (amplitude_ratio / 3) * outer_radius / minimum_shear * distance**6
    relative_cap = sixth_cap / cubic_cap
    relative_at_one = (amplitude_ratio / 3) * outer_radius / minimum_shear

    expected = {
        "smooth-step floor": (smooth_step_floor, 4),
        "angular boundary floor": (angular_floor, 8),
        "physical ratio coefficient": (physical_ratio, Fraction(3, 32)),
        "rescaled ratio coefficient": (rescaled_ratio, Fraction(3, 16)),
        "coefficient after the amplitude bound": (amplitude_ratio, Fraction(3, 8)),
        "shear floor": (minimum_shear, Fraction(9999, 10000)),
        "cubic cap in units of C3": (cubic_cap, Fraction(1, 64)),
        "sixth-power cap in units of C3": (sixth_cap, Fraction(625, 319968)),
        "sixth-to-cubic factor at distance 1/4": (relative_cap, Fraction(1250, 9999)),
        "sixth-to-cubic factor at distance 1": (relative_at_one, Fraction(80000, 9999)),
    }
    for label, (actual, target) in expected.items():
        print(f"{label}: {actual}")
        if actual != target:
            print(f"REJECT: expected {target}", file=stderr)
            return 1

    test_value = cubic_cap if args.omit_boundary else sixth_cap
    if test_value > sixth_cap:
        print(f"REJECT: {test_value} exceeds the sixth-power cap {sixth_cap}", file=stderr)
        return 1
    print("ACCEPT: the sixth-power cap is below the cubic cap at distance 1/4")
    return 0 if sixth_cap < cubic_cap and relative_at_one > 1 else 1


if __name__ == "__main__":
    raise SystemExit(main())
