# Cycle 22 · Bound the fitted amplitude’s rate of change

We tested how fast the fitted pulse strength in the September reference model can change as the axial parameter varies. We found a positive lower bound of 0.35 for the slope of the fitting equation and an explicit upper bound on the rate of change of its solution. This is a calculation for the reference model, with the later stress inequalities and the Navier–Stokes question still open in these notes.

## The normalized equation

Equation (A.19) of OpenAI’s 8 September 2026 preprint writes the normalized moment as $`F(A_b,\eta)=A_b^2K_b-(1-e^{-26})/4+\mathcal E(A_b,\eta)`$ and bounds the remainder and its first derivatives by an unspecified constant times $`\lambda(1+\log(1/\lambda))`$. We work on $`9/10\le A_b\le6/5`$, $`|\eta|\le1`$. Write $`L=\log(1/\lambda)`$, $`T=T_d`$, and take $`0<\lambda\le2^{-40}/(1+T)^2`$ and $`0<h\le\lambda/4`$. The value of $`\lambda`$ in [Cycle 16](cycle-16.md) meets this restriction: in its notation $`1+T<P=3^B<2^{2B}`$, and $`24B+112>4B+40`$. We use the same ideal inner and axial profiles as in Cycles 14–20. [Preprint, (A.6)–(A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129) · [Preprint, (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

We split $`\mathcal E`$ into the incoming moment, the squared axial end corrections and the azimuthal integral after the pulse. The main pulse and the end corrections have disjoint supports. The pulse’s entire azimuthal integral is already included in the term $`-(1-e^{-26})/4`$. We use partial derivatives at fixed trial amplitude until differentiating the fitted root.

## Incoming moment and axial end corrections

Let $`X_d`$ be the end of the long axial reduction, $`f=(1+\eta^2)^{-1}`$ and $`D=X_p e_b^2`$ with $`E(X_p,\eta)=e_b f`$. From the logarithmic slope $`l`$, $`(XE^2)'=2l XE^2`$ in log radius. The ramp and plateau between $`X_d`$ and $`X_p`$ therefore give
```math
\frac{X_d E(X_d,0)^2}{D}\le e^{2\lambda(1+60L)}<3.
```
Indeed, $`\lambda\le1/4096`$, $`12\log 2<12`$, and $`\lambda(1+60L)`$ is increasing on this interval, so the exponent is at most $`1442/4096<1`$. From [Cycle 14](cycle-14.md), $`E(X_d,0)>16`$. The incoming axial term in $`\mathcal E`$ is $`\lambda W\eta^2(1+\eta^2)^2`$, where $`W=\int_0^{X_d}k^2\,dX/D\le3/16`$ since $`0\le k\le4`$. The polynomial is at most 4 and its derivative in magnitude at most 16. This contributes at most $`(3/4)\lambda`$ in value and $`3\lambda`$ in derivative.

The incoming azimuthal squared term after normalization is independent of $`\eta`$. Before $`X_d`$, its integral in log radius, divided by $`X_d E(X_d,0)^2`$, is at most $`T+1+5/6`$: the long interval has constant $`XE^2`$, the first transition has length one with $`XE^2`$ nondecreasing, and the ideal inner part has logarithmic slope $`6/5`$ for $`XE^2`$. The ramp and plateau add at most $`1+60L`$. Thus the whole incoming contribution in value is at most $`\lambda[3/4+(3/2)(T+3+60L)]`$.

For positive unit-integral bumps of width $`3/10`$ obtained by rescaling the smooth-step derivative in (A.5) of OpenAI’s 8 September 2026 preprint, [Cycle 14](cycle-14.md) gives the supremum bound 60. Put $`Z=e^{-3/(5\lambda)}`$. The axial coefficients and partial derivatives from [Cycle 20](cycle-20.md) satisfy $`|c_i|\le1384Z`$, $`|\partial_\eta c_i|\le40Z`$ and $`|\partial_{A_b}c_i|\le1120Z`$. The normalized squared contribution is $`\lambda\sum_i c_i^2\int e^{-2\lambda y}\beta_i(y)^2\,dy`$, with each integral at most 60. Since $`Z\le5\lambda/3`$, the value and each partial derivative are bounded in magnitude by $`2^{31}\lambda^3`$. For example, the amplitude derivative multiplier before rounding is $`4\cdot60\cdot1384\cdot1120\cdot25/9<2^{31}`$. [Preprint, pulse and corrections (A.14)–(A.15)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

## The two angular corrections

For the interpolation in (A.10) of OpenAI’s 8 September 2026 preprint, choose $`T_f=180`$. The bound $`|\sigma'|\le18`$ and $`\log 2<1`$ put the logarithmic slope of $`H=\sqrt{2X}E`$ in $`[-\lambda-1/10,-\lambda]`$ on the interpolation. Let $`I`$ be the integral of $`H`$ from zero to the current radius, and use $`r_I=I/(XH)`$ before the two angular edits. In the unedited profile through their plateau, $`l\ge-3/20`$ and the only parameter factor in $`H`$ is $`f^{\theta}`$, with $`0\le\theta\le1`$. Expressing $`r_I`$ as the integral of backward ratios of $`XH`$ in log radius gives $`r_I\le20/17<2`$. A derivative of each ratio in $`\eta`$ multiplies it by a difference of two powers $`\theta`$ times $`J'_0`$, with both magnitudes at most one. Consequently $`|\partial_\eta r_I|<2`$. [Preprint, (A.7)–(A.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, equation for the angular moment ratio](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131)

Normalize the angular row at the first correction center and put $`d=(1-\lambda)^{-1}-r_I`$ there for the unedited profile. Its constant-slope plateau starts $`30L-3`$ log units before that center, so $`|d|\le2e^{-(1-\lambda)(30L-3)}\le54\lambda^{28}<1/150`$. The derivative satisfies $`|\partial_\eta d|\le2`$. Use coefficients $`z_1,z_2`$ for the relative changes in $`E`$. The exact two equations corresponding to (A.11) in OpenAI’s 8 September 2026 preprint are
```math
J_1(z_1+a z_2)=d,\qquad p(z_1)+b\,p(z_2)=0,
```
with $`a=e^{2(1-\lambda)}>2`$, $`b=e^{-2(1+2\lambda)}<1/3`$, and $`J_1=\int e^{(1-\lambda)v}\beta(v)\,dv\ge4/5`$. Here $`v`$ is the centered coordinate, $`\beta`$ is the common translated unit-integral bump, and $`p(z)=\int e^{-(1+2\lambda)v}(2z\beta(v)+z^2\beta(v)^2)\,dv`$. The angular equation is linear, and the second equation preserves the pressure integral with its weight in log radius. [Preprint, (A.11) and its two normalized rows](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

On $`|z|\le1/120`$, $`1+z\beta`$ lies in $`[1/2,3/2]`$. Writing $`\mu=\int e^{-(1+2\lambda)v}\beta(v)\,dv`$, this gives $`\mu\le p'(z)\le3\mu`$. For every $`z_2`$ in that interval, the required value $`-bp(z_2)`$ lies strictly between the values of $`p`$ at its endpoints, because $`3b<1`$. Thus the second row determines $`z_1`$, with derivative in $`z_2`$ between $`-1`$ and 0. Along it the first row has derivative at least $`J_1(a-1)>4/5`$ and is zero at $`z_2=0`$. The bound on $`d`$ puts the solution inside this small branch and gives $`|\partial_\eta z_i|\le5/2`$ for both coefficients. This uses the exact quadratic pressure row and its derivative.

## The post-pulse integral and the fitted root

In log radius measured after pulse end, divide $`XE^2`$ by $`D f^2 e^{-26}`$ and denote the resulting unedited integrand by $`q_0`$. The interpolation in (A.10) of OpenAI’s 8 September 2026 preprint gives $`q_0=e^{-2\lambda y}\exp(2(1-\theta)(J_0-\log 2))`$ through the plateau, with $`\theta=0`$ in the plateau. Thus $`q_0\le1`$ there and $`|\partial_\eta q_0|\le 2q_0`$. In the exterior, the angular match makes the unnormalized profile independent of $`\eta`$, so the same derivative bound holds. The first exterior transition contributes at most 1 to the integral, the slope-$`-1`$ hold at most $`1/2`$, and the rest at most $`(2/3)h^7`$ using the factor $`h^8`$ and $`l\le-3h/4`$ from (A.17)–(A.18) of OpenAI’s 8 September 2026 preprint. In total $`\int q_0\,dy\le183+30L`$. [Preprint, (A.10)–(A.13)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130) · [Preprint, (A.17)–(A.18)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=132)

On each correction support the actual integrand multiplies $`q_0`$ by $`(1+z_i\beta_i)^2`$. Its integral is at most $`(9/4)(183+30L)`$ in value and the integral of the absolute derivative is at most $`(9/2)(183+30L)+15`$. The added 15 comes from $`2(3/2)(5/2)`$ times the combined unit masses, using $`q_0\le1`$ on the supports. The post-pulse term in the remainder multiplies these estimates by $`\lambda e^{-26}/2`$ and is independent of the trial amplitude.

Combining the three pieces and using $`2^{31}\lambda^3\le\lambda`$ gives
```math
\begin{aligned}
|\mathcal E|&\le\lambda(2T+220+125L)<1/100,\\
|\partial_\eta\mathcal E|&\le\lambda(500+70L),\\
|\partial_{A_b}\mathcal E|&\le 2^{31}\lambda^3<1/100.
\end{aligned}
```
For the strict value comparison, $`\lambda(2T+220)\le222\cdot2^{-40}`$ and $`\lambda L\le2\sqrt{\lambda}\le2^{-19}`$. OpenAI’s 8 September 2026 preprint gives $`1/5<K_b\le1/4`$. Using $`e^{-26}<1/1000`$, the principal term is below $`-47/1000`$ at $`9/10`$ and above $`38/1000`$ at $`6/5`$. Our remainder bound preserves these signs. The full amplitude slope is at least $`9/25-1/100=7/20`$ across the bracket. It follows that the bracket has a unique smooth root and that the implicit derivative satisfies
```math
|A_b'(\eta)|\le(20/7)\lambda(500+70L)\le\lambda(1500+200L).
```
This supplies the input to the composed derivative of the two axial corrections in Cycle 20. It leaves their shape curvature and the other terms in the later stress comparison to be bounded. [Preprint, (A.19)–(A.20)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

## Exact arithmetic and a rejected control

~~~sh
python reproduce_cycle_22.py
python reproduce_cycle_22.py --failing-control
~~~

The [script](reproduce_cycle_22.py) checks the rational constants. A synthetic principal coefficient of $`201/1000`$ and a synthetic remainder slope of $`-1/100`$ give a full slope of $`1759/5000`$ at $`A_b=9/10`$. It passes the $`7/20`$ floor. A floor of $`9/25`$ fails with exit 1. This tests the implication from the coarse perturbation allowance and leaves the actual model’s slope separate.
