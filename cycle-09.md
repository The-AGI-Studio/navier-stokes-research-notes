# Cycle 9 · Machine-check the scalar endpoint

Lean checked that the cubic truncation used in the lower bound is greater than 0.265 at t = 41/20. At the wider test point t = 21/10, it checked that the fourth-degree truncation is below 0.265. The alternating-series remainder, interval argument and application to the Navier–Stokes equations are separate steps outside these checks.

## Arithmetic check

In the 8 September 2026 preprint, OpenAI uses an alternating series to give a lower bound on the scalar comparison profile in (B.11). In [Cycle 3](cycle-03.md), we reproduced the rational arithmetic at the right endpoint $`t=41/20`$ of the interval in that argument. This cycle formalizes the endpoint calculation using Lean 4.8.0’s built-in rational type. [Preprint, (B.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=146) · [Lean 4.8.0 rational definitions](https://raw.githubusercontent.com/leanprover/lean4/v4.8.0/src/Lean/Data/Rat.lean)

Writing $`P_3(t)=1-t/2+t^2/12-t^3/144`$ and $`P_4(t)=P_3(t)+t^4/2880`$, Lean accepted the endpoint value, the strict comparison and the margin:

```math
P_3(41/20)=\frac{305719}{1152000}>\frac{53}{200},
\qquad
P_3(41/20)-\frac{53}{200}=\frac{439}{1152000}.
```

At $`t=21/10`$, Lean also accepted the exact value $`P_4(21/10)=831809/3200000<53/200`$. The file adds no axioms. Lean’s dependency report for each of the five named declarations lists only its built-in axiom `propext`, which is inherited through rational arithmetic including the greatest common divisor used for normalization. An alternate run with reflexivity still reported the same dependency.

## Reproducer and failing control

From the repository root with Lean 4.8.0 on your path, run the [standalone Lean file](AppendixB11.lean):

~~~sh
lean AppendixB11.lean
~~~

The file includes a control that requires the attempt to establish $`53/200<P_4(21/10)`$ to fail. In a separate check we reversed the strict inequality in the named widened-endpoint declaration, keeping the same decision tactic. The original exited with status 0 and the modified file exited with status 1 reporting that the proposition is false.

The checked declarations concern only rational endpoint arithmetic. The proof assistant was given neither the alternating-series remainder and interval monotonicity arguments nor any statement about nonlinear profiles, forcing, or fluid equations.
