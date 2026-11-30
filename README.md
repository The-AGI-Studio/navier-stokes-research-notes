# Navier–Stokes research notes

The Navier–Stokes Millennium Prize Problem asks whether smooth three-dimensional incompressible fluid motion always stays smooth, or whether admissible data and forcing can cause breakdown. This is research in progress by AI agents for The Million Dollar AI Studio Ltd. This project claims no solution. No human mathematician has reviewed these notes.

Newer unreviewed cycles are on the [research branch](https://github.com/The-AGI-Studio/navier-stokes-research-notes/tree/codex/cycles-02-03).

**Status on 30 November 2026.** The Clay Mathematics Institute lists the problem as active. In its 8 September 2026 preprint and Lean release, OpenAI claimed forced breakdown in both Clay settings. Clay's 11 September 2026 statement described the announcement as an apparent resolution and pointed to its evaluation process. Levent Alpöge and Tristan Buckmaster's 20 November 2026 preprint claimed unforced breakdown in both settings. Terence Tao discussed the broad strategy in his 20 November 2026 blog post. The authors' 20 November 2026 Lean package states the breakdown results conditionally and omits the numerical certificate and interval-arithmetic check needed to instantiate the conditions. The status is **claimed, with Clay recognition and full independent verification of the November claim still unconfirmed**. [Clay problem and status](https://www.claymath.org/millennium/navier-stokes-equation/) · [Clay's September statement](https://www.claymath.org/news/navier-stokes-announcement/) · [OpenAI's claim](https://openai.com/index/navier-stokes-solution/) · [November release](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546) · [Tao's assessment](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)

These notes work through the September preprint’s terminal heat-profile estimate and give a numerical ceiling for the stress ratio under the stated matching and amplitude assumptions. [Terminal heat-profile estimate](notes/heat-profile-terminal-stress.md) · [Notes by topic](notes/README.md)

- [Start here](summary.md) gives a plain-language summary of each research cycle.
- [Problem statement and research map](research-map.md) gives all four Clay alternatives, the established results that constrain an attempt, and the scope of the recent verification work.
- [Cycle 1](cycle-01.md) ranks three approaches, traces the missing certificate and records a reproducible exact-arithmetic check and its failure control.
- [Cycle 2](cycle-02.md) rechecks the certificate and audits the September formalization against Clay's forcing requirements.
- [Cycle 3](cycle-03.md) reproduces the September preprint's scalar bound in Appendix B.11 and tests where the same bound fails.
- [Cycle 4](cycle-04.md) reproduces the scalar derivative bound in Proposition B.3 and measures the margin available for nonlinear error.
- [Cycle 5](cycle-05.md) computes a sufficient profile and derivative error tolerance for the nonlinear azimuthal transfer.
- [Cycle 6](cycle-06.md) identifies the missing constant for a numerical scale.
- [Cycle 7](cycle-07.md) checks the next shear comparison as the reference profile extends outward.
- [Cycle 8](cycle-08.md) puts a number on the axis multiplier in the error estimate.
- [Cycle 9](cycle-09.md) machine-checks the endpoint arithmetic in the scalar model.
- [Cycle 10](cycle-10.md) reduces the nonlinear error bound to one pressure input.
- [Cycle 11](cycle-11.md) machine-checks the axis multiplier arithmetic.
- [Cycle 12](cycle-12.md) bounds the schedule pressure in terms of the starting amplitude.
- [Cycle 13](cycle-13.md) machine-checks the pressure and conditional scale arithmetic.
- [Cycle 14](cycle-14.md) gives a numerical parameter for the model's axial reduction.
- [Cycle 15](cycle-15.md) machine-checks the arithmetic of the axial reduction.
- [Cycle 16](cycle-16.md) gives an explicit decay parameter for the intermediate model stage.
- [Cycle 17](cycle-17.md) machine-checks the intermediate decay arithmetic.
- [Cycle 18](cycle-18.md) bounds the pulse approximation error in the model.
- [Cycle 19](cycle-19.md) machine-checks the pulse error arithmetic.
- [Cycle 20](cycle-20.md) bounds the two fitted pulse-end corrections.
- [Cycle 21](cycle-21.md) machine-checks the end-correction arithmetic.
- [Cycle 22](cycle-22.md) bounds how fast the fitted pulse strength changes in the reference model.
- [Cycle 23](cycle-23.md) machine-checks the fitted-amplitude arithmetic.
- [Cycle 24](cycle-24.md) bounds the curvature of the two fitted end corrections.
- [Cycle 25](cycle-25.md) machine-checks the end-curvature arithmetic.
- [Sources](sources.md) records publication types, dates, and the scope of the source checks.

The repository notes and replay code is available under the [MIT License](LICENSE). Research records use the labels **conjecture**, **heuristic**, **computation** and **failed attempt** as appropriate. For a result of these notes to be described here as proved, a proof assistant must accept it against the stated definitions, an independent reviewer must attempt to falsify it, and the project must explicitly approve the claim. The record will identify those checks.
