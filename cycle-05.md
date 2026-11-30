# Cycle 5 · Quantify the nonlinear transfer at the azimuthal exit

30 November 2026. [Cycle 4](cycle-04.md) · [Scalar profile bound in Cycle 3](cycle-03.md)

**Computation.** In its 8 September 2026 preprint, OpenAI uses the approximation (B.13) in Proposition B.3 to transfer the linear azimuthal endpoint estimate to the normalized nonlinear profile. The preprint gets $`p_1>2.3`$ for sufficiently large $`\Lambda`$ in the region $`\chi>0.99`$. Here we calculate an explicit sufficient tolerance on the profile and its derivative and check the resulting azimuthal contribution to (B.19). [Approximation (B.13), p. 146](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=146) · [Endpoint argument, pp. 149–150](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=150)

At $`Y=4`$ write $`z=Y\chi`$, $`F=f_0(z)`$ and $`D=zf'_0(z)`$. Suppose the errors in $`\Phi`$ and in $`Y\Phi_Y`$ relative to $`F`$ and $`D`$ are bounded in absolute value by $`\varepsilon_v`$ and $`\varepsilon_d`$, respectively. Provided $`\Phi>0`$, the test $`p_1=-2Y\Phi_Y/\Phi>23/10`$ is equivalent to a positive cross-multiplied numerator. For the linear data, the same numerator is $`-2g-(3/10)F`$, where $`g=F+D`$. By the Cycle 3 and 4 bounds, $`F\le1`$ and $`g<-75535511/400000000`$, so the linear numerator is strictly greater than $`15535511/200000000`$. The component errors can reduce it by at most the amount below.

```math
2\varepsilon_d+\frac{23}{10}\varepsilon_v.
```

A sufficient certificate is $`\varepsilon_v<305719/1152000`$ to keep $`\Phi`$ positive, and $`2\varepsilon_d+(23/10)\varepsilon_v\le15535511/200000000`$ to retain strict positivity of the numerator. Exact arithmetic with both errors at most $`1/60`$ gives a profile floor of $`286519/1152000`$ and a remaining numerator margin strictly above $`3606533/600000000`$. Since $`p_1>2.3>0`$, adding $`p_2^2/p_1`$ cannot decrease it. For this region, the target $`2.2`$ in the preprint's example of (B.19) is therefore exceeded by more than $`0.1`$, conditional on the component bounds.

**Failed attempt.** The same target can fail with larger adverse errors, even at $`t=z/2=1.99`$ inside the selected region. Take the synthetic pair $`\Phi=F+1/10`$ and $`Y\Phi_Y=D+1/10`$ at that one point. Degree-nine alternating lower sums give a positive lower bound for $`\Phi`$ and a strictly negative upper bound for the cross-multiplied numerator. That pair misses the $`p_1>2.3`$ target. It is a control on the test, with no claim that the paper's nonlinear solution has those errors.

Run the [reproducer](check_azimuthal_transfer.py) with `python -B check_azimuthal_transfer.py`. The `--negative` run rejects the synthetic case with exit 1. The computation uses the earlier rational series evaluators from the same directory.

We have a numerical acceptance threshold for the azimuthal transfer. This cycle did not evaluate the constants behind OpenAI's $`O(\Lambda^{-1})`$ approximation, select a concrete $`\Lambda`$, or check the complementary region $`\chi\le0.99`$. A next calculation can trace the approximation constants and test whether their public bounds yield an effective parameter choice.
