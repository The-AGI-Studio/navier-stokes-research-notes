# Cycle 45 · Machine-check the return-ramp and terminal-cutoff arithmetic

We asked Lean to check the numbers behind the reference model’s return ramp and terminal cutoff. Lean accepted ten exact rational checks and rejected a version that still demands a positive floor at the zero endpoint. This checks the arithmetic behind the model calculation and leaves the profile analysis and the full Navier–Stokes problem open.

## Checks and dependencies

The [Lean file](TerminalAngularFloor.lean) uses Lean 4.8.0 to check the rational constants in [Cycle 44](cycle-44.md). Every declaration has exactly the axiom list [propext], Lean’s standard propositional extensionality axiom. The file adds no axioms.

| Lean declaration | Rational result |
| --- | --- |
| `parameterCaps` | The positive upper cap on $`h`$ is $`1/20000<1`$. |
| `taperAdmissibility` | The taper stays above $`1/2`$, and the derivative coefficient $`9/50`$ is strictly below $`1/4`$. |
| `returnRampFloor` | The ramp lower-bound coefficient, expressed per unit $`h`$, is $`333`$. |
| `handoffRange` | The positive floor $`1/200`$ is below the handoff cap $`27/50`$, which is below $`333`$. |
| `opposingAxialCaps` | The radial cap $`4/3`$ exceeds the pressure cap $`1+2/20000`$. |
| `axialRatioFactor` | Combining the axial and angular constants gives $`800/(3\cdot219700)`$. |
| `axialRatioCap` | The uniform ratio cap is $`1/(329550000\cdot20000^4)<1/10^{25}`$. |
| `shearCeiling` | At $`l=-1`$ the shear is $`4>2`$. |
| `secondConeBudget` | The upper bound on the second expression is less than $`2/10^{50}`$ and less than $`2`$. |
| `cutoffControl` | The endpoint value $`0`$ is below the required floor $`1/200`$. |

Run from the repository folder:

~~~sh
lean TerminalAngularFloor.lean
~~~

The built-in control checks that the tactic cannot establish the opposite endpoint inequality. To reproduce the rejection in a disposable copy, change only the theorem statement of `cutoffControl` from `terminalEndpointPerH < terminalFloorPerH` to `terminalFloorPerH ≤ terminalEndpointPerH` and run Lean on the copy. It exits 1 and reports the changed proposition false. An earlier run also hit the default recursion limit on the rational comparison with $`10^{50}`$. The final version raises that limit locally for the single declaration, and the clean run exits 0.

The file takes the model constants as inputs. The return-ramp integration, the midpoint symmetry of the smooth step, the backward integral that gives the positive floor and its exact vanishing at the endpoint, and the conversion of swirl loss into a stress-ratio bound are the analysis in Cycle 44. They remain outside this machine check, as do the heat replacement and the construction of a solution.
