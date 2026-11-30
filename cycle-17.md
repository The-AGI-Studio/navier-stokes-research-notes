# Cycle 17 · Machine-check the intermediate decay arithmetic

We asked Lean to check the arithmetic used to choose the intermediate decay rate in the September model. It accepted sixteen statements and rejected a larger parameter whose estimated bound was too high. This verifies the arithmetic of the model estimate, while the underlying calculus, the later stages and the Navier–Stokes question remain outside it.

## Exact arithmetic

[Cycle 16](cycle-16.md) uses the constant-slope interval from (A.9) and the source bounds in (A.27) of OpenAI’s 8 September 2026 preprint. Lean checked the rounded rational bounds used in the calculation, the integer prefactor $`43920000<2^{26}`$ and the linear exponent identities for every natural number $`B`$. With $`\lambda=2^{-(24B+112)}`$, the two numerical envelopes in Cycle 16 are exactly $`1/4`$ and $`1/8`$. These are bounds from the calculation, so the file makes no assertion that a profile attains either value. [Preprint, (A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

The failing control changes the offset in $`m=6B+28`$ from 28 to 25. Lean checked that the resulting envelopes are 2 and 8. The file requires the false comparison of the first envelope with 1 to fail. In a separate run, replacing 28 with 25 in the named acceptance statement alone caused Lean to reject it with exit status 1.

## Rerun the check

Run the [standalone file](IntermediateDecay.lean) from the repository root with Lean 4.8.0 on your path.

~~~sh
lean IntermediateDecay.lean
~~~

The file adds no axioms and prints the dependencies of every named statement. Lean reported the following exact lists.

| Statements | Axiom dependencies |
| --- | --- |
| 8 rational or mixed arithmetic statements | `[propext]` |
| 4 closed natural-number statements | empty |
| 4 linear identities or inequalities in the symbolic exponent | `[propext, Classical.choice, Quot.sound]` |

The real-variable source estimates, pressure integral, derivative bounds and exponential comparisons in Cycle 16 are written mathematical reasoning from the model and cited equations. Lean checks the finite arithmetic and the symbolic exponent bookkeeping, without expanding the enormous specified value of $`B`$.
