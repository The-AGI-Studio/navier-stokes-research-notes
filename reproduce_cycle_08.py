"""Check the rational inequalities in the Cycle 8 axis multiplier calculation."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    j0 = Q(1, 100)
    h_max = Q(1, 100)
    sigma = Q(1, 10000)
    a_max = Q(1, 2) + h_max
    d_min_exponent = Q(1, 2) - h_max
    edge = Q(101, 100)
    j_left = Q(1, 400)
    j_right = Q(1, 800)
    u_max_on_j = j0 - 4 * j_right
    h_max_on_j = j_left / 2 + u_max_on_j
    pressure_floor = Q(5, 8) * 10**2
    z_floor = 2 * j_right * pressure_floor - (
        a_max * (1 + 2 * j_left * u_max_on_j) * u_max_on_j + 4 * h_max_on_j
    )
    h_floors = (
        d_min_exponent * j_left,
        (1 - j_right**2) * u_max_on_j - j_right / 2,
        (1 - Q(1, 2) ** 2) * j0,
        d_min_exponent / 2,
        d_min_exponent + 4 * (1 - edge**2) - (edge**2 - 1) * j0,
    )
    h_floor = Q(1, 1000)
    chi_floor = h_floor**2 / (h_floor**2 + sigma**2)
    minus_w_floor = 3 - 8 * h_max * edge**2 - j0 * edge
    slope_bound = Q(9, 2) + 12 * 2**2 + 2 * j0 * 2
    radius = sigma / 106
    rho_over_radius = Q(1, 2) if args.failing_control else Q(1, 4)

    checks = (
        ("zero at the left endpoint for U", j0 - 4 * j_left == 0),
        ("positive U at the right endpoint", u_max_on_j == Q(1, 200)),
        ("H upper bound on J", h_max_on_j <= Q(1, 160)),
        ("Z lower bound on J", z_floor > Q(1, 10)),
        ("H lower bounds outside J", all(value > h_floor for value in h_floors)),
        ("chi threshold", chi_floor == Q(100, 101) > Q(99, 100)),
        ("minus-W threshold", minus_w_floor > Q(14, 5)),
        ("L stays away from zero", 2 * h_max * 2**2 < 1),
        ("disks stay inside |z| < 2", edge + radius < 2),
        ("H changes by at most sigma/2", slope_bound * radius < sigma / 2),
        ("Cauchy weight ratios are at most one", 4 * rho_over_radius <= 1),
    )
    for label, accepted in checks:
        if not accepted:
            print(f"FAIL: {label}. First derivative weight = {4 * rho_over_radius}.")
            return 1

    chi_norm = 1 + sigma**2 / (sigma / 2) ** 2
    c_sq_bound = 8 * 2
    multiplier_bound = chi_norm * c_sq_bound
    print(f"Z lower bound on J = {z_floor}; minimum H bound outside J = {min(h_floors)}.")
    print(f"chi lower bound = {chi_floor}; Cauchy disk radius = {radius}.")
    print(f"chi norm <= {chi_norm}; multiplier <= {multiplier_bound}; inverse input <= {40 * multiplier_bound}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
