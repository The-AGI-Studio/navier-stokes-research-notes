# Cycle 21 · Machine-check the end-correction arithmetic

We asked Lean to check the numbers behind the fitted end corrections in the September model. It accepted eleven rational statements and rejected the smaller inverse bound on a test matrix. This verifies arithmetic for part of the model, while the actual weighted integrals, the fitted amplitude and the Navier–Stokes question remain outside it.

## The exact calculations

[Cycle 20](cycle-20.md) uses the two fitted corrections from (A.15) of OpenAI’s 8 September 2026 preprint. Lean checked the rational row factors $`120/37`$ and $`40/37`$, both below 4, and the arithmetic leading to the end-coefficient factors 40, 1,120 and 1,384. It also checked that $`64\cdot1384=88576`$, the multiplier on the bump curvature bound in Cycle 20. [Preprint, (A.14)–(A.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

The synthetic control has decay parameter $`1/20`$, determinant magnitude $`1369/16000`$ and maximum inverse row sum $`2280/37`$. The accepted comparison with $`4/\lambda=80`$ holds. The smaller proposed $`3/\lambda=60`$ falls short by $`60/37`$. Replacing only 4 by 3 in the named acceptance statement caused Lean to reject the file with exit status 1. The synthetic matrix tests the separate rational bounds used in the calculation.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseEndCorrections.lean).

~~~sh
lean PulseEndCorrections.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the eleven named statements. It also checks that the false comparison using multiplier 3 cannot be accepted by the arithmetic tactic.

Lean takes the formulas for the matrix, its inverse rows and the rational factors as inputs. The incoming moment integrals, the exponential estimates and the passage to the actual fitted corrections are the cited or written analysis in Cycle 20. A numerical estimate for the composed amplitude derivative still needs the remainder and full amplitude derivative from the root equation.
