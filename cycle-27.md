# Cycle 27 · Machine-check the swirl margin arithmetic

We asked Lean to check the numbers behind the swirl error bound for the September reference model. It accepted twelve rational statements and rejected a smaller bound on a separate test equation. This checks arithmetic used in the reference model, while the integration and the Navier–Stokes question remain outside the machine check.

## The exact comparisons

[Cycle 26](cycle-26.md) estimates the swirl error in (A.29) of OpenAI’s 8 September 2026 preprint. Lean checked the rounding steps for the pulse and its first parameter derivative, the bounds 36 and 4 for the normalized average and its derivative, and the source coefficient $`363/20<19`$. It checked that the entry and forced-response envelopes each cost at most $`1/12`$ in the normalized error budget. With their sum $`1/6<1/4`$, the angular lower-bound coefficient can be taken as at least $`7/12>1/2`$ on the term proportional to the decay parameter. [Preprint, the angular approximation](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

For the scalar control, the file checks the constant-source response’s upper cap $`1/12`$ and the numerical lower bound $`19/288`$ at log radius 4. Since $`19/288>1/16`$, that smaller proposed cap fails. Changing only the stated comparison in the control theorem makes Lean reject the file with exit 1.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseSwirlError.lean).

~~~sh
lean PulseSwirlError.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the twelve named statements. To recreate the separate failing file, replace only `1 / 6` with `1 / 16` in `acceptedControlLower` and rerun the command. The file also includes a check that the arithmetic tactic rejects the false comparison.

The radial equations, bounds on the model profiles and integrating-factor argument are cited or written analysis in Cycle 26. The scalar control uses a bound on an exponential from that analysis. Lean checks the resulting rational comparisons.
