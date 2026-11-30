# Rational checks for the heat-correction stress tests

We checked the numbers used to test the slope and stresses after correcting the September reference model. Lean accepted nine rational statements, including both margin comparisons in the larger-radius example, and rejected the slope comparison at the radius that suffices for matching alone. The check covers arithmetic under specified model inputs and leaves the construction of a full Navier–Stokes solution open.

The [written calculation](heat-correction-derivatives-and-stress.md) bounds the derivative of the corrections and transfers profile and moment errors into the two stress tests. The formal file checks the following numerical steps over the rationals.

| Declaration | What is checked |
| --- | --- |
| `inverseAndQuadratic`, `coefficientDerivativeBound` | The inverse perturbation budget is $`1/2`$ and the quadratic error contributes $`9/2`$ to the numerator. The derivative bound is $`151200/R`$, or $`7/57600`$ at the matching radius. |
| `bumpAndSlopeConstants` | The logarithmic bump derivative cap is $`2880`$. The patch slope error has numerator $`1245024000`$, and the heat switch can spend at most $`h/4`$. |
| `normalizedMomentBounds`, `stressNumerators` | The four moment numerators are $`777609`$, $`2721618`$, $`259204`$, and $`1490408`$. The angular and axial stress numerator bounds use $`2138418`$ and $`4017632`$. |
| `exampleDenominators`, `exampleErrors` | At $`R=10^{12}`$ the example keeps its denominator tests inside their budgets and bounds each shear or ratio change below $`1/400`$. |
| `exampleMarginLosses` | The first and second losses are below $`1/100`$ and $`1/32`$, respectively. |
| `smallerRadiusFails` | At the matching radius $`1244160000`$ the slope error exceeds $`1/80`$ and the relative angular error exceeds $`1/4`$ for the stated example inputs. |

Lean 4.8.0 reports exactly `[propext]` for each named statement and the file adds no axioms. The implicit differentiation, heat integral estimate, stress identities, and reference floor and margin assumptions stay in the written calculation. The larger-radius input is an example of how to use the inequalities, and establishing those reference constants on one joint schedule remains open.

## Reproduce the check

Run the [Lean source file](../formal-proofs/HeatCorrectionStress.lean) from the repository root with Lean 4.8.0.

~~~sh
lean formal-proofs/HeatCorrectionStress.lean
~~~

The file prints the axiom lists and guards against accepting `slopeError matchingRadius ≤ (1 / 80 : Lean.Rat)`. To run a direct negative test, copy the file and replace the first conjunct of `smallerRadiusFails` by that inequality, keeping `by decide`. The copy exits with status 1. This checks the bound at that radius, while the true slope change could be smaller.
