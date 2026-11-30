# Rational checks for the heat-profile shear estimate

We tested the arithmetic that turns the heat-profile model’s shear estimate into two stress comparisons. Lean accepted nine rational statements, including the margin at radius $`16`$, and rejected the comparison that would give the same quarter-margin at radius $`8`$. The check leaves the heat integrals, the stress identities and the connection to a full Navier–Stokes solution outside its scope.

## What the formal file checks

The [shear estimate](heat-profile-shear-and-cone.md) derives the rational cap for the heat loss per unit $`h`$. The formal file uses $`h_*=1/20000`$ and checks the cap
```math
 B(X)=\frac{(1+h_*)\,2/X}{1-h_*(1+h_*)\,2/X}
```
at two radii. The analytic argument explains why this rational expression bounds the heat loss and why the denominator is positive for the required range.

| Exact declaration | Arithmetic checked |
| --- | --- |
| `heatArguments`, `admissibleRadiusDenominators` | Heat argument caps $`1/8`$ and $`1/4`$ at the two radii, the input numerator at $`16`$, and both denominator signs. |
| `radiusSixteenCertificate`, `taperBudget` | $`B(16)=400020000/3199979999<1/7<1/4`$, and the taper cap $`9/50<1/4`$. |
| `shearFloor` | Combining the shear losses leaves $`237/175>4/3`$ per unit $`h`$. |
| `stressRatioBudget`, `stressConeBudget` | The Cycle 49 ratio cap is positive and below $`10^{-31}`$. With the upper shear increment, the second stress comparison is bounded by $`10^{-66}<2`$. |
| `radiusEightValue`, `radiusEightControl` | $`B(8)=400020000/1599979999>1/4`$. This upper bound cannot certify the quarter-margin at $`8`$. |

Each of the nine named declarations reports exactly `[propext]` in Lean 4.8.0, with no added axioms. Lean checks the rational comparisons. The integral estimate for the heat factor, the taper bound used as input, and the correspondence between the shear coordinates and the physical stresses are given in the earlier written calculation and its sources.

## Reproduce the check

Run this command from the repository root with Lean 4.8.0. The [source file](../formal-proofs/TerminalHeatShear.lean) includes the failing comparison as a guarded check and prints the axiom lists.

~~~sh
lean formal-proofs/TerminalHeatShear.lean
~~~

For a direct false variant, copy the file and replace the comparison in `radiusEightControl` by `heatLossPerH 8 < (1 / 4 : Lean.Rat)`, leaving its `by decide` unchanged. The copy exits with status 1 because Lean detects that comparison is false. The failure concerns this arithmetic certificate at radius $`8`$.
