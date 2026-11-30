# Cycle 25 · Machine-check the end-curvature arithmetic

We asked Lean to check the numbers behind the curvature bounds for the two end corrections in the September reference model. It accepted thirteen rational statements and rejected a cap below the exact midpoint curvature. This checks the arithmetic for one approximation error in the reference model, while the stress comparison and the Navier–Stokes question remain outside this check.

## The exact comparisons

[Cycle 24](cycle-24.md) uses the smooth step and the two translated end corrections in OpenAI’s 8 September 2026 preprint. Lean checked the middle-region and endpoint upper bounds of $`117955`$ and $`696320/243`$, the width rescaling to a curvature cap of 4,400,000, and the midpoint value of $`3712000/27`$. It also checked the arithmetic used to bound the fitted coefficient’s first parameter derivative and the two Taylor error factors. [Preprint, smooth step and choice of bumps](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, the axial pulse](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

The file checks the arithmetic for the end contribution cap of $`2^{-35}`$ and checks that the upper envelopes for the main and end contributions sum to less than $`2^{-17}`$. Those comparisons use the angular lower-bound condition from Cycle 24 as an input to the preceding estimates. At the exact midpoint, $`3712000/27>135000`$. Changing the named acceptance statement to assert the smaller bound makes Lean reject the file with exit status 1.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseEndCurvature.lean).

~~~sh
lean PulseEndCurvature.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the thirteen named statements. The file also checks that its arithmetic tactic rejects the smaller midpoint cap. To recreate the separate failing file, replace only `4400000` with `135000` in `acceptedMidpointCap` and rerun the command.

The smooth-step differentiation, the endpoint exponential estimate, the passage from curvature to Taylor errors and the angular condition are written analysis in Cycle 24. Lean checks the rational numerical comparisons that those steps give.
