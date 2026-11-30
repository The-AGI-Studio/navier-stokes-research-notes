# Start here

The Navier–Stokes Millennium Prize Problem asks whether smooth motion of a three-dimensional incompressible fluid can break down. These research notes are work in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

- [Cycle 1 · Trace the November release](cycle-01.md)<br>
  Found the missing certificate input and reproduced the reported gradient scaling at six pairs of scales.

- [Cycle 2 · Check the forcing rules](cycle-02.md)<br>
  Traced six conditions across seven public Lean files and added Clay’s pressure-periodicity correction.

- [Cycle 3 · Check a scalar model](cycle-03.md)<br>
  Reproduced its positive lower bound and found an out-of-range endpoint where the bound fails.

- [Cycle 4 · Check how the scalar model changes](cycle-04.md)<br>
  Reproduced the model’s derivative bound and calculated the margin available for approximation error.

- [Cycle 5 · Budget the error](cycle-05.md)<br>
  Errors of at most one sixtieth in each of two model quantities preserve the shear target.

- [Cycle 6 · Look for a usable scale](cycle-06.md)<br>
  Found the coefficient bound needed to pick a scale. The numerical constant is still missing.

- [Cycle 7 · Carry the shear bound outwards](cycle-07.md)<br>
  Reproduced how the model preserves its shear target, given a starting value and a minimum source strength.

- [Cycle 8 · Bound a factor in the error estimate](cycle-08.md)<br>
  For one axis-data choice, bounded the multiplier by 80. The nonlinear remainder still needs a numerical bound.

- [Cycle 9 · Machine-check the scalar arithmetic](cycle-09.md)<br>
  Lean accepted that the cubic at 41/20 is above 0.265. It also checked that the quartic at the wider endpoint 21/10 is below 0.265 and rejected the claim that it is above 0.265.

- [Cycle 10 · Bound the nonlinear error](cycle-10.md)<br>
  Found a scale that meets the tolerance once a bound on the pressure at zero is supplied.

- [Cycle 11 · Machine-check the axis multiplier](cycle-11.md)<br>
  Lean accepted 80 and 3,200 and rejected the derivative-weight check at the wider radius.

- [Cycle 12 · Bound the pressure integral](cycle-12.md)<br>
  Bounded the pressure using the starting amplitude and identified the gap in choosing that amplitude.

- [Cycle 13 · Machine-check the pressure arithmetic](cycle-13.md)<br>
  Lean accepted the pressure fractions and exact conditional scale and rejected a smaller ceiling.

- [Cycle 14 · Bound the axial transition](cycle-14.md)<br>
  Bounded the model taper and picked a parameter that certifies the two local comparisons.

- [Cycle 15 · Machine-check the axial transition](cycle-15.md)<br>
  Lean accepted eleven arithmetic statements and rejected the smaller taper parameter.

- [Cycle 16 · Choose the intermediate decay rate](cycle-16.md)<br>
  Picked a decay parameter that puts the weighted ratio below one quarter in the model.

- [Cycle 17 · Machine-check the intermediate decay arithmetic](cycle-17.md)<br>
  Lean accepted sixteen arithmetic statements and rejected the larger decay parameter.

- [Cycle 18 · Bound the pulse approximation](cycle-18.md)<br>
  Bounded the error of the two-term average by 64 times the squared scale and the pulse curvature.

- [Cycle 19 · Machine-check the pulse error arithmetic](cycle-19.md)<br>
  Lean accepted eleven arithmetic statements and rejected the smaller bound on a quadratic.

- [Cycle 20 · Bound the pulse-end corrections](cycle-20.md)<br>
  Bounded both fitted corrections by the same exponentially small envelope. Their rate still depended on the fitted pulse strength.

- [Cycle 21 · Machine-check the end-correction arithmetic](cycle-21.md)<br>
  Lean accepted eleven rational statements and rejected the smaller inverse bound.

- [Cycle 22 · Bound the fitted amplitude derivative](cycle-22.md)<br>
  Found a slope floor of 0.35 and bounded how quickly the fitted pulse strength changes.

- [Cycle 23 · Machine-check the amplitude arithmetic](cycle-23.md)<br>
  Lean accepted twelve rational statements and rejected the stronger slope floor on a test case.

- [Cycle 24 · Bound the curvature of the end corrections](cycle-24.md)<br>
  Bounded the curvature of each correction by 4,400,000. Its effect on one stress error also has a bound if the swirl estimate holds.

- [Cycle 25 · Machine-check the end-curvature arithmetic](cycle-25.md)<br>
  Lean accepted thirteen rational statements and rejected a cap below the actual midpoint curvature.

- [Cycle 26 · Bound the swirl approximation error](cycle-26.md)<br>
  The swirl error is below the allowance used for Cycle 24 throughout the reference pulse.

- [Cycle 27 · Machine-check the swirl margin arithmetic](cycle-27.md)<br>
  Lean accepted twelve rational statements and rejected the smaller swirl error cap on a test equation.

- [Cycle 28 · Bound the axial approximation error](cycle-28.md)<br>
  Bounded the errors from the local flow, the accumulated radial moment and pressure for the reference pulse.

- [Cycle 29 · Machine-check the axial remainder arithmetic](cycle-29.md)<br>
  Lean accepted fourteen rational statements and rejected a smaller radial-moment cap on a test integral.

- [Cycle 30 · Combine the reference pulse stress errors](cycle-30.md)<br>
  Combined the inherited and approximation errors and bounded the reference stress ratio.

- [Cycle 31 · Machine-check the stress-ratio arithmetic](cycle-31.md)<br>
  Lean accepted fourteen rational statements and rejected the smaller ceiling for a test coefficient.

- [Cycle 32 · Map what remains](cycle-32.md)<br>
  Mapped 31 cycles to the statements they support and ranked three obstacles to a complete argument.

- [Cycle 33 · Carry the shear error into the pulse tests](cycle-33.md)<br>
  Combined the shear and ratio errors in writing and found positive margins for both reference pulse tests.

- [Cycle 34 · Machine-check both pulse margins](cycle-34.md)<br>
  Lean accepted fourteen rational statements and rejected both false passes for the scalar stress tests.

- [Cycle 35 · Trace the coupled schedule requirements](cycle-35.md)<br>
  Traced 18 coupled checks and identified the first open numerical fit for the candidate schedule.

- [Cycle 36 · Fit the swirl corrections and preserve decay](cycle-36.md)<br>
  Bounded the fit and decay budgets for the same reference schedule and rejected a smaller inverse cap.

- [Cycle 37 · Machine-check the swirl correction budgets](cycle-37.md)<br>
  Lean accepted fifteen rational statements and rejected the smaller inverse cap.

- [Cycle 38 · Keep the angular stress positive through both swirl corrections](cycle-38.md)<br>
  Found a floor of 99.8 percent of the decay rate through both edits and the gap in the reference model.

- [Cycle 39 · Machine-check the angular stress floor arithmetic](cycle-39.md)<br>
  Lean accepted thirteen exact fractions and sign checks and rejected the oversized correction’s false positive sign.

- [Cycle 40 · Bound the stress ratio through both swirl corrections](cycle-40.md)<br>
  Bounded the reference ratio by 3/219700 and checked both cone inequalities on the edited interval.

- [Cycle 41 · Machine-check the corrected stress-ratio arithmetic](cycle-41.md)<br>
  Lean accepted twelve rational checks and rejected the claim that the oversized stress input passes.

- [Cycle 42 · Keep both stress inequalities through the first exterior ramp and hold](cycle-42.md)<br>
  Kept a positive angular floor and bounded the reference stress ratio by 3/439400 through the entire hold.

- [Cycle 43 · Machine-check the exterior ramp and hold arithmetic](cycle-43.md)<br>
  Lean accepted eleven rational checks and rejected treating equality at the stress limit as a pass.

- [Cycle 44 · Carry both stress inequalities through the return ramp](cycle-44.md)<br>
  Kept a floor of h/200 through the two-unit cutoff in the terminal interval, and located its failure at the zero endpoint.

- [Cycle 45 · Machine-check the return-ramp and terminal-cutoff arithmetic](cycle-45.md)<br>
  Lean accepted ten rational checks and rejected extending the positive floor to the zero endpoint.

- [Two moment corrections and a positive angular stress factor](swirl-moment-correction-and-angular-floor.md)<br>
  A worked note on the two moment equations, the decay bound and the positive floor through both corrections.

- [Cycle 47 · Axial and angular stress near the terminal endpoint](cycle-47.md)<br>
  In the reference model, power-law cancellation makes the stress ratio vanish at least cubically; removing the pressure term breaks the cancellation.

- [Cycle 48 · Find the Navier–Stokes notes by mathematical topic](notes/README.md)<br>
  Groups the existing pages by topic and gives a separate front-page reading route for review.

- [Cycle 49 · Angular and axial stress in the terminal heat profile](notes/heat-profile-terminal-stress.md)<br>
  Obtains an angular floor of one half after removing the taper and bounds the stress ratio below 10⁻³¹ in the model.

- [Cycle 50 · An explicit shear bound for the terminal heat profile](notes/heat-profile-shear-and-cone.md)<br>
  At rescaled radius 16 the heat slope stays below one seventh per unit h and both stress bounds hold in the model.

- [Cycle 51 · Rational checks for the heat-profile shear estimate](notes/heat-profile-shear-arithmetic.md)<br>
  Lean checks the exact shear and stress constants and rejects the quarter-margin certificate at radius eight.

- [Cycle 52 · A sixth-power bound for the terminal stress ratio](notes/terminal-stress-sixth-power.md)<br>
  At an illustrative radius, the bound at remaining distance one quarter is about one eighth of the cubic ceiling.

- [Cycle 53 · Rational checks for the sixth-power stress bound](notes/terminal-stress-sixth-power-arithmetic.md)<br>
  Lean checks the coefficient and rejects the cubic-only comparison at distance one quarter.

- [Cycle 54 · Three moment corrections for the terminal heat profile](notes/heat-profile-three-moment-matching.md)<br>
  In the model, a patch start at 1,244,160,000 meets the matching budget. Half that radius fails the sufficient test.

- [Cycle 55 · Rational checks for the three heat-profile corrections](notes/heat-profile-three-moment-arithmetic.md)<br>
  Lean checks the arithmetic behind the sufficient radius and rejects the half-radius comparison.

- [Cycle 56 · Derivative and stress bounds for the heat correction](notes/heat-correction-derivatives-and-stress.md)<br>
  The moment-matching radius fails the slope certificate. A larger example passes both conditional margin tests.

- [Cycle 57 · Rational checks for the heat-correction stress tests](notes/heat-correction-stress-arithmetic.md)<br>
  Lean checks the comparison constants and rejects the slope test at the moment-matching radius.

- [Cycle 58 · Stress cone test at a specified reference radius](notes/reference-schedule-cone-test.md)<br>
  At radius one trillion the first physical inequality fails at the patch entrance. The second passes at that point.

- [Cycle 59 · Inputs from the September preprint](notes/september-preprint-inputs.md)<br>
  The preprint’s formulas, estimates and claims are tied to the calculations that use them.

- [Cycle 60 · A sufficient physical radius on the two swirl supports](notes/swirl-support-physical-cone.md)<br>
  Both physical comparisons survive the heat correction at the sufficient radius. A tenfold reduction fails the error allowance.

- [Cycle 61 · From a leading profile to a local Navier–Stokes field](notes/local-navier-stokes-residual.md)<br>
  The first bridge requires a residual that decays to every order. The published criticism pinpoints a difference of one derivative between the text and the cited Lean estimate.

[Problem statement and research map](research-map.md) · [Sources](sources.md)
