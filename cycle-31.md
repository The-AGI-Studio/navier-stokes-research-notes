# Cycle 31 · Machine-check the stress-ratio arithmetic

We asked Lean to check the numbers used to bound the stress ratio in the September reference model. It accepted fourteen rational statements and rejected a proposed coefficient cap of 2. This checks arithmetic for the model, while the argument about the full fluid equations remains outside the machine check.

## The exact comparisons

[Cycle 30](cycle-30.md) uses the pulse expansions in (A.28)–(A.30) of OpenAI’s 8 September 2026 preprint. Lean checked the constants 27 and 4 used for the pulse-entry terms, the bound 240 for the reference slope, the swirl error coefficient 80, and the factors used to combine the Taylor, swirl and axial errors. [Preprint, pulse expansion (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135) · [Preprint, (A.29)–(A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

Lean also checked that $`45875200001/144115188075855872<2^{-21}`$ and that the rounded bounds for the leading terms and the error sum to less than 509. It checked the leading coefficient envelope against $`2003/1000`$. The separate scalar control has exact coefficient $`5554998889/2773890111`$, which passes the cap $`2003/1000`$ and exceeds 2. Changing the acceptance theorem to use 2 caused Lean to exit with status 1.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseStressRatio.lean).

~~~sh
lean PulseStressRatio.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the fourteen named statements. To reproduce the failing file, replace only the right-hand side `2003 / 1000` with `2` in `acceptedCoefficientCap` and rerun the command. The clean file also checks that its arithmetic tactic rejects the smaller cap.

Decay across the pre-pulse stages, the Taylor and derivative estimates, the schedule inequalities and the reduction to rational coefficient bounds stay in the cited and written analysis. Testing the shear and cone conditions over the reference pulse and transferring them to a full fluid solution require further steps.
