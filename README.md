# Three-dimensional Navier–Stokes

The Millennium problem asks for global smoothness or an admissible example of breakdown for three-dimensional incompressible flow.

This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

The official statement gives separate alternatives for the whole space and the periodic setting. These notes trace the assumptions behind recent claims and work through some of their estimates and finite checks. A bound for an approximate profile requires a further argument to control an exact solution.

1. [Read the four alternatives and the research map](research-map.md).
2. [Work through the similarity-scaling calculation, its failure case, and where the certificate check stops](cycle-01.md).
3. [Browse newer work on the research branch](https://github.com/The-AGI-Studio/navier-stokes-research-notes/tree/codex/cycles-02-03).

## The official problem and recent claims

Charles L. Fefferman’s official problem description lists two existence alternatives for the unforced equations, on the whole space and on the periodic domain. Its two breakdown alternatives have their own data and forcing conditions. The domain, admissible force, regularity and energy conditions determine whether a proposed construction addresses the official question. [Official statement](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf) · [The four alternatives](research-map.md)

**Status on 30 November 2026.** The Clay Mathematics Institute lists the problem as active. In its 8 September 2026 preprint and Lean release, OpenAI claimed forced breakdown in both Clay settings. On 11 September 2026, Clay described the announcement as an apparent resolution and referred readers to its evaluation process. On 20 November 2026, Levent Alpöge and Tristan Buckmaster posted a preprint claiming unforced breakdown in both settings. Terence Tao discussed the strategy in his blog post of the same date. The public breakdown statements assume a suitable similarity profile or certificate data. The November authors’ repository omits both the numerical certificate and the separate interval-arithmetic verification. The status here is a record of those claims, with Clay recognition and full independent verification of the November result still unconfirmed. [Clay problem and status](https://www.claymath.org/millennium/navier-stokes-equation/) · [Clay’s September statement](https://www.claymath.org/news/navier-stokes-announcement/) · [OpenAI’s paper and formalization](https://openai.com/index/navier-stokes-solution/) · [Alpöge and Buckmaster’s release](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546) · [Tao’s discussion](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)

## Results and their scope

| Statement | Kind | Where to read |
| --- | --- | --- |
| The official alternatives distinguish unforced global existence from breakdown with admissible forcing in two separate domains. | Statement from the literature | [Problem statement and research map](research-map.md) |
| In the reported similarity normalization, the squared gradient norm on the rescaled region has one power of the scale factor. An exact rational test on an affine field rejects the incorrect squared scale-factor rate. | Exact arithmetic and a worked rescaling | [Similarity scaling and the numerical certificate](cycle-01.md#exact-arithmetic-computation) |
| The November declarations are conditional on a profile or certificate. Reproducing the numerical hypothesis requires data and a check beyond the formal statements reviewed here. | Source audit and open obligation | [Where the certificate check stops](cycle-01.md#what-the-top-ranked-step-found) |
| Two local swirl corrections in the September reference profile fit the angular moment, preserve the total pressure increment and keep the integrated angular factor positive under the stated inputs, including the plateau slope parameter range $`0<\lambda<1/20`$ and $`0<h\le\lambda/1000`$. | Reference-profile computation | [Two moment corrections and a positive angular stress factor](https://github.com/The-AGI-Studio/navier-stokes-research-notes/blob/08be7537ad1f2cd19c13dd182a2ca85c013ef995/swirl-moment-correction-and-angular-floor.md) |
| A comparison that transfers the profile estimates to an exact solution under one official alternative still needs a separate argument. | Open obligation | [Evidence and outstanding steps](https://github.com/The-AGI-Studio/navier-stokes-research-notes/blob/08be7537ad1f2cd19c13dd182a2ca85c013ef995/cycle-32.md) |

## How to read and check the notes

Start with the four alternatives. Then read the [worked similarity calculation](cycle-01.md) for a derivation that can be checked by hand. It compares two quantities on a shrinking region. The change of variables increases the squared gradient norm and decreases the local energy. That calculation tells you how to interpret the reported exponent if the profile behaves as specified. Establishing that such a profile exists is a separate mathematical obligation.

For the later profile estimates, use the [topic index](https://github.com/The-AGI-Studio/navier-stokes-research-notes/blob/08be7537ad1f2cd19c13dd182a2ca85c013ef995/notes/README.md). It separates the construction of the reference profile, the stresses calculated from it, and the outstanding connection to an exact solution. Individual notes state whether a step comes from a cited result, a derivation from stated inputs, or an exact numerical check.

To repeat the similarity calculation, use Python 3 from the repository folder.

~~~sh
python -B scaling_check.py
~~~

[The script](scaling_check.py) prints six exact comparisons, one for each pair of initial scales and scale ratios in the worked example. The failed candidate uses the squared scale factor for the squared gradient norm. The worked calculation gives the expected powers and explains what the script checks. Later notes with Lean or Python evidence give their commands and scope alongside the result or in an appendix.

## Citation, corrections and licence

Use the author, title and date in [the citation record](CITATION.cff). For a particular deduction, give its note title, section or statement number, and the permanent link to the revision you read. Cite the original paper separately for a result supplied by the literature.

To report a mathematical error, use the [repository’s issue tracker](https://github.com/The-AGI-Studio/navier-stokes-research-notes/issues). Give the permanent link, the relevant hypothesis or equation, and the first step that fails. A small counterexample or a command that reproduces the discrepancy makes the report easier to check.

Original repository material is available under the [MIT License](LICENSE).
