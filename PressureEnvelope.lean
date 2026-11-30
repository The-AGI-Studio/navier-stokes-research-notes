import Lean.Data.Rat

namespace NavierStokesNotes

def innerPressureFactor : Lean.Rat := 1 / (2 * (1 / 5))
def firstTransitionFactor : Lean.Rat := (1 / 2) * (1 / (1 - 1 / 5))
def laterPressureFactor : Lean.Rat := (1 / 2) * (1 / (1 + 2 / 5))
def totalPressureFactor : Lean.Rat :=
  innerPressureFactor + firstTransitionFactor + laterPressureFactor

theorem innerPressureFactorValue : innerPressureFactor = 5 / 2 := by decide
theorem firstTransitionFactorValue : firstTransitionFactor = 5 / 8 := by decide
theorem laterPressureFactorValue : laterPressureFactor = 5 / 14 := by decide
theorem totalPressureFactorValue : totalPressureFactor = 195 / 56 := by decide
theorem pressureCeiling : totalPressureFactor < 7 / 2 := by decide
theorem tighterCeilingRejected : 24 / 7 < totalPressureFactor := by decide
theorem tighterCeilingGap : totalPressureFactor - 24 / 7 = 3 / 56 := by decide

example : True := by
  fail_if_success
    have : totalPressureFactor < 24 / 7 := by decide
  exact True.intro

def schedulePressureFloor : Lean.Rat := (5 / 2) * Lean.mkRat (Int.ofNat (2 ^ 22)) 1

theorem schedulePressureFloorValue : schedulePressureFloor = 10485760 := by decide
theorem oldIllustrationTooSmall : (1000 : Lean.Rat) < schedulePressureFloor := by decide

def illustrativeAmplitudeCap : Nat := 10 ^ 30
def illustrativePressureCap : Nat := 7 * illustrativeAmplitudeCap ^ 2 / 2
def inverseBound : Nat := 3 ^ 114
def termBound : Nat := 364213226700800000000000
def illustrativeBallBound : Nat :=
  1 + max inverseBound (40 * (1002 + 224 * illustrativePressureCap))
def illustrativeScale : Nat :=
  20 * inverseBound * termBound * illustrativeBallBound ^ 2

theorem illustrativePressureCapExact :
    2 * illustrativePressureCap = 7 * illustrativeAmplitudeCap ^ 2 ∧
    illustrativePressureCap = 35 * 10 ^ 59 := by decide

theorem illustrativeScaleExact :
    illustrativeScale =
      17658786475353536168751440990406817225508289070598856932620413929744813703826223196843516358140383647814683588825555890143737340358997628667920163982448192358370345349695850081403566565037644447744000000000000 := by
  decide

theorem illustrativeScaleHas209Digits :
    10 ^ 208 ≤ illustrativeScale ∧ illustrativeScale < 10 ^ 209 := by decide

theorem endpointTolerance :
    (1 : Lean.Rat) / (32 * 2) = 1 / 64 ∧ (1 : Lean.Rat) / 64 < 1 / 60 := by decide

#print axioms innerPressureFactorValue
#print axioms firstTransitionFactorValue
#print axioms laterPressureFactorValue
#print axioms totalPressureFactorValue
#print axioms pressureCeiling
#print axioms tighterCeilingRejected
#print axioms tighterCeilingGap
#print axioms schedulePressureFloorValue
#print axioms oldIllustrationTooSmall
#print axioms illustrativePressureCapExact
#print axioms illustrativeScaleExact
#print axioms illustrativeScaleHas209Digits
#print axioms endpointTolerance

end NavierStokesNotes
