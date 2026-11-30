# Cycle 15 · Machine-check the axial transition arithmetic

We asked Lean to check the arithmetic used to choose the taper in the September model. Lean accepted eleven statements about the numbers and rejected the smaller setting. The check covers rational arithmetic for one stage of the model, while the calculus, the full schedule and the Navier–Stokes question remain outside it.

## What Lean checked

[Cycle 14](cycle-14.md) uses the step and schedule in (A.5)–(A.7) and the local comparisons in (A.24) of OpenAI’s 8 September 2026 preprint. The Lean file checks the numerical bounds for the two parts of the step, the angular and axial coefficients and the two comparisons at the chosen taper parameter. The two step bounds are $`35/2`$ and $`200/27`$, each below 18. The axial coefficient is 20,000 before substituting the bound on the derivative of the taper. At $`M_d=5760000`$ the resulting upper bound on $`|b_sw|`$ is $`1/4`$. Lean checked that the two comparison bounds are
```math
\frac74>0 \qquad\text{and}\qquad \frac{65}{128}<2.
```
[Preprint, step and taper](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, two local comparisons](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone Lean file](AxialTransition.lean).

~~~sh
lean AxialTransition.lean
~~~

The file adds no axioms. For each of the eleven named statements, Lean reported the exact axiom list as `[propext]`, its built-in propositional extensionality. The same file checks that the smaller choice $`M_d=1440000`$ gives $`257/128>2`$ and requires the assertion that this value is below 2 to be rejected. In a separate run we replaced only the parameter in the named acceptance statement with 1,440,000. Lean exited with status 1 and reported the comparison was false. This means the numerical estimate fails to certify the smaller choice.

The step derivative, integration of the coefficient equations, pressure representation, and assumptions on the schedule are the analysis behind these rational comparisons. They are outside the Lean check.
