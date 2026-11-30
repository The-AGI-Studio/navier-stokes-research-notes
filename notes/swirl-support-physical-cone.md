# A sufficient physical radius on the two swirl supports

We tested whether both physical stress inequalities survive the heat correction on the two swirl supports in the September reference model. A radius fixed by the earlier profile parameters is sufficient, and the bounds for the heat correction leave room in both comparisons throughout the supports and the gap. The calculation concerns that part of the model and leaves the construction of an exact Navier–Stokes solution open.

## The interval and its inputs

Keep the schedule and notation of the [reference radius test](reference-schedule-cone-test.md). The radius $`R=X_*`$ is at the start of the second reserved patch in the intermediate plateau. The three compensating bumps for the heat replacement are inside that patch. The two swirl supports tested here lie farther out on the uniform plateau after the pulse and interpolation. They are the two supports fitted in [Cycle 36](../cycle-36.md), including the gap treated in [Cycle 40](../cycle-40.md). On this whole interval the heat replacement and its three compensating bumps leave the local velocity profiles unchanged. Their contribution to the cumulative integrals can still change the stresses. OpenAI's 8 September 2026 preprint defines those integrals in (4.15)–(4.16), distinguishes the two fits in (A.11) and Proposition A.7, and places the compensation in the second reserved patch. [Stress integrals, p. 28](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28) · [Swirl fit, p. 130](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Heat compensation, pp. 139–140](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=139)

Use the subscript $`0`$ for the profile after the swirl fit and before the heat replacement. The [stage estimate](reference-schedule-cone-test.md) gives $`E_0/e_*\ge m`$, where $`e_*`$ is the amplitude at $`R`$ and $`\eta=0`$, and

```math
L_4=20+13/\lambda+180+30\log(1/\lambda),
\qquad m=\frac12 e^{-3L_4/2}.
```

Here $`0<m\le1`$ and $`e_*\le P`$, the initial amplitude cap in [Cycle 16](../cycle-16.md). These bounds depend only on the fixed reference stages. By [Cycle 38](../cycle-38.md),
$`Q_{s,0}\ge q_0=\lambda/2`$ and $`|Q_{s,0}-(\lambda-h)/(1-\lambda)|\le118746\lambda^{28}`$. The latter error is at most $`\lambda/1000`$, while $`(\lambda-h)/(1-\lambda)\le2\lambda`$. Thus $`Q_{s,0}\le3\lambda`$, and $`|Q_{s,0}+W|\le2`$ since $`W=1`$ here and $`\lambda\le1/20`$. The axial stress bound from Cycle 40 gives $`|w_0|\le3/219700<1/100`$. The vanishing local axial field and logarithmic slope bound in that cycle give $`b_s=0`$ and $`2+\lambda\le a\le2+3\lambda<3`$. Both values are identical before and after the heat correction on this interval.

## Compare the heat error with the allowed margin

**Conditional calculation.** Assume the hypotheses of the [three-moment fit](heat-profile-three-moment-matching.md) and its [stress error calculation](heat-correction-derivatives-and-stress.md). A sufficient choice on the two swirl supports and the gap is

```math
R\ge\frac{10^{10}P}{m\lambda}.
```

Since $`P\ge1`$ and $`m\le1`$, this choice also meets the earlier matching radius $`1244160000`$. The reference schedule and its matching inputs are held fixed while increasing $`R`$.

With $`K=2`$ and $`V=1/100`$ in the earlier error calculation, the relative swirl error cap $`p`$ and angular error cap $`q_e`$ satisfy

```math
p=\frac{86400}{mR}<\frac1{100000},
\qquad
q_e=\frac{2(2138418+172800)}{mR}<\frac{5000000}{mR},
\qquad \frac{q_e}{q_0}\le\frac1{1000}.
```

Here the stress calculation uses the same axis pressure datum and the exact moment restoration from the three-moment fit. The two product denominators remain positive, and the axial ratio change is bounded by

```math
|w-w_0|\le
2\left(\frac{4017632 e_*}{m q_0 R}
+\frac1{100}\left(p+\frac{5q_e}{4q_0}\right)\right)
<
2\left(\frac1{1000}+\frac1{100}
\left(\frac1{100000}+\frac{5}{4000}\right)\right)
<\frac1{400}.
```

The first term uses $`e_*\le P`$ and $`8035264<10^7`$. In particular the corrected quantities satisfy $`Q_s\ge\lambda/4`$ and $`|w|<1/80`$.

## Check the physical comparisons

In Lemma 4.5 and (4.23) of OpenAI's 8 September 2026 preprint, the two physical comparisons for $`v_s>2`$ are $`P_c>v_s`$ and $`(v_s-2)J_c^2<2(P_c-v_s)^2`$. Here $`b_s=0`$, so $`v_s=a`$, $`P_c=XQ_s/L`$ and $`J_c=P_cw`$, where $`L=1-2h\eta^2`$ lies in $`(0,1]`$. Since $`X\ge R`$ and $`R\ge32/\lambda`$, we have $`P_c\ge8`$. Therefore $`P_c-a>5`$ and $`P_c-a>P_c/2`$. Divide the second comparison by $`P_c^2`$. Its left side is at most $`3/(20\cdot80^2)`$, and its right side exceeds $`1/2`$. This verifies both strict inequalities using the same fitted coefficients and the same radius throughout the interval. [Physical coordinates and tests, pp. 31–32](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=31)

The [rational check](../computations/check_swirl_support_physical_cone.py) checks the constants in the radius argument without expanding the scale. Its failing control reduces the radius coefficient from $`10^{10}`$ to $`10^9`$. Then the stated axial-error ceiling exceeds the required allowance $`1/400`$, so this certificate fails. The control leaves the actual stress comparisons at that smaller radius undecided. The physical margins outside the two swirl supports and their gap, the compatible inner and outer match, and the exact equation remain open in these notes.

~~~sh
python -B computations/check_swirl_support_physical_cone.py
python -B computations/check_swirl_support_physical_cone.py --smaller-radius
~~~
