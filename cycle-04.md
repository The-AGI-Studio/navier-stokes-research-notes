# Cycle 4 · Reproduce the azimuthal endpoint derivative bound

30 November 2026. [Research map](research-map.md) · [Previous computation](cycle-03.md)

**November certificate check.** The public repository for Levent Alpöge and Tristan Buckmaster's 20 November 2026 preprint remained at `ad53419de079eb8f95f60313473374624a348546`. Its recursive tree listed 2,305 paths, its GitHub Releases page listed zero releases, and the public question about the certificate hash and file list was open with zero replies. The authors' pinned Lean notes describe the certificate data and interval check as external to the formalization. Buckmaster's public research page linked to the same paper. We found no usable certificate or checker on these surfaces. [Authors' repository](https://github.com/tristanbuckmaster/navier-stokes) · [Releases](https://github.com/tristanbuckmaster/navier-stokes/releases) · [Certificate question](https://github.com/tristanbuckmaster/navier-stokes/issues/8) · [Pinned Lean notes](https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/ad53419de079eb8f95f60313473374624a348546/lean/README.md) · [Buckmaster's research page](https://cims.nyu.edu/~tristanb/)

**Computation.** OpenAI's 8 September 2026 preprint, Proposition B.3, bounds the linear azimuthal derivative combination at the outer endpoint $`Y=4`$. Write $`z=Y\chi`$ and $`t=z/2`$. On the region $`\chi>0.99`$, one has $`99/50<t\le2`$. Differentiating the entire scalar series of (B.10) term by term gives the combination below. [Proposition B.3, pp. 149–150](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=149)

```math
g(z)=f_0(z)+z f'_0(z)=\sum_{n=0}^{\infty}\frac{(-t)^n}{(n!)^2}.
```

For $`n\ge1`$ the ratio of consecutive magnitudes is at most $`1/2`$. Truncation after degree four therefore gives a strict upper bound $`Q(t)`$. On the full closed interval from $`99/50`$ to $`2`$, the computed derivative upper bound is negative. The left endpoint gives the maximum of the bounding polynomial.

```math
Q(t)=1-t+\frac{t^2}{4}-\frac{t^3}{36}+\frac{t^4}{576},
\qquad
Q'(t)\le-\frac{(99/50)^2}{12}+\frac{8}{144}<0,
\qquad
Q(99/50)=-\frac{75535511}{400000000}.
```

The bound is $`-0.1888387775`$, below the preprint's $`-0.18`$ threshold. By the scalar bound checked in Cycle 3, $`0<f_0(z)\le1`$. Thus the ratio $`p_{\mathrm{lin}}=-2zf'_0/f_0=2-2g/f_0`$ is strictly above $`475535511/200000000=2.377677555`$. To retain the preprint's target $`p_1>2.3`$ uniformly on this region, a sufficient bound on the absolute ratio error $`|p_1-p_{\mathrm{lin}}|`$ is $`15535511/200000000=0.077677555`$. Using only $`g<-0.18`$ gives the smaller sufficient allowance $`0.06`$.

**Failed attempt.** Extending $`g<-0.18`$ to $`t=1.9`$ fails. There the degree-five lower bound already exceeds $`-0.18`$. The [reproducer](check_azimuthal_derivative.py) runs the calculation with `python -B check_azimuthal_derivative.py`, and with `--negative` it rejects that extension with exit 1.

The calculation covers the linear endpoint and gives a sufficient allowance in the ratio. It leaves the actual nonlinear error in (B.13) unevaluated. The next calculation turns the ratio requirement into separate tolerances on the normalized profile and its radial derivative.
