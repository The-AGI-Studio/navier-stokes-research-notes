# Rational checks for the sixth-power stress bound

We tested the numbers in the comparison between the cubic and sixth-power bounds for the terminal heat-profile model. Lean accepted seven rational statements and rejected the claim that the cubic-only test value meets the sixth-power ceiling at remaining distance one quarter. The check covers the arithmetic, while the stress identities, heat-profile analysis and comparison with a full Navier–Stokes solution lie outside it.

## The rational statements

The [written estimate](terminal-stress-sixth-power.md) bounds the stress ratio on the last logarithmic unit by $`C_6\delta^6`$, where $`C_6/C_3=X_b/[8(1-2h)]`$ and $`C_3`$ is the earlier cubic coefficient. The formal file works with fixed rational inputs. For the example it takes $`X_b=64`$, $`\delta=1/4`$, and the worst allowable value of $`1-2h`$ when $`h\le1/20000`$. It expresses the two ceilings in units of $`C_3`$.

| Declaration | Statement checked |
| --- | --- |
| `boundaryFactors` | The two boundary factors are $`4`$ and $`8`$, and the angular floor factor is positive. |
| `ratioFactors` | The coefficient transitions are $`3/32`$, $`3/16`$ and $`3/8`$. |
| `positiveShearFloor` | At the given cap on $`h`$, the rational shear floor is $`9999/10000>0`$. |
| `exampleCaps` | The cubic power is $`1/64`$, the sixth power is $`1/4096`$, and the normalized sixth-power ceiling is $`625/319968`$. |
| `relativeCap` | At remaining distance one quarter, the sixth-to-cubic ceiling ratio is $`1250/9999<1/7`$. |
| `ratioAtUnitDistance` | At remaining distance one, the ratio of those ceilings is $`80000/9999>1`$. |
| `cubicOnlyControl` | The normalized sixth-power ceiling is strictly below the cubic-only test value at one quarter. |

Lean 4.8.0 reports exactly `[propext]` for every declaration. The file adds no axioms. The derivation of the angular boundary term, the sign of the angular integrals, the axial pressure estimate and the restored moment identities are mathematical inputs to the arithmetic. The example leaves open whether the chosen rescaled radius occurs in a jointly admissible schedule.

## Reproduce the check

Run the [Lean source file](../formal-proofs/TerminalStressSixthPower.lean) from the repository root with Lean 4.8.0.

~~~sh
lean formal-proofs/TerminalStressSixthPower.lean
~~~

The file prints the axiom lists and includes a guarded rejection of `cubicCap ≤ sixthCap`. For a separate negative test, copy the file and replace the comparison in `cubicOnlyControl` by `cubicCap ≤ sixthCap`, keeping `by decide`. The copy exits with status 1 because Lean detects that inequality is false.
