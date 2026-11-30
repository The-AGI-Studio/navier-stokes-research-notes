# Three moment corrections for the terminal heat profile

We tested whether three separated corrections can restore the three quantities altered by the heat replacement in the September reference model. At the tested radius, the bound on the correction matrix and the size of the heat error give sufficient room for exact matching in the model. The calculation takes the preceding reference schedule as an input and leaves the stress margins after the correction and the comparison with a full Navier–Stokes solution open.

OpenAI’s 8 September 2026 preprint uses three smooth corrections and states exact restoration for sufficiently large radius in Proposition A.7. We give a sufficient numerical radius for its three moment equations, conditional on the preceding stages. The norm used here is the maximum of the absolute components, with its induced matrix norm, and all bounds are uniform for $`-1\le\eta\le1`$. [Proposition A.7, pp. 139–140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139)

## The three correction supports

**1. Cited setup.** Use the intermediate and exterior stages of Proposition A.4 in OpenAI’s 8 September 2026 preprint, with $`0<\lambda\le1/20`$, $`0<h\le\lambda/1000`$, and the [terminal taper with $`c_o=1/100`$](../cycle-44.md). Let $`X_*`$ be the start of the second reserved patch, $`x=X/X_*`$ and $`f(\eta)=1/(1+\eta^2)`$. On this patch the original swirl profile is $`E=e_* f(\eta)x^{-1/2-\lambda}`$, with $`e_*>0`$ and axial velocity $`U=0`$. The patch has logarithmic length five, so $`1<x<e^5`$. The intervals $`[2,3]`$, $`[5,6]`$ and $`[9,10]`$ all lie inside it. [Stage lengths, (A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Normalization, (A.43)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139)

For each left endpoint $`a=2,5,9`$, take the bump proportional to $`\sigma(8(x-a)-1)\sigma(8(a+1-x)-1)`$, with proportionality chosen to give integral one. Here $`\sigma`$ is the smooth step from zero to one in (A.5) of OpenAI’s 8 September 2026 preprint. Before normalization this product is one on $`[a+1/4,a+3/4]`$ and vanishes outside $`[a+1/8,a+7/8]`$. Thus $`0\le\beta_i\le2`$, $`\int\beta_i^2\le2`$, and the supports are disjoint. The swirl edit is $`e_*\sum_i c_i(\eta)\beta_i(x)`$. [Smooth step, (A.5)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129)

## The inverse and quadratic bounds

**2. Computed bounds.** Let $`B`$ be the derivative of the three normalized moment changes from (A.43), and $`Q`$ the bilinear map giving their quadratic part. The bounds used below are

```math
\lVert B^{-1}\rVert_\infty<2400,
\qquad \lVert Q\rVert_\infty\le3.
```

In (A.43) of OpenAI’s 8 September 2026 preprint the weights for the pressure, $`S`$ and angular rows are $`f x^{-3/2-\lambda}`$, $`-f x^{-1/2-\lambda}`$ and $`\sqrt2\,x^{1/2}`$. Each matrix entry is its row weight integrated against its column bump. Divide the rows by $`f,-f,\sqrt2`$, respectively, to form $`M`$. For a sample point $`x_i`$ in each support, factor $`x_i^{-3/2-\lambda}`$ out of column $`i`$. The remaining rows are the evaluations of $`1,x,g(x)=x^{2+\lambda}`$. Their determinant is

```math
(x_2-x_1)(x_3-x_1)(x_3-x_2)\,g[x_1,x_2,x_3],
```

where the last factor is the second divided difference. Subtract the interpolating quadratic from $`g`$ and apply Rolle’s theorem twice at its three zeros. Its leading coefficient is $`g''(\xi)/2`$ for some $`\xi\in(x_1,x_3)`$. Since $`g''(x)=(2+\lambda)(1+\lambda)x^\lambda\ge2`$, the divided difference is at least one.

The gaps are at least $`2,6,3`$ in the displayed order. On all three intervals $`x^{-\lambda}\ge7/8`$, since $`10(7/8)^{20}<1`$. The square roots at the three upper endpoints are at most $`2,3,4`$, respectively. Hence the determinant of the sampled columns before factoring is bounded below by

```math
\frac{36(7/8)^3}{(3\cdot2)(6\cdot3)(10\cdot4)}=\frac{343}{61440}.
```

Multilinearity gives the determinant of $`M`$ as the integral of this sampled determinant against the product of the three unit-mass bumps. In $`M`$ the respective entry caps for the nonnegative rows are $`1/2,1,4`$. The absolute value of a two-row minor is at most the product of those two caps, since it is a difference of two nonnegative products. Each adjugate row therefore has sum of absolute values at most $`4+2+1/2=13/2`$. Restoring the three row factors contributes at most two to the inverse norm, since $`f\ge1/2`$. This gives $`\lVert B^{-1}\rVert_\infty\le798720/343<2400`$.

In the normalized pressure and $`S`$ rows the quadratic weights are $`1/(2x)`$ and $`-1/2`$, respectively. The angular row is linear. Products of distinct bumps vanish, so those two bilinear row bounds are $`3/2`$ and $`3`$, using $`x\ge2`$ and $`\int\beta_i^2\le2`$. This gives the claimed $`Q`$ bound. The other two moments, $`M`$ and $`J`$, are unchanged because the axial velocity is zero on both edited regions. [Moment definitions, (4.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Linear and quadratic moment terms, pp. 139–140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=140)

## A numerical test for exact matching

**3. Computed bound.** On a reference schedule with the stated inputs and $`X_*\ge1244160000`$, the three pointwise matching equations satisfy the sufficient smallness condition of Lemma A.2 in OpenAI’s 8 September 2026 preprint. For an additional radius restriction on such a schedule one may impose $`X_R\ge1244160000`$, since $`X_R<X_*`$. The coefficient bound at the test radius is $`\lVert c\rVert_\infty\le1/28800`$. [Lemma A.2, pp. 127–128](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127) · [Patch ordering, Lemma 4.8](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=35)

Let $`X_K=e^{1/5}X_{\mathrm{tail}}`$, $`s=X_K/X_*>1`$, $`A=1/2+h`$, and $`e_K=E_{\mathrm{pow}}(X_K)`$. At $`\eta=0`$, the stage definitions in §A.2 of OpenAI’s 8 September 2026 preprint give $`\sqrt{X_K}E_{\mathrm{cl}}(X_K,0)\le\sqrt{X_*}e_*`$. To see this endpoint comparison, the intermediate and pulse stages have slope $`l=-\lambda`$ for $`\log(\sqrt{2X}E)`$. During interpolation, (A.10) decreases the extra amplitude factor. The two corrections in (A.11) preserve the plateau endpoints. The exterior ramps, hold and terminal taper have $`l<0`$. Thus the comparison through the plateau uses its two endpoints. At $`X_K`$ the reference equals $`e_K f_o(1/5)`$ with $`f_o\ge1/2`$, so $`m\sqrt{s}\le2`$ for $`m=e_K/e_*`$. [Profile stages, (A.9)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

The [heat estimate](heat-profile-shear-and-cone.md) gives $`0\le 1-\mathcal H(Z)\le h(1+h)Z`$. For $`u=X/X_K\ge1`$, the reference obeys $`E_{\mathrm{cl}}\le e_K u^{-A}`$. The cutoff in (A.39) of OpenAI’s 8 September 2026 preprint takes values in $`[0,1]`$, and the heat argument has $`0\le Z\le2/X`$. Writing $`b=2h(1+h)\le3h`$, we get

```math
0\le E_{\mathrm{cl}}-E_{\mathrm{heat\;edit}}\le b e_K X_K^{-1}u^{-A-1}.
```

Both fields are positive. The difference of their squares is therefore at most twice this error times $`E_{\mathrm{cl}}`$. Integrating the three weights from (A.40)–(A.42) of OpenAI’s 8 September 2026 preprint and dividing by the moment scales in (A.43) gives

```math
|d_p|\le\frac{b m^2}{X_K(2A+1)},\qquad
|d_S|\le\frac{b m^2 s}{2A X_K},\qquad
|d_I|\le\frac{\sqrt2\, b m s^{3/2}}{h X_K}.
```

The three integrals from $`u=1`$ to infinity have values $`1/(2A+1),1/(2A),1/h`$. The pressure and $`S`$ terms are each bounded by $`4/X_*`$ using $`b<1`$, $`m\sqrt s\le2`$ and $`s>1`$. The angular term is at most $`6\sqrt2/X_*<9/X_*`$. This gives $`d_0=\sup_\eta\max(|d_p|,|d_S|,|d_I|)\le9/X_*`$. [Heat moment changes, (A.39)–(A.43)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139)

With the stated inverse and quadratic bounds the test is $`8\cdot2400^2\cdot3\cdot d_0\le1`$. At $`X_*=1244160000`$ it passes with the discrepancy cap $`1/138240000`$. Lemma A.2 in OpenAI’s 8 September 2026 preprint then supplies the small solution of the three exact moment equations, with coefficient cap $`2\cdot2400\cdot9/X_*\le1/28800`$ and smooth dependence on $`\eta`$. This coefficient cap also preserves positivity on the supports, where $`E_{\mathrm{cl}}/e_*\ge7/64`$ and the added bump term has magnitude at most $`1/14400`$. The estimates here use the small-solution conclusion of the cited lemma. [Local solvability, Lemma A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127)

At half the test radius, $`X_*=622080000`$, the same upper certificate is two and fails the sufficient test. The calculation leaves matching at that smaller radius undecided; the actual discrepancies can be below the caps.

**4. Open in these notes.** We have a numerical radius for the three moments given the preceding reference stages. A fully specified joint schedule would also have to establish the earlier parameters and check the slope and both stress margins after this correction. That check needs quantitative derivative bounds on the bumps, the discrepancy, and the correction's effect on the stress. Passage from the model to an exact Navier–Stokes solution stays open here. [Stress transfer, Proposition A.7, p. 140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=140)

## Arithmetic appendix

The [exact-rational check](../computations/check_heat_profile_three_moments.py) checks the numerical bounds and the half-radius control. Run these commands from the repository root. The second exits with status 1.

~~~sh
python -B computations/check_heat_profile_three_moments.py
python -B computations/check_heat_profile_three_moments.py --half-radius
~~~
