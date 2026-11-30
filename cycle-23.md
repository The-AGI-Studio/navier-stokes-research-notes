# Cycle 23 · Machine-check the fitted-amplitude arithmetic

We asked Lean to check the numerical comparisons behind the rate bound in the September reference model. It accepted twelve statements and rejected a stronger slope floor on a test case. This checks arithmetic for the model, while the integrals, differentiation and the Navier–Stokes question remain outside the machine check.

## The exact comparisons

[Cycle 22](cycle-22.md) bounds the scalar remainder appearing in (A.19) of OpenAI’s 8 September 2026 preprint. Lean checked the constants for the incoming axial term, the local angular adjustment, the exterior integral bound and the three squared-bump estimates. It also checked the rounding comparisons that give $`\lambda(2T+220+125L)`$ in value and $`\lambda(500+70L)`$ for the first parameter derivative at fixed amplitude. Here $`T`$ is the length of the early axial reduction and $`L=\log(1/\lambda)`$. [Preprint, (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

Lean accepted the rational upper cap $`131072111/549755813888<1/100`$, the two endpoint sign comparisons after allowing this larger $`1/100`$ error, and the slope calculation $`9/25-1/100=7/20`$. The corresponding divisions are $`500/(7/20)\le1500`$ and $`70/(7/20)=200`$, the two constants in the rate bound. The synthetic full slope of $`1759/5000`$ passes $`7/20`$. Changing the acceptance statement to $`9/25`$ makes Lean reject the file with exit status 1. The initial implementation used power notation unavailable for this version of rational numbers. The file now defines rational powers by multiplication.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone file](PulseAmplitudeRate.lean).

~~~sh
lean PulseAmplitudeRate.lean
~~~

The file adds no axioms. Lean prints exactly `[propext]` for each of the twelve named statements. The file also checks that its arithmetic tactic rejects the false comparison. To recreate the separate failing file, change only the left-hand side of the theorem `acceptedSyntheticFloor` from `7 / 20` to `9 / 25` and rerun the command.

Lean takes the numerical envelopes as inputs. The preparation of the schedule, the exponential and integral estimates, the two fitted angular corrections and the use of the implicit derivative are written analysis in Cycle 22. The fitted amplitude bound is limited to the ideal reference model. The pulse stress comparison remains to be worked through.
