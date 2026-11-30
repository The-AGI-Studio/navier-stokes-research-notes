# Cycle 16 · Choose the intermediate decay rate

We tested how small the next decay parameter has to be in the September model. An explicit choice makes the quantity that controls the local test less than one quarter. The calculation covers the model’s entry ramp and intermediate interval, while the later pulse, the completed schedule and the Navier–Stokes problem remain outside it.

## Parameters and input estimates

OpenAI’s 8 September 2026 preprint prescribes a unit ramp with logarithmic slope $`l=-\lambda\sigma`$ followed by slope $`l=-\lambda`$ for $`60\log(1/\lambda)`$, with axial profile $`U=0`$ on both. The preprint gives the angular and axial estimates on the second interval in (A.27) with constants that depend on earlier choices. We compute values for those constants for the schedule inputs from [Cycle 14](cycle-14.md). [Preprint, (A.6) and (A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

Set $`M_d=5760000`$, $`B=3^{M_d}+10`$, $`P=3^B`$ and $`T=e^{M_d}+10`$. Thus $`P>e^T\ge1+T`$. Use $`|\eta|\le1`$, $`0<\lambda\le1/(240P)`$ and $`0<h\le\min(\lambda/4,1/(1000P))`$. With $`d=1-\eta^2`$, $`D=1/2-h`$, $`A=1/2+h`$, $`L=1-2h\eta^2`$ and $`J_0=\log(1+\eta^2)`$, write $`c_\eta=D\eta J'_0`$. Then $`c_\eta\ge(49/100)\eta^2`$, $`|c_\eta|\le1`$ and $`|\partial_\eta c_\eta|\le2`$. Here $`Q_s`$ and $`N_s`$ are the integrated angular and axial sources, $`E`$ the azimuthal profile, and $`w=N_s/(EQ_s)`$. Use the pressure reference from [Cycle 12](cycle-12.md) with later pressure-neutral changes omitted from the future integral. The local assumptions here do not assign sizes to the subsequent corrections.

## Lower bound on the angular term

At the end of the long axial reduction, [Cycle 14](cycle-14.md) gives $`Q_s\ge(\eta^2+e^{-T})/40`$ and $`|N_s|/E^2\le250(1+T)|\eta|`$. At the start of the unit ramp, the average $`\bar k`$ in the velocity formula satisfies $`\bar k\le4e^{-11}<1/2`$. OpenAI’s 8 September 2026 preprint derives this form from $`\bar k'=k-\bar k`$ and $`k=0`$ on the final eleven units of the long reduction. Therefore $`W=1-L\bar k\ge1/2`$ through the ramp and the intermediate interval. On the ramp the source for $`Q_s`$ is $`(-l)W-h+c_\eta\ge-h`$ and the coefficient in the scalar equation is $`1+l\le1`$. Its integrating factor gives, for $`0\le z\le1`$,
```math
Q_s(z,\eta)\ge e^{-z}\frac{\eta^2+e^{-T}}{40}-h
\ge\frac{\eta^2+e^{-T}}{240}\ge\frac{1}{240P}.
```
Here $`e<3`$ and $`h\le1/(1000P)<e^{-T}/240`$. [Preprint, (4.8)–(4.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, (A.26)–(A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

On the constant-slope interval let $`y`$ start at the end of the ramp and set $`r=1-\lambda`$ and $`p=e^{-ry}`$. The source in (A.27) of OpenAI’s 8 September 2026 preprint is at least $`\lambda/4+(49/100)\eta^2`$, using $`h\le\lambda/4`$ and $`W\ge1/2`$. Integration, using $`r\le1`$, gives
```math
Q_s(y,\eta)\ge\frac{\eta^2}{240}+\frac{p}{240P}+\frac{\lambda}{4}(1-p)
\ge\frac{\eta^2+\lambda+p}{480P}.
```
For the last comparison, $`p/(480P)\ge p\lambda/4`$ and $`\lambda/4\ge\lambda/(480P)`$. Thus $`c_{\mathrm{pre}}=1/(480P)`$ suffices for the first estimate in (A.27). [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Upper bounds from the source equations

The coefficients in (4.9) of OpenAI’s 8 September 2026 preprint give $`|S_q|\le11`$ and $`|\partial_\eta S_q|\le45`$ through the unit ramp, including the earlier ideal and taper stages. Indeed the bounds are $`3(3/5)+7h+9`$ and $`(3/5)16+16h+16+18`$, using $`|l|\le3/5`$, $`|W|\le3`$, $`|\partial_\eta W|\le16`$, $`0\le k\le4`$, $`|J'_0|\le2`$ and $`|J''_0|\le2`$. The coefficient $`1+l\ge3/4`$ is independent of $`\eta`$. Integrating from the ideal region with the same choice as in Cycle 14 gives $`|Q_s|+|\partial_\eta Q_s|\le100`$ at the plateau entrance. For $`q_\infty=(\lambda-h+c_\eta)/r`$ the same norm is at most 5. In the plateau the source minus $`r q_\infty`$ is $`-\lambda L\bar k(0)e^{-y}`$, with $`|L\bar k(0)|+|\partial_\eta(L\bar k(0))|\le5`$. Consequently the value plus first derivative of $`Q_s-q_\infty`$ is bounded in absolute sum by $`(105+5y/4)p\le110(1+y)p`$. [Preprint, (4.8)–(4.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

On both intermediate pieces, $`S_n`$ consists only of the pressure terms in (4.9) of OpenAI’s 8 September 2026 preprint. The argument for $`17 E^2|\eta|`$ in Cycle 14 extends here: the current shape is still proportional to $`f=e^{-J_0}`$, and all future unedited squares at the axis decay at least as $`e^{-(v-y)}`$. For the ramp, $`E(z)\ge E(0)/3`$ and $`E(z)^2\le E(0)^2e^{-z}`$. Integrating $`N_s'+N_s=S_n`$ and using $`E(0)\le P`$ bounds $`|N_s/E|`$ on the ramp by $`3P[250(1+T)+17]|\eta|\le1000P^2|\eta|`$. On the plateau, $`E(y)=E(0)e^{-(1/2+\lambda)y}`$ with its origin reset, so the same integral gives
```math
|N_s/E|\le(1000P^2+17Py)|\eta|e^{-(1/2-\lambda)y}
\le1000P^2|\eta|(1+y)e^{-(1/2-\lambda)y}.
```
[Preprint, (4.9) and (A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133) · [Preprint, (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

For the first parameter derivative, the square of the unedited profile is $`c(v)^2 f^{2\theta(v)}`$, $`0\le\theta\le1`$, so its second derivative in $`\eta`$ has absolute value at most $`20c(v)^2`$. In (A.23) of OpenAI’s 8 September 2026 preprint this gives $`|\Pi_{\eta\eta}|\le70P^2`$ before the long reduction and $`|\Pi_{\eta\eta}|\le40E^2`$ from its entrance through the plateau. The derivatives of the three pressure terms in (4.9) are bounded in sum by $`175P^2`$ before the long stage and $`110E^2`$ thereafter. The sums before rounding are $`(28+70+70+25/4)P^2`$ and $`(16+40+40+5)E^2`$, using the pressure and first derivative bounds in Cycle 14. The first derivatives of the three geometric terms with $`U=k\eta`$ sum to at most $`19+92+34\le150`$ before and during the long reduction. These bounds use $`|k'|\le1`$, $`|\partial_\eta(1-2\eta U)|\le16`$ and $`|\partial_\eta H_c|\le17/2`$. [Preprint, (4.7)–(4.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=26) · [Preprint, (A.21)–(A.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

The same exponential convolution for $`\partial_\eta N_s`$ starts the long reduction at magnitude at most $`177P^2`$, giving an initial ratio to $`E^2`$ of at most 1416. On the long reduction the ratio is bounded by $`1416+110y+150/256\le1500(1+y)`$. On the unit ramp the geometric terms vanish and the bound on $`|\partial_\eta N_s|/E`$ is $`3P[1500(1+T)+110]\le5000P^2`$. On the plateau its bound is $`(5000P^2+110Py)e^{-(1/2-\lambda)y}`$. Differentiating the denominator $`E`$ adds at most $`2|N_s/E|`$. Therefore $`|\partial_\eta(N_s/E)|\le10000P^2(1+y)e^{-(1/2-\lambda)y}`$. The upper coefficient $`C_{\mathrm{pre}}=10000P^2`$ covers both the angular error and the axial estimates in (A.27) of OpenAI’s 8 September 2026 preprint. The smaller value $`1000P^2`$ for the axial estimate without the derivative suffices below. [Preprint, (A.26)–(A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Select the next parameter

On the ramp, the two bounds above give $`|w|\le240000P^3`$. On the plateau, the inequality $`|\eta|/(\eta^2+p)\le1/(2\sqrt p)`$ gives
```math
\sqrt\lambda\,|w|\le240000P^3\sqrt\lambda\,(1+y)e^{\lambda y/2}
\qquad (0\le y\le60\log(1/\lambda)).
```

Choose $`\lambda=2^{-n}`$ with $`n=4m`$, $`m=6B+28`$, and choose $`h=\lambda/(1000P)`$. The earlier restrictions hold since $`240P<2^{8+2B}\le2^n`$. For $`m\ge4`$, $`n\le2^m`$ by induction starting at $`4\cdot4=2^4`$. Also $`1+y\le61n`$ and $`\lambda y/2\le30n2^{-n}<1`$, so $`e^{\lambda y/2}<3`$. Since $`P^3<2^{6B}`$, the bound for either interval is strictly less than $`2^{26+6B-m}=1/4`$, using $`240000\cdot61\cdot3=43920000<2^{26}`$. The factored choice requires no expansion of the enormous integers.

For (A.24) in OpenAI’s 8 September 2026 preprint the first left side is $`a=2-2l\ge2`$, since $`b_s=0`$. The second is $`(a-2)w^2\le2\lambda w^2<1/8`$. This supplies a sufficient decay parameter for the local comparisons on the ramp and plateau. The preprint’s subsequent pulse comparison uses additional derivative and remainder bounds. Those and the later moment corrections remain to be quantified before we can give a complete numerical schedule. [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134) · [Preprint, pulse after (A.27)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Reproduce the arithmetic

~~~sh
python reproduce_cycle_16.py
python reproduce_cycle_16.py --failing-control
~~~

The [script](reproduce_cycle_16.py) checks the rational comparisons and cancels the common symbolic exponent $`6B`$. Changing only the offset in $`m`$ from 28 to 25 changes our power-of-two upper envelope from $`1/4`$ to 2. The script exits 1 because this envelope no longer certifies the required threshold below 1.
