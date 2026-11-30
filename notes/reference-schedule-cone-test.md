# Test the stress cone at a specified reference radius

We tested the swirl and angular stress factor from the second correction patch to the heat switch in the September reference model. The stage estimates give positive lower bounds, but at the chosen radius the physical angular inequality already fails at the patch entrance, while the second inequality passes at that point. This rules out that radius for this model schedule and leaves larger radii and the full Navier–Stokes equations open.

## Schedule and notation

Use the [intermediate schedule](../cycle-16.md) with $`M_d=5760000`$, $`B=3^{M_d}+10`$, $`P=3^B`$, $`n=4(6B+28)`$, $`\lambda=2^{-n}`$ and $`h=\lambda/(1000P)`$. Use the small pulse fit from [Cycle 22](../cycle-22.md), the two fitted swirl corrections and interpolation length $`T_f=180`$ from [Cycle 36](../cycle-36.md), and the exterior taper with $`c_o=1/100`$ from [Cycle 44](../cycle-44.md). Place the start of the second reserved patch at rescaled radius $`R=X_*=10^{12}`$. The pre-heat baseline includes the pulse and the two earlier swirl corrections. This is a specified test of the reference model before imposing the large-radius requirement.

OpenAI’s 8 September 2026 preprint gives the reference stages in (A.6)–(A.13) and places the second patch at log radii $`(T_w-20,T_w-15)`$ within the intermediate plateau of length $`T_w=60\log(1/\lambda)`$. Let $`Y=\log(X/R)`$ and let $`e_*`$ be the amplitude at $`R`$ for $`\eta=0`$. Write $`E_0`$ and $`Q_{s,0}`$ for the pre-heat swirl and integrated angular factor. [Parameter order and patch placement](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Pulse and exterior stages](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130)

## Reference floors by stage

The exact initial ratio is $`E_0(R,\eta)/e_*=(1+\eta^2)^{-1}\ge1/2`$. In the stages below, $`-1\le l\le0`$ for the logarithmic slope of $`\sqrt{2X}E_0`$. On the two fitted swirl supports this uses the bound on the logarithmic derivative of the relative edit in [Cycle 36](../cycle-36.md). On the interpolation it uses the specified smooth step and $`T_f=180`$, and the ramps and hold use the prescribed slopes. Thus throughout a stage ending by $`Y=L_j`$,

```math
\frac12 e^{-3L_j/2}\le E_0/e_*\le e^{-Y/2}.
```

Use cumulative endpoints $`L_1=20`$, $`L_2=L_1+13/\lambda`$, $`L_3=L_2+180`$, $`L_4=L_3+30\log(1/\lambda)`$, $`L_5=L_4+1+H`$, and $`L_6=L_5+1`$, where $`H=4\log(1/h)`$. For the wait and heat switch use $`L_7=L_6+2\log(200(H+3)/h)+1/2`$. These are finite in factored form. Each row gives a uniform floor up to its stated endpoint.

| Stage | Endpoint for the swirl floor | Floor for the integrated angular factor |
| --- | --- | --- |
| Remaining intermediate plateau, including the patch | $`L_1`$ | $`\lambda/4`$ by the [intermediate comparison](../cycle-16.md), since its two constant terms form a convex combination and $`\lambda\le1/(240P)`$. |
| Axial pulse | $`L_2`$ | $`\lambda/2`$ by the [pulse swirl estimate](../cycle-26.md). |
| Interpolation | $`L_3`$ | $`\lambda/2`$ by the scalar barrier below. |
| Uniform plateau and its two fitted swirl corrections | $`L_4`$ | $`\lambda/2`$ by the barrier off the supports and the [two-support estimate](../cycle-38.md) there and in the gap. |
| First exterior ramp and steep hold | $`L_5`$ | $`(999/1000)\lambda`$ by the [ramp and hold estimate](../cycle-42.md). |
| Return ramp | $`L_6`$ | $`(333/1000)\lambda`$ by the [return-ramp estimate](../cycle-44.md). |
| Constant-slope wait and heat-switch interval | $`L_7`$ | $`h/200`$ by the [terminal angular floor](../cycle-44.md). |

For the interpolation, the source in the angular equation is $`-l-h+\vartheta_f c_\eta`$ by §A.5 of OpenAI’s 8 September 2026 preprint. Here $`c_\eta\ge0`$, $`0\le\vartheta_f\le1`$, and $`l\le-\lambda`$. At $`Q_{s,0}=\lambda/2`$, the derivative is at least $`\lambda-h-\lambda/2>0`$. The pulse-exit lower bound therefore carries through the interpolation and the unedited parts of the plateau. The same argument after the second bump uses the stronger floor on the support at its left endpoint. [Interpolation comparison, p. 136](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136)

For the final wait, $`Q_{s,0}=(\lambda-h)/(1-\lambda)\le2\lambda`$ at the first exterior ramp. In (A.16) of OpenAI’s 8 September 2026 preprint, the angular factor has derivative at most one while $`-1\le l<0`$ and the factor is positive. Before the final wait the two ramps and hold therefore give $`Q_{s,0}\le H+3`$. The wait has decay rate $`1-h\ge1/2`$ and stops at $`Q_p\ge h/200`$. This gives the stated upper length. [Exterior equation and endpoint condition, p. 132](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

## A failing cone test at the patch entrance

Evaluate at $`X=R`$ and $`\eta=0`$, before the three heat corrections have any support. Their equality of total moments leaves the pressure datum unchanged. The earlier axial field is odd in $`\eta`$, the swirl is even, and the axis pressure datum in Lemma A.5 of OpenAI’s 8 September 2026 preprint is even. Hence $`U=M=0`$ at this point and the first parameter derivatives of $`S`$ and pressure vanish there. Formula (4.16) gives $`N_s=0`$. At this location $`U`$ vanishes throughout the plateau, so $`b_s=0`$, and $`a=v_s=2+2\lambda`$. [Moment formulas, p. 28](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Pressure datum, pp. 132–133](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

At this point the asymptotic angular factor is $`(\lambda-h)/(1-\lambda)\le2\lambda`$. In the [intermediate estimate](../cycle-16.md), the absolute error is at most $`110(1+y)e^{-(1-\lambda)y}`$ with $`y=T_w-20`$. Put $`\ell=\log(1/\lambda)`$. Then $`y\ge40\ell`$, $`y\le60n`$, and $`1-\lambda\ge9/10`$, so the exponential is at most $`\lambda^{36}`$. Also $`110(1+60n)\le2^n`$. Indeed $`n\le2^{n/4}`$ for this choice, $`110\cdot61<2^{13}`$ and $`13+n/4\le n`$. Thus $`Q_{s,0}\le3\lambda`$. At $`\eta=0`$, the similarity factor $`1-2h\eta^2`$ is one. Therefore $`P_c=p_{s,1}=RQ_{s,0}\le3\cdot10^{12}\cdot2^{-80}<1`$ and $`J_c=0`$.

For the two physical cone inequalities in Lemma 4.5 of OpenAI’s 8 September 2026 preprint, the first requires $`P_c>v_s`$ and fails with $`P_c-v_s<-1`$. The second comparison at this same point gives $`(v_s-2)J_c^2=0<2(P_c-v_s)^2`$. The scale-free tests (A.24) at the entrance itself give $`a>0`$ and $`0<2`$. They supply no positive physical angular stress at the chosen radius without the additional radial requirement. The corrected and pre-heat values agree at this point since the first correction support lies to its right. [Stress coordinates and radial threshold, Lemma 4.5, pp. 31–32](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=31) · [Scale-free tests, (A.24)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

**Open in these notes.** The first physical inequality already rules out this radius, even with exact matching. With the same reference stages, the upper bound at the entrance makes $`X_*>2/(3\lambda)`$ necessary at that point. The second inequality was evaluated at the failing point. Its uniform version after correction at a larger radius still needs the baseline margins and local error budgets. The [rational check](../computations/check_reference_radius_cone.py) reproduces this failure. With the extra flag it requires both physical comparisons at the chosen radius and exits with status 1.

~~~sh
python -B computations/check_reference_radius_cone.py
python -B computations/check_reference_radius_cone.py --require-cone
~~~
