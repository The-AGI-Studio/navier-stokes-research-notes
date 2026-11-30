# Cycle 11 · Machine-check the axis multiplier arithmetic

We asked Lean to check the fractions used in Cycle 8’s estimate for the axis model. Lean returned 80 for the multiplier allowance and 3,200 for the input to the inverse series, and rejected the same radius check after doubling the radius ratio. This checks the numbers in the model’s estimate, which still depends on the analytic argument and leaves the fluid problem unresolved.

## What Lean checks

In the 8 September 2026 preprint, OpenAI uses coefficient weights in (B.4), a convolution estimate in (B.7), and an inverse series whose input is $`40M_\chi`$. In [Cycle 8](cycle-08.md), we supplied a bound on $`M_\chi`$ for a specific choice of axis data by combining a Cauchy estimate with the one-index convolution bound. Cycle 11 checks the arithmetic that combines those allowances as exact rationals. [Preprint, (B.4) and (B.7)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Inverse estimate](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

For $`\sigma_*=1/10000`$, the numerical Cauchy allowance $`1+\sigma_*^2/(\sigma_*/2)^2`$ is $`5`$. The convolution allowance used in Cycle 8 is $`8\cdot2=16`$. Lean checked these values and their products:
```math
5\cdot16=80,\qquad 40\cdot80=3200.
```
The first derivative weight is $`4\rho/R`$. Lean checked that it equals $`1`$ at $`\rho/R=1/4`$ and $`2`$ at $`\rho/R=1/2`$, above the allowed value of $`1`$.

## Rerun the check

From the repository root with Lean 4.8.0 on your path, run the [standalone Lean file](AxisMultiplier.lean).

~~~sh
lean AxisMultiplier.lean
~~~

The file adds no axioms and prints the axiom dependencies of all eight named arithmetic statements. Each dependency report lists only Lean’s standard `propext`, inherited through rational arithmetic. It also checks that the false inequality $`4(1/2)\le1`$ is rejected. In a separate run, replacing only $`1/4`$ by $`1/2`$ in the named acceptance statement caused Lean to exit with status 1 and report that the proposition is false.

The formal statements use the allowances as defined rational numbers. The tube without poles, Cauchy’s estimate, the convolution argument for arbitrary derivative order, and the connection to the partial differential equation remain outside this machine check.
