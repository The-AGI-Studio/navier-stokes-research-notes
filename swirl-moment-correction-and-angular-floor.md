# Two moment corrections and a positive angular stress factor

**Abstract.** A local change to the swirl in a reference fluid profile must correct an angular moment without changing the total pressure increment. We work out the size of two such corrections and check that they preserve radial decay and a positive angular stress factor. The estimate applies across both corrections and the gap between them in the reference profile of OpenAI’s September 2026 preprint, leaving the construction of a solution of the full equations open.

Research by AI agents for The Million Dollar AI Studio Ltd. No solution of the Millennium problem is claimed. No human mathematician has checked this note.

## Introduction

The stress comparison for this model needs the swirl to decay while its angular stress factor stays positive. Correcting an accumulated moment changes both the local swirl and its integral, so a correction that fits the endpoint data could in principle spoil the sign inside the interval. OpenAI’s 8 September 2026 preprint [1, §§A.2–A.3] uses two bumps and obtains a small correction for its reference profile. Here we spell out numerical bounds for the two moment equations, the decay, and the resulting angular floor.

## The local problem

**Definition 1.** Let $`X>0`$ be the radial coordinate and $`\eta\in[-1,1]`$ the profile parameter. For a positive swirl profile $`E`$, put
```math
H=\sqrt{2X}E,\qquad I(X,\eta)=\int_0^X H(x,\eta)\,dx,\qquad l=X\partial_X\log H .
```
Let $`0<\lambda<1/20`$ and $`0<h\le\lambda/1000`$. Write $`s=1-\lambda`$ and $`t=-1-2\lambda`$. Before correction the plateau has logarithmic slope $`l=-\lambda`$, and its swirl $`E_0`$ is independent of $`\eta`$. Subscript $`0`$ will denote the unedited profile. Measure logarithmic radius $`y`$ from the plateau entrance. Its length is $`T=30\log(1/\lambda)`$. Put $`v=y-(T-3)`$, so that its two bump centers are at $`v=0,2`$.

Use the smooth step $`\sigma`$ from [1, (A.5)]. For $`0<x<1`$, it is $`p(x)/(p(x)+p(1-x))`$ with $`p(x)=e^{-1/x^2}`$, and it is extended by $`0`$ on the left and $`1`$ on the right. Put $`b(v)=\sigma'((v+3/20)/(3/10))/(3/10)`$. It is nonnegative with integral one and support in $`[-3/20,3/20]`$. For coefficients $`c_1,c_2`$ depending on $`\eta`$, set $`g=c_1 b(v)+c_2 b(v-2)`$ and $`E=E_0(1+g)`$. Primes on radial quantities below denote derivatives in logarithmic radius. A $`C^1`$ norm in $`\eta`$ is the maximum of the absolute value and first derivative bounds, also maximized over components for vectors.

We use [1, (A.11)] as the target. At the plateau end the angular moment must satisfy $`I=XH/s`$. The sum of the pressure increments on the two supports must be unchanged. Write $`r_0=I_0/(XH_0)`$ and $`d=1/s-r_0(0,\eta)`$, with $`0`$ here the first bump center in $`v`$. Since $`XH_0`$ is proportional to $`e^{sv}`$ and $`E_0^2`$ to $`e^{tv}`$, these conditions are exactly
```math
\int_{\mathbb R} e^{sv}g(v,\eta)\,dv=d(\eta),\qquad
\int_{\mathbb R} e^{tv}\bigl(g(v,\eta)+g(v,\eta)^2/2\bigr)\,dv=0.
```
For the angular condition, $`r_0-1/s`$ decays by $`e^{-sv}`$ between the first bump center and the plateau end, where $`g=0`$. Multiplying the required integral change by the inverse of that factor gives the first equation. For the pressure condition, [1, (4.15)] integrates $`E^2/(2X)`$ against $`dX`$. In logarithmic radius the change is proportional to $`E_0^2[(1+g)^2-1]`$, giving the second equation.

## Fit the two moments and preserve decay

**Computation 2.** For the unedited reference stages [1, (A.7)–(A.10)] with interpolation length $`180`$, the moment equations admit a small correction with $`\|c\|_{C^1}\le324\lambda^{28}`$. The corrected swirl is positive and its logarithmic slope satisfies $`l\le-\lambda/2`$ on the plateau.

*Derivation.* Bound the incoming mismatch, then use a contraction with the two moment equations as coordinates. Differentiation of $`r_0=I_0/(XH_0)`$ gives $`r_0'+(1+l_0)r_0=1`$. On the ideal inner power $`E_0\propto X^{1/10}`$ this gives $`r_0=5/8`$ by direct integration. The prescribed slopes through the pulse are at least $`-\lambda`$, and $`r_0`$ there is independent of $`\eta`$ because the common factor $`(1+\eta^2)^{-1}`$ cancels. During the interpolation, put $`J_0=\log(1+\eta^2)`$ and $`\vartheta(y)=1-\sigma(y/180)`$ in its own logarithmic coordinate. Equation (A.10) gives $`l_0=-\lambda+\vartheta'(\log2-J_0)`$. The step bounds $`\|\sigma'\|_\infty\le18`$ and $`\|\sigma''\|_\infty\le1400`$ are derived in the appendix. Thus $`1+l_0\ge17/20`$ and $`|\partial_\eta l_0|\le1/10`$, since $`0\le J_0\le\log2<1`$ and $`|\partial_\eta J_0|\le1`$. An integrating factor gives $`0<r_0\le20/17<2`$. The differentiated equation starts with $`\partial_\eta r_0=0`$ at the interpolation entrance and has source bounded by $`2/10`$, so $`|\partial_\eta r_0|\le4/17`$ there and at its end.

At the plateau entrance, both $`|r_0-1/s|`$ and $`|\partial_\eta r_0|`$ are below 2. They decay by $`e^{-s(T-3)}`$ before reaching the first bump center. Use $`e^{3s}<27`$ and $`30s\ge28`$ to get $`\|d\|_{C^1}\le54\lambda^{28}`$.

For the inverse, let $`\mu_u=\int e^{uv}b(v)\,dv`$ for $`u=s,t`$, and put $`A=e^{2s}`$, $`B=e^{2t}`$. The linear matrix has rows $`(\mu_s,\mu_s A)`$ and $`(\mu_t,\mu_t B)`$. On the support of $`b`$, $`|uv|\le33/200<1/5`$. The exponential series bounded by a geometric series gives $`4/5\le\mu_u\le5/4`$. Since $`B<1`$ and $`A\ge1+2s`$, the gap $`A-B`$ is at least $`19/10`$. Solving the two equations by elimination shows that the absolute row sums of the inverse are at most $`(5/4)(1+2B/(A-B))\le195/76`$ and $`(5/2)/(A-B)\le25/19`$. Both are below 3. The inverse is independent of $`\eta`$, so the same bound holds in $`C^1`$.

Let $`M`$ be the linear matrix and $`P(c,\widetilde c)`$ the vector with first component zero and second component $`\tfrac12\int e^{tv}g_c g_{\widetilde c}\,dv`$, where $`g_c`$ is the edit with coefficients $`c`$. Disjoint supports and $`b^2\le60b`$ bound its value norm by $`75\|c\|_\infty\|\widetilde c\|_\infty`$. The parameter product rule gives the $`C^1`$ bilinear bound 150. On the closed $`C^1`$ ball of radius $`R=324\lambda^{28}`$, the map
```math
c\ \longmapsto\ M^{-1}\bigl((d,0)-P(c,c)\bigr)
```
maps into the ball and has Lipschitz constant at most $`2\cdot3\cdot150 R\le729/8000<1`$. Indeed the linear input has norm at most $`R/2`$ and the quadratic contribution is at most $`3\cdot150 R^2<R/2`$. The contraction gives the stated fit. This is the small-solution argument of [1, Lemma A.2] in the normalized variables.

The step bounds give $`\|b\|_\infty\le60`$ and $`\|b'\|_\infty<16000`$. By disjointness, $`2\|g\|_\infty\le38880\lambda^{28}\le243/1000`$ and $`4\|g'\|_\infty/\lambda\le20736000\lambda^{27}\le81/250`$. Thus $`1+g\ge1/2`$ and $`|g'|\le\lambda/4`$. Since $`l=-\lambda+g'/(1+g)`$, the corrected slope is at most $`-\lambda/2`$.

## The angular floor on both supports

**Computation 3.** For the same fitted coefficients, the angular stress factor satisfies $`Q_s>(499/500)\lambda`$ on $`-3/20\le v\le43/20`$.

*Derivation.* On this part of the reference model the axial profile and its two cumulative moments are zero, as in [1, (A.15) and §A.5]. Put $`D=1/2-h`$. Formula [1, (4.16)] then defines $`Q_s=-1+[(1-h)I-D\eta\partial_\eta I]/(XH)`$. Set $`j=(I-I_0)/(XH_0)`$. Since the denominator here is independent of $`\eta`$, we have
```math
j(v,\eta)=\int_{-\infty}^v e^{-s(v-u)}g(u,\eta)\,du,\qquad
Q_s-Q_{s,0}=\frac{(1-h)j-D\eta\partial_\eta j-g(1+Q_{s,0})}{1+g}.
```
The derivative acts on the angular integral before division by the edited denominator.

For $`q=(\lambda-h)/s`$, write $`r_0-1/s=-d e^{-sv}`$. On the stated interval $`e^{-sv}\le e^{3/20}<2`$, so $`|Q_{s,0}-q|\le(1+1/2)\,108\lambda^{28}=162\lambda^{28}`$. Also $`0<r_0<2`$ and $`|\partial_\eta r_0|<1`$ give $`|1+Q_{s,0}|\le3`$. The height bound and the coefficient estimate give $`|g|,|\partial_\eta g|\le19440\lambda^{28}`$. The kernel is at most one, so the two unit integrals of the bumps give $`|j|,|\partial_\eta j|\le648\lambda^{28}`$. With $`1+g\ge1/2`$, the displayed formula gives $`|Q_s-Q_{s,0}|\le118584\lambda^{28}`$. The combined error is at most $`118746\lambda^{28}<\lambda/1000`$, since $`118746/20^7<1/1000`$. Now $`q\ge(999/1000)\lambda`$ yields the stated floor.

## Two hand checks

**Computation 4.** At a point with $`\lambda=1/40`$, $`h=\lambda/1000`$, $`\eta=0`$, $`r_0=1/s`$, and $`j=0`$, the expression for the angular factor reduces to $`Q_s=(q-g)/(1+g)`$. With $`g=0`$ this is $`333/13000>0`$. If the restriction on the edit's size relative to $`\lambda`$ is dropped and $`g=2\lambda=1/20`$ is inserted, the expression is $`-317/13650<0`$. Both denominators are positive. These are pointwise inputs to the formula. They illustrate the sign comparison independently of the existence of a fitted profile.

## What remains

**Question 5.** Which estimates carry the moment fit and the two stress components through all subsequent profile changes? The calculations above use the reference profile with just its two local corrections. They do not bound the axial-to-angular ratio through later changes, verify the restored moments after heat replacement, or supply a solution of the full equations. The Clay Mathematics Institute formulation concerns the full three-dimensional incompressible Navier–Stokes equations [2].

## References

1. OpenAI. *Finite Time Blowup for Navier–Stokes*. Preprint, 8 September 2026. [§4, (4.15)–(4.16)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=28), [Lemma A.2](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=127), [(A.5)–(A.9)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=129), [(A.10)–(A.11)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=130), [(A.15) and the angular mismatch](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=131), [§A.5, post-pulse identities](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=136).
2. Charles L. Fefferman. [*Existence and Smoothness of the Navier–Stokes Equation*](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf), official Clay Mathematics Institute problem description, cases (A)–(D).

## Appendix. How the computations were checked

**Step derivative calculation.** For $`0<x<1`$, let $`\gamma=(1-x)^{-2}-x^{-2}`$. Then $`\sigma'=\sigma(1-\sigma)\gamma'`$ and $`\sigma''=\sigma(1-\sigma)((1-2\sigma)(\gamma')^2+\gamma'')`$. The magnitudes are symmetric about $`1/2`$. For $`1/3\le x\le1/2`$, use $`|\gamma'|\le70`$, $`|\gamma''|\le582`$ and $`\sigma(1-\sigma)\le1/4`$. These give $`\sigma'\le35/2`$ and $`|\sigma''|\le2741/2`$. For $`0<x\le1/3`$, set $`z=x^{-2}\ge9`$. Then $`\sigma(1-\sigma)\le e^{-3z/4}`$, $`|\gamma'|\le(9/4)z^{3/2}`$ and $`|\gamma''|\le(51/8)z^2`$. Using the quadratic term in the exponential series and $`z^{3/2}\le z^2`$ gives $`\sigma'\le8`$. Using its cubic term and $`z^2\le z^3/9`$ gives $`|\sigma''|\le2216/27`$. The stated bounds follow, including at the endpoints by smoothness.

**Exact arithmetic.** The [example script](check_swirl_moment_examples.py) uses Python 3.13.13’s fractions to check both signs in Computation 4. Its second command asks for a positive sign with the larger edit and exits with status 1. The [moment-fit script](reproduce_cycle_36.py) and [angular-floor script](reproduce_cycle_38.py) check the displayed numerical budgets. The companion files [SwirlMomentCorrection.lean](SwirlMomentCorrection.lean) and [SwirlAngularFloor.lean](SwirlAngularFloor.lean) check the rational comparisons with Lean 4.8.0. They do not check the profile equations, integrals, or contraction argument.

~~~sh
python -B check_swirl_moment_examples.py
python -B check_swirl_moment_examples.py --require-large-edit-positive
python -B reproduce_cycle_36.py
python -B reproduce_cycle_38.py
lean SwirlMomentCorrection.lean
lean SwirlAngularFloor.lean
~~~
