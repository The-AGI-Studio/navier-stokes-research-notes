"""Check Cycle 24's rational constants and the midpoint curvature control."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    center_bound = Q(70**3 + 3 * 70 * 582 + 6600, 4)
    endpoint_factor = Q(9, 4)**3 + 3 * Q(9, 4) * Q(51, 8) / 9 + Q(25, 81)
    endpoint_bound = Q(17, 3) * 120 * Q(4, 3)**5
    assert 24 * (243 + 32) == 6600
    assert Q(24) * (1 + Q(1, 32)) <= 25
    assert endpoint_factor < 17
    assert endpoint_bound == Q(696320, 243) < 3000
    assert center_bound == 117955 < 118000

    width = Q(3, 10)
    curvature = 4_400_000
    midpoint_step = (Q(1, 4) * (1 - 6 * Q(1, 4)) * 32**3
                     + Q(1, 4) * 1536)
    midpoint_bump = abs(midpoint_step) / width**3
    assert 118000 / width**3 == Q(118000000, 27) < curvature
    assert midpoint_step == -3712 and midpoint_bump == Q(3712000, 27)

    cutoff = Q(1, 2**40)
    rate = (1500 + 200 * 40) * cutoff
    assert rate == 9500 * cutoff < Q(1, 100)
    assert 40 * (1 + 28 * rate) < 41
    end_shape, end_eta_shape = 1384 * curvature, 41 * curvature
    assert (end_shape, end_eta_shape) == (6089600000, 180400000)
    end_error, end_eta_error = 64 * end_shape, 64 * end_eta_shape
    assert (end_error, end_eta_error) == (389734400000, 11545600000)

    exponential_factor = 6 * Q(5, 3)**3
    assert exponential_factor == Q(250, 9)
    end_ratio = (192 * end_shape + Q(320, 7) * end_eta_shape) * exponential_factor
    main_ratio = 192 * Q(98016, 5) + Q(320, 7) * Q(16336, 100)
    assert end_ratio == Q(2060537600000000, 63) < 2**45
    assert main_ratio == Q(26398976, 7) < 2**22
    assert 2**45 * cutoff**2 == Q(1, 2**35) < Q(1, 30_000_000_000)
    assert 2**22 * cutoff + Q(1, 2**35) < Q(1, 2**17)

    proposed = 135_000 if args.failing_control else curvature
    print(f"Step derivative bounds: {center_bound} and {endpoint_bound}")
    print(f"End-correction Taylor error factors: {end_error}, {end_eta_error}")
    print(f"Midpoint curvature: {midpoint_bump}; proposed cap: {proposed}")
    if midpoint_bump > proposed:
        print("The proposed curvature cap fails at the bump midpoint.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
