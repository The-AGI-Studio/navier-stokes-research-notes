# Cycle 43 · Machine-check the exterior ramp and hold arithmetic

We asked Lean to check the numbers used to extend the stress comparison in the reference model. Lean accepted eleven exact fraction checks and rejected the claim that equality at the stress limit counts as a pass. This checks the arithmetic for the ramp and hold and leaves the fluid-profile derivation and the Navier–Stokes problem open.

## Checks and dependencies

The [Lean file](ExteriorRampHold.lean) uses Lean 4.8.0 and checks the fractions in [Cycle 42](cycle-42.md). Every declaration in the table has exactly the axiom list `[propext]`, Lean’s built-in propositional extensionality axiom. The file adds no axioms.

| Lean declaration | Rational result |
| --- | --- |
| `parameterCeilings` | The cap on $`h`$ is $`1/20000`$, and twice that cap is $`1/10000`$. |
| `lastBumpEndpoint` | The final unedited plateau spans $`17/20`$ units. |
| `angularFloorFactor` | The angular floor coefficient is the positive fraction $`999/1000`$. |
| `holdGrowthFloor` | The linear growth coefficient is at least $`19999/20000`$. |
| `opposingAxialCaps` | The pressure cap of $`10001/10000`$ is below the radial cap $`4/3`$. |
| `axialToAngularFactor` | Dividing by the angular floor coefficient gives $`4000/2997<3/2`$. |
| `uniformRatioCap` | The rounded stress ratio cap is $`3/439400<7/1000000`$. |
| `holdShearCap` | The shear ceiling is $`4>2`$. |
| `coneBudget` | The upper bound for the second cone expression is $`9/96536180000<1/10^{10}`$. |
| `coneMargin` | The second cone margin exceeds $`2-1/10^{10}`$. |
| `strictBoundary` | The synthetic input $`w=1`$ attains the limit $`2`$. |

From the repository folder, run:

~~~sh
lean ExteriorRampHold.lean
~~~

For the false variant, replace only `2 ≤ coneExpression 1` in `strictBoundary` with `coneExpression 1 < 2` in a disposable copy. Lean rejects the altered comparison with exit 1. The original file also includes a guard against that false assertion succeeding.

The angular equation, its integrating-factor comparison, the signed tail integrals, and the model’s transition and hold remain the written and cited analysis in Cycle 42. The arithmetic here uses their constants. The later transition and a full solution remain outside this check.
