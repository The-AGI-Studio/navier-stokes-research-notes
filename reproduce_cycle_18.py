"""Reproduce the exact constants and the kernel control in Cycle 18."""

import argparse
from fractions import Fraction as Q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--failing-control", action="store_true")
    args = parser.parse_args()
    kernel_cap = 63 if args.failing_control else 64

    decay = Q(1, 4)
    beta = Q(1, 2) - decay
    moments = (1 / beta, 1 / beta**2, 2 / beta**3)
    exact_error = decay**2 * moments[2] / 2
    proposed_error = kernel_cap * decay**2
    assert moments == (4, 16, 128) and exact_error == 4

    middle = Q(70**2 + 6 * (81 + 16), 4)
    edge = (Q(81, 16) + Q(17, 24)) / Q(9, 128)
    step_cap = 1400
    assert middle == Q(2741, 2) < step_cap
    assert edge == Q(2216, 27) < step_cap
    shape = 50 * 18 + 2 * 18 + 11 * step_cap
    amplitude_shape = Q(6, 5) * shape
    amplitude_error = 64 * amplitude_shape
    assert shape == 16_336
    assert amplitude_shape == Q(98016, 5)
    assert amplitude_error == Q(6273024, 5)
    assert 3 * 64 == 192 and 64 * Q(5, 7) == Q(320, 7)

    first_maximum = Q(241, 100)**2 / 8
    second_maximum = Q(241, 50)**2 / 14
    first_gap = Q(37, 50) - first_maximum
    second_gap = Q(42, 25) - second_maximum
    assert first_maximum == Q(58081, 80000) and first_gap == Q(1119, 80000)
    assert second_maximum == Q(58081, 35000) and second_gap == Q(719, 35000)

    print(f"Kernel at beta = {beta}: moments {', '.join(map(str, moments))}")
    print(f"Step second derivative: {middle}, {edge} <= {step_cap}")
    print(f"Pulse shape second derivative <= {shape}; main term coefficient <= {amplitude_error}")
    print(f"Nominal cone gaps: {first_gap}, {second_gap}")
    print(f"Kernel control: exact error {exact_error}; multiplier {kernel_cap} allows {proposed_error}")
    if exact_error > proposed_error:
        print("The proposed multiplier fails on the quadratic.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
