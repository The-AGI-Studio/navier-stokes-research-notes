# Rational checks for the three heat-profile corrections

We checked the numbers used to choose a radius for the three corrections in the September heat-profile model. Lean accepted nine rational statements, including the sufficient radius and the failure of the same comparison at half that radius. The check covers the arithmetic behind the model estimate and leaves the stress margins and the comparison with a full Navier–Stokes solution open.

The [written estimate](heat-profile-three-moment-matching.md) bounds the normalized three-moment matrix and the quadratic terms. It then applies a sufficient smallness test to the discrepancy caused by inserting the heat factor. The formal file accepts the rational comparisons used in these steps.

| Declaration | Statement checked |
| --- | --- |
| `supportComparisons`, `commonPowerFloor` | The gap product is $`36`$. The square-root caps for the upper endpoints are $`2,3,4`$, and $`10(7/8)^{20}<1`$. |
| `determinantComparison`, `inverseComparison` | The determinant floor is $`343/61440>0`$, the adjugate bound is $`13/2`$, and the resulting inverse bound is $`798720/343<2400`$. |
| `quadraticComparison` | The two nonzero quadratic row bounds are $`3/2`$ and $`3`$. |
| `discrepancyComparison` | The rational upper bound $`3/2`$ for $`\sqrt2`$ gives the numerator $`9`$ in the discrepancy bound. At the tested radius the latter is $`1/138240000`$. |
| `sufficientRadius`, `halfRadiusFails` | The smallness multiplier is $`138240000`$. The product with the discrepancy cap is $`1`$ at radius $`1244160000`$ and $`2`$ at half that radius. |
| `localPositivity` | The coefficient cap is $`1/28800`$, and its doubled value $`1/14400`$ is below the unmodified profile floor $`7/64`$ on the supports. |

In Lean 4.8.0, every named declaration reports exactly `[propext]`. The file adds no axioms. The estimates for integrals of the smooth bumps, the divided-difference argument, the heat discrepancy estimate, and the existence of smooth coefficients from the local matching lemma remain in the written argument and its cited source. The radius is sufficient for those matching equations conditional on the model inputs. It does not certify all the requirements of the schedule.

## Reproduce the check

Run the [Lean source file](../formal-proofs/HeatProfileThreeMoments.lean) from the repository root with Lean 4.8.0.

~~~sh
lean formal-proofs/HeatProfileThreeMoments.lean
~~~

The file prints the axiom lists and guards against accepting `matchingBudget (testedRadius / 2) ≤ 1`. For a direct negative test, copy the file and replace the conclusion of `halfRadiusFails` by that inequality. Keep the tactic `by decide`. The copy exits with status 1 because the half-radius upper certificate is two. This failure concerns the sufficient bound and leaves the actual solvability at that radius undecided.
