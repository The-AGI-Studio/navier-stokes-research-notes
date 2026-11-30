"""Check the combined stress-ratio arithmetic and the coefficient control."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()

    loose_cutoff = Q(1, 2**40)
    beta_inverse = Q(5, 2)
    assert 60 * (Q(1, 2) - Q(1, 20)) == 27
    assert Q(4) * 4 / 16 == 1 and 2 * (Q(3, 2) + Q(1, 2)) == 4
    assert beta_inverse * 14 == 35
    assert Q(50, 9) == 2 * Q(5, 3)**2
    assert 1400 * Q(10, 3)**2 < 16000
    slope_bound = Q(6, 5) * 199 + 1384 * 16000 * Q(50, 9) * loose_cutoff
    assert slope_bound < 240

    numerator = 14 + Q(3, 2) * (14 * beta_inverse + Q(240, 20) * beta_inverse**2)
    reciprocal = Q(1, 6) / (Q(1, 2) * Q(3, 4))
    assert numerator == 179 < 180 and 180 * reciprocal == 80
    assert 11 * beta_inverse + 199 * beta_inverse**2 * loose_cutoff < 28
    assert Q(5, 7) * 28 == 20
    end_eta_factor = 41 * (60 * beta_inverse + 16000 * beta_inverse**2)
    end_ratio_factor = Q(5, 7) * end_eta_factor * Q(50, 9)
    assert end_eta_factor == 4106150
    assert end_ratio_factor == Q(1026537500, 63) < 2**24

    assert 2**24 * Q(1, 2**20) == 16
    assert 2**45 * loose_cutoff == 32 and 80 + Q(34, 15) < 83
    assert 2**22 + 35 + 16 + 32 + 4 + 83 < 2**23
    uniform_error = 20 * (1500 + 200 * 80) * Q(1, 2**40) + Q(1, 2**57)
    assert uniform_error == Q(45875200001, 144115188075855872) < Q(1, 2**21)
    leading_cap = Q(2003, 1000)
    coefficient_envelope = Q(1000, 999) * Q(1, 2) / Q(4999, 10000)**2
    assert coefficient_envelope < leading_cap
    assert 2 * 14 + leading_cap * 240 + Q(1, 2**21) < 509

    decay = Q(1, 10000)
    height = decay / 1000
    beta = Q(1, 2) - decay
    test_coefficient = decay * (Q(1, 2) - height) * (1 - decay) / (beta**2 * (decay - height))
    assert test_coefficient == Q(5554998889, 2773890111)
    proposed = Q(2) if args.failing_control else leading_cap
    print(f"Uniform error envelope: {uniform_error} < 2^-21; absolute ratio cap: 509")
    print(f"Coefficient envelope: {coefficient_envelope} < {leading_cap}")
    print(f"Test coefficient: {test_coefficient}; proposed cap: {proposed}")
    if test_coefficient > proposed:
        print("The proposed coefficient cap fails on the scalar control.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
