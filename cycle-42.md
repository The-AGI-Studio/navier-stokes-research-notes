# Cycle 42 · Keep both stress inequalities through the first exterior ramp and hold

We tested both stress inequalities in the September reference model from the end of the swirl corrections through the first exterior ramp and the full hold that follows it. The angular factor stays above 99.9 percent of the original decay rate, and the stress ratio stays below 0.000007 in magnitude. This extends the check to another part of the model and leaves the later transition and the full Navier–Stokes problem open.

## Carry the exact angular match forward

Use the same schedule as [Cycle 40](cycle-40.md), so $`0<\lambda<1/20`$, $`0<h\le\lambda/1000`$, and $`E/\lambda\le1/219700`$ at the end of the second correction. Here $`E`$ is the positive swirl, $`H=\sqrt{2X}E`$, $`I=\int_0^X H\,dx`$, and $`l`$ is the logarithmic derivative of $`H`$ in radius $`X`$. Reset $`y=\log(X/X_{\rm rel})`$ at the start of the exterior ramp. The final unedited part of the plateau begins at $`y=-17/20`$, since the second bump is centered one unit before the plateau ends and has half-width $`3/20`$. OpenAI’s 8 September 2026 preprint specifies a unit ramp from $`l=-\lambda`$ to $`l=-1`$, then a hold of length $`4\log(1/h)`$ at $`l=-1`$. [Preprint, (A.10)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

[Cycle 36](cycle-36.md) gives the exact match $`I/(XH)=1/(1-\lambda)`$ at $`y=0`$, for each value of the parameter $`\eta`$. Writing $`r=I/(XH)`$ gives $`r'+(1+l)r=1`$ directly from the integral. On the final unedited part of the plateau, $`l=-\lambda`$, so the constant match also holds backward to $`y=-17/20`$ by uniqueness for this linear equation. From $`y=0`$ onward the coefficients and initial ratio are independent of $`\eta`$. Thus $`r`$ and $`I`$ are independent of $`\eta`$ on the interval being tested. With $`U=M=J=0`$, formula (4.16) of OpenAI’s 8 September 2026 preprint gives
```math
Q_s=-1+(1-h)r,\qquad Q_s'+(1+l)Q_s=-l-h,\qquad
Q_s(0)=q=\frac{\lambda-h}{1-\lambda}.
```
[Preprint, (4.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Preprint, exact handoff](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

Subtracting the constant $`q`$ gives the exact source
```math
(Q_s-q)'+(1+l)(Q_s-q)=(-l-\lambda)(1+q)\ge0
```
on the ramp and hold, since $`l\le-\lambda`$. The integrating factor is positive, so the initial equality implies $`Q_s\ge q>(999/1000)\lambda`$. The strict comparison uses $`1-\lambda<1`$ and $`h\le\lambda/1000`$. On the hold the equation integrates to $`Q_s(1+t)=Q_s(1)+(1-h)t`$ for $`0\le t\le4\log(1/h)`$. In particular, the lower bound holds throughout the hold, and there $`Q_s`$ grows at a rate at least $`19999/20000`$ per unit logarithmic radius.

## Bound the ratio with the two opposing axial terms

The future swirl is independent of $`\eta`$ from $`y=-17/20`$ onward. Under the same reference moment balance as Cycle 40, the derivatives of $`S`$ and $`\Pi`$ in $`\eta`$ vanish here. In OpenAI’s 8 September 2026 preprint, the tail identities (A.23) and (A.31) and formula (4.16) give
```math
N_s=2\eta\left[
h\int_y^\infty e^{v-y}E(v)^2\,dv
-A\int_y^\infty E(v)^2\,dv
\right],\qquad A=\frac12+h.
```
The future slope satisfies $`l\le-3h/4`$: on the remaining plateau and ramp it is at most $`-\lambda`$, and the later exterior and terminal parts satisfy the stated exterior bound. Integrating $`(\log E)'=l-1/2`$ gives $`E(v)^2\le E(y)^2e^{-(1+3h/2)(v-y)}`$ for $`v\ge y`$. [Preprint, pressure normalization (A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, tail representation and estimates](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=137)

The first nonnegative term in brackets, multiplied by $`2`$, is at most $`(4/3)E(y)^2`$. The second, multiplied by $`2`$, is at most $`(1+2h)E(y)^2`$, which is smaller than $`(4/3)E(y)^2`$ because $`2h\le1/10000`$. The absolute value of the difference of two nonnegative numbers is at most the larger, so $`|N_s|\le(4/3)E(y)^2`$ for $`|\eta|\le1`$. Since $`E`$ decreases from its value at $`y=-17/20`$, the Cycle 40 swirl cap persists. Thus throughout the interval
```math
|w|=\left|\frac{N_s}{EQ_s}\right|
<\frac{4000}{2997}\frac{E}{\lambda}
<\frac32\frac{E}{\lambda}
\le\frac{3}{439400}.
```

## Evaluate the cone inequality and the failing control

The shear parameters in (4.11) of OpenAI’s 8 September 2026 preprint are $`a=2-2l`$ and $`b_s=0`$ here. Because $`-\!1\le l\le-\lambda`$, the first expression in (A.24) of that preprint is $`a\ge2+2\lambda>2`$. The second expression becomes
```math
(a-2)w^2<2\left(\frac{3}{439400}\right)^2
=\frac{9}{96536180000}<\frac{1}{10^{10}}<2.
```
At the synthetic control $`a=4`$ and $`w=1`$, with $`b_s`$ still zero, the second expression equals $`2`$ and fails the strict comparison. The [Python reproducer](reproduce_cycle_42.py) checks the rational constants and this boundary case. The estimates stop at the end of the hold. The return ramp toward $`l=-h`$, the later order-$`h`$ angular floor and the connection to a full solution remain outside the calculation. [Preprint, (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

~~~sh
python -B reproduce_cycle_42.py
python -B reproduce_cycle_42.py --failing-control
~~~
