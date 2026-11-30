# Cycle 37 · Machine-check the swirl correction budgets

We asked Lean to check the numbers behind the swirl correction in the September reference model. It accepted fifteen rational statements and rejected a proposed inverse cap that is smaller than the test input requires. The check covers the arithmetic used in one correction of the model, while the flow estimates and the comparison with a full fluid solution remain outside it.

## The exact comparisons

[Cycle 36](cycle-36.md) uses (A.11) and Lemma A.2 of OpenAI’s 8 September 2026 preprint to turn the two moment conditions and decay requirement into numerical checks. The Lean file checks the inverse row allowances $`195/76`$ and $`25/19`$, both below $`3`$. It checks the pressure allowances $`75`$ and $`150`$, the damping bound $`17/20`$ and the derivative allowance $`4/17`$. The incoming discrepancy multiplier $`54`$ gives the fitted coefficient multiplier $`324`$. [Preprint, Lemma A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127) · [Preprint, angular moment edit](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

Lean checks the fit, height and relative slope budgets $`729/4000`$, $`243/1000`$ and $`81/250`$, each below $`1`$. These are rational upper envelopes obtained in Cycle 36 by dropping powers of the decay parameter. For the separate inverse test, the first component needs magnitude above a lower allowance of $`4/5`$. The proposed cap $`3/4`$ is smaller than that allowance.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](SwirlMomentCorrection.lean).

~~~sh
lean SwirlMomentCorrection.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the fifteen named statements. The clean file checks that Lean’s arithmetic tactic rejects the smaller cap. To reproduce the separate failing run, change only the right-hand side of `acceptedInverseCap` from `3` to `3 / 4` and run the same command. That version exited 1 and identified the comparison as false.

The moment equations, exponential weight estimates, differential comparison for the incoming discrepancy and the use of the finite-dimensional existence lemma remain in the cited or written analysis. This file does arithmetic on the resulting constants. The stress margin through the corrected supports still needs a comparison for the model’s swirl quantity.
