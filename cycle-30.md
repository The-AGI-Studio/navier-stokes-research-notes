# Cycle 30 · Combine the reference pulse stress errors

We tested how closely a simpler formula tracks the stress ratio in the September reference pulse. After including the two errors carried in from before the pulse, the absolute difference between the formula and the reference ratio is less than one two-millionth throughout the pulse. This bounds a ratio in the model, while a comparison with a full fluid solution still needs further work.

## Bound both terms carried in at pulse entry

Retain the reference schedule of [Cycle 16](cycle-16.md) and the fitted profile of [Cycle 22](cycle-22.md). In particular $`\lambda\le2^{-80}`$, $`h/\lambda=1/(1000P)\le1/1000`$, and $`|\eta|\le1`$. Write $`L=\log(1/\lambda)`$, $`D=1/2-h`$, $`c_\eta=D\eta J'_0`$ with $`J_0=\log(1+\eta^2)`$, and $`\beta=1/2-\lambda`$. OpenAI’s 8 September 2026 preprint writes $`U=ER_b`$ on the pulse and expands the normalized average $`m=A_X(U)/E`$ in (A.28). Write $`R=R_b`$, $`R_\xi=\partial_\xi R_b`$ with $`\xi=\lambda y`$, and $`V=R/\beta-\lambda R_\xi/\beta^2`$. The value expansion is $`m=V+m(0)e^{-\beta y}+\varepsilon`$ and its first parameter derivative has the analogous three terms. [Preprint, pulse and (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

Let $`X_d`$ be the end of the long axial reduction and $`X_p`$ the pulse entrance. From [Cycle 20](cycle-20.md), the only dependence of $`m(0)=M(X_p)/(X_p E(X_p))`$ on $`\eta`$ is the factor $`\eta(1+\eta^2)`$. With $`|M(X_d)|\le4X_d|\eta|`$ and $`E(X_d,0)>16`$, the coefficient before the radial decay factor is at most $`1/4`$. The factor and its derivative have magnitudes at most 2 and 4. The decay is at most $`e^{-\beta T_w}`$ because $`XE`$ is increasing across the ramp and grows at rate $`\beta`$ on the plateau of length $`T_w=60L`$. Since $`\beta\ge9/20`$, both inherited terms have magnitude at most $`\lambda^{27}`$ throughout the pulse, including the factor $`e^{-\beta y}`$. Using $`D+c_\eta\le3/2`$ and $`Q_s\ge\lambda/2`$ from [Cycle 26](cycle-26.md), their contribution to $`w=N_s/(E Q_s)`$ is at most $`4\lambda^{26}`$. [Preprint, incoming averages (A.14)–(A.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

## Separate the leading quotient and its errors

Put $`q=(\lambda-h+c_\eta)/(1-\lambda)`$. By [Cycle 28](cycle-28.md), the part of the axial numerator using the average is $`-R+(D+c_\eta)m-D\eta m_\eta`$ and the remaining axial error contributes at most $`(34/15)\lambda^{27}`$ to $`w`$. For $`F=-R+(D+c_\eta)V`$, the leading quotient with denominator $`q`$ is exactly
```math
\frac{F}{q}=\frac{1-\lambda}{\beta}R-C_d R_\xi,\qquad
C_d=\frac{\lambda(D+c_\eta)(1-\lambda)}
{\beta^2(\lambda-h+c_\eta)}.
```
This uses $`D+c_\eta-\beta=\lambda-h+c_\eta`$. To compare with $`2R-C_d R_\xi`$ as in the pulse expansion of OpenAI’s 8 September 2026 preprint, the coefficient replacement costs at most $`(\lambda/\beta)|R|\le35\lambda`$, using $`|R|\le14`$ from Cycle 26. [Preprint, the ratio and its coefficient after (A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

The main shape $`R_0`$ has $`\|R_0'\|_\infty\le1+11\cdot18=199`$ by the product rule and the smooth-step bound in [Cycle 18](cycle-18.md). The unit-mass bumps have first log-radius derivative at most $`1400(10/3)^2<16000`$ by the second derivative bound on the step in Cycle 18. With $`Z=e^{-3/(5\lambda)}\le(50/9)\lambda^2`$, the disjoint end bumps contribute at most $`1384\cdot16000 Z/\lambda`$ to $`|R_\xi|`$. The fitted amplitude is at most $`6/5`$. At $`\lambda\le2^{-40}`$ this gives $`|R_\xi|<240`$.

The contribution from the swirl error to the leading quotient is $`F(1/Q_s-1/q)`$. Since $`|Q_s-q|\le\lambda^{29}/6`$, $`Q_s\ge\lambda/2`$, and $`q\ge3\lambda/4`$, its reciprocal factor has magnitude at most $`(4/9)\lambda^{27}`$. The bounds $`|R|\le14`$, $`|R_\xi|\le240`$, $`\beta^{-1}\le5/2`$, and $`\lambda\le1/20`$ give $`|F|\le179<180`$. The swirl contribution is therefore at most $`80\lambda^{27}`$. [Cycle 26, explicit swirl estimate](cycle-26.md)

## Bound the leading parameter derivative

Cycle 16 gives $`c_\eta\ge(49/100)\eta^2`$. The arithmetic-geometric mean inequality gives $`|\eta|/(\lambda+c_\eta)\le5/(7\sqrt\lambda)`$, and $`Q_s\ge(\lambda+c_\eta)/2`$. The prefactor of $`V_\eta`$ is thus at most $`5/(7\sqrt\lambda)`$ in magnitude. The main-shape part of $`|V_\eta|`$ is at most
```math
\big[(5/2)11+(25/4)\lambda\cdot199\big]|A_b'|
\le28|A_b'|.
```
Cycle 22 gives $`|A_b'|\le\lambda(1500+200L)`$. The resulting main derivative contribution is at most $`20\sqrt\lambda(1500+200L)`$. The end-coefficient rates are at most $`41Z`$ from [Cycle 24](cycle-24.md), so the end part of $`|V_\eta|`$ is bounded by $`\big[(5/2)\cdot41\cdot60+(25/4)\cdot41\cdot16000\big]Z=4106150Z`$. After the prefactor and the bound on $`Z`$, this is at most $`2^{24}\lambda^{3/2}`$ in the ratio.

## Combine the bounds and identify the scope

Cycle 24 bounds the Taylor contribution by $`2^{22}\lambda+2^{45}\lambda^2`$ when the swirl lower bound holds. Cycle 26 supplies that condition. The other errors above combine with it to give
```math
\big|w-(2R-C_dR_\xi)\big|
\le20\sqrt\lambda(1500+200L)+2^{23}\lambda
<2^{-21}.
```
For the first inequality, the non-logarithmic terms after factoring out $`\lambda`$ are bounded by $`2^{22}+35+16+32+4+83<2^{23}`$ on $`\lambda\le2^{-40}`$. For the second, both $`\sqrt\lambda`$ and $`\sqrt\lambda\log(1/\lambda)`$ increase on $`0<\lambda\le2^{-80}`$. Using $`\log 2<1`$, the right side of the first comparison is at most $`350000\cdot2^{-40}+2^{-57}<2^{-21}`$.

Also $`C_d\le(1000/999)(1/2)(10000/4999)^2<2003/1000`$. Indeed, the factor $`(D+c_\eta)/(\lambda-h+c_\eta)`$ decreases with $`c_\eta\ge0`$, $`h/\lambda\le1/1000`$, and $`\beta\ge4999/10000`$. Together with $`|R|\le14`$ and $`|R_\xi|\le240`$, this gives the absolute bound $`|w|<509`$ outright on the reference pulse.

To use this in the model’s stress inequalities, the shear factor and its errors still need to be combined with this ratio. A statement about a full solution would also need the bounds on the other radial stages, matching the regular axis and exterior, and control of the correction from the reference fields to a solution of the fluid equations. Those steps lie outside this computation. [Preprint, pulse cone test and exterior](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136) · [Preprint, construction of the leading flow and corrections](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=1)

## Exact arithmetic and a rejected control

~~~sh
python reproduce_cycle_30.py
python reproduce_cycle_30.py --failing-control
~~~

The [script](reproduce_cycle_30.py) checks the rational constants. A separate coefficient test takes $`\lambda=1/10000`$, $`h=\lambda/1000`$, and $`c_\eta=0`$ in the formula for $`C_d`$. Its value is $`5554998889/2773890111`$, about 2.002602. A cap of 2 fails with exit 1. The test uses the local coefficient inequalities and is separate from the fitted reference schedule.
