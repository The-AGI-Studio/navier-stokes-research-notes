# Cycle 39 · Machine-check the angular stress floor arithmetic

We asked Lean to check the numbers behind the positive angular stress floor in the reference model. Lean accepted thirteen exact fraction checks and rejected the prediction that an oversized test correction leaves the factor positive. This checks the arithmetic for the model and leaves the fluid-profile estimates and the Navier–Stokes problem open.

## What Lean checked

The [Lean file](SwirlAngularFloor.lean) encodes the constants and the synthetic control from [Cycle 38](cycle-38.md). It uses the rational type from Lean 4.8.0 with no added axioms. The exact axiom list printed by Lean is the same for every theorem in the table.

| Lean theorem | Exact arithmetic | Axioms |
| --- | --- | --- |
| transportFactor | The geometric comparison is $`20/17<2`$. | propext |
| baselineRatioCap | The limiting ratio at the scale cap is $`20/19<2`$. | propext |
| transportedCap | The discrepancy coefficient is $`108`$ and its upper bound after scale decay is below $`1`$. | propext |
| baselineBudget | The baseline error coefficient is $`162`$ and $`2+1/2<3`$. | propext |
| bumpBudgets | The pointwise and integrated edit coefficients are $`19440`$ and $`648`$. | propext |
| divisorSafety | The relative edit budget is below $`1/2`$. | propext |
| perturbationBudget | The edit adds an error coefficient of $`118584`$. | propext |
| totalBudget | The combined error coefficient is $`118746`$. | propext |
| roundingBudget | The rounded normalized error is $`59373/640000000<1/1000`$. | propext |
| positiveFloor | Subtracting the allowance leaves the positive floor coefficient $`499/500`$. | propext |
| controlDivisor | The oversized test denominator is $`11/10>0`$. | propext |
| cleanControl | The clean synthetic angular factor is $`1978381/30400000>0`$. | propext |
| oversizedControl | The oversized synthetic angular factor is $`-1061619/33440000<0`$. | propext |

From the repository folder, run the file with Lean 4.8.0:

~~~sh
lean SwirlAngularFloor.lean
~~~

For the separate failing variant, reverse only the strict sign comparison in the final theorem to assert `0 < controlSource oversizedEdit`. Lean rejects it as false with exit code 1. The original file also contains a guard against that assertion succeeding.

The identities for integrated stress, the control of the angular derivative, and the representation of the local edit as an integral remain the written and cited analysis in Cycle 38. Lean evaluates the fractions used there. It leaves the other stress comparison and the connection between the reference profiles and any full solution outside this check.
