# Cycle 41 · Machine-check the corrected stress-ratio arithmetic

We asked Lean to check the numbers behind the stress comparison in the reference model. Lean accepted twelve exact fraction checks and rejected the claim that the oversized test ratio passes the stress limit. This checks the arithmetic for the two corrections and leaves the fluid-profile derivation and the Navier–Stokes problem open.

## Checks and exact dependencies

The [Lean file](SwirlStressRatio.lean) checks the rationals from [Cycle 40](cycle-40.md) with Lean 4.8.0. Each declaration in the table has exactly the axiom list `[propext]`, Lean’s built-in propositional extensionality axiom. The file adds no axioms.

| Lean declaration | Exact comparison |
| --- | --- |
| `plateauDecayComparison` | The slope magnitude $`1/2`$ exceeds $`3/(4\cdot1000)`$. |
| `parameterCap` | Twice the upper bound on $`h`$ is $`1/10000`$. |
| `derivativeDensity` | The squared-swirl derivative coefficient is $`77760`$. |
| `derivativeIntegrals` | The combined length is $`3/5`$, giving $`23328`$ for each derivative integral and $`46656`$ for the pair. |
| `axialBudget` | The axial coefficient is at most $`7002487/3000000<5/2`$. |
| `cubicExponentialCoefficient` | The cubic comparison coefficient is $`1/10985`$. |
| `relativeSwirlBudget` | The bound on $`E/\lambda`$ is $`1/219700`$. |
| `ratioRounding` | The coefficient $`1250/499`$ is below $`3`$, giving the ratio cap $`3/219700`$. |
| `coneShearCeiling` | The shear ceiling is $`43/20>2`$. |
| `secondConeBudget` | The ceiling for the second cone expression is $`27/965361800000<1/10^{10}`$. |
| `secondConeMargin` | The second cone margin exceeds $`2-1/10^{10}`$. |
| `oversizedConeControl` | With synthetic ratio $`4`$, the expression is $`12/5>2`$. |

From the repository folder, run:

~~~sh
lean SwirlStressRatio.lean
~~~

To rerun the failing variant, replace only `2 < secondConeExpression 4` in `oversizedConeControl` by `secondConeExpression 4 < 2` in a disposable copy. Lean rejects this comparison with exit 1. The clean file also has a guard for the same false comparison.

The pressure and tail identities, integration bounds, the exponential comparison and the application to the reference profile are in the written and cited argument in Cycle 40. Lean checks only the exact arithmetic fed by those estimates. The rest of the reference schedule and the passage to a full solution remain open in these notes.
