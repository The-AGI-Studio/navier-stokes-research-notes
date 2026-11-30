"""Check the rational swirl error envelopes and the scalar response control."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()
    cutoff = Q(1, 2**40)
    comparison_scale = Q(1, 20)
    damping_floor = 1 - comparison_scale
    average_integral_cap = Q(5, 2)
    pulse_bound = Q(66, 5) + 138400 * cutoff
    pulse_eta_bound = Q(11, 100) + 4100 * cutoff
    assert pulse_bound < 14 and pulse_eta_bound < 1
    assert Q(1, 2) - comparison_scale >= Q(2, 5)
    assert 1 + 14 * average_integral_cap == 36
    assert 1 + average_integral_cap <= 4
    assert 2 * 36 + 4 == 76

    source_factor = 76 * comparison_scale + 14 * (1 + comparison_scale / 2)
    assert source_factor == Q(363, 20) < 19
    assert 19 / damping_floor == 20
    assert 60 * damping_floor == 57 and 110 * 61 == 6710
    assert Q(6710, 20**4) < Q(1, 12)
    assert Q(20, 240) == Q(1, 12)
    total = Q(1, 12) + Q(1, 12)
    assert total == Q(1, 6) < Q(1, 4)
    assert Q(3, 4) - total > Q(1, 2)

    control_source = Q(19, 240)
    control_steady = control_source / damping_floor
    control_time = 4
    control_exponent = damping_floor * control_time
    control_lower = control_steady * control_exponent / (1 + control_exponent)
    assert control_steady == Q(1, 12)
    assert control_lower == Q(19, 288)
    proposed = Q(1, 16) if args.failing_control else total
    print(f"Source coefficient: {source_factor} < 19; propagated coefficient at most 20")
    print(f"Normalized pulse error cap: {total}; quarter-margin coefficient: 1/4")
    print(f"Scalar response lower bound: {control_lower}; proposed cap: {proposed}")
    if control_lower > proposed:
        print("The proposed swirl cap fails on the scalar response control.")
        return 1
    assert control_steady <= proposed
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
