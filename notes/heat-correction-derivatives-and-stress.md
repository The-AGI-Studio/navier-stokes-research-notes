# Derivative and stress bounds for the heat correction

We tested whether the three corrections in the September reference model stay small enough to protect its slope and two stress inequalities. The coefficient derivatives have a numerical bound, and the slope and stress tests now have explicit error allowances, but the radius that suffices for moment matching alone fails the slope test. The allowances give a conditional test for a reference schedule and leave its connection to a full Navier–Stokes solution open.

Use the supports and normalization of the [three-moment calculation](heat-profile-three-moment-matching.md). Write $`R=X_*`$, $`R_0=1244160000`$, and retain its hypotheses with $`R\ge R_0`$. Subscript $`0`$ below denotes the uncorrected reference fields. The interval runs from the correction patch to the end of the heat switch at $`y=1/2`$ in the terminal coordinate. OpenAI’s 8 September 2026 preprint states that a sufficiently large radius preserves the slope and stress margins there in Proposition A.7. We calculate numerical perturbation bounds and specify what reference margins they require. [Proposition A.7, pp. 139–140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=140)

## 1. Derivatives of the matching coefficients

**Computed bound.** With the maximum component norm, the fitted coefficients satisfy $`\lVert c\rVert_\infty\le43200/R`$ and $`\lVert c'\rVert_\infty\le151200/R`$, where the prime denotes differentiation in $`\eta`$.

In the heat edit, the uncorrected tail and radial cutoff are independent of $`\eta`$. The heat argument is $`Z=2(1-\eta^2)/X`$, so $`|\partial_\eta Z|\le4/X`$. The [heat derivative estimate](heat-profile-shear-and-cone.md) gives $`|\mathcal H'(Z)|\le h(1+h)`$. Differentiating the edit therefore bounds its absolute derivative by twice the earlier majorant for the absolute edit. Differentiating the quadratic heat moments also gives at most twice their earlier majorants, since the edited field is positive and at most the unedited field. This gives $`\lVert d'\rVert_\infty\le18/R`$ for the normalized mismatch $`d`$. The component bounds are $`8/R,8/R,18/R`$ in pressure, $`S`$ and angular order. These estimates also apply to absolute integrals over any part of the heat tail. [Heat switch and changes, (A.39)–(A.43) in OpenAI’s 8 September 2026 preprint](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139)

The moment equations are $`Bc+Q(c,c)=d`$. The symmetric bilinear map $`Q`$ is independent of $`\eta`$, and $`B'=FB`$ with $`F=\mathrm{diag}(f'/f,f'/f,0)`$ and $`|f'/f|\le1`$. The differentiated equation is

```math
(B+2Q(c,\cdot))c'=d'-F(d-Q(c,c)).
```

Here $`\lVert B^{-1}\rVert\,2\lVert Q\rVert\lVert c\rVert\le1/2`$ by the earlier bounds, so the inverse on the left has norm at most $`4800`$ by the geometric series. Also $`3(43200/R)^2\le(9/2)/R`$ for $`R\ge R_0`$. Thus the right side has norm at most $`(18+9+9/2)/R`$, giving the claimed derivative bound. At $`R_0`$ this is $`7/57600`$.

## 2. The logarithmic slope

**Computed bound.** On the patch, $`|\Delta l|\le1245024000/R`$. The sufficient slope test $`l\le-\lambda/2`$ there therefore passes for $`R\ge2490048000/\lambda`$. On the heat switch and through $`y=1/2`$, the earlier radius $`R\ge R_0`$ suffices for $`l\le-h/2`$.

For the patch, the [smooth-step estimate](../cycle-14.md) gives $`\lVert\sigma'\rVert_\infty\le18`$. The two transition strips in each bump are disjoint and the unnormalized integral is at least $`1/2`$, giving $`|\partial_x\beta_i|\le288`$ and $`|x\partial_x\beta_i|\le2880`$. With $`e_*`$ the amplitude at the patch start, this gives $`|\Delta E|/e_*\le86400/R`$ and $`|X\partial_X\Delta E|/e_*\le124416000/R`$. The edited field on the supports has $`E/e_*\ge7/64-1/14400>1/10`$. Using $`|X\partial_X\log E_0|\le1`$ there in the difference of logarithmic derivatives gives the stated slope bound. Between the patch and the heat switch the slope is unchanged.

For the heat switch choose $`\chi(y)=\sigma((y-1/5)/(3/10))`$, so $`|\chi'|\le60`$. The ratio of edited to unedited field is $`1-\chi(1-\mathcal H)`$, which is at least $`1/2`$. Both $`1-\mathcal H`$ and $`|X\partial_X\mathcal H|`$ are at most $`3h/X`$. The radial logarithmic derivative of the ratio therefore has magnitude at most $`366h/X\le h/4`$. The baseline has $`l\le-3h/4`$ on this collar by the [taper estimate](../cycle-44.md). At $`R_0`$ the patch bound is $`1+1/1440`$, above the allowed $`\lambda/2`$ even at $`\lambda=1/20`$. This failure concerns the available upper bound.

## 3. Stress errors along the entire interval

**Computed bounds.** Normalize $`\Delta I,\Delta S,\Delta\Pi`$ by $`e_*R^{3/2},e_*^2R,e_*^2`$, respectively. For the values and their first $`\eta`$ derivatives the bounds are

| Normalized error | Value bound times $`R`$ | Derivative bound times $`R`$ |
| --- | ---: | ---: |
| Angular moment | 777609 | 2721618 |
| $`S`$ and pressure, each | 259204 | 1490408 |

Indeed, write $`C=43200/R`$ and $`C'=151200/R`$ for the two coefficient caps. From the disjoint unit-mass bumps the integrals of the absolute edit and its parameter derivative, after division by $`e_*`$, are at most $`3C`$ and $`3C'`$. The angular weight is at most six, giving $`18C`$ and $`18C'`$. The baseline normalized field and its parameter derivative have magnitude at most one on the supports. The quadratic half-square error is bounded by $`(1+C)`$ times the absolute normalized edit. Its derivative is bounded by the absolute normalized edit plus $`(1+2C)`$ times the absolute normalized edit derivative. Since $`C\le1`$, integration gives $`6C`$ and $`3C+9C'`$. The pressure weight is smaller. Add the heat partial-integral bounds $`9/R,18/R`$ in the angular row and $`4/R,8/R`$ in each other row. The forward pressure uses the same axis datum. The axial field, $`M`$, $`J`$, and $`W`$ are unchanged. [Moment and stress formulas (4.15)–(4.16) in OpenAI’s 8 September 2026 preprint](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28)

Take baseline lower bounds $`E_0/e_*\ge m>0`$, $`Q_{s,0}\ge q_0>0`$, $`a_0\ge a_{\min}>0`$, and upper bounds $`|Q_{s,0}+W|\le K`$, $`|b_{s,0}|\le B`$, $`|w_0|\le V`$, $`|a_0-2|\le A_2`$. Write $`p=86400/(mR)`$, which bounds $`|\theta|=|\Delta E/E_0|`$ on the interval. On the heat region the amplitude comparison from the three-moment calculation gives the smaller absolute bound $`2e_*/R`$. Put

```math
q_e=2(2138418/(mR)+Kp),\quad
a_e=2490048000/R,\quad b_e=2Bp.
```

For $`p\le1/4`$ the formulas (4.11) and (4.16) of OpenAI’s 8 September 2026 preprint give $`|\Delta a|\le a_e`$, $`|\Delta b_s|\le b_e`$, and $`|\Delta Q_s|\le q_e`$. In the angular formula the numerator change is $`(1-h)\Delta I-D\eta\partial_\eta\Delta I`$, with normalized bound $`2138418/R`$. Its original denominator $`XH_0`$ is at least $`m e_*R^{3/2}`$, and the edited denominator changes by the factor $`1+\theta`$. In the axial formula the normalized bound $`|\Delta N_s|/e_*^2\le4017632/R`$ uses $`4h\le1`$, $`4A\le3`$ and $`X\ge R`$. If additionally $`q_e/q_0\le1/4`$, the product $`EQ_s`$ remains at least half its original value. The ratio $`w=N_s/(EQ_s)`$ then changes by at most

```math
w_e=2\left(\frac{4017632 e_*}{m q_0 R}+V\left(p+\frac{5q_e}{4q_0}\right)\right).
```

**Conditional stress test.** Suppose the baseline has positive margins $`M_1`$ and $`M_2`$ in the two tests (A.24) in OpenAI’s 8 September 2026 preprint. Put $`P=Bw_e+(V+w_e)b_e`$ and require $`a_e<a_{\min}`$. The first margin stays positive if $`M_1>a_e+P`$. The second stays positive if $`M_2`$ exceeds

```math
2P+\frac{(2B+b_e)b_e}{a_{\min}-a_e}+\frac{B^2 a_e}{a_{\min}(a_{\min}-a_e)}
+a_e(V+w_e)^2+A_2(2V+w_e)w_e.
```

The terms bound, in order, the changes of $`2b_sw`$, $`b_s^2/a`$ (numerator and denominator), and $`(a-2)w^2`$ (the two factors). [Shear (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Two margin tests (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

For an arithmetic example take $`R=10^{12}`$, $`\lambda=1/40`$, $`m=q_0=1/10`$, and $`K,B,V,e_*,a_{\min},A_2`$ all equal to one. Both denominator tests pass and $`a_e,b_e,w_e<1/400`$. The first margin loss is below $`1/100`$ and the second below $`1/32`$. If the baseline supplies margins $`1/4`$ and $`1/4`$, both survive and the slope allowance passes. These are test inputs for the inequalities. The value $`m=1/10`$, for example, has not been established for the whole modeled interval at that schedule. At $`R_0`$ the same inputs fail the slope allowance and the test $`q_e/q_0\le1/4`$.

**Open in these notes.** The tests require numerical baseline floors and margins simultaneously on the whole interval, along with its earlier schedule conditions. The compact-interval statement in Proposition A.7 of OpenAI’s 8 September 2026 preprint uses qualitative bounds there. The slope estimates above apply to the two edited regions, and the stress error allowances cover the entire interval. A full numerical certificate would still have to supply the baseline constants and any required physical cone threshold in addition to (A.24). [Comparison through the heat switch, p. 140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=140)

## Reproduce the arithmetic

The [rational check](../computations/check_heat_correction_derivatives.py) tests the numerical bounds and both conditional margins. The second command changes only the radius and exits with status 1.

~~~sh
python -B computations/check_heat_correction_derivatives.py
python -B computations/check_heat_correction_derivatives.py --matching-radius
~~~
