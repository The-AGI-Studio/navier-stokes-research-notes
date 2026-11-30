# Cycle 7 · Carry the model’s shear bound outwards

We checked whether a lower limit on shear at the edge of the model’s inner region stays valid as the calculation moves outward. It does under the stated source and slope bounds, and a test with a weaker source falls below the limit. This checks one step in a model of the flow and leaves open whether the full fluid construction meets the assumptions needed for breakdown.

30 November 2026. **Exact-arithmetic computation.** [Start here](summary.md) · [Cycle 5](cycle-05.md) · [Cycle 6](cycle-06.md)

## The first comparison in Lemma B.4

In its 8 September 2026 preprint, OpenAI uses Lemma B.4 and equations (B.23)–(B.25) to carry the inner profile’s shear into a reference continuation. This cycle takes the source and slope inputs of that preprint as hypotheses and reproduces the first scalar comparison on the azimuthal region $`\chi>0.99`$. It also takes the starting value $`p_{1,r}(X_0)>2.3`$ from the azimuthal endpoint argument, which Cycle 5 recovered conditionally on the two component errors. [OpenAI preprint, Proposition B.3 and Lemma B.4, pp. 150–151](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=150)

Write $`p=p_{1,r}`$, $`x=X/X_0`$ and $`y=\log x`$ with $`X_0=4/\Lambda`$. At fixed $`\eta`$, $`\chi`$ is constant in $`x`$. Use $`L>0`$, $`S_{q,r}\ge(47/50)L\Lambda\chi+12/5`$, and $`l_r\le1`$. On the interval where $`p`$ is positive, the differential equation in (B.25) gives a comparison after dropping the positive constant contribution from the source.

```math
\frac{dp}{dy}+p
=\frac{XS_{q,r}}{L}+(1-l_r)p
\ge \frac{94}{25}\chi x.
```

Multiplication by $`x`$ and integration give the lower bound for $`x\ge1`$ on the stated reference interval. Positivity continues throughout that interval by this same inequality up to any putative first zero, since the lower bound stays positive there.

```math
p(x)\ge\frac{p(1)}x+A(x-x^{-1}),\qquad A=\frac{47}{25}\chi.
```

Put $`P=23/10`$. With the weakest comparison input $`p(1)=P`$, the excess over the target is $`(x-1)[A(x+1)-P]/x`$. The exact bound $`A\ge4653/2500`$ gives $`2A-P\ge889/625>0`$. Thus the comparison is above the target for every $`x>1`$ in the reference interval. At $`x=1`$ the original starting value is already strictly above it. The positive $`p`$ also makes the contribution $`p_{2,r}^2/p`$ nonnegative on this region.

**Failed attempt.** Keep the synthetic initial shear $`p(1)=231/100`$ and the test point $`x=11/10`$ fixed. Replacing the integrated source coefficient by $`A=1`$ makes the lower comparison $`126/55`$, which is $`1/110`$ below the target. This is an exact failure of the weakened comparison, with no inference about the actual reference profile. The [script](check_reference_shear.py) exits 0 for the published coefficient floor and exits 1 with `--negative` for the weakened one.

## What the lane has reproduced

For OpenAI’s 8 September 2026 preprint, the computations now cover the scalar floor in (B.11), the azimuthal derivative bound in Proposition B.3, a sufficient error budget for the azimuthal part of (B.19), the conversion from a coefficient bound to that budget, and this first scalar comparison from Lemma B.4. The last three steps use stated inputs. The calculations leave the actual (B.13) error constant, the complementary axial region, the source and cutoff estimates for Lemma B.4, and the rest of the continuation and solution construction unchecked. Cycle 2’s separate source audit traces forcing requirements through the September Lean definitions and supplies source correspondence for those requirements. [Cycles 2–6](summary.md) · [OpenAI preprint, Appendix B](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=144)
