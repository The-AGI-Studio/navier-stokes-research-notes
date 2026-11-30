# Cycle 19 · Machine-check the pulse error arithmetic

We asked Lean to check the numbers used to bound the pulse approximation in the September model. It accepted eleven rational statements and rejected the smaller bound on a test quadratic. The check covers arithmetic for this part of the model, while the calculus, the fitted pulse and the Navier–Stokes question remain outside it.

## What Lean checked

[Cycle 18](cycle-18.md) uses the exponential expansion and the pulse comparisons in (A.28)–(A.30) of OpenAI’s 8 September 2026 preprint. At $`\beta=\lambda=1/4`$, Lean checked that the kernel moment formulas give 4, 16 and 128, and that the quadratic remainder is 4. The acceptance statement uses multiplier 64. The failing control replaces only that multiplier by 63, whose bound $`63/16`$ falls short by $`1/16`$. Lean rejected the replacement with exit status 1. [Preprint, (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135) · [Preprint, (A.29)–(A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

The file also checks the rational comparisons leading to the second-derivative bounds of 1,400 for the step and 16,336 for the main pulse shape, the corresponding main-term coefficient $`6273024/5`$, and the nominal gaps $`1119/80000`$ and $`719/35000`$. These gaps measure the difference between each nominal quadratic maximum and its target. The file leaves the gap for the pulse with fitted corrections undetermined.

## Rerun the check

With Lean 4.8.0 on your path, run the [standalone file](PulseRemainder.lean) from the repository root.

~~~sh
lean PulseRemainder.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the eleven named statements. The file also checks that the false comparison using 63 cannot be accepted by the arithmetic tactic.

The variation-of-constants formula, kernel integrals, derivative estimates and fitted-coefficient assumptions are cited or worked out in Cycle 18. Lean takes the resulting formulas as inputs and checks their rational arithmetic. The numerical sizes of the fitted end corrections and their parameter derivatives remain open in these notes.
