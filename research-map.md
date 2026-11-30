# Problem statement and research map

30 November 2026. The current status is recorded in the [README](README.md). The results below are attributed to their sources. The four alternatives reproduce the mathematical requirements of Fefferman's official description in fresh wording, with his equation numbers retained for comparison.

## The four Clay alternatives

Fix any viscosity $`\nu>0`$ and dimension three. The velocity $`u`$ and scalar pressure $`p`$ solve the system with prescribed initial velocity $`u_0`$ and body force $`f`$.

```math
\partial_t u+(u\cdot\nabla)u=\nu\Delta u-\nabla p+f,
\qquad \nabla\cdot u=0,\qquad u(x,0)=u_0(x).
```

On $`\mathbb{R}^3`$, the data and force must obey all the derivative bounds in (4) and (5). For every spatial multi-index $`\alpha`$ and nonnegative integers $`m,K`$, the relevant constants are uniform over the displayed domain.

```math
|\partial_x^\alpha u_0(x)|\le C_{\alpha K}(1+|x|)^{-K},
\qquad
|\partial_x^\alpha\partial_t^m f(x,t)|\le C_{\alpha mK}(1+|x|+t)^{-K}.
```

An admissible whole-space solution has $`u,p\in C^\infty(\mathbb{R}^3\times[0,\infty))`$ and uniformly bounded kinetic energy, $`\sup_{t\ge0}\int_{\mathbb{R}^3}|u(x,t)|^2\,dx<\infty`$, as in (6) and (7).

In the periodic setting, $`u_0`$ and $`f`$ are spatially periodic under the three unit coordinate translations in (8). The smooth force obeys (9), $`|\partial_x^\alpha\partial_t^m f(x,t)|\le C_{\alpha m K}(1+|t|)^{-K}`$ for all those indices. The solution on the covering space has smooth $`u,p`$ for all $`t\ge0`$ and periodic velocity $`u`$, as in (10) and (11). The appended Clay erratum also requires periodic pressure. [Clay erratum](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf#page=6) · [Fefferman, official problem description, pp. 11–12](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)

| Alternative | Exact requirements in equivalent wording |
| --- | --- |
| **A. Whole-space existence and smoothness** | For every smooth, divergence-free $`u_0`$ obeying (4), with $`f=0`$, there is a global solution of the system obeying (6) and (7). |
| **B. Periodic existence and smoothness** | For every smooth, divergence-free, spatially periodic $`u_0`$ obeying (8), with $`f=0`$, there is a global solution of the system obeying (10), (11) and the appended pressure-periodicity requirement. |
| **C. Whole-space breakdown** | There exist smooth, divergence-free $`u_0`$ and smooth $`f`$ obeying (4) and (5) for which no global solution of the system obeys (6) and (7). |
| **D. Periodic breakdown** | There exist smooth, divergence-free $`u_0`$ and smooth $`f`$ obeying (8) and (9) for which no global solution of the system obeys (10) and (11). |

Clay asks for one of A–D. C and D allow $`f=0`$ as well as admissible nonzero forcing. An unforced counterexample on both domains would refute A and B and establish C and D. A counterexample with nonzero forcing can establish C or D and leaves the corresponding unforced question open. [Fefferman, official problem description, p. 12](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf#page=2)

## Established results and barriers

### Existence and partial regularity

- Jean Leray's 1934 Acta Mathematica paper constructs global finite-energy weak solutions. His energy bound controls $`L^\infty_t L^2_x`$ and the time integral of $`\|\nabla u\|_2^2`$. Smooth data admit smooth solutions locally in time. The analogous unforced global regularity questions in two dimensions are classical. [Leray (1934)](https://doi.org/10.1007/BF02547354) · [Fefferman, pp. 12–13](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf#page=2)
- Caffarelli, Kohn and Nirenberg's 1982 journal paper showed that the possible interior singular set of a suitable weak solution, under their hypotheses, has zero one-dimensional parabolic Hausdorff measure. Suitability includes a local energy inequality. Their smallness estimates concern scale-invariant quantities on backward parabolic cylinders. A set of zero measure can still contain singular points. [Fefferman's official survey of Caffarelli, Kohn and Nirenberg (1982)](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf#page=4)

### Critical-space criteria

- The Ladyzhenskaya–Prodi–Serrin range $`u\in L^q(0,T;L^p(\mathbb{R}^3))`$, $`3<p\le\infty`$, $`2/q+3/p=1`$, is a regularity criterion. Escauriaza, Seregin and Šverák's 2003 journal paper handles the endpoint $`L^\infty_t L^3_x`$ using backward uniqueness. These are conditions on the evolving solution. The endpoint uses ordinary spatial $`L^3`$. Tao's 2019 preprint obtains quantitative bounds conditional on the critical $`L^3`$ bound. [Serrin (1962)](https://doi.org/10.1007/BF00253344) · [Escauriaza, Seregin and Šverák (2003)](https://doi.org/10.1070/RM2003v058n02ABEH000609) · [Tao](https://arxiv.org/abs/1908.04958)
- Critical initial-data smallness gives global well-posedness, for example in Koch and Tataru's 2001 journal paper on the $`\mathrm{BMO}^{-1}`$ framework. Smallness of an initial norm and boundedness of a norm along the flow are different hypotheses. Barker and Popkin’s February 2026 preprint localizes a slightly supercritical Orlicz regularity criterion for three-dimensional incompressible Navier–Stokes. Its proof uses quantitative estimates for critically bounded solutions of a forced equation whose forcing comes from localization. [Koch and Tataru](https://math.berkeley.edu/~tataru/papers/nas.pdf) · [Barker and Popkin](https://arxiv.org/abs/2602.09951v1)

### Non-uniqueness of weak solutions

- Buckmaster and Vicol's 2019 Annals paper constructs non-unique finite-energy weak solutions of the unforced periodic equation. The result concerns a weak class broader than the Leray–Hopf energy class. Albritton, Brué and Colombo's 2022 Annals paper exhibits distinct Leray solutions with the same zero initial velocity and the same body force in a weaker forcing class than Clay's. [Buckmaster and Vicol (2019)](https://arxiv.org/abs/1709.10033) · [Albritton, Brué and Colombo (2022)](https://annals.math.princeton.edu/2022/196-1/p03)
- Thomas Hou, Yixuan Wang and Changhe Yang’s March 2026 revision claims a computer-assisted construction of multiple suitable Leray–Hopf solutions with the same compactly supported initial velocity, smooth away from the origin, for the unforced whole-space problem. Hou, Qin, Song and Zhang's 4 November 2026 preprint claims suitable Leray–Hopf non-uniqueness by a viscous cascade, also with initial data singular at the origin. Both claims start outside Clay's smooth-data class. In the Leray–Hopf class, weak–strong uniqueness identifies an energy solution with a sufficiently regular solution for as long as the latter exists with the same data. [Hou, Wang and Yang, March 2026 preprint, Theorem 1](https://arxiv.org/html/2509.25116v2#Thmtheorem1) · [Hou, Qin, Song and Zhang](https://arxiv.org/abs/2611.06117) · [Weak–strong uniqueness in the Prodi–Serrin class, Tao §2](https://arxiv.org/abs/1402.0290)

### Supercriticality and the nonlinear term

For the unforced whole-space equation, the scaling at fixed viscosity is $`u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)`$ with pressure $`p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t)`$. At a fixed rescaled time the $`L^p`$ norm has scaling factor $`\lambda^{1-3/p}`$. Thus concentration at large $`\lambda`$ makes the $`L^2`$ norm smaller and leaves the $`L^3`$ norm unchanged. The energy and integrated dissipation both scale as $`\lambda^{-1}`$ in squared form, so the basic energy bound permits concentration at arbitrarily small scales. Tao's 2016 journal paper constructs blow-up for an averaged Navier–Stokes equation retaining the energy cancellation and relevant nonlinearity bounds. A positive argument applicable unchanged to that averaged equation would fail. Stan Palasek's 13 May 2026 shell-model preprint gives a further comparison, in a model with its own interactions. [Tao (2016)](https://arxiv.org/abs/1402.0290) · [2026 shell-model preprint](https://arxiv.org/abs/2605.13827)

### Computer-assisted blow-up

- Chen and Hou’s two-part proof gives a computer-assisted finite-time singularity from smooth, finite-energy data for axisymmetric 3D Euler flow in a periodic cylinder with boundary. Part I develops the nonlinear stability argument and Part II supplies the rigorous numerical inequalities. Their 2025 PNAS article summarizes the proof. Euler sets $`\nu=0`$, and their geometry is part of the argument. Thomas Hou's 2022 revised numerical manuscript proposes a candidate for the viscous equations. [Part I](https://arxiv.org/abs/2210.07191) · [Part II, SIAM article](https://users.cms.caltech.edu/~hou/papers/MMS-Numerics-2025.pdf) · [2025 PNAS overview](https://users.cms.caltech.edu/~hou/papers/chen-hou-singularity-formation-in-3d-euler-equations-with-smooth-initial-data-and-boundary.pdf) · [Hou, numerical investigation](https://arxiv.org/abs/2107.06509)
- Candidate profiles must respect Liouville obstructions. Nečas, Růžička and Šverák's 1996 journal article excludes nonzero stationary Leray profiles in $`L^3`$. Chae's 2015 revised manuscript excludes certain asymptotically discretely self-similar profiles with $`L^3`$ control, and Chae and Wolf's 2017 revised manuscript excludes a backward discretely self-similar scenario near scale factor one under its hypotheses. Thus discrete similarity alone supplies no escape. A proposed profile needs a precise tail and parameter analysis. [Nečas, Růžička and Šverák (1996)](https://doi.org/10.1007/BF02551584) · [Chae](https://arxiv.org/abs/1306.0305) · [Chae and Wolf](https://arxiv.org/abs/1610.09464)

## What has been checked about the 2026 blow-up claims

| Claim | Who checked what |
| --- | --- |
| **8 September. OpenAI, forced, C and D** | Future Present Labs reports that its pinned Lean build succeeded and that the two audited Navier–Stokes declarations and the two audited Euler declarations depended only on standard Lean axioms. Its optional Comparator replay was outside that audit. In their 6 October 2026 preprint, Bastounis, Circelli and Hansen independently compared natural-language and Lean materials and report that the Lean argument does not correspond to the written argument. A kernel pass supports the formal statements it checked. Whether the formal definitions match every material hypothesis in Fefferman and how the paper's argument compares are separate questions. Clay's 11 September 2026 announcement places assessment of the claimed result within its evaluation process. The 29 October 2026 HOL Light development reports a second formalization and a statement-equivalence check against a separate encoding of the Clay text. [HOL Light development](https://raw.githubusercontent.com/hol-light-family/Navier_Stokes/47f0ed8928fcaa02db4bac3ae4ecba37599cf9a1/README.md) [OpenAI manuscript and repository](https://openai.com/index/navier-stokes-solution/) · [Avery Wagar’s Future Present Labs audit, 9 September 2026](https://raw.githubusercontent.com/FuturePresentLabs/ns-verify/485a9c9c016bfce5fc6620ba8cceef6babe40b04/audits/20260909T120225Z.md) · [Independent semantic critique](https://arxiv.org/abs/2610.08144) · [Clay's statement](https://www.claymath.org/news/navier-stokes-announcement/) |
| **20 November. Alpöge and Buckmaster, unforced, whole space and torus** | In his 20 November 2026 blog post, Tao discusses the argument's strategy. In its 23 November 2026 public source audit, the DEBRIEF project records what the preprint and Lean source cover. The authors' 20 November 2026 release says the required certificate and interval check are external and the release patch was unrebuilt at assembly. The public issue asking for hash and serialization details remained open on 30 November. No end-to-end independent reproduction was located for this claim. [Paper at the release commit](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf) · [Tao's assessment](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/) · [Independent source audit](https://github.com/Nervous-Machine/DEBRIEF-math-navierstokes) · [Authors' verification notes](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546) · [Certificate packaging question](https://github.com/tristanbuckmaster/navier-stokes/issues/8) |
