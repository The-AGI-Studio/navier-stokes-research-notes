# Cycle 26 · Bound the swirl approximation error

We tested whether the swirl approximation in the September reference model stays within the error allowance used in Cycle 24. It stays within the allowance throughout the pulse, including the error carried in from the earlier part of the model. This checks the required swirl estimate for the reference pulse, while the remaining stress terms and the Navier–Stokes question still need separate work.

## The exact source on the pulse

OpenAI’s 8 September 2026 preprint gives the angular approximation (A.29) with an unspecified error constant. We estimate its error for the explicit schedule of [Cycle 16](cycle-16.md) and fitted pulse of [Cycle 22](cycle-22.md). We use $`|\eta|\le1`$, $`0<h\le\lambda/4`$, $`\lambda\le2^{-40}`$, and $`P\lambda\le1/240`$, all of which hold for the Cycle 16 choices. Here $`P`$ is the starting azimuthal amplitude and $`\lambda`$ the decay parameter. Write $`y`$ for log radius from the pulse entrance, $`D=1/2-h`$, $`d=1-\eta^2`$, $`J_0=\log(1+\eta^2)`$, and $`c_\eta=D\eta J'_0\ge0`$. The angular term to approximate is $`Q_s`$, with comparison value $`q_\infty=(\lambda-h+c_\eta)/(1-\lambda)`$. [Preprint, definitions (4.8)–(4.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, (A.29)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

The pulse in OpenAI’s 8 September 2026 preprint uses $`l=-\lambda`$, $`U=E R_b`$ and $`E=e_b(1+\eta^2)^{-1}e^{-(1/2+\lambda)y}`$. Thus $`(\log E)_\eta=-J'_0`$ with $`|J'_0|\le1`$. Write $`m=A_X(U)/E`$ for the normalized radial average of $`U`$. Using (4.8)–(4.9) of OpenAI’s 8 September 2026 preprint gives
```math
\begin{aligned}
Q_s' +(1-\lambda)Q_s &= S_q,\\
S_q-(\lambda-h+c_\eta)&=\lambda(W-1)+E R_b(2h\eta+dJ'_0),\\
W-1&=-2D\eta Em-d\,\partial_\eta(Em).
\end{aligned}
```
Here the prime on $`Q_s`$ is the derivative in $`y`$. The stage boundaries are fixed in $`\eta`$ for this reference schedule. In particular, the first parameter derivative of $`m`$ can be taken at fixed $`y`$. [Preprint, pulse profile and stage boundaries](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (4.8)–(4.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26)

## Bound the source difference

By [Cycle 18](cycle-18.md) the normalized main shape is at most 11, and by Cycle 22 its fitted amplitude is at most $`6/5`$. The unit-mass end bumps have maximum at most 60 and disjoint supports. Their coefficients and first parameter derivatives are bounded by $`1384Z`$ and $`41Z`$, respectively, by [Cycles 20](cycle-20.md) and [24](cycle-24.md), where $`Z=e^{-3/(5\lambda)}`$. Using $`Z\le(5/3)\lambda`$ and the bound $`|A_b'|\le1/100`$ from Cycle 24 yields
```math
|R_b|\le66/5+138400\lambda<14,\qquad
|\partial_\eta R_b|\le11/100+4100\lambda<1 .
```
The Cycle 20 bounds on the incoming moment $`F_1=m(0)`$ and its parameter derivative are both 1. In (A.28) of OpenAI’s 8 September 2026 preprint the average solves $`m'+(1/2-\lambda)m=R_b`$. Solving this equation and its first parameter derivative, using $`(1/2-\lambda)^{-1}\le5/2`$, gives $`|m|\le36`$ and $`|m_\eta|\le4`$. Hence $`|W-1|\le E(2|m|+|m_\eta|)\le76E`$. With $`\lambda\le1/20`$ and $`h\le\lambda/4`$ the source difference is at most
```math
E\,[76\lambda+14(1+2h)]\le(363/20)E<19E.
```
At the entrance to the long plateau the azimuthal amplitude is at most $`P`$. In the Cycle 16 schedule, it can multiply by at most $`e^{1/10}`$ in the first unit transition, then is divided by $`e^{T_d/2}`$ during the long axial stage, and decreases across the ramp. The plateau has length $`T_w=60\log(1/\lambda)`$ and azimuthal decay rate $`1/2+\lambda`$. Therefore throughout the pulse $`E\le P e^{-T_w/2}=P\lambda^{30}`$. [Preprint, (A.7)–(A.9) and the pulse](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Check the quarter-margin

The pulse-entry error inherits the estimate from Cycle 16 for (A.27) of OpenAI’s 8 September 2026 preprint. Its size is at most $`110(1+T_w)e^{-(1-\lambda)T_w}`$. Since $`60(1-\lambda)\ge57`$ and $`\log(1/\lambda)\le1/\lambda`$, this is at most $`6710\lambda^{56}`$. Solving the first equation for $`Q_s-q_\infty`$ separates the decaying entry discrepancy from the forced response. As $`19/(1-\lambda)\le20`$, we obtain
```math
\begin{aligned}
|Q_s-q_\infty|
&\le 6710\lambda^{56}+20P\lambda^{30}\\
&\le \lambda^{29}/6
<(\lambda+c_\eta)/4 .
\end{aligned}
```
The last bounds use $`20P\lambda\le1/12`$, $`6710\lambda^{27}\le6710/20^4<1/12`$, and $`c_\eta\ge0`$. In particular $`q_\infty\ge3\lambda/4+c_\eta`$ and $`Q_s\ge(\lambda+c_\eta)/2`$ throughout the reference pulse. This supplies the quarter-margin condition used in Cycle 24 for the Taylor contribution. The axial remainder in (A.30) of OpenAI’s 8 September 2026 preprint and the full stress comparison remain outside this estimate. [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135) · [Preprint, (A.29)–(A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## Exact arithmetic and a rejected control

~~~sh
python reproduce_cycle_26.py
python reproduce_cycle_26.py --failing-control
~~~

In a separate scalar control, normalize by $`\lambda^{29}`$ and use zero entry error, damping $`19/20`$ and constant source $`19/240`$. Its response is at most $`1/12`$. At log radius 4 its response is at least $`(1/12)(19/24)=19/288`$, since $`e^{19/5}\ge1+19/5`$. This exceeds a proposed cap of $`1/16`$. The [script](reproduce_cycle_26.py) checks the rational comparisons and rejects the smaller cap with exit 1. The control tests the numerical envelope for the scalar equation and is separate from the fitted pulse.
