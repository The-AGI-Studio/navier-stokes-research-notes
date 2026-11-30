"""Check the finite pressure-envelope and conditional scale arithmetic for Cycle 12."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true",
                        help="replace only the proposed pressure multiplier by 24/7")
    args = parser.parse_args()

    inner = Q(5, 2)
    first_transition = Q(5, 8)
    tail = Q(5, 14)
    envelope = inner + first_transition + tail
    multiplier = Q(24, 7) if args.failing_control else Q(7, 2)

    # Example retention factors for the five finite pieces of the tail.
    # The last piece runs to infinity. The analytic argument telescopes for any lengths.
    retentions = (Q(1, 2), Q(2, 3), Q(3, 4), Q(4, 5), Q(5, 6), Q(0))
    remaining = tail
    pieces = []
    for retention in retentions:
        outgoing = remaining * retention
        pieces.append(remaining - outgoing)
        remaining = outgoing
    assert sum(pieces) == tail and remaining == 0
    assert envelope == Q(195, 56)
    lower_from_order = Q(5, 2) * 2**22
    assert lower_from_order == 10_485_760 > 1000
    print(f"Pressure contributions / P_*^2: {inner}, {first_transition}, {tail}.")
    print(f"Combined envelope: {envelope}. Proposed multiplier: {multiplier}.")
    if envelope > multiplier:
        print(f"FAIL: the derived envelope exceeds the proposed multiplier by {envelope - multiplier}.")
        return 1

    # A cap on P_* is assumed here. This calculation does not find an admissible schedule.
    pressure_cap_on_amplitude = 10**30
    pressure_cap = multiplier * pressure_cap_on_amplitude**2
    assert pressure_cap.denominator == 1
    inverse = 3**114
    term_factor = 364_213_226_700_800_000_000_000
    ball_bound = 1 + max(inverse, 40 * (1002 + 224 * pressure_cap.numerator))
    remainder = 10 * term_factor * ball_bound**2
    scale = 2 * inverse * remainder
    endpoint = Q(inverse * remainder, 32 * scale)
    assert endpoint == Q(1, 64) < Q(1, 60)
    print(f"Illustrative P_* cap: 10^30; pressure cap: {pressure_cap}.")
    print(f"Illustrative scale: {scale} ({len(str(scale))} digits).")
    print(f"Certified arithmetic implication: endpoint allowance {endpoint} < 1/60.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
