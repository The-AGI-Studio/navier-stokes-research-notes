# Cycle 14 · Give the axial transition a numerical bound

We tested how slowly the axial flow has to taper in one part of the September model. A schedule parameter of 5,760,000 gives both local inequalities room to spare. The calculation fixes one parameter for this stage of the model, while the rest of the schedule and the Navier–Stokes problem remain open in these notes.

## Step function and schedule

OpenAI’s 8 September 2026 preprint prescribes the smooth step $`\sigma`$ in (A.5) and the axial amplitude $`U=k\eta`$ in (A.7) and the transition that follows it. Write $`y`$ for the log radius measured from the start of the long axial reduction and $`P=P_*`$. Use $`|\eta|\le1`$, $`T_d=e^{M_d}+10`$, $`P>e^{T_d}`$ and $`0<h\le\min(1/100,e^{-T_d}/20)`$. The pressure estimates below use the later slopes listed in [Cycle 12](cycle-12.md) and the pressure-neutral correction specified in (A.11). [Preprint, (A.5)–(A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.10)–(A.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

Differentiating the step on $`0<t<1`$ gives $`2\sigma(1-\sigma)(t^{-3}+(1-t)^{-3})`$. The derivative is symmetric, equals 8 at the midpoint and vanishes outside the step. On $`1/3\le t\le1/2`$ it is at most $`(27+8)/2=35/2`$. On $`0<t\le1/3`$, put $`v=t^{-2}\ge9`$. Then $`\sigma(1-\sigma)\le e^{-v+9/4}\le e^{-3v/4}`$, $`t^{-3}\le v^2`$ and $`(1-t)^{-3}\le27/8`$. The quadratic term in the exponential gives $`e^{3v/4}\ge9v^2/32`$, so the derivative on this region is at most $`(64/9)(1+27/(8\cdot81))=200/27`$. Thus $`\|\sigma'\|_\infty\le18`$.

The derivative formula for $`k`$ in OpenAI’s 8 September 2026 preprint now gives $`|k'|\le e_d/(1+y)`$ with $`e_d\le72/M_d`$. We take $`M_d\ge72`$ throughout. [Preprint, axial reduction following (A.7)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)

## Lower bound on the angular coefficient

Use $`A=1/2+h`$, $`D=1/2-h`$, $`d=1-\eta^2`$, $`L=1-2h\eta^2`$, $`J_0=\log(1+\eta^2)`$ and $`f=(1+\eta^2)^{-1}`$. In (A.25) of OpenAI’s 8 September 2026 preprint, the ideal inner coefficient $`Q_s`$ is at least $`((3/5)(4\cdot49/50-1)-1/100)/(8/5)=871/800>1`$. The term containing $`\eta J'_0`$ is nonnegative. The same preprint gives an angular source at least $`-h`$ over the first unit transition, where the coefficient of $`Q_s`$ in (4.9) is between $`1`$ and $`8/5`$. Integrating gives $`Q_s(0)\ge e^{-8/5}-h>91/900>1/10`$ at the start of the long reduction, using $`e<3`$. [Preprint, (4.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, (A.25) and first transition](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

The long-stage source in (A.26) of OpenAI’s 8 September 2026 preprint is at least $`-h+(49/100)\eta^2`$, since $`D\ge49/100`$, $`k\ge0`$ and $`\eta J'_0=2\eta^2/(1+\eta^2)\ge\eta^2`$. Integrate the scalar equation with coefficient 1 and use $`h\le e^{-T_d}/20`$:
```math
Q_s(y,\eta)\ge e^{-y}/20+(49/100)\eta^2(1-e^{-y})
\ge (\eta^2+e^{-y})/40.
```
The last comparison uses $`\eta^2\le1`$. [Preprint, (A.26)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Upper bound on the axial coefficient

In (4.7)–(4.9) of OpenAI’s 8 September 2026 preprint, the average of $`U=k\eta`$ is $`\bar{k}\eta`$, with $`0\le\bar{k}\le4`$, so $`|W|=|1-L\bar{k}|\le3`$ and $`|H_c|=|(D+dk)\eta|\le(9/2)|\eta|`$. With $`|1-2\eta U|\le7`$, $`|k'|\le1`$ and $`A\le1`$, the three geometric terms of the source $`S_n`$ have absolute sum at most $`(3+28+18)|\eta|\le50|\eta|`$. This estimate also covers the earlier stretches, where $`k=4`$ is constant. [Preprint, (4.7)–(4.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26)

For radii through the long axial reduction, the future integral in (A.23) of OpenAI’s 8 September 2026 preprint is unchanged by the later pressure-neutral edits. Write the square of the unedited shape as $`c(v)^2 f^{2\theta(v)}`$, with $`c(v)`$ its axis amplitude and $`0\le\theta(v)\le1`$. Its parameter derivative has magnitude at most $`4|\eta|c(v)^2`$. By the [Cycle 12](cycle-12.md) envelope, before the long stage $`|\Pi|\le(7/2)P^2`$ and $`|\Pi_\eta|\le14P^2|\eta|`$. The three pressure terms in (4.9) have absolute sum at most $`(14+14+5/4)P^2|\eta|\le30P^2|\eta|`$, using $`2\eta D_X\Pi=\eta E^2`$ and $`E^2\le(5/4)P^2`$ there. Integrating $`N_s'+N_s=S_n`$ from the ideal inner region with the zero integration constant gives $`|N_s(0)|\le31P^2|\eta|`$ because $`P\ge10`$. At this entrance $`E(0,\eta)^2=P^2 e^{-2/5}f^2\ge P^2/8`$, so $`|N_s(0)|\le248E(0,\eta)^2|\eta|`$. [Preprint, (4.7)–(4.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, Lemma A.5 and (A.21)–(A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

During the long stage, the later unedited square at the axis satisfies $`c(v)^2\le c(y)^2 e^{-(v-y)}`$ for $`v\ge y`$, and $`c(y)^2\le4E(y,\eta)^2`$ since $`\theta(y)=1`$. Using (A.23) in OpenAI’s 8 September 2026 preprint gives $`|\Pi|\le2E^2`$ and $`|\Pi_\eta|\le8E^2|\eta|`$, so the pressure contribution is at most $`17E^2|\eta|`$. Here $`E(y,\eta)^2=E(0,\eta)^2e^{-y}> e^{T_d}/8>256`$ because $`P>e^{T_d}`$, $`T_d>11`$ and $`e>2`$. Integration of the axial equation gives
```math
\frac{|N_s|}{E^2}\le (248+17y+50/E^2)|\eta|\le250(1+y)|\eta|.
```
[Preprint, (A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, (A.26)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Numerical choice and scope

With $`w=N_s/(EQ_s)`$ and $`b_s=2k'\eta/E`$ as in OpenAI’s 8 September 2026 preprint, combine the preceding bounds to get
```math
|b_sw|\le 20000e_d\le\frac{1440000}{M_d},\qquad b_s^2\le1/64.
```
The first bound uses $`\eta^2/(\eta^2+e^{-y})\le1`$. The second uses $`|k'|\le1`$ and $`E>16`$. Choose **$`M_d=5760000`$** for $`|b_sw|\le1/4`$. Since $`a=2`$ during this stage, the two sides tested in (A.24) in OpenAI’s 8 September 2026 preprint satisfy
```math
a-b_sw\ge7/4>0,\qquad
2b_sw+b_s^2/a+(a-2)w^2\le65/128<2.
```
[Preprint, (A.24) and the axial reduction](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

A concrete amplitude meeting $`P>e^{T_d}`$ is $`P=3^{3^{M_d}+10}`$, given in factored form. Imposing $`h\le1/(20P)`$ suffices for the local $`e^{-T_d}/20`$ restriction. This supplies inputs for the long axial reduction. The subsequent intermediate power law in (A.27) of OpenAI’s 8 September 2026 preprint, the pulse and the moment adjustments still need numerical thresholds before these notes can specify a complete admissible schedule. [Preprint, parameter order (A.6)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.27) and following stages](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Reproduce the arithmetic

~~~sh
python reproduce_cycle_14.py
python reproduce_cycle_14.py --failing-control
~~~

The [script](reproduce_cycle_14.py) checks the numerical comparisons over the rationals. Changing only $`M_d`$ to $`1440000`$ raises the upper estimate for the second side to $`257/128`$, above 2, and exits 1. This failed attempt shows where this estimate stops certifying that choice.
