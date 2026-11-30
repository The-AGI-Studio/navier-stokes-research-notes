"""Check the rational bounds for the reference return ramp and terminal interval."""

import argparse
from fractions import Fraction as F


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-endpoint", action="store_true")
    args = parser.parse_args()

    scale_cap = F(1, 20)
    h_to_scale_cap = F(1, 1000)
    h_cap = scale_cap * h_to_scale_cap
    ramp_floor = (1 - h_to_scale_cap) / (3 * h_to_scale_cap)
    assert h_cap == F(1, 20000) and ramp_floor == 333

    taper = F(1, 100)
    derivative_cap = 18 * taper
    handoff_cap = 2 * 3**3 * taper
    angular_floor = taper / 2
    assert derivative_cap == F(9, 50) < F(1, 4)
    assert 0 < angular_floor == F(1, 200) <= handoff_cap == F(27, 50) < ramp_floor

    axial_cap = F(4, 3)
    assert 1 + 2 * h_cap < axial_cap
    ratio_factor = axial_cap / (angular_floor * 219700)
    ratio_cap = ratio_factor * scale_cap * h_cap**5
    assert ratio_cap == F(1, 329550000 * 20000**4) < F(1, 10**25)

    cone_cap = 2 * ratio_cap**2
    assert cone_cap < F(2, 10**50) < 2

    print(f"Return ramp floor per h: {ramp_floor}.")
    print(f"Taper derivative cap per h: {derivative_cap}.")
    print(f"Terminal handoff cap per h: {handoff_cap}.")
    print(f"Terminal angular floor per h through y=2: {angular_floor}.")
    print(f"Reference axial-to-angular ratio cap: {ratio_cap}.")
    print("Second cone expression is less than 2/10^50.")

    if args.include_endpoint:
        at_endpoint = F(0)
        if at_endpoint < angular_floor:
            print("The endpoint has Q_s/h = 0 and fails the positive floor.")
            raise SystemExit(1)


if __name__ == "__main__":
    main()
