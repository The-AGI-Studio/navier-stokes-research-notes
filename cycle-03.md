# Cycle 3 · Recompute the bound in Appendix B.11

30 November 2026. **Exact-arithmetic computation.** [Cycle 2](cycle-02.md) · [Sources](sources.md)

## The step

In its 8 September 2026 preprint, OpenAI uses the scalar comparison function $`f_0`$ in Appendix B.3 to control a normalized azimuthal profile. Equation (B.11) supplies a positive lower bound on $`0\le z\le 4.1`$. We chose the September claim because its public preprint gives both the function and the truncation, so this part can be reproduced from the public record. We checked the formula in the rendered PDF. [OpenAI preprint, p. 146, equation (B.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=146)

Write $`t=z/2`$ and $`a_n(t)=t^n/(n!(n+1)!)`$, so $`f_0(z)=\sum_{n=0}^\infty(-1)^n a_n(t)`$. For $`t>0`$ and $`n\ge1`$, the ratio $`a_{n+1}(t)/a_n(t)`$ is $`t/((n+1)(n+2))\le t/6`$. The case $`t=0`$ gives $`f_0(0)=1`$ directly. At the published endpoint the ratio is bounded by $`41/120<1`$. Grouping the terms from the linear term onward gives the upper bound of 1, and grouping from the quartic term onward gives the cubic lower bound. This uses monotonicity from the linear term onward, which is the relevant tail at the published endpoint.

```math
P_3(t)=1-\frac{t}{2}+\frac{t^2}{12}-\frac{t^3}{144},\qquad
P_3'(t)=-\frac12+\frac{t}{6}-\frac{t^2}{48}\le -\frac{19}{120}.
```

The last inequality holds on the whole interval $`0\le t\le 41/20`$. Thus the smallest cubic value there is its value at $`41/20`$. Exact rational arithmetic reproduces the published lower bound and its margin above the decimal floor.

```math
P_3(41/20)=\frac{305719}{1152000},\qquad
P_3(41/20)-\frac{53}{200}=\frac{439}{1152000}.
```

The degree-11 and degree-12 sums enclose the series at the endpoint. Rounded outwards, they place $`f_0(4.1)`$ strictly between $`0.2711140554036`$ and $`0.2711140554037`$. This refinement concerns the endpoint only. The cubic monotonicity calculation supplies the uniform bound.

## Failing control

Try the same floor with the interval widened to $`z=4.2`$. The alternating terms still shrink from the linear term onward. At the new endpoint the degree-four sum is an upper bound of $`831809/3200000`$. That is below $`53/200`$ by $`16191/3200000`$. The control therefore rejects the widened interval with an exact witness. The paper's stated interval ends at $`4.1`$.

Run `python check_axis_profile_bound.py` for the published endpoint and `python check_axis_profile_bound.py --negative` for the widened interval. The clean command exits 0 and the control exits 1. Both use Python's standard library and no floating-point arithmetic. This reproduction covers equation (B.11) alone. The ensuing nonlinear profile construction, its error bounds and the fluid's behaviour are outside this computation.

## Proposed next step

Trace the next use in the September preprint, Proposition B.3. Its azimuthal branch combines (B.11) with a different alternating-series bound for $`f_0(z)+z f_0'(z)`$. Recompute that strict margin on the stated endpoint interval and distinguish it from the approximation needed to transfer the estimate to the nonlinear profile. Recheck the November certificate first. [OpenAI preprint, pp. 149–150](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=149)
