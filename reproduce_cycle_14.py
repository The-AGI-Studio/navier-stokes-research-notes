"""Reproduce the rational arithmetic in Cycle 14."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()
    schedule = 1_440_000 if args.failing_control else 5_760_000

    middle = Q(27 + 8, 2)
    edge = Q(64, 9) * (1 + Q(27, 8 * 81))
    step_cap = 18
    assert middle == Q(35, 2) < step_cap
    assert edge == Q(200, 27) < step_cap

    ideal_angular = (Q(3, 5) * (4 * Q(49, 50) - 1) - Q(1, 100)) / Q(8, 5)
    entrance_angular = Q(1, 9) - Q(1, 100)
    assert ideal_angular == Q(871, 800) > 1
    assert entrance_angular == Q(91, 900) > Q(1, 10)
    assert Q(49, 100) > Q(1, 40)

    geometric = 50
    assert 3 + 28 + 18 <= geometric
    assert 14 + 14 + Q(5, 4) <= 30
    entrance_axial = 30 + Q(geometric, 10**2)
    assert entrance_axial <= 31
    assert Q(3, 5) / 4 >= Q(1, 8)
    initial_ratio = 31 * 8
    long_pressure = 8 + 8 + 1
    field_floor = Q(2**11, 8)
    ratio_cap = 250
    assert initial_ratio == 248 and long_pressure == 17 and field_floor == 256
    assert initial_ratio + geometric / field_floor <= ratio_cap
    assert long_pressure <= ratio_cap

    coefficient = 2 * ratio_cap * 40
    schedule_numerator = 4 * step_cap * coefficient
    cross_cap = Q(schedule_numerator, schedule)
    bs_squared = 4 / field_floor
    first_lower = 2 - cross_cap
    second_upper = 2 * cross_cap + bs_squared / 2
    assert coefficient == 20_000 and schedule_numerator == 1_440_000
    assert bs_squared == Q(1, 64)
    print(f"Step derivative bounds: {middle}, {edge} <= {step_cap}")
    print(f"Angular lower bounds: ideal {ideal_angular}, entrance {entrance_angular}")
    print(f"Axial coefficient: {coefficient} e_d <= {schedule_numerator}/M_d")
    print(f"M_d = {schedule}: cross term <= {cross_cap}; b_s squared <= {bs_squared}")
    print(f"Cone tests: first >= {first_lower}; second <= {second_upper}")
    if not (first_lower > 0 and second_upper < 2):
        print("These estimates fail to certify both strict comparisons.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
