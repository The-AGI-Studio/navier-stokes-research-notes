# Cycle 13 · Machine-check the pressure and scale arithmetic

We asked Lean to check the numbers used to bound the pressure in the September model. It confirmed that the three contributions add to less than three and a half and rejected a smaller proposed ceiling. The check verifies the arithmetic of the estimate, while the analysis and the selection of an admissible schedule remain outside it.

## What was checked

[Cycle 12](cycle-12.md) uses the radial pieces in Appendix A.2 and pressure formula (A.21) from OpenAI’s 8 September 2026 preprint. We entered the three coefficients from the model calculation as rational expressions. Lean 4.8.0 checked each coefficient and the sum:
```math
\frac52+\frac58+\frac5{14}=\frac{195}{56}<\frac72.
```
The failed comparison uses $`24/7`$ as the ceiling. Lean checked that this is smaller than $`195/56`$ by exactly $`3/56`$. [Preprint, Appendix A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Pressure definition](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

The file also checks the arithmetic behind the pressure floor $`(5/2)2^{22}=10485760`$, which is greater than the illustrative pressure of 1,000 in Cycle 10. It checks that an assumed amplitude cap $`10^{30}`$ gives the pressure input $`35\cdot10^{59}`$, the full 209-digit conditional scale from Cycle 12, and the arithmetic allowance $`1/64<1/60`$. The amplitude cap is an input to this calculation. The machine check includes no assertion of its admissibility.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone Lean file](PressureEnvelope.lean).

~~~sh
lean PressureEnvelope.lean
~~~

The file adds no axioms and prints the dependencies of the 13 named arithmetic statements. Ten statements use Lean’s built-in `propext`, inherited through rational arithmetic. The three integer statements report no axiom dependencies. It requires the attempted false comparison $`195/56<24/7`$ to be rejected. In a separate run, we changed only the ceiling in the named acceptance statement from $`7/2`$ to $`24/7`$. Lean exited with status 1 and reported that the proposition is false.

The file checks finite rational and integer arithmetic. The slope inequalities, exponential comparisons, definite integrals, and assumptions that make a schedule admissible are the separate analysis behind those numbers.
