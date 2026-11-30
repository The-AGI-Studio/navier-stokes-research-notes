"""Check Cycle 20's rational constants and synthetic inverse control."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()
    inverse_multiplier = 3 if args.failing_control else 4
    decay = Q(1, 20)
    slope_floor = Q(1, 2) - 2 * decay
    exponent_radius = Q(1, 2) * Q(3, 20)
    bump_floor = 1 - exponent_radius
    assert slope_floor == Q(2, 5) and bump_floor == Q(37, 40)
    assert 1 / bump_floor == Q(40, 37)
    first_inverse_factor = 6 / (2 * bump_floor)
    second_inverse_factor = 2 / (2 * bump_floor)
    assert first_inverse_factor == Q(120, 37) < 4
    assert second_inverse_factor == Q(40, 37) < 4
    assert 11 / slope_floor == Q(55, 2) < 28
    assert slope_floor * (2 - 3 * decay) == Q(37, 50) > Q(7, 10)
    assert Q(7, 10) - Q(1, 10) == Q(3, 5)
    assert 4 * 4 / Q(16) == 1
    offset = 4 * 10
    amplitude_factor = offset * 28
    bracket_bound = offset + amplitude_factor * Q(6, 5)
    assert offset == 40 and amplitude_factor == 1120 and bracket_bound == 1384
    assert 64 * bracket_bound == 88576

    a, b = Q(29, 10), Q(14, 5)
    assert 1 <= b < a < 3 and a - b == 2 * decay
    determinant_size = bump_floor**2 * (a - b)
    row_sum = (a + b) / (bump_floor * (a - b))
    assert determinant_size == Q(1369, 16000)
    assert row_sum == Q(2280, 37) > 2 / (bump_floor * (a - b))
    proposed = inverse_multiplier / decay
    print(f"Inverse row factors: {first_inverse_factor}, {second_inverse_factor}")
    print(f"End coefficient factors: {offset}, {amplitude_factor}; bracket bound {bracket_bound}")
    print(f"Synthetic maximum inverse row sum: {row_sum}; proposed cap {proposed}")
    if row_sum > proposed:
        print("The proposed multiplier fails on the synthetic matrix.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
