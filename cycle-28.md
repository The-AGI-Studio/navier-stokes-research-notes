# Cycle 28 · Bound the axial approximation error

We tested how much error is left in the axial stress approximation in the September reference model. We bounded three contributions, from the local flow, its accumulated radial moment, and pressure. This gives a bound for the reference pulse, while the complete stress comparison and the Navier–Stokes question remain outside the calculation.

## Split the exact expression

Use the reference schedule from [Cycle 16](cycle-16.md) and the fitted pulse from [Cycle 22](cycle-22.md). In particular $`|\eta|\le1`$, $`0<h\le\lambda/4`$, $`\lambda\le2^{-40}`$, and $`P\lambda\le1/240`$. In the notation of OpenAI’s 8 September 2026 preprint, $`E`$ is the azimuthal profile, $`U=ER_b`$ is the axial profile, $`m=A_X(U)/E`$ is its normalized radial average, and $`S`$ is the integral of $`U^2-E^2/2`$ against $`dX`$ from zero to $`X`$. The pressure $`\Pi`$ is normalized to vanish at radial infinity. Put $`D=1/2-h`$, $`A=1/2+h`$, $`d=1-\eta^2`$, $`J_0=\log(1+\eta^2)`$ and $`c_\eta=D\eta J'_0`$. The pulse has $`E_\eta/E=-J'_0`$ with $`|J'_0|\le1`$. [Preprint, cumulative moments (4.15)–(4.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Preprint, pulse profile](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

The radial moment $`M=\int_0^X U\,dx`$ satisfies $`M/(XE)=m`$ and $`M_\eta/(XE)=m_\eta-J'_0m`$. Substituting in (4.16) of OpenAI’s 8 September 2026 preprint gives the exact difference from the leading expression in (A.30):
```math
\begin{aligned}
\mathcal R
&=\frac{N_s}{E}-[-R_b+(D+c_\eta)m-D\eta m_\eta]\\
&=(1-W)R_b+\frac{4h\eta S-d S_\eta}{XE}
  +\frac{4A\eta\Pi-d\Pi_\eta}{E}.
\end{aligned}
```
The instantaneous profile term is bounded by $`1064E`$, using $`|W-1|\le76E`$ and $`|R_b|\le14`$ from [Cycle 26](cycle-26.md). [Preprint, (4.16) and (A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Preprint, the axial approximation](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## Bound the radial-moment term from the fitted endpoint

Write $`y`$ for log radius from pulse entrance, $`Y=13/\lambda`$ for pulse end, and $`\mathcal S=S/(XE^2)`$. Let $`q`$ be the actual post-pulse $`XE^2`$ divided by its pulse-end value at the same $`\eta`$. The fitted equation in Cycle 22 sets $`S(\infty)=0`$, so the remaining integral can be taken from the current radius outwards. OpenAI’s 8 September 2026 preprint uses $`U=0`$ after the pulse and $`XE^2`$ proportional to $`e^{-2\lambda y}`$ on the pulse. Thus
```math
\mathcal S(y,\eta)
=-\int_y^Y e^{-2\lambda(v-y)}\big(R_b(v,\eta)^2-1/2\big)\,dv
 +\tfrac12 e^{-2\lambda(Y-y)}\int_{\rm post}q\,dv .
```
The log-radius limits are fixed in $`\eta`$ for this reference schedule. The two pulse integrals for the value and its first parameter derivative have bounds $`98/\lambda`$ and $`14/\lambda`$, using $`|R_b|\le14`$, $`|\partial_\eta R_b|\le1`$, and the exponential weight integral $`1/(2\lambda)`$. [Preprint, fitted root and moment (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, pulse and stage boundaries](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

For $`L=\log(1/\lambda)`$, Cycle 22 gives $`\int_{\rm post}q\le(9/4)(183+30L)`$ and $`\int_{\rm post}|q_\eta|\le(9/2)(183+30L)+15`$, including the angular corrections after the pulse. The normalized factor $`e^{-2\lambda(Y-y)}`$ is independent of $`\eta`$ and at most one. Since $`\lambda L\le40\cdot2^{-40}`$ for $`\lambda\le2^{-40}`$, each post-pulse contribution is at most $`1/\lambda`$ after the factor $`1/2`$. Consequently
```math
|\mathcal S|\le99/\lambda,\qquad
|\mathcal S_\eta|\le15/\lambda,\qquad
\frac{|S_\eta|}{XE^2}\le(15+2\cdot99)/\lambda=213/\lambda.
```
The last step uses $`S_\eta/(XE^2)=\mathcal S_\eta-2J'_0\mathcal S`$. As $`4h\le\lambda`$ and $`|\eta|,|d|\le1`$, the radial-moment term in $`\mathcal R`$ is at most $`E(99+213/\lambda)\le218E/\lambda`$.

## Bound the pressure term and combine

OpenAI’s 8 September 2026 preprint gives the backward pressure formula (A.23) and the pressure-neutral identity (A.11). For any point on the pulse, the later angular corrections integrate to zero in that pressure formula for every $`\eta`$, so they can be omitted from both $`\Pi`$ and $`\Pi_\eta`$ here. For the unedited future profile the logarithmic slope of $`E`$ is at most $`-1/2`$ and its dependence on $`\eta`$ has the form $`f^{\theta(v)}`$ for $`f=(1+\eta^2)^{-1}`$ and $`0\le\theta\le1`$. Thus for $`v\ge y`$, $`E(v)^2/E(y)^2\le e^{-(v-y)}`$ and $`|\partial_\eta E(v)^2|\le2E(v)^2`$. The pressure integral gives $`|\Pi|\le E^2/2`$ and $`|\Pi_\eta|\le E^2`$, so the pressure term is at most $`(2A+1)E\le(81/40)E<3E`$. [Preprint, pressure formula and neutrality](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, unedited azimuthal profile](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

Using $`\lambda\le1/20`$, $`E\le P\lambda^{30}`$ from Cycle 26, and $`P\lambda\le1/240`$ gives
```math
|\mathcal R|\le1067E+218E/\lambda
\le272E/\lambda
\le(17/15)\lambda^{28}.
```
The verified lower bound $`Q_s\ge(\lambda+c_\eta)/2`$ in Cycle 26 implies that this remainder alone contributes at most $`(34/15)\lambda^{27}`$ to the stress ratio $`w=N_s/(EQ_s)`$. Using this bound in the full reference-pulse comparison still requires combining the average's entry term, the leading coefficients and the shear estimates with their errors.

## Exact arithmetic and a rejected control

~~~sh
python reproduce_cycle_28.py
python reproduce_cycle_28.py --failing-control
~~~

For a separate scalar integral, take a constant shape 14 over a slab of length $`3/\lambda`$ with the same exponential weight and with zero integral beyond the slab. Its normalized moment magnitude times $`\lambda`$ is $`(391/4)(1-e^{-6})`$. The exponential series gives $`e^6\ge1+6+18=25`$, so the magnitude lies between $`2346/25`$ and $`391/4`$. The [script](reproduce_cycle_28.py) checks the rational constants and rejects a proposed cap of 90 with exit 1. This scalar slab tests the moment envelope used above.
