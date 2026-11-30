# Axial and angular stress near the terminal endpoint

We tested whether the axial factor in the September reference model becomes small at least as fast as the angular factor as both approach zero. The axial-to-angular ratio falls at least as fast as the cube of the distance to the endpoint in logarithmic radius, and stays below $`10^{-31}`$ in magnitude on the last unit of the interval. The calculation concerns the reference power-law profile and identifies the estimate needed when that power law is replaced by a heat profile.

## Compare the two factors on the same interval

Use the reference schedule and terminal taper from [the return-ramp calculation](cycle-44.md). Thus $`0<\lambda<1/20`$, $`0<h\le\lambda/1000`$, $`|\eta|\le1`$, and $`\rho=h/100`$. Denote logarithmic radius on the terminal interval by $`y\in[0,3]`$. Put $`A=1/2+h`$ and write $`E_{\mathrm{pow}}(y)`$ for the pure exterior swirl, proportional to $`e^{-Ay}`$. OpenAI’s 8 September 2026 preprint defines $`E=E_{\mathrm{pow}} f`$ with $`f(y)=1-\rho[1-\sigma((y-1)/2)]`$ and logarithmic slope $`l=-h+f'/f`$, where $`\sigma`$ is the smooth step in (A.5). Extend $`f`$ by 1 beyond $`y=3`$. On the interval $`1/2\le f\le1`$ and $`-h\le l\le-3h/4`$. [Preprint, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.12)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

Set $`\delta=3-y`$ and $`G(y)=1-f(y)`$. For $`2\le y<3`$, $`G>0`$. In (A.16) of OpenAI’s 8 September 2026 preprint, the backward integral for the angular factor $`Q_s`$ has nonnegative integrand $`f'(v)/f(v)`$ multiplied by $`\exp(\int_y^v(1+l)\,ds)`$. Since $`0\le1+l\le1`$, the exponential weight is between 1 and $`e^\delta`$. Also $`f(v)\ge f(y)`$ as $`f`$ increases. Integration of $`f'`$ gives
```math
G(y)\le Q_s(y)\le e^\delta G(y)/f(y).
```
In particular $`Q_s/G`$ tends to 1 as $`y`$ increases to 3. [Preprint, (A.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

## Cancel the pure power before estimating the axial factor

For the same reference moment balances and the pressure normalized at infinity, the exterior axial formula in OpenAI’s 8 September 2026 preprint gives
```math
N_s(y)=2\eta E_{\mathrm{pow}}(y)^2\int_0^\infty k(u)f(y+u)^2\,du,\qquad
k(u)=h e^{-2hu}-A e^{-(1+2h)u}.
```
Here $`u`$ is the increase in logarithmic radius. The two terms of the kernel have equal mass because $`h/(2h)=A/(1+2h)=1/2`$. Subtract 1 from $`f^2`$ under the integral. The remaining integrand vanishes for $`u\ge\delta`$. Since $`|k|\le A`$ and $`1-f^2\le2G`$,
```math
|N_s(y)|\le4A E_{\mathrm{pow}}(y)^2\int_0^\delta G(y+u)\,du.
```
[Preprint, exterior axial formula from (A.23) and (A.31)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=137)

For $`0<r\le\delta\le1`$, the smooth-step formula in (A.5) gives
```math
G(3-r)=\rho\,\frac{\exp(-4/r^2)}{\exp(-4/r^2)+\exp(-4/(2-r)^2)}.
```
At $`\delta\le1`$ the first exponential in the denominator is at most the second. The second exponential increases as $`r`$ decreases. Therefore the ratio of the denominator at $`\delta`$ to the denominator at $`r`$ is at most 2. Also $`r^{-2}-\delta^{-2}\ge 2(\delta-r)/\delta^3`$ by integrating the derivative of the inverse square. With $`r=\delta-u`$ this yields
```math
\frac{G(y+u)}{G(y)}\le 2e^{-8u/\delta^3},\qquad
\int_0^\delta G(y+u)\,du\le \tfrac14\delta^3 G(y).
```
The endpoint $`u=\delta`$ is included by continuity. [Preprint, (A.5) and (A.12)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Terminal multiplier](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

## The ratio and a failure case

Combining the bounds and writing $`w=N_s/(E Q_s)`$ gives
```math
|w(y)|\le\frac{A}{f(y)^2}E(y)\delta^3
\le 4 E(y)\delta^3
\le\frac{\delta^3}{70304000000000000000000000000000}
<10^{-31}.
```
For the last bound, the preceding reference calculation gives $`E\le\lambda h^6/219700`$, with $`\lambda\le1/20`$ and $`h\le1/20000`$. Here $`w`$ tends to zero, while $`Q_s`$ and $`N_s`$ are both zero at $`y=3`$. In the sufficient model inequalities (A.24) of OpenAI’s 8 September 2026 preprint, $`b_s=0`$ and the shear $`a=2-2l`$ is between 2 and 4, so the first expression is positive and the second is less than $`2/10^{62}`$. This applies up to the endpoint from the left. It yields no positive uniform lower bound on $`Q_s`$ there. Thus for any fixed radial scale $`X_R`$, the quantity $`XQ_s/L`$ tends to zero. Here $`X`$ is the profile radius and $`L=1-2h\eta^2`$ stays positive. An argument requiring $`XQ_s/L`$ uniformly large cannot reach the endpoint. [Preprint, (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

As a failure case, omit the pressure term $`-A e^{-(1+2h)u}`$ and set $`\eta=1`$. On the endpoint's pure-power tail the altered integral gives $`N_s/E_{\mathrm{pow}}^2=1`$ instead of zero, while the angular factor is still zero. The shared decay fails. The [Python check](reproduce_cycle_47.py) verifies the rational constants and the failed cancellation.

## What must be checked for the heat profile

OpenAI’s 8 September 2026 preprint changes the swirl to a heat-profile multiplier times $`f`$ and restores the moments in Proposition A.7. Its Lemma A.8 uses the restored identities to express the physical angular and axial stresses, $`T_\theta`$ and $`T_z`$, as backward residual integrals. These are the quantities to compare after the heat replacement. The first estimate to reproduce is a uniform positive lower bound on
```math
\frac{qL\,T_\theta}{r_{\mathrm{phys}}K\,G(y)}
```
on the remaining collar, where $`r_{\mathrm{phys}}`$ is physical radius, $`K`$ the exact swirl heat field, and $`q`$ and $`L`$ the profile scale and coefficient in (A.52)–(A.54). The published starting point is the last nonnegative integral in (A.54), with weights involving $`K`$ and the radii. A corresponding bound on the normalized axial integral from (A.53) would then test the stress ratio for the heat profile. OpenAI’s 8 September 2026 preprint states a stronger endpoint factorization for that profile in Proposition A.10. This calculation leaves those heat-profile estimates and the full equations outside its scope. [Preprint, Proposition A.7](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139) · [Preprint, Lemma A.8](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=140) · [Preprint, Proposition A.10 and (A.52)–(A.54)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

~~~sh
python -B reproduce_cycle_47.py
python -B reproduce_cycle_47.py --omit-pressure
~~~

The second command exits with status 1.
