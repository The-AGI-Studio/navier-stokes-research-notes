# An explicit shear bound for the terminal heat profile

We tested how far out the September heat-profile model must be for its two stress inequalities to hold on the last part of the taper. At rescaled squared radius $`X\ge16`$, the angular stress is positive and the second inequality holds with a large margin. The calculation is conditional on the model’s exact moment matching and leaves its comparison with a full Navier–Stokes solution open.

## 1. Hypotheses and cited formulas

Use the last unit $`2\le y<3`$ of [the terminal heat profile](heat-profile-terminal-stress.md), with the same exact moment and regular-axis hypotheses. Let $`h`$ be positive with $`h\le1/20000`$, let $`|\eta|\le1`$, and write $`d=1-\eta^2`$ and $`Z=2d/X`$. The radius $`X=r^2/(2q)`$ is the rescaled squared radius, so $`X\ge16`$ means $`r^2\ge32q`$. The taper $`f`$ has $`0\le f'/f\le9h/50`$ by [the return-ramp calculation](../cycle-44.md), where the prime is a derivative in the logarithmic radius $`y`$.

For OpenAI’s 8 September 2026 preprint, Lemma A.6 gives the heat factor
```math
\mathcal H(Z)=\frac{1}{\Gamma(1+h)}
 \int_0^\infty e^{-v}v^h(1+Zv)^{-h}\,dv .
```
The same preprint’s (A.56) gives the angular shear coefficient $`a=2+2h+2Z\mathcal H'(Z)/\mathcal H(Z)-2f'/f`$. The other shear coefficient $`b_s`$ is zero on the collar. [Heat factor and derivatives, (A.32)–(A.35)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=138) · [Shear and cone, (A.56)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=143)

## 2. Heat slope at an explicit radius

**Computed bound.** For $`X\ge16`$,
```math
0\le-\frac{Z\mathcal H'(Z)}{\mathcal H(Z)}
\le h\frac{400020000}{3199979999}<\frac h7.
```

In (A.34) of OpenAI’s 8 September 2026 preprint, the formula for $`-\mathcal H'`$ has an integrand with the factor $`(1+Zv)^{-h-1}\le1`$. The remaining integral is $`\Gamma(2+h)`$, so $`0\le-\mathcal H'(Z)\le h(1+h)`$ for $`Z\ge0`$. Integration from zero, with $`\mathcal H(0)=1`$, gives $`\mathcal H(Z)\ge1-h(1+h)Z`$. On the stated interval, put $`m=(1+h)Z`$. Since $`Z\le1/8`$,
```math
m\le\frac{20001}{160000},\qquad
1-hm\ge\frac{3199979999}{3200000000}>0.
```
Thus the normalized loss per unit $`h`$ is at most $`m/(1-hm)\le400020000/3199979999`$. The taper can contribute a further loss of at most $`9h/50`$. Substitution in $`a`$ yields
```math
2+\frac{237}{175}h<a\le2+2h,\qquad
\frac{237}{175}=2-\frac27-\frac9{25}>\frac43.
```
Both lower bounds are strict because the rational upper cap for the heat loss is strictly below $`1/7`$. [Heat-factor derivative, (A.34)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=138)

## 3. Both stress inequalities

**Computed comparison.** With $`b_s=0`$ we have $`v_s=a>2`$. Lemma 4.5 of OpenAI’s 8 September 2026 preprint writes the two inequalities as $`P_c>v_s`$ and $`(v_s-2)J_c^2<2(P_c-v_s)^2`$. By (4.23) of that preprint, $`P_c-v_s=T_{0,\theta}/F`$ and $`J_c=T_{0,z}/F`$, with $`F>0`$. The physical pair $`(T_\theta,T_z)`$ is a common positive multiple of the profile pair. Thus the first test is $`T_\theta>0`$, and after division the second is
```math
(a-2)\left(\frac{T_z}{T_\theta}\right)^2<2 .
```
The [terminal heat-profile calculation](heat-profile-terminal-stress.md) gives $`T_\theta>0`$ on $`2\le y<3`$. There $`|T_z/T_\theta|<10^{-31}`$, so the left side is less than $`10^{-66}`$, using $`a-2\le2h\le1/10000`$. The comparison uses the physical stress ratio, including radial viscosity. [Lemma 4.5 and (4.23)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=31) · [Stress-coordinate inequalities](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=32)

## 4. Failing control and remaining scope

At the test radius $`X=8`$, use the largest permitted $`h=1/20000`$ and take $`\eta=0`$, so $`Z=1/4`$. The same upper-bound calculation gives $`400020000/1599979999`$ per unit $`h`$, which exceeds $`1/4`$. The calculation therefore fails to certify the quarter-margin at that smaller radius. This comparison is about the upper bound and leaves the value of the actual logarithmic derivative at that radius undetermined.

The strict angular inequality holds on the stated interval before the endpoint, where the stresses vanish. The quantitative joint choice of the preceding matching parameters, the stronger endpoint factorization and the comparison with a solution stay outside this calculation.

## Arithmetic appendix

The [Python check](../computations/check_heat_profile_shear.py) repeats the rational comparisons from the repository root. The radius-eight command exits with status 1.

~~~sh
python -B computations/check_heat_profile_shear.py
python -B computations/check_heat_profile_shear.py --radius-eight
~~~
