# Cycle 18 · Bound the error in the pulse approximation

We tested how much error comes from replacing an average of the pulse in the September model by its first two Taylor terms. The error is at most 64 times the squared decay parameter times a bound on the pulse’s second derivative. We can bound the main pulse shape, while the fitted end corrections, the full stress comparison and the Navier–Stokes question remain outside this calculation.

## The exponential average

OpenAI’s 8 September 2026 preprint sets $`m=A_X(U)/E`$, writes the pulse as $`U=ER_b`$ and gives $`m'+\beta m=R_b`$, where the prime on $`m`$ is in log radius $`y`$, the argument of $`R_b`$ is $`\xi=\lambda y`$, and $`\beta=1/2-\lambda`$. The preprint expands this exponential average in (A.28), keeping the initial-value term. We make its Taylor error explicit. [Preprint, pulse shape in Appendix A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

Use $`0<\lambda\le1/4`$, which includes the value in [Cycle 16](cycle-16.md). Extend $`R_b`$ by zero to the left of the pulse, using its flat start. Variation of constants gives
```math
m(y)=m(0)e^{-\beta y}+\int_0^\infty e^{-\beta v}R_b(\xi-\lambda v,\eta)\,dv.
```
For $`M_2=\|\partial_\xi^2R_b\|_\infty`$, the pointwise Taylor error is bounded by $`\lambda^2v^2 M_2/2`$. The zeroth, first and second kernel moments, by integration by parts, are $`1/\beta`$, $`1/\beta^2`$ and $`2/\beta^3`$. It follows that
```math
m(y)=m(0)e^{-\beta y}+\frac{R_b}{\beta}-\frac{\lambda\partial_\xi R_b}{\beta^2}+\varepsilon,\qquad
|\varepsilon|\le\frac{\lambda^2 M_2}{\beta^3}\le64\lambda^2 M_2.
```
The same calculation for the first parameter derivative gives $`|\partial_\eta\varepsilon|\le64\lambda^2 M_{2,\eta}`$, where $`M_{2,\eta}=\|\partial_\eta\partial_\xi^2R_b\|_\infty`$. Here $`\beta`$ has no $`\eta`$ dependence. The inherited initial value and its parameter derivative remain separate.

## Bound the prescribed pulse shape

For the smooth step in (A.5) of OpenAI’s 8 September 2026 preprint, [Cycle 14](cycle-14.md) gives $`\|\sigma'\|_\infty\le18`$. Put $`g=(1-t)^{-2}-t^{-2}`$ for $`0<t<1`$. Differentiating twice gives $`\sigma''=\sigma(1-\sigma)[(1-2\sigma)(g')^2+g'']`$. The derivative magnitude is symmetric across $`t=1/2`$ and zero outside $`[0,1]`$. [Preprint, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)

- On $`1/3\le t\le1/2`$, $`|g'|\le70`$, $`|g''|\le6(81+16)=582`$ and $`\sigma(1-\sigma)\le1/4`$. Thus $`|\sigma''|\le2741/2`$.
- For $`0<t\le1/3`$, set $`v=t^{-2}\ge9`$. Since $`(1-t)^{-3}\le27/8`$, $`|g'|\le(9/4)v^{3/2}`$. Also $`(1-t)^{-4}\le81/16`$, so $`|g''|\le(51/8)v^2\le(17/24)v^3`$. The product $`\sigma(1-\sigma)`$ is at most $`e^{-3v/4}`$ and $`e^{3v/4}\ge9v^3/128`$ by the cubic term of the series. This gives $`|\sigma''|\le2216/27`$.

Both regions fit $`\|\sigma''\|_\infty\le1400`$. OpenAI’s 8 September 2026 preprint defines the main pulse shape as $`R_0=\phi_b(\xi)[1-\sigma(\xi-10)]`$, with $`\phi_b'(\xi)=\sigma(50\xi)`$ for $`\xi\ge0`$. Thus $`0\le\phi_b'\le1`$, $`|\phi_b''|\le900`$, and $`\phi_b\le11`$ wherever the cutoff or its derivatives enter the product. By the product rule,
```math
\|R_0''\|_\infty\le900+2\cdot18+11\cdot1400=16336.
```
The bound $`\partial_\xi R_0\le1`$ also follows from $`\sigma'\ge0`$ and $`\phi_b\ge0`$. [Preprint, axial pulse](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

## What enters the later stress comparison

The root bracket in (A.19)–(A.20) of OpenAI’s 8 September 2026 preprint gives $`|\mathrm{Amp}|\le6/5`$ once its smallness conditions are met. With that bracket as an input, the main term $`\mathrm{Amp}R_0`$ contributes at most $`(98016/5)`$ to $`M_2`$ and $`16336\|\partial_\eta\mathrm{Amp}\|_\infty`$ to $`M_{2,\eta}`$. Its contribution to the undifferentiated Taylor error is at most $`(6273024/5)\lambda^2`$. [Preprint, (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

The two translated end bumps in OpenAI’s 8 September 2026 preprint are given in $`y`$ rather than $`\xi`$. Put $`K_i=\|\partial_y^2\beta_i\|_\infty`$ and $`C_i=\|c_i\|_\infty`$. The corresponding norm contribution to $`M_2`$ is at most $`\lambda^{-2}(C_1K_1+C_2K_2)`$, and that to $`M_{2,\eta}`$ replaces each $`C_i`$ by $`\|\partial_\eta c_i\|_\infty`$. In the Taylor bound, this $`\lambda^{-2}`$ cancels the displayed $`\lambda^2`$. Numerical bounds on the fitted coefficients and their derivatives are needed here. The first parameter derivative of the main amplitude also needs its own numerical constant from (A.20). [Preprint, end bumps and (A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

In (A.29)–(A.30) of OpenAI’s 8 September 2026 preprint, let $`c_\eta=D\eta J_0'`$ and keep $`h\le\lambda/4`$. If the angular approximation error is at most $`(\lambda+c_\eta)/4`$, the quoted leading term yields $`Q_s\ge(\lambda+c_\eta)/2`$. Under this condition, the part of $`w=N_s/(EQ_s)`$ due to the Taylor error is bounded by
```math
\frac{(D+c_\eta)|\varepsilon|+D|\eta||\partial_\eta\varepsilon|}{Q_s}
\le192\lambda M_2+\frac{320}{7}\lambda^{3/2}M_{2,\eta}.
```
Here $`D\le1/2`$, $`c_\eta\le1`$, and $`c_\eta\ge(49/100)\eta^2`$ give $`|\eta|/(\lambda+c_\eta)\le5/(7\sqrt\lambda)`$. The preprint’s two nominal quadratic maxima in the subsequent pulse test are $`58081/80000`$ and $`58081/35000`$. They leave exact gaps of $`1119/80000`$ and $`719/35000`$ below its stated targets $`0.74`$ and $`1.68`$. These gaps apply to the nominal expressions. Using them for the actual pulse requires bounds on the end corrections, the initial term and the other errors in (A.29)–(A.30), in addition to the Taylor estimate worked here. [Preprint, (A.29)–(A.30) and pulse comparisons](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## Reproduce the arithmetic

~~~sh
python reproduce_cycle_18.py
python reproduce_cycle_18.py --failing-control
~~~

The [script](reproduce_cycle_18.py) checks the rational constants and uses a quadratic test function with second derivative 1 on the real line. For this kernel test at $`\lambda=\beta=1/4`$, the remainder is exactly 4. Changing the multiplier from 64 to 63 proposes $`63/16<4`$ and exits 1. The quadratic tests the kernel estimate and is separate from the pulse construction.
