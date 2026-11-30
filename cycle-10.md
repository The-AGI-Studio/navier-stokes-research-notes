# Cycle 10 · Bound the nonlinear error in terms of the axis pressure

We tested how large the nonlinear error could be in the September model using the same choice of axis data as in Cycle 8. We found a formula that keeps both endpoint errors within one sixtieth once an upper bound on the pressure magnitude at zero is supplied. The model calculation gives a way to choose a scale, and the published values we checked leave that pressure input unevaluated and the fluid problem unresolved.

## Pressure input and parameter range

Retain the axis choices $`j_0=1/100`$, $`\delta_*=1/10`$ and $`\sigma_*=1/10000`$ from [Cycle 8](cycle-08.md). Assume the schedule of OpenAI’s 8 September 2026 preprint has already been chosen as required by its Appendix A, with $`0<h\le1/100`$, $`P_*\ge10`$ and the prescribed pressure $`\Pi_0`$. Let $`M=-\Pi_0(0)`$ and let $`M^+`$ be any integer upper bound on $`M`$. OpenAI’s 8 September preprint defines this pressure by the integral (A.21) and gives the lower bound $`M\ge(5/2)P_*^2`$ in (A.22). The schedule of this cycle is still unspecified numerically. [Preprint, Lemma A.5 and (A.21)–(A.22)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

In the proof of Lemma A.5, OpenAI’s 8 September 2026 preprint writes the pressure integrand, piece by piece, as $`c(y)^2 f(z)^{2\vartheta(y)}`$, with $`f(z)=(1+z^2)^{-1}`$ and $`0\le\vartheta\le1`$. On $`|\Im z|\le1/2`$, the real part of $`1+z^2`$ is at least $`3/4`$, so the real-axis logarithm extends there and $`|f(z)|\le2`$. Thus $`|\Pi_0|\le4M`$ throughout that strip by comparison with the integral at zero. Cauchy's estimate on disks of radius $`1/4`$ gives $`|\Pi'_0|\le16M`$ on $`|\Im z|\le1/4`$. The single input $`M^+`$ therefore controls both pressure bounds. [Preprint, proof of Lemma A.5](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=134)

Write $`R=1/1060000`$, the disk radius of Cycle 8, and choose $`\rho=R/8=1/8480000`$ and the interval $`I=[-101/100,101/100]`$. The pressure estimate justifies this interval's complex neighborhood. Take $`\Omega`$ to be the open $`R/2`$-neighborhood of $`I`$ in the complex plane. It is convex and contained in $`|z|<2`$. On all the radius-$`R`$ disks about $`I`$, the bounds in Cycle 8 yield $`|L^{-1}|\le2`$, $`|L|\le2`$, $`|d|\le5`$, $`|U_*|\le9`$, $`|W_*|\le4`$, $`|H_*|\le42`$ and $`|H_*\pm i\sigma_*|\ge\sigma_*/2`$. For example the cubic formula gives $`|H_*|\le9+32+5/100<42`$. The decomposition of $`H_*/(H_*^2+\sigma_*^2)`$ into the average of the two reciprocals yields $`|\zeta_*|\le4/\sigma_*=40000`$. Substitution in $`Z_*`$ then bounds $`|Z_*/L|`$ by $`1002+224M`$.

In OpenAI’s 8 September 2026 preprint, the amplitude condition (B.16) requires $`C\ge\sup_{\Omega}|\varphi_*|`$. In (B.3) the line from $`0`$ to $`z\in\overline{\Omega}`$ has length at most $`2`$, so $`|\varphi_*(z)|\le\exp(80000\Lambda)`$. We can take $`C=3^{80000\Lambda}`$. Then $`g^2=(\varphi_*/C)^2`$ has absolute value at most 1 on the closed radius-$`R/2`$ disks about $`I`$. A function of $`\eta`$ only with absolute value at most $`q`$ on those disks has coefficient norm at most $`q`$, by the Cauchy argument of Cycle 8 with $`\rho/(R/2)=1/4`$. [Preprint, (B.3)–(B.4) and (B.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Amplitude condition](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

## Bound the integrated remainders

In the inverse estimate in OpenAI’s 8 September 2026 preprint, use Cycle 8's $`40M_\chi\le3200\le57^2`$. Dropping the factor $`k+1`$ in each series denominator and bounding a sum of squares by the square of the sum gives
```math
S(M_\chi)\le\sum_{k\ge0}\left(\frac{57^k}{k!}\right)^2\le \exp(114)<3^{114}=:S_0 .
```
The unperturbed center is $`(\Phi_0,u_0)=(f_0(Y\chi),-YZ_*/(2L))`$. Its two component norms are at most $`S_0`$ and $`40(1002+224M^+)`$, respectively. The first uses the inverse bound with input 1. The second uses the fact that for a radial-degree-zero input, multiplication by $`Y`$ increases the norm by at most 80 in (B.4). Define the closed unit ball about this center using the maximum of the two component norms, and set $`N=1+\max\{S_0,40(1002+224M^+)\}`$. Both component norms on the ball are at most $`N`$. [Preprint, (B.4), (B.9) and the fixed-point map](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Fixed-point map](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

Use the following term count after expanding $`W`$ and $`H_c`$ from (B.14) and dividing each of the remainders by $`L`$ as in OpenAI’s 8 September 2026 preprint. Each row lists the factors involving the variable profile, with fixed axis factors and powers of $`\Lambda^{-1}`$ absorbed into the coefficients. The averaging operator is $`\mathcal A=A_X`$ and $`p=\mathcal I(g^2\Phi^2)`$ uses integration in $`Y`$. [Preprint, (B.14)–(B.15) and remainders](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

| Remainder | Linear profile terms | Quadratic profile terms |
| --- | --- | --- |
| $`R_1`$ | $`\Phi,\ D_X\Phi,\ \Phi_\eta`$ | $`(\mathcal A u)\Phi,\ (\partial_\eta\mathcal A u)\Phi,\ u\Phi`$ twice, $`(\mathcal A u)D_X\Phi,\ (\partial_\eta\mathcal A u)D_X\Phi,\ u\Phi_\eta`$ |
| $`R_2`$ | $`u,\ D_Xu,\ u_\eta`$ | $`u^2,\ (\mathcal A u)D_Xu,\ (\partial_\eta\mathcal A u)D_Xu,\ uu_\eta,\ p,\ \partial_\eta p,\ D_Xp`$ |

All fixed coefficients in the table are bounded in absolute value by $`400000`$ on the disks, for $`\Lambda\ge1`$. The largest allowance is for $`d\zeta_*/L`$, bounded by $`5\cdot40000\cdot2`$. The combined axial coefficient $`(A(1-4\eta U_*)+4d)/L`$ is bounded by $`186`$, using $`A\le1`$. The remaining products use $`h\le1/100`$, $`D\le1/2`$, and the displayed bounds on $`\eta`$, $`d`$, $`L`$, $`H_*`$ and $`W_*`$. These disk bounds also bound the coefficient norms.

Use $`B=256`$ as the algebra constant, since Cycle 8 bounds $`C_{\mathrm{sq}}\le16`$. In Lemma B.1 of OpenAI’s 8 September 2026 preprint, (B.9) bounds the radial inverse $`J_\nu`$, integration and multiplication by $`Y`$ by 80, and averaging has norm at most 1 by its coefficient divisor. Equation (B.10) bounds $`\partial_\eta\mathcal I`$ by $`80/\rho`$. For the terms in (B.6), the prefactor $`80/\rho`$ times the two convolutions gives $`80B/\rho`$ before multiplying by the external coefficient, which costs another factor $`B`$. A term without an $`\eta`$ derivative fits the same upper allowance by (B.5) and (B.9). For the three pressure terms, two products give $`\|g^2\Phi^2\|_\rho\le B^2N^2`$. Integration, differentiated integration and $`D_Xp=Yg^2\Phi^2`$ each cost at most $`80/\rho`$. Multiplication by the external coefficient costs one more $`B`$, then $`J_1`$ costs at most 80. [Preprint, Lemma B.1 and (B.5)–(B.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Pressure terms](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

A single deliberately large term factor is therefore $`Q=80(80/\rho)B^3\cdot400000`$, and $`A_1=A_2=10QN^2`$ suffice for the two integrated remainder norms. Holding the fixed coefficients and $`g`$ fixed, replacing the variable factors one at a time in every degree-one or degree-two term gives the common Lipschitz bound $`20QN`$ on the ball. In particular the pressure contributions use two copies of $`\Phi`$ in this difference estimate.

## Select a scale once the input is supplied

With $`\Lambda=2S_0 A_1`$ and $`C`$ as above, the two components of the map in OpenAI’s 8 September 2026 preprint stay within $`1/4`$ of the center in the maximum norm. The map’s Lipschitz bound is at most $`1/(2N)<1`$. The coefficient error from [Cycle 6](cycle-06.md) has constant coefficient zero. At the endpoint $`Y=4`$ the same conversion in Cycle 6 bounds both the value error and the error in the scaled derivative by $`1/64<1/60`$. This is a computation within the Appendix B axis model. It supplies a numerical recipe conditional on one upper pressure input, and the choice is deliberately loose. [Preprint, fixed-point map and analytic estimate](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

The unevaluated input is an **upper bound on $`-\Pi_0(0)=\frac12\int c(y)^2\,dy`$ for a particular admissible schedule**. The assumptions from Cycle 8 only prescribe a lower bound on $`P_*`$ and contain no upper bound on this integral. In fact the lower bound from (A.22) grows with $`P_*^2`$, so a uniform pressure upper bound for all such permitted parameters cannot be extracted from the lower bound. We did not evaluate a schedule from Appendix A, and hence have no single numerical scale for this example yet. The estimates used here give a route to one by enclosing that integral after specifying the schedule. [Preprint, Lemma A.5](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

## Exact check and failing control

~~~sh
python reproduce_cycle_10.py
python reproduce_cycle_10.py --failing-control
~~~

The [script](reproduce_cycle_10.py) checks the finite arithmetic with an illustrative $`M^+=1000`$. The clean calculation gives $`1/64`$ at an illustrative 189-digit scale. Halving only the selected scale leaves the ball invariant under the same upper bounds but gives the weaker bound $`1/32`$, and the script exits 1. This control fails to certify the tolerance. The pressure input in this run is illustrative and has no role as evidence for a particular schedule.
