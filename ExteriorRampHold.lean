import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def scaleCap : Lean.Rat := 1 / 20
def hRatioCap : Lean.Rat := 1 / 1000
def hCap : Lean.Rat := scaleCap * hRatioCap
def finalPlateauLength : Lean.Rat := 1 - 3 / 20
def angularFactor : Lean.Rat := 1 - hRatioCap
def holdGrowth : Lean.Rat := 1 - hCap

def radialCap : Lean.Rat := 2 / (3 / 2)
def pressureCap : Lean.Rat := 1 + 2 * hCap
def relativeSwirlCap : Lean.Rat := 1 / 219700
def ratioFactor : Lean.Rat := radialCap / angularFactor
def ratioCap : Lean.Rat := (3 / 2) * relativeSwirlCap

def holdShear : Lean.Rat := 2 - 2 * (-1)
def coneExpression (ratio : Lean.Rat) : Lean.Rat :=
  (holdShear - 2) * ratPower ratio 2

theorem parameterCeilings : hCap = 1 / 20000 ∧ 2 * hCap = 1 / 10000 := by decide

theorem lastBumpEndpoint : finalPlateauLength = 17 / 20 := by decide

theorem angularFloorFactor : angularFactor = 999 / 1000 ∧ 0 < angularFactor := by decide

theorem holdGrowthFloor : holdGrowth = 19999 / 20000 ∧ 0 < holdGrowth := by decide

theorem opposingAxialCaps : radialCap = 4 / 3 ∧ pressureCap = 10001 / 10000 ∧
    pressureCap < radialCap := by decide

theorem axialToAngularFactor : ratioFactor = 4000 / 2997 ∧ ratioFactor < 3 / 2 := by decide

theorem uniformRatioCap : ratioCap = 3 / 439400 ∧ ratioCap < 7 / 1000000 := by decide

theorem holdShearCap : holdShear = 4 ∧ 2 < holdShear := by decide

theorem coneBudget : coneExpression ratioCap = 9 / 96536180000 ∧
    coneExpression ratioCap < 1 / ratPower 10 10 ∧ coneExpression ratioCap < 2 := by decide

theorem coneMargin : 2 - 1 / ratPower 10 10 < 2 - coneExpression ratioCap := by decide

theorem strictBoundary : coneExpression 1 = 2 ∧ 2 ≤ coneExpression 1 := by decide

example : True := by
  fail_if_success
    have : coneExpression 1 < 2 := by decide
  exact True.intro

#print axioms parameterCeilings
#print axioms lastBumpEndpoint
#print axioms angularFloorFactor
#print axioms holdGrowthFloor
#print axioms opposingAxialCaps
#print axioms axialToAngularFactor
#print axioms uniformRatioCap
#print axioms holdShearCap
#print axioms coneBudget
#print axioms coneMargin
#print axioms strictBoundary

end NavierStokesNotes
