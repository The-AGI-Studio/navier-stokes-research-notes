# Navier–Stokes notes by topic

The notes work through selected calculations for three-dimensional incompressible flow. They trace the official alternatives and explain numerical bounds for the September reference profile. Each entry states its mathematical scope. The exact-solution comparison remains an open part of this work.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

These notes work through the September preprint’s terminal heat-profile estimate and give a numerical ceiling for the stress ratio under the stated matching and amplitude assumptions. [Terminal heat-profile estimate](heat-profile-terminal-stress.md)

## The official alternatives and the evidence

| Page | What it shows | What remains outside it |
| --- | --- | --- |
| [The repository and problem](../README.md) | Introduces the regularity and breakdown question and explains the scope of the notes. | A solution of any of the four alternatives. |
| [The four Clay alternatives](../research-map.md) | Gives the whole-space and periodic statements, with the conditions that distinguish them. | An argument satisfying one official alternative in full. |
| [Sources and the status of the claims](../sources.md) | Identifies dated primary sources and the scope of the formal evidence. | Independent verification of everything those sources assert. |
| [Similarity scaling and the numerical certificate](../cycle-01.md) | Reproduces six exact scaling comparisons and identifies missing numerical inputs in the cited release. | The missing interval computation and the claimed breakdown. |
| [Forcing hypotheses in the September and November releases](../cycle-02.md) | Separates whole-space and periodic forcing conditions and traces relevant formal declarations. | The identification of every formal predicate with Clay’s conditions. |

## Building the September reference profile

| Page | What it shows | What remains outside it |
| --- | --- | --- |
| [A scalar lower bound from Appendix B.11](../cycle-03.md) | Checks a truncated expression at the stated endpoint. | The corresponding estimate for the nonlinear profile. |
| [The derivative of the axis comparison model](../cycle-04.md) | Measures the margin available for a nearby azimuthal profile. | An error bound for the actual nearby profile. |
| [An error allowance for the azimuthal transfer](../cycle-05.md) | Gives sufficient tolerances for the value and scaled derivative. | Whether the nonlinear construction meets both tolerances. |
| [The scale required by the coefficient bound](../cycle-06.md) | Reduces a numerical scale choice to a bound on one constant. | A numerical value for that constant. |
| [The source strength needed to preserve shear](../cycle-07.md) | Shows how the scalar shear margin propagates given the starting value and source bound. | The same propagation for an unverified input profile. |
| [The axis multiplier for explicit data](../cycle-08.md) | Bounds one multiplier by 80 for a particular axis-data choice. | A bound on the entire nonlinear remainder. |
| [Arithmetic of the Appendix B.11 truncations](../cycle-09.md) | Checks the accepted cubic endpoint and the failure of a widened quartic comparison. | The analytic truncation estimate and nonlinear transfer. |
| [Pressure at the axis and the scale choice](../cycle-10.md) | Expresses a sufficient scale in terms of one pressure input. | A verified numerical value of that pressure input. |
| [Axis-multiplier arithmetic](../cycle-11.md) | Checks the constants 80 and 3,200 and a wider-radius rejection. | The validity of the physical-profile premises. |
| [Pressure of a prescribed reference schedule](../cycle-12.md) | Bounds the pressure integral in terms of the starting amplitude. | A numerical bound on the starting amplitude itself. |
| [Pressure and scale arithmetic](../cycle-13.md) | Checks the rational envelope and the conditional scale inequality. | Existence of the underlying schedule with the required amplitude. |
| [The smooth step and axial taper](../cycle-14.md) | Gives explicit derivative and local taper bounds for the model. | The cone comparison across the later pulse and exterior. |
| [Axial-taper arithmetic](../cycle-15.md) | Checks the rational taper budgets and a failing smaller parameter. | The smooth-step derivation and the wider profile construction. |
| [Intermediate power-law decay](../cycle-16.md) | Chooses a model decay parameter giving a weighted ratio below one quarter. | Whether all later matching requirements hold for the same choice. |
| [Intermediate-decay arithmetic](../cycle-17.md) | Checks the finite scalar comparisons and rejects a larger test value. | The analytic continuation and its physical interpretation. |
| [Taylor error in the pulse average](../cycle-18.md) | Bounds the two-term Taylor error by the pulse curvature and the squared scale. | The contribution from fitted pulse endpoints without curvature estimates. |
| [Pulse Taylor arithmetic](../cycle-19.md) | Checks the rational coefficients and the failed smaller error cap. | The Taylor estimate as a statement about the full equations. |
| [Two fitted corrections at the pulse end](../cycle-20.md) | Bounds both corrected coefficients with an exponentially small envelope. | Their parameter derivatives without a fitted-amplitude derivative bound. |
| [Endpoint-fit arithmetic](../cycle-21.md) | Checks the inverse bound and a smaller bound that fails. | The existence of a full profile beyond the fitted interval. |
| [Sensitivity of the fitted pulse amplitude](../cycle-22.md) | Gives a slope floor and a bound for the derivative of the fitted strength. | The rest of the stress argument. |
| [Fitted-amplitude arithmetic](../cycle-23.md) | Checks the slope and derivative constants and rejects the stronger test floor. | An analytic regularity claim about solutions. |
| [Curvature of the pulse-end corrections](../cycle-24.md) | Bounds each correction’s curvature and gives a conditional stress-error estimate. | The final stress conclusion without a swirl error bound. |
| [Endpoint-curvature arithmetic](../cycle-25.md) | Checks the rational bounds and a cap below the midpoint curvature. | The nonlocal part of the stress calculation. |
| [Swirl approximation error along the pulse](../cycle-26.md) | Checks the reference swirl error against its allocated tolerance. | The individual axial terms. |
| [Swirl-error arithmetic](../cycle-27.md) | Checks the numbers in the swirl allowance and rejects a smaller test cap. | The profile estimates needed for a PDE conclusion. |
| [Coupled conditions on the reference schedule](../cycle-35.md) | Lists 18 groups of inequalities and identifies an unresolved fit at the stated point in the argument. | A numerical simultaneous choice for the entire construction. |
| [The two swirl moment equations and radial decay](../cycle-36.md) | Bounds the inverse and quadratic pressure term and preserves decay with both moments fitted. | The angular stress sign across the edited supports. |
| [Swirl moment arithmetic](../cycle-37.md) | Checks the correction budgets and rejects a smaller inverse cap. | The analytical fit, contraction and profile construction. |
| [Two moment corrections and a positive angular stress factor](../swirl-moment-correction-and-angular-floor.md) | Derives the moment fit, radial decay and angular floor in one worked note. | The axial stress comparison, the heat replacement and the full equations. |

## Stress bounds from the pulse to the exterior

| Page | What it shows | What remains outside it |
| --- | --- | --- |
| [Local, radial and pressure errors in the axial factor](../cycle-28.md) | Separates and bounds the three reference pulse error terms. | The total angular-to-axial comparison across the later profile. |
| [Axial-remainder arithmetic](../cycle-29.md) | Checks the rational budgets and a failing smaller moment cap. | The derivation of the underlying integral estimates. |
| [The combined reference-pulse stress ratio](../cycle-30.md) | Combines inherited and local errors into an absolute ratio-error bound. | The corresponding result after replacement by the exact solution. |
| [Stress-ratio arithmetic](../cycle-31.md) | Checks the exact ratio coefficients and rejects a smaller ceiling. | The analytic derivation and the Navier–Stokes claim. |
| [Shear and ratio margins on the reference pulse](../cycle-33.md) | Uses both error bounds in the two model stress inequalities. | A uniform comparison for the completed solution. |
| [Arithmetic of both pulse inequalities](../cycle-34.md) | Checks the two margins and rejects two scalar false passes. | The model-to-solution step. |
| [A positive angular factor across the swirl corrections](../cycle-38.md) | Bounds the angular factor across both edits and their gap. | The axial-to-angular ratio and the subsequent heat replacement. |
| [Arithmetic of the angular floor](../cycle-39.md) | Checks the reference-model constants and an oversized edit with the wrong sign. | Angular positivity for a profile outside the stated conditions. |
| [Both stress inequalities across the swirl supports](../cycle-40.md) | Bounds the local reference ratio by 3/219700 and checks the two cone expressions. | The comparison farther out in the exterior. |
| [Arithmetic of the corrected-support stress ratio](../cycle-41.md) | Checks the fractions in the two stress estimates and an oversized input. | The analytic tail argument or the full solution. |
| [The first exterior ramp and the constant hold](../cycle-42.md) | Carries the reference floor and the two stress bounds through that interval. | The return ramp and terminal collar. |
| [Arithmetic of the first ramp and hold](../cycle-43.md) | Checks both margin calculations and rejects a strict-boundary equality. | The integrating-factor step and reference-profile hypotheses. |
| [The return ramp and terminal cutoff](../cycle-44.md) | Gives an angular floor of h/200 through two units of the terminal interval. | A positive constant floor all the way to the zero endpoint. |
| [Arithmetic of the terminal cutoff](../cycle-45.md) | Checks the return-ramp and taper constants and rejects a positive floor at zero. | The analytic taper comparison and the heat profile. |
| [Cancellation at the reference terminal endpoint](../cycle-47.md) | Uses equal kernel masses to bound the stress ratio by a cubic in the remaining logarithmic distance. | The corresponding comparison for the heat profile. |
| [Angular and axial stress in the terminal heat profile](heat-profile-terminal-stress.md) | Makes the September preprint’s stress comparison explicit on the last unit of the terminal interval, with a normalized angular floor of one half and a stress-ratio magnitude below 10⁻³¹. | Exact moment restoration at one joint schedule, the shear test and the passage to a full solution. |
| [An explicit shear bound for the terminal heat profile](heat-profile-shear-and-cone.md) | Gives a heat-slope cap at rescaled radius 16 and checks both stress inequalities on the final unit. | One explicit joint schedule and the passage to an exact solution. |
| [Rational checks for the heat-profile shear estimate](heat-profile-shear-arithmetic.md) | Checks the heat cap, shear margin and cone constants, including the failed radius-eight certificate. | The analytic heat estimates and stress identities. |
| [A sixth-power bound for the terminal stress ratio](terminal-stress-sixth-power.md) | Uses the angular boundary term to give a coefficient for the sixth-power bound on the last unit. | A joint schedule and the comparison with a full solution. |
| [Rational checks for the sixth-power stress bound](terminal-stress-sixth-power-arithmetic.md) | Checks the rational factors and rejects a cubic-only value above the sixth-power ceiling. | The stress identities, matching assumptions and endpoint analysis. |
| [Three moment corrections for the terminal heat profile](heat-profile-three-moment-matching.md) | Gives a uniform inverse bound and a radius sufficient for three exact moment equations. | The preceding joint schedule and the stress margins after the corrections. |
| [Rational checks for the three heat-profile corrections](heat-profile-three-moment-arithmetic.md) | Checks the determinant floor, inverse cap and matching budget, including the half-radius control. | The matrix and heat estimates, smooth matching and the stress margins. |
| [Derivative and stress bounds for the heat correction](heat-correction-derivatives-and-stress.md) | Bounds coefficient derivatives and gives explicit slope and stress tests through the heat switch. | The numerical baseline floors and margins for one joint schedule. |
| [Rational checks for the heat-correction stress tests](heat-correction-stress-arithmetic.md) | Checks the rational derivative and margin budgets and rejects the smaller radius. | The analytic inequalities and the baseline profile conditions. |
| [Stress cone test at a specified reference radius](reference-schedule-cone-test.md) | Gives stage-by-stage swirl and angular floors and tests both physical inequalities at the patch entrance. | A joint cone certificate at a larger radius or a bound for a full solution. |
| [Inputs from the September preprint](september-preprint-inputs.md) | Locates the September preprint inputs and traces which calculations use each one. | Independent verification of the preprint’s arguments or the full time-dependent construction. |
| [A sufficient physical radius on the two swirl supports](swirl-support-physical-cone.md) | Gives a common radius for both physical stress comparisons on the supports and their gap after the heat correction. | The physical margins outside this interval or the construction of an exact solution. |
| [From a leading profile to a local Navier–Stokes field](local-navier-stokes-residual.md) | Identifies the all-orders residual estimate and locates the published criticism of its mean correction. | Independent verification of the local-field construction or the later comparison with a global solution. |

## What remains

| Page | What it shows | What remains outside it |
| --- | --- | --- |
| [Which mathematical steps remain open](../cycle-32.md) | Maps the local results to their premises and the first outstanding implications. | A proof closing any of the listed gaps. |
| [The research record in order](../summary.md) | Locates each calculation and companion check in the order it appeared. | A continuous proof of a Millennium problem alternative. |
