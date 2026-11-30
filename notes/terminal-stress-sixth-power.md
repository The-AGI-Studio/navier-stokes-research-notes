# A sixth-power bound for the terminal stress ratio

We tested how quickly the axial stress becomes small compared with the angular stress at the edge of the September heat-profile model. On the last unit, the ratio is bounded by a multiple of the sixth power of the remaining logarithmic distance, with an explicit coefficient that depends on the outer radius. The calculation assumes exact moment matching in the model and leaves the comparison with a full Navier–Stokes solution open.

OpenAI’s 8 September 2026 preprint states a proof of smooth endpoint factorization and a sixth-power comparison sufficiently near the endpoint. Here we use its stress formulas to obtain a coefficient on the entire last unit. [Proposition A.10, (A.48)–(A.50)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

## The explicit comparison

**1. Computed bound.** Use the hypotheses of the [terminal heat-profile estimate](heat-profile-terminal-stress.md), including the restored moment identities and regularity at the axis, and fix the axial position and time. Let $`2\le y<3`$, $`\delta=3-y`$, and $`G(y)=1-f(y)>0`$. Let $`X=r^2/(2q)`$ be the rescaled squared radius and $`X_b`$ its value at $`y=3`$. Then $`T_\theta>0`$ and

```math
\left|\frac{T_z}{T_\theta}\right|
\le C_6\delta^6,
\qquad
C_6=\frac{3\lambda h^6X_b}{8\cdot219700(1-2h)}.
```

The bound applies to the ratio of the two physical stresses in the reference profile. It is uniform in $`|\eta|\le1`$ at a fixed schedule and can be used with the earlier bound $`C_3\delta^3`$, where $`C_3=3\lambda h^6/219700`$.

## The boundary term

Write $`v=(y-1)/2=1-\delta/2`$ and $`\rho=h/100`$. From the smooth step (A.5) and terminal multiplier (A.12) in OpenAI’s 8 September 2026 preprint,

```math
\beta(\delta)=\frac4{\delta^2}-\frac4{(2-\delta)^2},
\qquad
\sigma(v)=\frac1{1+e^{-\beta(\delta)}},
\qquad
G(y)=\frac{\rho}{1+e^{\beta(\delta)}}.
```

Since $`0<\delta\le1`$, we have $`\beta\ge0`$ and $`\sigma(v)\ge1/2`$. Differentiation in $`y`$ gives

```math
\frac{f'(y)}{G(y)}
=\sigma(v)\left(\frac8{\delta^3}+\frac8{(2-\delta)^3}\right)
\ge\frac4{\delta^3}.
```

The prime on $`f`$ denotes a derivative in $`y`$. Since $`dy/dr=2/r`$, the radial derivative is $`f_r=2f'/r`$. The two integral terms in (A.54) of OpenAI’s 8 September 2026 preprint are nonnegative under the heat-profile hypotheses $`K>0`$, $`K_r<0`$ and $`f'\ge0`$. Retaining the boundary term therefore gives

```math
T_\theta(r)\ge K(r)f_r(r)\ge\frac{8K(r)G(y)}{r\delta^3}>0.
```

[OpenAI preprint, smooth step (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Terminal multiplier (A.12)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Angular stress (A.54)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

## Combine with the axial pressure estimate

The [terminal heat-profile estimate](heat-profile-terminal-stress.md) gives

```math
|T_z(r)|\le\frac{3|\eta|rK(r)^2}{4q^DL}\,\delta^3G(y).
```

Dividing by the positive boundary estimate cancels $`G(y)`$ and one factor of $`K(r)`$. Using $`r^2=2qX`$ gives

```math
\left|\frac{T_z}{T_\theta}\right|
\le\frac{3|\eta|r^2K(r)}{32q^DL}\,\delta^6
=\frac{3X|\eta|}{16L}\,q^{1-D}K(r)\,\delta^6.
```

Here $`1-D=A`$, and the heat formula gives $`q^AK(r)=E_{\mathrm{pow}}(X)\mathcal H(Z)\le E_{\mathrm{pow}}(X)`$. The earlier amplitude bound is $`E_{\mathrm{pow}}(X)f(y)\le\lambda h^6/219700`$ and $`f\ge1/2`$, so $`q^AK(r)\le2\lambda h^6/219700`$. Finally $`L=1-2h\eta^2\ge1-2h>0`$ and $`X\le X_b`$. These substitutions give the stated coefficient. The sixth-power ceiling is smaller than the cubic ceiling wherever $`\delta^3<8(1-2h)/X_b`$. [Reference amplitude](../cycle-44.md) · [OpenAI preprint, axial pressure (A.53)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=142)

## An example and a failed inference

Take $`X_b=64`$ to compare the coefficients, and use $`h\le1/20000`$, which gives $`1-2h\ge9999/10000`$. At $`\delta=1/4`$ the sixth-power ceiling is at most $`1250/9999`$ times the cubic ceiling, about one eighth. At $`\delta=1`$ the sixth-power ceiling at this radius is larger, so the two estimates are useful on different parts of the interval.

In units of $`C_3`$, a scalar test value saturating only the cubic envelope at $`\delta=1/4`$ has magnitude $`1/64`$. The sixth-power test allows at most $`625/319968`$ there. The cubic-only value fails the test. It is a control for what can be inferred from the two bounds and makes no assumption that a model profile attains the cubic envelope. The example radius is for comparison and leaves its admissibility in the full schedule open.

**2. Open in these notes.** The magnitude estimate is for $`\delta>0`$, where the denominator is positive. The smooth endpoint extension uses the cited factorization in Proposition A.10 of OpenAI’s 8 September 2026 preprint. Restoring the moments at one explicit joint schedule and comparing the resulting profile with a full solution remain open here. [OpenAI preprint, factorization in Proposition A.10](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=143)

## Arithmetic appendix

From the repository root, run the [exact-rational check](../computations/check_terminal_stress_sixth_power.py). The second command deliberately uses the cubic-only value and exits with status 1.

~~~sh
python -B computations/check_terminal_stress_sixth_power.py
python -B computations/check_terminal_stress_sixth_power.py --omit-boundary
~~~
