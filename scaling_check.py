"""Check local similarity scaling on an affine field using exact rationals."""

from fractions import Fraction


def integrate_affine_field(scale: Fraction) -> tuple[Fraction, Fraction]:
    """Integrate squared velocity and squared gradient on the rescaled cube."""
    half_width = 1 / scale
    side = 2 * half_width
    # The rescaled velocity is scale**2 * (x_1, -x_2, 0).
    coordinate_second_moment = 2 * half_width**3 / 3
    squared_velocity = 2 * scale**4 * coordinate_second_moment * side**2
    squared_gradient = 2 * scale**4 * side**3
    return squared_velocity, squared_gradient


def main() -> None:
    unit_energy, unit_gradient = integrate_affine_field(Fraction(1))
    if (unit_energy, unit_gradient) != (Fraction(16, 3), Fraction(16)):
        raise SystemExit("Unit cube integral disagrees with the analytic control")

    for scale in (Fraction(1), Fraction(7, 3)):
        energy, gradient = integrate_affine_field(scale)
        for ratio in (Fraction(3, 2), Fraction(2), Fraction(5, 2)):
            next_energy, next_gradient = integrate_affine_field(scale * ratio)
            energy_ratio = next_energy / energy
            gradient_ratio = next_gradient / gradient
            if energy_ratio != 1 / ratio or gradient_ratio != ratio:
                raise SystemExit(f"Scaling mismatch at scale {scale}, ratio {ratio}")
            wrong_gradient_ratio = ratio**2
            if gradient_ratio == wrong_gradient_ratio:
                raise SystemExit(f"Incorrect rate passed at scale {scale}, ratio {ratio}")
            print(
                f"scale={scale}, ratio={ratio}: energy={energy_ratio}, "
                f"gradient squared={gradient_ratio}; rejected {wrong_gradient_ratio}"
            )


if __name__ == "__main__":
    main()
