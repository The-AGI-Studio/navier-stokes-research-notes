"""Check the three-moment derivative, slope and stress certificates."""

from argparse import ArgumentParser
from fractions import Fraction as F
from sys import stderr


def main() -> int:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--matching-radius", action="store_true")
    args = parser.parse_args()

    matching_radius = 1244160000
    coefficients = 43200
    invertible_margin = F(2400 * 2 * 3 * coefficients, matching_radius)
    quadratic_error = F(3 * coefficients**2, matching_radius)
    coefficient_derivative = 4800 * (18 + 9 + quadratic_error)
    bump_radial_derivative = 10 * 2 * 8 * 18
    field_error = 2 * coefficients
    patch_slope = 10 * (bump_radial_derivative * coefficients + field_error)
    angular_error = 18 * coefficients + 9
    angular_derivative = 18 * coefficient_derivative + 18
    quadratic_moment = 6 * coefficients + 4
    quadratic_moment_derivative = 3 * coefficients + 9 * coefficient_derivative + 8
    angular_numerator = angular_error + angular_derivative / 2
    axial_numerator = 4 * quadratic_moment + 2 * quadratic_moment_derivative

    exact = (
        invertible_margin == F(1, 2), quadratic_error == F(9, 2),
        coefficient_derivative == 151200, coefficient_derivative / matching_radius == F(7, 57600),
        patch_slope == 1245024000, F(patch_slope, matching_radius) == 1 + F(1, 1440),
        F(366, matching_radius) <= F(1, 4),
        angular_numerator == 2138418, axial_numerator == 4017632,
    )
    if not all(exact):
        print("REJECT: an exact coefficient differs", file=stderr)
        return 1

    radius = matching_radius if args.matching_radius else 10**12
    slope_parameter = F(1, 40)
    field_floor = angular_floor = F(1, 10)
    relative_field = F(field_error, radius) / field_floor
    angular_stress = 2 * (F(angular_numerator) / (field_floor * radius) + relative_field)
    relative_angular_stress = angular_stress / angular_floor
    slope_error = F(patch_slope, radius)
    shear_error = 2 * slope_error
    cross_shear_error = 2 * relative_field
    ratio_error = 2 * (
        F(axial_numerator) / (field_floor * angular_floor * radius)
        + relative_field + F(5, 4) * relative_angular_stress
    )
    print(f"coefficient derivative bound: {coefficient_derivative}/R")
    print(f"radius: {radius}; slope error: {slope_error}; allowed slope loss: {slope_parameter / 2}")
    print(f"relative angular error: {relative_angular_stress}; allowed: 1/4")
    if slope_error > slope_parameter / 2 or max(relative_field, relative_angular_stress) > F(1, 4):
        print("REJECT: slope or denominator certificate exceeds its budget", file=stderr)
        return 1

    if max(shear_error, cross_shear_error, ratio_error) >= F(1, 400):
        print("REJECT: the example does not give the stated common error cap", file=stderr)
        return 1
    product_change = ratio_error + (1 + ratio_error) * cross_shear_error
    first_loss = shear_error + product_change
    second_loss = (
        2 * product_change + ((2 + cross_shear_error) * cross_shear_error + shear_error) / (1 - shear_error)
        + shear_error * (1 + ratio_error)**2 + (2 + ratio_error) * ratio_error
    )
    if not (first_loss < F(1, 100) and second_loss < F(1, 32)):
        print("REJECT: the example exceeds a stated stress loss bound", file=stderr)
        return 1
    print(f"ACCEPT: first loss {float(first_loss):.8f} < 1/100; second loss {float(second_loss):.8f} < 1/32")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
