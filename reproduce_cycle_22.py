"""Check the exact constants and a synthetic slope control for Cycle 22."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    cutoff = Q(1, 2**40)
    assert Q(1442, 4096) < 1
    assert Q(16 * 3, 256) == Q(3, 16)
    assert Q(3, 16) * 4 == Q(3, 4) and Q(3, 16) * 16 == 3
    assert Q(54, 20**4) < Q(1, 150) == Q(4, 5) / 120
    assert 1 + Q(1, 2) + Q(2, 3) < 3
    assert 2 * Q(3, 2) * Q(5, 2) * 2 == 15

    bump_factors = (
        Q(2 * 60 * 1384**2) * Q(25, 9),
        Q(4 * 60 * 1384 * 40) * Q(25, 9),
        Q(4 * 60 * 1384 * 1120) * Q(25, 9),
    )
    assert max(bump_factors) < 2**31
    assert 2**31 * cutoff**2 < 1 and 2**31 * cutoff**3 < Q(1, 100)

    value_constant = Q(3, 4) + Q(3, 2) * 3 + Q(9, 8) * 183 + 1
    value_log = Q(3, 2) * 60 + Q(9, 8) * 30
    derivative_constant = 3 + (Q(9, 2) * 183 + 15) / 2 + 1
    derivative_log = Q(9, 4) * 30
    assert value_constant <= 220 and value_log <= 125
    assert derivative_constant <= 500 and derivative_log <= 70
    value_cap = 222 * cutoff + Q(125, 2**19)
    assert value_cap < Q(1, 100)

    principal_left = Q(9, 10)**2 / 4 - (1 - Q(1, 1000)) / 4
    principal_right = Q(6, 5)**2 / 5 - Q(1, 4)
    assert principal_left < -Q(47, 1000) and principal_right == Q(38, 1000)
    assert Q(1, 100) < min(-principal_left, principal_right)
    floor = 2 * Q(9, 10) / 5 - Q(1, 100)
    assert floor == Q(7, 20)
    assert 500 / floor <= 1500 and 70 / floor == 200

    synthetic_slope = 2 * Q(9, 10) * Q(201, 1000) - Q(1, 100)
    assert synthetic_slope == Q(1759, 5000)
    proposed = Q(9, 25) if args.failing_control else floor
    print(f"Remainder value cap: {value_cap}; amplitude slope floor: {floor}")
    print("Amplitude derivative bound: 1500*lambda + 200*lambda*log(1/lambda)")
    print(f"Synthetic full slope: {synthetic_slope}; proposed floor: {proposed}")
    if synthetic_slope < proposed:
        print("The proposed slope floor fails on the synthetic case.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
