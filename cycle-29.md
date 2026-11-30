# Cycle 29 · Machine-check the axial remainder arithmetic

We asked Lean to check the numbers behind the axial error bound in the September reference model. It accepted fourteen rational statements and rejected a cap that is too small for a separate test integral. This checks arithmetic used in the model, while the integration and the Navier–Stokes question remain outside the machine check.

## The exact comparisons

[Cycle 28](cycle-28.md) bounds the axial remainder in (A.30) of OpenAI’s 8 September 2026 preprint. Lean checked the pulse and post-pulse moment budgets, including the normalized caps 99 and 15 and the factor 213 after differentiating the normalization. It checked the local profile coefficient 1064, the radial-moment comparison $`4359/20<218`$, and the pressure comparison $`81/40<3`$. [Preprint, the axial approximation](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

The file checks the combined coefficient $`5427/20<272`$ and the scaled coefficients $`17/15`$ and $`34/15`$ that multiply the powers of the decay parameter in Cycle 28. For the separate scalar slab control, it checks that the moment magnitude has lower bound $`2346/25`$ and upper cap $`391/4`$ in normalized units. The lower bound exceeds 90, so the smaller proposed cap fails. Changing the acceptance comparison made Lean reject the file with exit 1.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseAxialError.lean).

~~~sh
lean PulseAxialError.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the fourteen named statements. To recreate the separate failing file, replace only `99` with `90` in `acceptedSlabLower` and rerun the command. The file also checks that its arithmetic tactic rejects the smaller cap.

The identity from radial moments, the tail integral, pressure neutrality and the use of the swirl lower bound are cited or written analysis in Cycle 28. Lean checks the resulting rational arithmetic. The complete reference-pulse stress comparison remains open in these notes.
