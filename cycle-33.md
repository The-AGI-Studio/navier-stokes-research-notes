# Cycle 33 · Carry the shear error into the pulse tests

We checked whether the difference between the actual shear factor in the September reference model and its simpler approximation could upset either of the two pulse stress tests. The written calculation keeps both tests inside their limits for the chosen reference pulse, and a separate example shows how a larger error can make a test fail. This checks one stage of the model, leaving the later matching and full fluid equations outside the calculation.

## Bound the shear error

In its 8 September 2026 preprint, OpenAI defines the shear factors in (4.11) by $`a=2-2l`$ and $`b_s=2D_XU/E`$, where $`D_X=X\partial_X`$ and $`l=D_X\log(\sqrt{2X}E)`$. The same preprint sets $`l=-\lambda`$ and $`U=ER_b`$ on the reference pulse. Put $`R=R_b`$ and $`\xi=\lambda y`$, with $`y=\log(X/X_{\rm in})`$ and $`X_{\rm in}`$ the pulse entrance. Then $`D_X=\partial_y`$ and $`D_X\log E=-1/2-\lambda`$. The product rule gives
```math
a=2+2\lambda,\qquad b_s=-R+2\lambda(R_\xi-R).
```
Thus $`\lvert b_s+R\rvert\le508\lambda`$, since [Cycle 30](cycle-30.md) has $`\lvert R\rvert\le14`$ and $`\lvert R_\xi\rvert<240`$. [Preprint, shear definition (4.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=27) · [Preprint, reference pulse](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## Keep the signs of the end corrections separate

Use the same $`0<\lambda\le2^{-80}`$ as Cycle 30. Write $`R=M+B`$, with $`M=A_bR_0`$, the nonnegative main profile, and $`B`$ the signed sum of the two end corrections. [Cycle 22](cycle-22.md) gives $`9/10\le A_b\le6/5`$. From [Cycle 18](cycle-18.md), $`0\le R_0\le11`$ and $`R_0'\le1`$, so $`0\le M<14`$ and $`M_\xi\le6/5`$. The end supports are disjoint, each coefficient is bounded by $`1384Z`$ in [Cycle 20](cycle-20.md), and the unit-mass bump and its first derivative in $`y`$ have caps $`60`$ and $`16000`$. Using $`Z=e^{-3/(5\lambda)}\le (50/9)\lambda^2`$ and converting the derivative to $`\xi`$ gives
```math
\lvert B\rvert\le462000\lambda^2,\qquad
\lvert B_\xi\rvert\le124000000\lambda.
```
In particular, $`R_\xi\le6/5+1/1000=1201/1000`$. Cycle 30 gives $`0<C_d<2003/1000`$, so $`C_dR_\xi\le241/100`$, including where the slope is negative. The upper slope bound is used only in this one-sided estimate.

Use the errors $`\delta=b_s+M`$ and $`\omega=w-(2M-C_dR_\xi)`$. Combining the shear identity with Cycle 30 gives
```math
\lvert\delta\rvert\le508\lambda+462000\lambda^2<2^{-40},\qquad
\lvert\omega\rvert\le2^{-21}+924000\lambda^2<2^{-20}.
```
The two strict comparisons follow by substituting $`\lambda\le2^{-80}`$. This keeps the signed ends out of the nonnegative variable in the two quadratic maxima and retains their slope in the one-sided bound.

## Insert the errors into both pulse tests

OpenAI’s 8 September 2026 preprint gives (A.24) as the pair $`a-b_sw>0`$ and $`2b_sw+b_s^2/a+(a-2)w^2<2`$. Use the absolute ratio cap $`\lvert w\rvert<509`$ from Cycle 30. The first product is
```math
b_sw=-2M^2+C_dR_\xi M-M\omega+\delta w
\le-2M^2+(241/100)M+E_1,
\qquad E_1=14\cdot2^{-20}+509\cdot2^{-40}.
```
For the second test, $`a\ge2`$ gives $`b_s^2/a\le M^2/2+14\cdot2^{-40}+2^{-81}`$. Also $`(a-2)w^2\le2\cdot509^2\cdot2^{-80}`$. The second left side is therefore at most $`-(7/2)M^2+(241/50)M+E_2`$, with
```math
E_2=2E_1+14\cdot2^{-40}+2^{-81}+2\cdot509^2\cdot2^{-80}.
```
Both $`E_1`$ and $`E_2`$ are below $`1/1000`$, for example by bounding the powers with $`2^{20}>10^6`$, $`2^{40}>10^{12}`$ and $`2^{80}>10^{24}`$. Completing each square gives the maxima from Cycle 18, namely $`58081/80000`$ and $`58081/35000`$. Adding $`1/1000`$ to each still leaves $`b_sw<37/50`$ and the second left side below $`42/25`$. Thus the written calculation gives $`a-b_sw>63/50`$ and leaves a margin greater than $`8/25`$ in the second test. [Preprint, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134) · [Preprint, pulse comparison](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

## What a larger error can break

In a separate scalar test, set $`M=3/4`$, $`C_d=2`$, $`R_\xi=6/5`$, $`b_s=-3/4`$ and $`a=2+2\lambda`$ with the same scale restriction. The ratio comparator is $`-9/10`$. An error of $`-1/3`$ gives $`w=-37/30`$ and $`b_sw=37/40`$. The first test still passes. Since $`a\le3`$, the second left side is at least $`37/20+3/16=163/80>2`$, so the second test fails. An error of $`-2`$ instead gives $`b_sw=87/40`$, which also fails the first test because $`a\le21/10<87/40`$. These are scalar controls for the comparisons with looser error allowances.

This is a written reference-model calculation. The arithmetic and controls await the next machine check. A cone argument for the complete construction still needs the rest of the radial stages, the conditions on the stress coordinates and radius in Lemma 4.5, and the transfer from reference fields through the matching and corrections to a Navier–Stokes solution. [Preprint, Lemma 4.5 and scope](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=31)
