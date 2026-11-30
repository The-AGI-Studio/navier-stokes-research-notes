"""Check the axial remainder constants and the scalar moment control."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    cutoff = Q(1, 2**40)
    post_length_factor = 183 + 30 * 40
    post_value = Q(9, 8) * post_length_factor * cutoff
    post_eta = (Q(9, 4) * post_length_factor + Q(15, 2)) * cutoff
    assert post_length_factor == 1383
    assert post_value < 1 and post_eta < 1

    pulse_value, pulse_eta = Q(14**2, 2), Q(2 * 14, 2)
    moment_value, moment_eta = pulse_value + 1, pulse_eta + 1
    moment_raw_eta = moment_eta + 2 * moment_value
    assert (pulse_value, pulse_eta) == (98, 14)
    assert (moment_value, moment_eta, moment_raw_eta) == (99, 15, 213)
    moment_term = moment_raw_eta + moment_value * Q(1, 20)
    assert moment_term == Q(4359, 20) < 218

    profile_term = 76 * 14
    pressure_term = 2 * (Q(1, 2) + Q(1, 80)) + 1
    assert profile_term == 1064 and pressure_term == Q(81, 40) < 3
    combined = 218 + Q(profile_term + 3, 20)
    assert combined == Q(5427, 20) < 272
    scaled = Q(272, 240)
    assert scaled == Q(17, 15) and 2 * scaled == Q(34, 15)

    slab_upper = (14**2 - Q(1, 2)) / 2
    exponential_floor = 1 + 6 + Q(6**2, 2)
    slab_lower = slab_upper * (1 - 1 / exponential_floor)
    assert slab_upper == Q(391, 4) and exponential_floor == 25
    assert slab_lower == Q(2346, 25)
    proposed = 90 if args.failing_control else moment_value

    print(f"Profile coefficient: {profile_term}; moment coefficient: {moment_term} < 218")
    print(f"Pressure coefficient: {pressure_term} < 3; combined coefficient: {combined} < 272")
    print(f"Scaled axial remainder coefficient: {scaled}; stress-ratio coefficient: {2 * scaled}")
    print(f"Scalar slab lower bound: {slab_lower}; proposed cap: {proposed}")
    if slab_lower > proposed:
        print("The proposed moment cap fails on the scalar slab control.")
        return 1
    assert slab_upper <= proposed
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
