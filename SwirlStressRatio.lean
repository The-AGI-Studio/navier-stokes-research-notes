import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def scaleCap : Lean.Rat := 1 / 20
def hCap : Lean.Rat := scaleCap / 1000
def supportLength : Lean.Rat := 2 * (3 / 10)
def squaredDerivativeCap : Lean.Rat := 4 * (60 * 324)
def oneTailDerivative : Lean.Rat := (1 / 2) * supportLength * squaredDerivativeCap
def axialCap : Lean.Rat :=
  4 / 3 + 1 + 2 * hCap + 2 * oneTailDerivative * ratPower scaleCap 6

def swirlCoefficient : Lean.Rat := 48 / (240 * ratPower 13 3)
def relativeSwirlCap : Lean.Rat := swirlCoefficient * scaleCap
def angularFloor : Lean.Rat := 499 / 500
def ratioCoefficient : Lean.Rat := (5 / 2) / angularFloor
def ratioCap : Lean.Rat := 3 * relativeSwirlCap

def coneShear : Lean.Rat := 2 + 3 * scaleCap

def secondConeExpression (w : Lean.Rat) : Lean.Rat :=
  (coneShear - 2) * ratPower w 2

theorem plateauDecayComparison : (3 / 4 : Lean.Rat) / 1000 < 1 / 2 := by decide

theorem parameterCap : 2 * hCap = 1 / 10000 := by decide

theorem derivativeDensity : squaredDerivativeCap = 77760 := by decide

theorem derivativeIntegrals : supportLength = 3 / 5 ∧
    oneTailDerivative = 23328 ∧ 2 * oneTailDerivative = 46656 := by decide

theorem axialBudget : axialCap = 7002487 / 3000000 ∧ axialCap < 5 / 2 := by decide

theorem cubicExponentialCoefficient : swirlCoefficient = 1 / 10985 := by decide

theorem relativeSwirlBudget : relativeSwirlCap = 1 / 219700 := by decide

theorem ratioRounding : ratioCoefficient = 1250 / 499 ∧
    ratioCoefficient < 3 ∧ ratioCap = 3 / 219700 := by decide

theorem coneShearCeiling : coneShear = 43 / 20 ∧ 2 < coneShear := by decide

theorem secondConeBudget : secondConeExpression ratioCap = 27 / 965361800000 ∧
    secondConeExpression ratioCap < 1 / (ratPower 10 10) := by decide

theorem secondConeMargin : 2 - 1 / (ratPower 10 10) <
    2 - secondConeExpression ratioCap := by decide

theorem oversizedConeControl : secondConeExpression 4 = 12 / 5 ∧
    2 < secondConeExpression 4 := by decide

example : True := by
  fail_if_success
    have : secondConeExpression 4 < 2 := by decide
  exact True.intro

#print axioms plateauDecayComparison
#print axioms parameterCap
#print axioms derivativeDensity
#print axioms derivativeIntegrals
#print axioms axialBudget
#print axioms cubicExponentialCoefficient
#print axioms relativeSwirlBudget
#print axioms ratioRounding
#print axioms coneShearCeiling
#print axioms secondConeBudget
#print axioms secondConeMargin
#print axioms oversizedConeControl

end NavierStokesNotes
