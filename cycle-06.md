# Cycle 6 · Find the missing constant for a usable scale

We checked whether the published estimates let us pick a numerical scale small enough in physical distance to keep the model’s two approximation errors within one sixtieth. We found a way to translate the paper’s coefficient bound into those two error limits, but the paper does not give a numerical value for the bound we need. This tells us exactly what to calculate next for the model and leaves the real fluid problem open.

30 November 2026. **Source audit and exact-arithmetic computation.** [Start here](summary.md) · [Cycle 5](cycle-05.md)

## November certificate and checker

The repository accompanying Levent Alpöge and Tristan Buckmaster’s 20 November 2026 preprint still pointed to the same commit, with 2,305 tree paths and zero GitHub releases. The public file-list question was open with zero responses. The authors’ 20 November Lean package describes the certificate data and interval computation as external to that package. No release of their certificate or checker was located on the authors’ public surfaces checked. [Repository](https://github.com/tristanbuckmaster/navier-stokes) · [Releases](https://github.com/tristanbuckmaster/navier-stokes/releases) · [File-list question](https://github.com/tristanbuckmaster/navier-stokes/issues/8) · [Authors’ Lean notes](https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/ad53419de079eb8f95f60313473374624a348546/lean/README.md#L72) · [Buckmaster’s publications](https://cims.nyu.edu/~tristanb/publications/)

In a 29 November 2026 GitHub comment, Sedgwick Mortimer linked a public independent checker. In the checker source we read on 30 November, the tree test checks for the presence of an N_matrix field and the invertibility test reads the supplied V_invertible flag. Other routines compare supplied numbers, and the public worksheet lists 15 transcriptions as pending. This is public checker code. A replay against the authors’ certificate still requires the certificate bytes, the encoding, and evidence that the needed inequalities are recomputed. We read the code and worksheet and did not execute them. [29 November issue comment](https://github.com/tristanbuckmaster/navier-stokes/issues/7) · [Checker source](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py) · [Worksheet](https://github.com/JCMax1A1/ns-cert-verifier/blob/main/TRANSCRIPTION_WORKSHEET.md)

## September approximation constants

In its 8 September 2026 preprint, OpenAI gives the scale relation $`Y=\Lambda X`$ and an error bound $`C_{r,s}/\Lambda`$ in (B.13) for each fixed radial and parameter derivative order. The direct reading at $`Y=4`$ would require $`\Lambda\ge60\max\{C_{0,0},4C_{1,0}\}`$, as well as the admissibility thresholds from Proposition B.2. The preprint gives no numerical values for these constants or thresholds in that argument. We traced them back one step to the fixed-point map. [Coefficient weights and radial inverses, pp. 145–146](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=145) · [Proposition B.2, pp. 146–148](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

In OpenAI’s 8 September preprint, the azimuthal component of the fixed-point map gives the following identity for the error $`E=\Phi-f_0(Y\chi)`$. Here $`T=J_2\chi/2`$ denotes multiplication by $`\chi`$ followed by the scaled radial inverse. If $`A_1`$ bounds $`\|J_2R_1\|_\rho`$ uniformly on the fixed ball for the permitted parameters, we can take $`K=A_1 S(M_\chi)/2`$, with $`M_\chi`$ bounding the multiplication operator by $`\chi`$. [Fixed-point map and inverse bound, p. 148](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=148)

```math
E=\frac{(1+T)^{-1}J_2R_1}{2\Lambda},
\qquad
S(M)=\sum_{k=0}^{\infty}\frac{(40M)^k}{k!(k+1)!},
\qquad
\|E\|_\rho\le\frac{K}{\Lambda}.
```

**Computation.** At parameter derivative order zero, the weights in (B.4) give $`|E_n(\eta)|\le\|E\|_\rho/[20^n(n+1)^2]`$. The constant coefficient vanishes by the normalization at the axis. For all $`n\ge1`$, both $`1/(n+1)^2`$ and $`n/(n+1)^2`$ are at most $`1/4`$. At $`Y=4`$, the geometric tail therefore gives a common bound on the two quantities used in Cycle 5.

```math
\max\{|E(4,\eta)|,|4\partial_Y E(4,\eta)|\}
\le \frac{\|E\|_\rho}{4}\sum_{n=1}^{\infty}(1/5)^n
=\frac{\|E\|_\rho}{16}
\le\frac{K}{16\Lambda}.
```

A sufficient tolerance condition is $`\Lambda\ge15K/4`$. **The missing numerical input is a uniform bound for $`K`$ on an explicitly chosen fixed-point ball and parameter neighborhood**, or equivalently usable bounds on $`M_\chi`$ and $`A_1`$ there. OpenAI’s 8 September 2026 preprint specifies how to choose the complex neighborhood and $`\rho`$ and bounds the scaled remainders symbolically. It gives no numerical $`M_\chi`$, uniform remainder bound $`A_1`$, or ball and Lipschitz estimates to compute the admissible lower threshold $`\Lambda_0`$. A numerical run also needs the amplitude condition $`C\ge C_0(\Lambda)`$, including the supremum in (B.16). The public estimates in this argument therefore supply a recipe and leave the concrete scale undetermined. [Axis choices and coefficient weights, pp. 144–145](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=144) · [Remainders, amplitude and invariant ball, pp. 147–148](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf#page=147)

**Failed attempt.** With synthetic $`K=16`$, scale 60 just certifies the $`1/60`$ tolerance. Scale 59 only gives the upper bound $`1/59`$ and fails to certify it. The [exact-arithmetic script](check_scale_tolerance.py) exits 0 for the first input and exits 1 with `--negative` for the second. Neither synthetic scale is a choice for the preprint’s nonlinear profile.
