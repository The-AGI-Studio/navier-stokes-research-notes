# Cycle 40 · Bound the stress ratio through both swirl corrections

We tested the remaining stress inequality across both swirl corrections in the September reference model. The axial-to-angular stress ratio stays below 0.000014 in magnitude, which leaves both inequalities satisfied on this interval. This checks the corrected part of the model and leaves the rest of the schedule and its connection to a full Navier–Stokes solution open.

## Express the two tail contributions

Keep the [Cycle 16](cycle-16.md) schedule and the [Cycle 36](cycle-36.md) fitted corrections, with $`0<\lambda<1/20`$, $`0<h\le\lambda/1000`$ and $`240P\lambda\le1`$. Here $`P`$ bounds the swirl at pulse entrance. Write $`y=\log(X/X_*)`$ for any fixed reference radius $`X_*>0`$, and use $`|\eta|\le1`$, $`d=1-\eta^2`$ and $`A=1/2+h`$. The estimate covers the interval from the left edge of the first swirl correction to the right edge of the second, including their gap.

OpenAI’s 8 September 2026 preprint uses $`U=M=J=0`$ after the pulse, the balance $`S(\infty)=0`$, and pressure normalized to vanish at radial infinity. In (4.16), (A.23) and (A.31) of that preprint these conditions give
```math
N_s=\frac{4h\eta S-d\,\partial_\eta S}{X}+4A\eta\Pi-d\,\partial_\eta\Pi,\qquad
\frac{S}{X}=\frac12\int_y^\infty e^{v-y}E(v,\eta)^2\,dv,\qquad
\Pi=-\frac12\int_y^\infty E(v,\eta)^2\,dv.
```
[Preprint, (4.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Preprint, (A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, (A.31)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

For all future $`v`$ from a point in this interval, the edited plateau has $`l\le-\lambda/2`$. The remaining plateau has $`l=-\lambda`$, and the exterior profile in OpenAI’s 8 September 2026 preprint has $`l\le-3h/4`$, including its terminal interval. Since $`\lambda/2\ge3h/4`$ and $`(\log E)'=l-1/2`$, we have
```math
E(v,\eta)^2\le E(y,\eta)^2 e^{-(1+3h/2)(v-y)}.
```
In particular $`S/X\le E(y,\eta)^2/(3h)`$ and $`|\Pi|\le E(y,\eta)^2/2`$. The factor $`h`$ in $`4h\eta S/X`$ cancels the $`1/h`$ in the first bound. [Preprint, (A.11)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, exterior decay](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=137)

## Bound the axial contribution and the ratio

Along the future part of the plateau and the exterior, the unedited swirl is independent of $`\eta`$. Its first parameter derivative after the edit therefore vanishes outside the two supports. [Cycle 38](cycle-38.md) gives $`|\partial_\eta g|\le19440\lambda^{28}`$ and $`1+g\ge1/2`$, whence
```math
|\partial_\eta(E^2)|\le 77760\lambda^{28}E^2
```
there. The total length of the two supports in log radius is $`3/5`$. For the differentiated tail integrals both exponential kernels after the decay estimate are at most 1. Thus $`|\partial_\eta S|/X`$ and $`|\partial_\eta\Pi|`$ are each at most $`23328\lambda^{28}E^2`$. Differentiation is justified by the smooth profile, fixed supports and bounded derivative on their finite union. With $`|d|\le1`$, the four terms give
```math
\frac{|N_s|}{E^2}\le
\frac43+1+2h+46656\lambda^{28}
\le\frac{7002487}{3000000}<\frac52.
```
The rational ceiling uses $`2h\le1/10000`$ and $`\lambda^{28}\le(1/20)^6`$.

OpenAI’s 8 September 2026 preprint keeps $`l=-\lambda`$ through the pulse of length $`13/\lambda`$, and the following interpolation also has negative slope. The intermediate ramp and plateau have decreasing $`E`$, so the entrance cap $`P`$ from Cycle 16 also bounds $`E`$ at pulse entrance. The slope stays negative through the corrected plateau by Cycle 36. Thus on our interval $`E\le P e^{-13/(2\lambda)}`$. Using $`240P\lambda\le1`$ and the single cubic term $`e^x\ge x^3/6`$ gives
```math
\frac{E}{\lambda}\le \frac{48}{240\cdot13^3}\lambda
=\frac{\lambda}{10985}\le\frac{1}{219700}.
```
The Cycle 38 lower bound $`Q_s>(499/500)\lambda`$ now gives $`|w|=|N_s/(E Q_s)|<(1250/499)E/\lambda<3/219700`$. [Preprint, intermediate slope and pulse length](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

## Check the cone inequalities and a control

By (4.11) of OpenAI’s 8 September 2026 preprint, $`b_s=0`$ where $`U=0`$, and $`a=2-2l`$. On the plateau $`l=-\lambda+(\partial_y g)/(1+g)`$. Cycle 36 bounds $`|\partial_y g|\le\lambda/4`$ and $`1+g\ge1/2`$, so $`2+\lambda\le a\le2+3\lambda`$. The two left sides in (A.24) of that preprint are then bounded as follows.
```math
a-b_sw=a>2,\qquad
2b_sw+\frac{b_s^2}{a}+(a-2)w^2
\le \frac3{20}\left(\frac3{219700}\right)^2
=\frac{27}{965361800000}<2.
```
The second inequality has margin greater than $`2-1/10^{10}`$. This local calculation uses the exact reference moment balance and the specified reference tail. It leaves the shear and angular floor away from this interval, the match to other profiles, and the full solution open. [Preprint, (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

The [Python reproducer](reproduce_cycle_40.py) uses exact fractions. For a scalar control, hold $`a=43/20`$ and $`b_s=0`$ and replace only the small ratio input by $`w=4`$. The first comparison still passes, but the second left side rises to $`12/5`$, above the limit $`2`$. This compares inputs to the cone test.

~~~sh
python -B reproduce_cycle_40.py
python -B reproduce_cycle_40.py --failing-control
~~~
