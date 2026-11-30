# Cycle 20 · Bound the two fitted pulse-end corrections

We tested how large the two end corrections in the September model can be. Both corrections have an explicit exponentially small bound, and we found how their derivatives depend on the fitted amplitude. This bounds one pair of corrections in the model, while the full pulse stress comparison and the Navier–Stokes question remain outside the calculation.

## Set up the two equations

OpenAI’s 8 September 2026 preprint sets the moments $`M=\int U\,dX`$ and $`J=\int UH\,dX`$ to zero at the end of the pulse by adding two translated bumps to $`R_b=U/E`$. We use the pulse coordinate $`y=\log(X/X_p)`$, with $`X_p`$ the pulse entrance, and restrict $`0<\lambda\le1/20`$, which includes the choice in [Cycle 16](cycle-16.md). Write $`A_b`$ for the trial pulse amplitude and $`f=(1+\eta^2)^{-1}`$, with $`|\eta|\le1`$. Use positive bumps of unit integral, which can be arranged by rescaling the fitted coefficients. The common shape $`b`$ is supported on $`[-3/20,3/20]`$. Its centers are $`y_1=13/\lambda-3`$ and $`y_2=y_1+2`$. [Preprint, moment definitions and pulse shape](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (A.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

With the row normalizations from (A.15) of OpenAI’s 8 September 2026 preprint, the weights before centering are $`e^{s_jy}`$, with $`s_1=1/2-\lambda`$ and $`s_2=1/2-2\lambda`$. Divide row $`j`$ by $`e^{s_jy_1}`$ and put $`\mu_j=\int e^{s_j v}b(v)\,dv`$. The two rows of the matrix for $`(c_1,c_2)`$ are then $`(\mu_j,\mu_j e^{2s_j})`$. The normalized right-hand side is the negative of the incoming moment plus main pulse contribution:
```math
r_j=-e^{-s_j y_1}\left(F_j+A_b\int_0^{11/\lambda} e^{s_jy} R_0(\lambda y)\,dy\right),
```
where $`F_1=M(X_p)/(X_p E(X_p))`$ and $`F_2=J(X_p)/(X_p H(X_p) E(X_p))`$. This keeps the matrix independent of $`\eta`$ and $`A_b`$. [Preprint, (A.14)–(A.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

## Bound the matrix and the right-hand side

Both slopes lie between $`2/5`$ and $`1/2`$. Since $`|s_jv|\le3/40`$ on the bump, $`37/40\le\mu_j\le40/37`$ by $`e^{-x}\ge1-x`$ and $`e^x\le(1-x)^{-1}`$. Write $`a=e^{2s_1}`$ and $`b_*=e^{2s_2}`$. Both are below 3, and $`a-b_*=e^{2s_2}(e^{2\lambda}-1)\ge2\lambda`$. The absolute inverse row sums are
```math
\frac{b_*/\mu_1+a/\mu_2}{a-b_*},
\qquad \frac{1/\mu_1+1/\mu_2}{a-b_*}.
```
They are at most $`120/(37\lambda)`$ and $`40/(37\lambda)`$, respectively. Thus the inverse has maximum row sum less than $`4/\lambda`$.

To bound the incoming terms, let $`X_d`$ be the end of the long axial reduction and let $`L=\log(X_p/X_d)`$. In the reference schedule in OpenAI’s 8 September 2026 preprint, $`U=k\eta`$ with $`0\le k\le4`$ before $`X_d`$, and $`U=0`$ from $`X_d`$ to $`X_p`$. The angular-momentum profile $`H=\sqrt{2X}E`$ is nondecreasing up to $`X_d`$. On the subsequent ramp and plateau, its logarithmic slope is between $`-\lambda`$ and 0. Therefore $`H(X_p)\ge H(X_d)e^{-\lambda L}`$ and $`E(X_p)\ge E(X_d)e^{-(1/2+\lambda)L}`$. These bounds give
```math
|F_1|\le\frac{4|\eta|}{E(X_d)}e^{-s_1 L},\qquad
|F_2|\le\frac{4|\eta|}{E(X_d)}e^{-s_2 L}.
```
In both ratios the only parameter dependence is a scalar multiple of $`\eta/f`$. Its derivative has magnitude at most 4, and $`E(X_d,0)>16`$ by [Cycle 14](cycle-14.md). Each $`F_j`$ and its first $`\eta`$ derivative thus has magnitude at most 1. [Preprint, (A.7)–(A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, incoming moments in (A.14)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

From [Cycle 18](cycle-18.md), $`0\le R_0\le11`$ on its support. After multiplying by $`e^{-s_jy_1}`$, its integral is bounded by
```math
\frac{11}{s_j}e^{-s_j(2/\lambda-3)}
\le28e^{-7/(10\lambda)}.
```
Here $`11/s_j\le55/2`$ and $`s_j(2-3\lambda)\ge37/50>7/10`$. The incoming factor $`e^{-s_jy_1}`$ satisfies the same exponential bound without 28. The maximum norm of $`r`$ is at most $`(1+28|A_b|)e^{-7/(10\lambda)}`$. Its derivative along an amplitude $`A_b(\eta)`$ is at most $`(1+28|A_b'|)e^{-7/(10\lambda)}`$.

## Bounds for each fitted coefficient

Use $`e^{1/(10\lambda)}\ge1/(10\lambda)`$ to absorb the inverse factor $`1/\lambda`$. For each $`i`$, the result can be written $`c_i=u_i(\eta)+v_i A_b`$, with $`v_i`$ independent of $`\eta`$ and
```math
|u_i|,\ |u_i'|\le40e^{-3/(5\lambda)},\qquad
|v_i|\le1120e^{-3/(5\lambda)}.
```
If the root bracket $`|A_b|\le6/5`$ from (A.19)–(A.20) of OpenAI’s 8 September 2026 preprint applies, then $`|c_i|\le1384e^{-3/(5\lambda)}`$. The composed derivative is bounded by $`40(1+28|A_b'|)e^{-3/(5\lambda)}`$. The first quantity still needed to make that derivative independent of an unknown input is an explicit constant on the first parameter derivative of the amplitude equation’s remainder on its root bracket, together with a positive lower bound for its full amplitude derivative. Those are the numerator and denominator in the implicit derivative used in (A.20). [Preprint, (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

For example, with the fixed bump curvature bounds $`K_i=\|\partial_y^2\beta_i\|_\infty`$ defined in Cycle 18, these coefficient estimates contribute at most $`88576(K_1+K_2)e^{-3/(5\lambda)}`$ to the undifferentiated Taylor error under the root bracket. This follows from $`64\cdot1384=88576`$ after the change of radial variable cancels the two powers of $`\lambda`$. The fitted-amplitude derivative and the rest of the stress estimate still need separate numerical bounds.

## Reproduce the arithmetic

~~~sh
python reproduce_cycle_20.py
python reproduce_cycle_20.py --failing-control
~~~

The [script](reproduce_cycle_20.py) checks the rational constants and a synthetic two-row matrix satisfying the separate numerical entry and gap bounds above. At $`\lambda=1/20`$, with both $`\mu_j=37/40`$, $`a=29/10`$ and $`b_*=14/5`$, its maximum inverse row sum is $`2280/37`$. The multiplier 4 allows 80. The smaller multiplier 3 allows only 60, which this control exceeds, so the script exits 1. This is a control on what follows from the separate interval bounds.
