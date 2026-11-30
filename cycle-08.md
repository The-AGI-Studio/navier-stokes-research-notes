# Cycle 8 · Put a number on the axis multiplier

We tested whether one of the numbers controlling the error in the September model could be bounded for a concrete choice of data at the axis. For those data, we found that the multiplier in the estimate is at most 80, and our check rejected a wider choice of radius for this calculation. The model’s full error still depends on a nonlinear estimate that we have yet to evaluate, so the calculation leaves the Navier–Stokes question unresolved.

## November release check

On 30 November 2026, the authors’ public repository for the November Alpöge–Buckmaster preprint had zero GitHub releases and 2,285 tracked file blobs at the pinned commit. The certificate-hash question remained open with zero replies. The separate verifier repository maintained by GitHub user JCMax1A1 had checker code at its pinned commit, but we found no usable author certificate and matching interval transcript in these records and did not run a validation against author inputs. [Authors’ public package](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546) · [Releases](https://github.com/tristanbuckmaster/navier-stokes/releases) · [Hash question](https://github.com/tristanbuckmaster/navier-stokes/issues/8) · [Separate verifier snapshot](https://github.com/JCMax1A1/ns-cert-verifier/tree/4b9c4b86930a0068f2423df6e9b6777dd0debda2)

## Calculation and assumptions

The starting point is [Cycle 6](cycle-06.md), where we wrote the error coefficient as $`K=A_1 S(M_\chi)/2`$. Here $`A_1`$ is an upper bound for $`\|J_2 R_1\|_\rho`$ on the chosen ball of profiles, and $`S(m)=\sum_{k\ge0}(40m)^k/[k!(k+1)!]`$. In OpenAI’s 8 September 2026 preprint, the inverse estimate on PDF page 148 uses $`M_\chi`$ as an operator bound for multiplication by $`\chi`$. This cycle evaluates a bound for that input to $`S`$ and identifies the remaining quantity in $`A_1`$. [Preprint, PDF page 148](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

As in OpenAI’s 8 September 2026 preprint, assume the outer schedule is already admissible and provides the pressure datum $`\Pi_0`$ of Lemma A.5, with $`0<h\le1/100`$. We take $`P_*\ge10`$ as an additional explicit lower bound on the schedule’s pressure parameter. The inputs from Lemma A.5 and (A.22) are that $`\Pi_0`$ is holomorphic near $`[-1,1]`$, $`\eta\Pi'_0(\eta)>0`$ there for real $`\eta\ne0`$ in $`[-1,1]`$, and $`\Pi_0(\eta)\le -(5/2)P_*^2(1+\eta^2)^{-2}`$ on $`[-1,1]`$. The computation is uniform over schedules meeting those assumptions. [Preprint, Lemma A.5 and (A.22)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=133)

Take $`A=1/2+h`$, $`D=1/2-h`$, $`d=1-\eta^2`$, $`L=1-2h\eta^2`$, and choose $`j_0=1/100`$, $`\delta_*=1/10`$, and $`\sigma_*=1/10000`$. In (B.1) of OpenAI’s 8 September 2026 preprint, substituting this $`j_0`$ gives $`U_*=4\eta+j_0`$, $`H_*=D\eta+dU_*`$, and $`Z_*=-A(1-2\eta U_*)U_*-4H_*-d\Pi'_0+4A\eta\Pi_0`$. The formula $`-W_*=3-8h\eta^2+(1-2h)j_0\eta`$ from the same section gives $`-W_*>14/5`$ for $`|\eta|\le101/100`$. Choose a compact interval $`I`$ slightly larger than $`[-1,1]`$, contained in $`[-101/100,101/100]`$ and within the holomorphy neighborhood of $`\Pi_0`$. [Preprint, (B.1)–(B.3)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=144)

### Check the real-axis choice

On $`J=[-1/400,-1/800]`$, we have $`0\le U_*\le 1/200`$, $`|H_*|\le1/160`$, and $`-d\Pi'_0\ge0`$. The pressure bound gives $`-\Pi_0\ge5P_*^2/8`$ there and $`4A\eta\Pi_0\ge P_*^2/640\ge5/32`$. Consequently,

```math
Z_*\ \ge\ \frac5{32}-\frac1{40}-\frac{51}{100}\frac{1+1/40000}{200}\ >\ \frac1{10}.
```

Outside $`J`$, the following lower bounds on $`|H_*|`$ hold on the indicated portions of $`I`$. For the first interval $`U_*\le0`$. For the second $`U_*\ge1/200`$ and $`D\eta\ge-1/1600`$. For the last, use $`H_*=(D+4d)\eta+d/100`$ and the reverse triangle inequality.

| Real parameter interval | Lower bound on $`\lvert H_* \rvert`$ |
| --- | --- |
| $`[-1,-1/400]`$ | $`49/40000`$ |
| $`[-1/800,0]`$ | $`(1-1/640000)/200-1/1600`$ |
| $`[0,1/2]`$ | $`3/400`$ |
| $`[1/2,1]`$ | $`49/200`$ |
| $`1<\lvert\eta\rvert\le101/100`$ | $`4096/10000-201/1000000`$ |

Each bound is strictly greater than $`1/1000`$. Thus $`|Z_*|\le\delta_*`$ implies $`\chi=H_*^2/(H_*^2+\sigma_*^2)\ge100/101>99/100`$. This is the real-axis inequality (B.2) in OpenAI’s 8 September 2026 preprint. [Preprint, (B.2)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=144)

### Bound multiplication by the axis coefficient

For complex $`z`$, write $`H_*(z)=(D+4)z-4z^3+j_0(1-z^2)`$. On $`|z|\le2`$, $`|H_*'(z)|\le9/2+48+1/25<53`$ and $`|1-L(z)|\le 2(1/100)2^2<1`$. For every real $`\eta\in I`$, the closed disk of radius $`R=\sigma_*/106=1/1060000`$ around $`\eta`$ lies in $`|z|<2`$. In it, $`|H_*(z)-H_*(\eta)|\le\sigma_*/2`$, so $`|H_*(z)\pm i\sigma_*|\ge\sigma_*/2`$. Using $`\chi=1-\sigma_*^2/(H_*^2+\sigma_*^2)`$ gives $`|\chi(z)|\le5`$ on these disks. The preprint’s common complex neighborhood can be made smaller to lie inside the holomorphy domain of $`\Pi_0`$. Choose $`\rho>0`$ within that neighborhood’s admissible radius with $`\rho\le R/4`$.

Cauchy’s estimate now gives $`|\chi^{(\beta)}|\le5\beta!/R^\beta`$. In the norm (B.4) of OpenAI’s 8 September 2026 preprint, $`\chi`$ has only radial degree zero. Its normalized derivative bound is at most $`5(\beta+1)^2(\rho/R)^\beta\le5`$, because the weight starts at 1 and each successive ratio is at most $`4\rho/R`$. [Preprint, (B.4)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145)

In the product $`\chi F`$, multiply at a fixed radial degree and apply the Leibniz rule in $`\eta`$. The binomial ratio in (B.8) is at most 1, and (B.7) is needed only in the derivative index, since the radial index does not split. Hence $`\|\chi F\|_\rho\le5C_{\mathrm{sq}}\|F\|_\rho`$. Here $`C_{\mathrm{sq}}=8\sum_{n\ge1}n^{-2}\le16`$ by comparison of the tail with $`\sum_{n\ge2}1/[n(n-1)]`$. We can use $`M_\chi=80`$, giving $`40M_\chi=3200`$ in the inverse series. [Preprint, (B.7)–(B.8) and inverse estimate, 8 September 2026](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Inverse estimate, PDF page 148](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

To try bounding $`A_1`$, the $`b=0`$ case of the inverse estimate on page 148 of OpenAI’s 8 September 2026 preprint gives $`\|J_2 F\|_\rho\le40\|F\|_\rho`$ for $`F\in B_\rho`$. Substituting $`R_1`$ into that bound would require control of the unintegrated derivative terms. Instead, the same preprint applies Lemma B.1 to the products with $`J_2`$ still in place. The remaining task is a numerical bound on this integrated remainder over an explicit invariant ball. The pressure terms enter the companion remainder $`R_2`$ and must be controlled to certify that ball. We did not evaluate the full $`K`$ or a scale and amplitude that certify the contraction and the one-sixtieth tolerance. [Preprint, (B.5)–(B.10)](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Remainders and inverse estimate](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

## Reproducer and failing control

Run [the exact rational check](reproduce_cycle_08.py) with Python 3. The script checks the finite inequalities used above. The derivative argument and the bounds involving every coefficient are given in the text.

~~~sh
python reproduce_cycle_08.py
python reproduce_cycle_08.py --failing-control
~~~

The control changes only $`\rho/R`$ from $`1/4`$ to $`1/2`$. The first derivative weight becomes $`2`$ and the script exits with status 1, so the stated Cauchy argument no longer supplies the bound at that radius. This control tests the estimate used in this cycle, and the true operator norm at the wider radius is unknown.
