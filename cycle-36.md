# Cycle 36 · Fit the swirl corrections and preserve decay

We tested whether two small changes to the swirl in the September reference model can match both target quantities without undoing the radial decay. The estimates meet both requirements at the same settings as the earlier pulse and plateau calculations. This checks one correction in the model, while the stress margin through the correction and the full fluid equations still need separate work.

## Use one schedule for both tests

Keep the [Cycle 16](cycle-16.md) taper, amplitude $`P`$, decay $`\lambda=2^{-n}`$ with $`n=4(6B+28)`$, and $`h=\lambda/(1000P)`$, where $`B`$ is the size parameter defined in that cycle. In particular, $`0<\lambda\le2^{-80}<1/20`$. Use the interpolation length $`T_f=180`$ from [Cycle 35](cycle-35.md). In its 8 September 2026 preprint, OpenAI uses (A.10) to remove the parameter dependence of the unedited swirl, and (A.11) to correct its angular moment and keep the pressure integral unchanged. Use the width $`3/10`$ and center spacing $`2`$ of those corrections. [Preprint, reference stages (A.6)–(A.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, normalized correction equations](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

Reset $`y=0`$ at the start of the uniform plateau, after interpolation. Write $`T=30\log(1/\lambda)`$ for its length and $`y_1=T-3`$ for the first bump center. Use $`v=y-y_1`$ in the normalized equations. The bumps are $`b(v)`$ and $`b(v-2)`$, where $`b`$ is the nonnegative unit-integral rescaling of the smooth-step derivative to $`[-3/20,3/20]`$. [Cycles 14](cycle-14.md) and [18](cycle-18.md) give $`\lVert b\rVert_\infty\le60`$ and $`\lVert b'\rVert_\infty<16000`$. Thus these values bound the sum of the absolute bump values and the sum of the absolute derivatives, respectively, since the supports are disjoint.

Write $`g=c_1b(v)+c_2b(v-2)`$ for the relative edit. Put $`r=I/(XH)`$, $`s=1-\lambda`$ and $`t=-1-2\lambda`$. On the unedited plateau $`XH`$ grows at rate $`s`$ and $`E^2`$ decays at rate $`t`$. Normalize the angular equation by $`XH`$ at $`y_1`$ and the pressure equation by $`2E^2`$ there. With $`d=1/s-r(y_1)`$ from the unedited plateau, the exact two equations are
```math
\int e^{sv}g(v)\,dv=d,\qquad
\int e^{tv}\big(g(v)+g(v)^2/2\big)\,dv=0.
```
The first right hand side follows by propagating $`r-1/s`$ from $`y_1`$ to the end and undoing that exponential factor with the normalization. The second follows by expanding the square of $`E(1+g)`$. The bump supports avoid both endpoints.

## Bound the inverse and its quadratic term

Let $`\mu_u=\int e^{uv}b(v)\,dv`$, $`A=e^{2s}`$ and $`D=e^{2t}`$. The matrix in the two equations is the one in (A.1) of OpenAI’s 8 September 2026 preprint, with rows $`(\mu_s,\mu_s A)`$ and $`(\mu_t,\mu_t D)`$. On the bump, $`\lvert uv\rvert\le33/200<1/5`$ for $`u=s,t`$, so $`4/5\le\mu_u\le5/4`$ by elementary exponential bounds. Since $`0<D<1`$ and $`2s\ge19/10`$, $`A-D\ge19/10`$. The inverse row sums are bounded by
```math
\frac54\left(1+\frac{2D}{A-D}\right)\le\frac{195}{76}<3,
\qquad \frac{5/2}{A-D}\le\frac{25}{19}<3.
```
The matrix is independent of $`\eta`$ in these normalized equations. Hence its operator norm after inversion is at most 3 both in the maximum norm and in the $`C^1`$ norm that takes the maximum over components and derivative orders. [Preprint, (A.1)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127)

The quadratic pressure term has associated bilinear map $`(c,\widetilde c)\mapsto\tfrac12\int e^{tv} g_cg_{\widetilde c}\,dv`$. The first row is linear. Disjoint supports and $`b^2\le60b`$ give the bilinear norm bound $`\tfrac12\cdot60\mu_t(1+D)\le75`$. One parameter derivative allows a factor 2 by the product rule, so the $`C^1`$ bilinear norm bound is 150.

## Bound the incoming discrepancy

For the angular moment, OpenAI’s 8 September 2026 preprint uses $`r'+(1+l)r=1`$. The ideal inner profile has $`r=5/8`$. From there through the end of interpolation the unedited logarithmic slopes satisfy $`1+l\ge17/20`$, since $`l\ge-\lambda-1/10`$. Nonnegativity and scalar comparison give $`0<r\le20/17<2`$. Before interpolation $`r`$ is independent of $`\eta`$ because the factor $`f(\eta)`$ cancels from $`I/(XH)`$. During interpolation $`l=-\lambda+\vartheta_f'(\log 2-J_0)`$, where $`J_0=\log(1+\eta^2)`$ and $`\lvert J'_0\rvert\le1`$. Thus $`\lvert l_\eta\rvert\le18/T_f=1/10`$. Differentiating the scalar equation and using the same damping gives $`\lvert r_\eta\rvert\le (1/10)\cdot2/(17/20)=4/17`$ at the beginning of the uniform plateau. [Preprint, angular moment evolution and interpolation](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131) · [Preprint, (A.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

The value discrepancy at the beginning of that plateau is at most 2 because $`0<r<2`$ and $`1/s<2`$. Both it and its first parameter derivative decay by $`e^{-s(T-3)}=e^{3s}\lambda^{30s}`$. Using $`e^3<27`$ and $`30s\ge28`$, the discrepancy vector $`(d,0)`$ obeys
```math
\lVert(d,0)\rVert_{C^1}\le54\lambda^{28}.
```

## Test the fit and decay together

Applying the sufficient inequalities of [Cycle 35](cycle-35.md) with inverse norm 3 and both quadratic norms at most 150 gives a contraction budget at most $`583200\lambda^{28}`$ and a coefficient bound $`\lVert c\rVert_{C^1}\le324\lambda^{28}`$. This invokes Lemma A.2 of OpenAI’s 8 September 2026 preprint for the existence of the small correction. The height budget is at most $`38880\lambda^{28}`$ and the slope budget after division by $`\lambda`$ is at most $`20736000\lambda^{27}`$. All three are below 1 at the chosen schedule. Even replacing $`\lambda`$ by $`1/20`$ and retaining just five, four and six powers, respectively, bounds them by $`729/4000`$, $`243/1000`$ and $`81/250`$. [Preprint, Lemma A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127)

The same small correction fits the two normalized moments and satisfies $`\lVert g\rVert_\infty\le1/2`$, $`\lVert g'\rVert_\infty\le\lambda/4`$. Thus the edited swirl is positive and its logarithmic slope remains at most $`-\lambda/2`$. The comparison for $`Q_s`$ throughout the two supports, bounds at further derivative orders if needed, and the transfer to a full solution remain outside this computation.

## Reproduce the arithmetic and the failed inverse cap

Under the test right hand side $`(0,1)`$, the magnitude of the first component after applying the inverse is $`A/[\mu_t(A-D)]>1/\mu_t\ge4/5`$. Thus a proposed inverse cap of $`3/4`$ fails even though a cap of 3 works. The test changes the proposed cap for this matrix and uses a separate right hand side. The [reproducer](reproduce_cycle_36.py) checks the rational bounds and exits 1 for the smaller cap.

~~~sh
python reproduce_cycle_36.py
python reproduce_cycle_36.py --failing-control
~~~
