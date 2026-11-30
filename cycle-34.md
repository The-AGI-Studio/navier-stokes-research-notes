# Cycle 34 · Machine-check both pulse margins

We asked Lean to check the numbers that keep the two stress tests inside their limits in the September reference model. It accepted fourteen rational statements and rejected an attempted pass for each of the two failing cases from Cycle 33. The check covers arithmetic for one stage of the model, while the fluid equations and matching of the reference profile remain outside it.

## What Lean checked

[Cycle 33](cycle-33.md) uses the reference pulse and the two comparisons in (A.24) of OpenAI’s 8 September 2026 preprint. The Lean file checks the shear coefficient $`508`$, the two end-bump allowances, the upper slope product bound $`241/100`$, and the rational inputs that limit both error budgets to less than $`1/1000`$. It checks the coefficients used to complete the squares and the nominal maxima $`58081/80000`$ and $`58081/35000`$. Subtracting each maximum and its error allowance from $`2`$ leaves the exact rational budgets below. [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134) · [Preprint, reference pulse comparison](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

```math
101839/80000>63/50,qquad 2971/8750>8/25.
```

In the scalar case with a downward ratio shift of $`1/3`$, the first test still has room and the second left side is bounded below by $`163/80>2`$. With a downward shift of $`2`$, the first test’s margin is bounded above by $`-3/40`$. Lean checks these comparisons and contains both rejected pass conditions as controls.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseConeMargins.lean).

~~~sh
lean PulseConeMargins.lean
~~~

Lean prints exactly `[propext]` for each of the fourteen named statements. The file adds no axioms. The initial run reached Lean’s default recursion limit when reducing the powers of two. The published file sets a larger recursion allowance. To reproduce the separate failing runs, replace the proposition in `controlSecondFails` with `controlSecondFloor < 2` or the proposition in `controlFirstFails` with `0 < controlFirstCeiling`, keeping `by decide`. Each mutation was run separately and exited 1 with its comparison reported false.

The product rule for the shear, the analytic input bounds, the reduction to quadratic maxima and the matching needed to use the pulse in a full solution remain in the written analysis. Lean checks the resulting rational calculations.
