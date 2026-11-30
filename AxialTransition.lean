import Lean.Data.Rat

namespace NavierStokesNotes

def middleStepBound : Lean.Rat := (27 + 8) / 2
def edgeStepBound : Lean.Rat := (64 / 9) * (1 + 27 / (8 * 81))
def idealAngularBound : Lean.Rat := ((3 / 5) * (4 * (49 / 50) - 1) - 1 / 100) / (8 / 5)
def entranceAngularBound : Lean.Rat := 1 / 9 - 1 / 100
def fieldFloor : Lean.Rat := Lean.mkRat (Int.ofNat (2 ^ 11)) 8
def squareBound : Lean.Rat := 4 / fieldFloor
def axialCoefficient : Lean.Rat := 2 * 250 * 40
def scheduleNumerator : Lean.Rat := 4 * 18 * axialCoefficient
def crossBound (md : Lean.Rat) : Lean.Rat := scheduleNumerator / md
def firstConeBound (md : Lean.Rat) : Lean.Rat := 2 - crossBound md
def secondConeBound (md : Lean.Rat) : Lean.Rat := 2 * crossBound md + squareBound / 2

theorem stepBounds :
    middleStepBound = 35 / 2 ∧ middleStepBound < 18 ∧
    edgeStepBound = 200 / 27 ∧ edgeStepBound < 18 := by decide

theorem angularBounds :
    idealAngularBound = 871 / 800 ∧ 1 < idealAngularBound ∧
    entranceAngularBound = 91 / 900 ∧ 1 / 10 < entranceAngularBound := by decide

theorem angularSourceComparison : (1 : Lean.Rat) / 40 < 49 / 100 := by decide

theorem entranceAxialBounds :
    (3 + 28 + 18 : Lean.Rat) ≤ 50 ∧ (14 + 14 + 5 / 4 : Lean.Rat) ≤ 30 ∧
    (30 + 50 / 100 : Lean.Rat) ≤ 31 ∧ (1 / 8 : Lean.Rat) ≤ (3 / 5) / 4 := by decide

theorem squaredFieldAndAxialRatioBounds :
    fieldFloor = 256 ∧ (31 * 8 : Lean.Rat) = 248 ∧
    248 + 50 / fieldFloor ≤ 250 ∧ (8 + 8 + 1 : Lean.Rat) = 17 ∧
    (17 : Lean.Rat) ≤ 250 := by decide

theorem coefficientAndNumerator : axialCoefficient = 20000 ∧ scheduleNumerator = 1440000 := by
  decide

theorem crossAndSquareAtChoice : crossBound 5760000 = 1 / 4 ∧ squareBound = 1 / 64 := by decide

theorem coneValuesAtChoice :
    firstConeBound 5760000 = 7 / 4 ∧ secondConeBound 5760000 = 65 / 128 := by decide

theorem verifiedFirstConeBound : 0 < firstConeBound 5760000 := by decide
theorem verifiedSecondConeBound : secondConeBound 5760000 < 2 := by decide

theorem controlAboveThreshold :
    secondConeBound 1440000 = 257 / 128 ∧ 2 < secondConeBound 1440000 := by decide

example : True := by
  fail_if_success
    have : secondConeBound 1440000 < 2 := by decide
  exact True.intro

#print axioms stepBounds
#print axioms angularBounds
#print axioms angularSourceComparison
#print axioms entranceAxialBounds
#print axioms squaredFieldAndAxialRatioBounds
#print axioms coefficientAndNumerator
#print axioms crossAndSquareAtChoice
#print axioms coneValuesAtChoice
#print axioms verifiedFirstConeBound
#print axioms verifiedSecondConeBound
#print axioms controlAboveThreshold

end NavierStokesNotes
