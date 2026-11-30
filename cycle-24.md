# Cycle 24 · Bound the curvature of the pulse-end corrections

We tested how sharply the two end corrections in the September reference model can bend. We bounded their curvature and found that their effect on one approximation error is below one thirty-billionth if a separate estimate of the surrounding swirl holds. This controls one error in the reference model, while the angular estimate and the full stress comparison still need separate checks.

## Curvature of the prescribed shape

OpenAI’s 8 September 2026 preprint chooses rescaled copies of its smooth-step derivative for the correction bumps and gives the two axial end bumps width $`3/10`$ in log radius $`y`$. With width $`d=3/10`$ and center $`y_i`$, use the unit-integral normalization $`\beta_i(y)=d^{-1}\sigma'((y-y_i)/d+1/2)`$. The normalization can be absorbed into each fitted coefficient, as in [Cycle 20](cycle-20.md). The two supports are disjoint since the centers are two log-radius units apart. [Preprint, smooth step and choice of bumps](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, the axial pulse](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

For $`0<t<1`$ write $`g=(1-t)^{-2}-t^{-2}`$ and $`p=\sigma(1-\sigma)`$, so that $`\sigma`$ is the logistic function of $`g`$. Differentiating three times gives
```math
\sigma'''=p\big[(1-6p)(g')^3+3(1-2\sigma)g'g''+g'''\big].
```
Here $`p\le1/4`$ and both $`|1-6p|`$ and $`|1-2\sigma|`$ are at most one. The third derivative is symmetric about $`1/2`$ and vanishes outside $`[0,1]`$.

- For $`1/3\le t\le1/2`$, [Cycle 18](cycle-18.md) bounds $`|g'|\le70`$ and $`|g''|\le582`$. Directly $`|g'''|\le24(243+32)=6600`$. Hence $`|\sigma'''|\le(70^3+3\cdot70\cdot582+6600)/4=117955`$.
- For $`0<t\le1/3`$ let $`v=t^{-2}\ge9`$. Then $`|g'|\le(9/4)v^{3/2}`$, $`|g''|\le(51/8)v^2`$, $`p\le e^{-3v/4}`$, and $`|g'''|=24(v^{5/2}+(1-t)^{-5})\le25v^{5/2}`$. After factoring out $`v^{9/2}`$, the three terms inside the square brackets are bounded in absolute sum by $`(9/4)^3+3(9/4)(51/8)/9+25/81<17`$. Since $`v^{9/2}\le v^5/3`$ and $`e^{3v/4}\ge(3v/4)^5/120`$, we get $`|\sigma'''|\le696320/243<3000`$.

These give $`\|\sigma'''\|_\infty\le118000`$. Differentiating the normalization twice gives the shape curvature bound
```math
\|\partial_y^2\beta_i\|_\infty\le118000\,d^{-3}
=\frac{118000000}{27}<4400000.
```

## Carry the bound into the Taylor error

Use the scale restriction of [Cycle 22](cycle-22.md), which implies $`\lambda\le2^{-40}`$, and let $`Z=e^{-3/(5\lambda)}`$. On this interval $`\lambda\log(1/\lambda)`$ is increasing and is at most $`40\cdot2^{-40}`$, since $`\log 2<1`$. Thus Cycle 22 gives $`|A_b'|\le9500\cdot2^{-40}<1/100`$. By Cycle 20, $`|c_i|\le1384Z`$ and $`|c_i'|\le40(1+28\cdot 9500\cdot 2^{-40})Z<41Z`$ along the fitted root.

Put $`K=4400000`$, and write $`R_{\rm end}=c_1\beta_1+c_2\beta_2`$ for the end corrections. The disjoint supports imply $`\|\partial_y^2 R_{\rm end}\|_\infty\le1384KZ`$ and $`\|\partial_\eta\partial_y^2 R_{\rm end}\|_\infty\le41KZ`$. These are respectively $`6089600000Z`$ and $`180400000Z`$. In the exponential average of (A.28) of OpenAI’s 8 September 2026 preprint, [Cycle 18](cycle-18.md) bounds the Taylor errors by $`64\lambda^2`$ times the curvature in $`\xi=\lambda y`$. Two derivatives in $`\xi`$ introduce $`\lambda^{-2}`$. Thus the end corrections contribute at most $`389734400000Z`$ to the Taylor error in the average and $`11545600000Z`$ to its first parameter derivative. The inherited initial-value term is separate. [Preprint, (A.28)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=135)

## Conditional contribution to the stress ratio

Keep the condition from Cycle 18 that the angular approximation error is at most $`(\lambda+c_\eta)/4`$, where $`c_\eta=D\eta J_0'`$. Under this condition the part of the stress ratio $`w=N_s/(EQ_s)`$ due to the Taylor error is bounded by $`192\lambda M_2+(320/7)\lambda^{3/2}M_{2,\eta}`$, with the two curvature norms in $`\xi`$. For the end terms this is bounded by
```math
192(1384K)\frac{Z}{\lambda}+\frac{320}{7}(41K)\frac{Z}{\sqrt\lambda}
\le 2^{45}\lambda^2\le2^{-35}.
```
The inequality uses $`Z\le(250/9)\lambda^3`$ from the cubic exponential term and $`\lambda^{5/2}\le\lambda^2`$. The exact combined constant before rounding is $`2060537600000000/63<2^{45}`$.

The main pulse contributes at most $`98016/5`$ to $`M_2`$ and $`16336/100`$ to $`M_{2,\eta}`$, by the shape curvature from Cycle 18 and the fitted rate above. Its contribution to the ratio through the Taylor error is at most $`2^{22}\lambda`$, since $`192(98016/5)+(320/7)(16336/100)=26398976/7<2^{22}`$. The main and end contributions together are below $`2^{-17}`$ under the same angular condition. This calculation leaves the angular approximation in (A.29) and the non-Taylor terms in (A.30) of OpenAI’s 8 September 2026 preprint to be quantified for the cone test. [Preprint, (A.29)–(A.30)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## Exact arithmetic and a rejected control

~~~sh
python reproduce_cycle_24.py
python reproduce_cycle_24.py --failing-control
~~~

At the center $`t=1/2`$ of the prescribed step, $`p=1/4`$, $`g'=32`$, $`g''=0`$ and $`g'''=1536`$. The same formula gives $`\sigma'''(1/2)=-3712`$, so the unit-mass bump’s curvature magnitude there is $`3712000/27`$, about 137,481. The [script](reproduce_cycle_24.py) checks the rational constants and rejects a proposed curvature cap of 135,000 with exit 1. This control is at an exact point of the chosen shape.
