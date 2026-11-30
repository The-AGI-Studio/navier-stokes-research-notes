"""Check the rational constants and dyadic margins in Cycle 16."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()
    offset = 25 if args.failing_control else 28

    # The positive mixing terms retain these coefficients for all P >= 1.
    assert Q(4, 2**11) < Q(1, 2)
    assert Q(1, 120) - Q(1, 240) == Q(1, 240)
    assert Q(1, 1000) < Q(1, 240)
    assert Q(1, 240) / 4 <= Q(1, 480)
    assert Q(49, 100) >= Q(1, 240)

    angular_source = 3 * Q(3, 5) + Q(7, 100) + 9
    angular_derivative = Q(3, 5) * 16 + Q(16, 100) + 16 + 18
    assert angular_source <= 11 and angular_derivative <= 45
    assert (11 + 45) / Q(3, 4) <= 100
    assert (Q(1, 4) + 1 + 2) / Q(3, 4) <= 5
    assert 4 * (1 + Q(4, 100)) <= 5
    assert 100 + 5 <= 110 and Q(5, 4) <= 110

    assert 28 + 70 + 70 + Q(25, 4) <= 175
    assert 16 + 40 + 40 + 5 <= 110
    assert 19 + 92 + 34 <= 150
    assert 175 + Q(150, 100) <= 177
    assert 177 * 8 + Q(150, 256) <= 1500 and 110 <= 1500
    assert 3 * (250 + 17) <= 1000 and 17 <= 1000
    assert 3 * (1500 + 110) <= 5000 and 110 <= 5000
    assert 5000 + 2 * 1000 <= 10000

    ramp_prefactor = 1000 * 240
    plateau_prefactor = 1000 * 480 // 2
    assert ramp_prefactor == plateau_prefactor == 240_000
    assert 240 < 2**8
    assert 4 * 6 >= 2 and 4 * offset >= 8
    assert 4 * 4 == 2**4 and 30 < 2**12
    duration_factor = 60 + 1
    prefactor = 3 * duration_factor * plateau_prefactor
    exp_ceiling = 26
    assert prefactor == 43_920_000 < 2**exp_ceiling
    # (26 + 6*B) - m, where m = 6*B + offset.
    envelope = Q(2)**(exp_ceiling - offset)
    second_comparison = 2 * envelope**2
    print("Angular lower coefficient: 1/(480 P)")
    print("Axial coefficients: 1000 P^2 for the value, 10000 P^2 with the derivative bound")
    print(f"Weighted ratio prefactor: {prefactor} < 2^{exp_ceiling}")
    print(f"Decay parameter: 2^-(24 B + {4 * offset}), B = 3^5760000 + 10")
    print(f"Weighted ratio envelope: {envelope}; second comparison envelope: {second_comparison}")
    if envelope >= 1:
        print("This envelope fails to certify a weighted ratio below 1.")
        return 1
    assert envelope == Q(1, 4) and second_comparison == Q(1, 8)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
