# Angular and axial stress in the terminal heat profile

OpenAI’s 8 September 2026 preprint states a proof of positivity of the angular stress on the terminal interval it analyzes and bounds the stress ratio near the endpoint by a constant times the sixth power of the remaining logarithmic distance. On the last unit of the interval, we use the preprint’s stress formulas to give an explicit one-half floor for the normalized angular coefficient and a $`10^{-31}`$ ceiling for the magnitude of the stress ratio. This calculation is conditional on exact moment matching in the model and leaves the passage to a Navier–Stokes solution open. [Proposition A.10 and (A.48)–(A.50)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

## Hypotheses

Use the terminal multiplier $`f(y)`$ and the reference-amplitude bound from [the return-ramp calculation](../cycle-44.md). On the last unit $`2\le y<3`$ put $`\delta=3-y`$ and $`G(y)=1-f(y)`$. Then $`G>0`$, $`1/2\le f\le1`$, $`f'\ge0`$ and $`f=1`$ for $`y\ge3`$. The multiplier is $`f(y)=1-(h/100)[1-\sigma((y-1)/2)]`$, with the smooth step $`\sigma`$ of (A.5) in OpenAI’s 8 September 2026 preprint. [Smooth step, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) Use $`0<\lambda\le1/20`$, $`0<h\le\lambda/1000`$, $`A=1/2+h`$, $`D=1/2-h`$ and $`L=1-2h\eta^2>0`$ with $`|\eta|\le1`$.

**1. Cited inputs.** OpenAI’s 8 September 2026 preprint gives the heat replacement in Proposition A.7 and the backward stress formulas in Lemma A.8 under the restored moment identities and regular-axis hypotheses. We use those identities as hypotheses. At fixed axial position and time the scale $`q>0`$ and $`\eta`$ are fixed. For physical radius $`r`$ write $`s=r^2/2`$, $`X=s/q`$ and $`Z=2(1-t)/s`$. Lemma A.6 of OpenAI’s 8 September 2026 preprint gives $`K(r)=c_\infty s^{-A}\mathcal H(Z)`$, where $`\mathcal H(0)=1`$, $`\mathcal H>0`$, $`\mathcal H'\le0`$ and $`K_r<0`$. [Profile variables, (4.1)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=24) · [Heat field, (A.32)–(A.35)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=138) · [Moment restoration, (A.39)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139) · [Backward formulas, (A.46)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=141)

## A positive angular coefficient

**2. Computed bound.** Throughout $`2\le y<3`$,
```math
\frac{qL T_\theta(r)}{rK(r)G(y)}\ge\frac12.
```

Let $`r_b`$ be the radius at $`y=3`$. The three terms in (A.54) of OpenAI’s 8 September 2026 preprint are nonnegative since $`K>0`$, $`K_r<0`$ and $`f'\ge0`$. Retain the last term, whose integrand is supported up to $`r_b`$. For $`r'=r e^{u/2}`$, the increase in logarithmic radius is $`u`$ and the heat argument is $`Ze^{-u}`$. Thus
```math
\frac{K(r')}{K(r)}
=e^{-Au}\frac{\mathcal H(Ze^{-u})}{\mathcal H(Z)}
\ge e^{-Au},
\qquad
\frac{r'^2}{r^2}\,dr'=\frac r2 e^{3u/2}\,du.
```
Since $`A<3/2`$, the two exponential factors give a weight of at least one. Therefore
```math
T_\theta(r)\ge
\frac{rK(r)}{2qL}\int_0^\delta e^{(3/2-A)u}f'(y+u)\,du
\ge \frac{rK(r)}{2qL}G(y).
```
The unnormalized stress still vanishes at $`y=3`$. [OpenAI preprint, (A.54)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

## Compare with the axial pressure integral

**3. Computed bound.** On the same interval,
```math
\left|\frac{T_z}{T_\theta}\right|
\le \frac{3\lambda h^6}{219700}\,\delta^3
\le \frac{3\delta^3}{20\cdot219700\cdot20000^6}
<10^{-31}.
```

Write $`y'=y+u`$. Because $`K`$ decreases and $`0<f\le1`$, (A.53) of OpenAI’s 8 September 2026 preprint gives
```math
|p_z(r')|
=\frac{2|\eta|}{q^D L}\int_{y'}^3 K(v)^2f(v)f'(v)\,dv
\le\frac{2|\eta|K(r)^2}{q^D L}\,G(y').
```
Here $`K(v)`$ is the same field evaluated at log radius $`v`$. On this interval the meridional velocities are zero, so the leading axial residual in (A.46) is $`p_z`$. The integral in (A.53) is zero past $`r_b`$. Since $`r'\,dr'/r=(r/2)e^u\,du`$ and $`e^\delta<3`$,
```math
|T_z(r)|\le
\frac{3|\eta|rK(r)^2}{q^D L}\int_0^\delta G(y+u)\,du.
```
The smooth-step estimate from [the power-law endpoint calculation](../cycle-47.md) gives $`G(y+u)/G(y)\le2e^{-8u/\delta^3}`$. Integrating this exponential on the positive half-line gives an upper bound of $`\delta^3G(y)/4`$ for the taper integral. Dividing by the angular bound yields
```math
\left|\frac{T_z}{T_\theta}\right|\le
\frac32|\eta|\,q^{1-D}K(r)\,\delta^3.
```
Now $`1-D=A`$, so $`q^{1-D}K=E_{\mathrm{pow}}\mathcal H(Z)\le E_{\mathrm{pow}}`$. The reference amplitude satisfies $`E_{\mathrm{pow}} f\le\lambda h^6/219700`$. Use $`f\ge1/2`$, $`|\eta|\le1`$ and $`h\le1/20000`$ to obtain the stated ratio. [OpenAI preprint, (A.53)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142) · [Reference amplitude](../cycle-44.md)

## An example and a failed stronger test

At $`\delta=1/2`$ the ratio bound falls by a factor of eight, to $`3/(160\cdot219700\cdot20000^6)`$ even at the upper limits for $`h`$ and $`\lambda`$.

A proposed uniform floor of $`3/4`$ fails for the last term of (A.54) taken by itself. In the normalization of statement 2, its value is the average of $`e^{3u/2}K(r')/[2K(r)]`$ against the weights $`f'(y+u)\,du/G(y)`$, which have total mass one. As $`y`$ increases to $`3`$ at fixed axial position and time, the averaged function converges uniformly on $`0\le u\le\delta`$ to $`1/2`$, by continuity and positivity of the heat field at $`r_b`$. Hence the average tends to $`1/2`$ and violates the stronger floor near the endpoint. This test concerns the retained integral alone.

## What remains

**4. Open in these notes.** A quantitative choice of the heat radius must control the logarithmic derivative $`-Z\mathcal H'(Z)/\mathcal H(Z)`$ in the shear inequality. The calculation here uses a cubic upper bound and leaves the sharper endpoint factorization in Proposition A.10 of OpenAI’s 8 September 2026 preprint outside its scope. Moment restoration at one explicit joint schedule and the comparison with a full solution remain open. [OpenAI preprint, Proposition A.10 and (A.55)–(A.56)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=143)

## Arithmetic appendix

Run from the repository root. The [Python check](../computations/check_heat_profile_terminal_stress.py) uses exact fractions for the constants and exits with status 1 for the stronger-floor control.

~~~sh
python -B computations/check_heat_profile_terminal_stress.py
python -B computations/check_heat_profile_terminal_stress.py --require-larger-angular-floor
~~~
