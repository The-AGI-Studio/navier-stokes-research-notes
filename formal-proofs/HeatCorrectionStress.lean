import Lean.Data.Rat

namespace HeatCorrectionStress

def matchingRadius : Lean.Rat := 1244160000
def testRadius : Lean.Rat := 1000000000000
def amplitudeCap : Lean.Rat := 43200
def inverseUse : Lean.Rat := 2400 * 2 * 3 * amplitudeCap / matchingRadius
def quadraticError : Lean.Rat := 3 * amplitudeCap * amplitudeCap / matchingRadius
def coefficientDerivative : Lean.Rat := 4800 * (18 + 9 + quadraticError)
def radialBumpCap : Lean.Rat := 10 * 2 * 8 * 18
def fieldNumerator : Lean.Rat := 2 * amplitudeCap
def slopeNumerator : Lean.Rat := 10 * (radialBumpCap * amplitudeCap + fieldNumerator)
def angularValue : Lean.Rat := 18 * amplitudeCap + 9
def angularDerivative : Lean.Rat := 18 * coefficientDerivative + 18
def quadraticValue : Lean.Rat := 6 * amplitudeCap + 4
def quadraticDerivative : Lean.Rat := 3 * amplitudeCap + 9 * coefficientDerivative + 8
def angularStressNumerator : Lean.Rat := angularValue + angularDerivative / 2
def axialStressNumerator : Lean.Rat := 4 * quadraticValue + 2 * quadraticDerivative

def relativeField (radius : Lean.Rat) : Lean.Rat := 10 * fieldNumerator / radius
def relativeAngular (radius : Lean.Rat) : Lean.Rat :=
  10 * 2 * (10 * angularStressNumerator / radius + relativeField radius)
def slopeError (radius : Lean.Rat) : Lean.Rat := slopeNumerator / radius
def aError : Lean.Rat := 2 * slopeError testRadius
def bError : Lean.Rat := 2 * relativeField testRadius
def wError : Lean.Rat :=
  2 * (100 * axialStressNumerator / testRadius + relativeField testRadius +
    (5 / 4) * relativeAngular testRadius)
def productError : Lean.Rat := wError + (1 + wError) * bError
def firstLoss : Lean.Rat := aError + productError
def secondLoss : Lean.Rat :=
  2 * productError + ((2 + bError) * bError + aError) / (1 - aError) +
    aError * (1 + wError) * (1 + wError) + (2 + wError) * wError

theorem inverseAndQuadratic : inverseUse = 1 / 2 ∧ quadraticError = 9 / 2 := by decide

theorem coefficientDerivativeBound :
    coefficientDerivative = 151200 ∧ coefficientDerivative / matchingRadius = 7 / 57600 := by decide

theorem bumpAndSlopeConstants :
    radialBumpCap = 2880 ∧ slopeNumerator = 1245024000 ∧
    (366 : Lean.Rat) / matchingRadius ≤ 1 / 4 := by decide

theorem normalizedMomentBounds :
    angularValue = 777609 ∧ angularDerivative = 2721618 ∧
    quadraticValue = 259204 ∧ quadraticDerivative = 1490408 := by decide

theorem stressNumerators :
    angularStressNumerator = 2138418 ∧ axialStressNumerator = 4017632 := by decide

theorem exampleDenominators :
    relativeField testRadius ≤ 1 / 4 ∧ relativeAngular testRadius ≤ 1 / 4 ∧ aError < 1 := by decide

theorem exampleErrors :
    slopeError testRadius < 1 / 80 ∧ aError < 1 / 400 ∧ bError < 1 / 400 ∧ wError < 1 / 400 := by decide

set_option maxRecDepth 4096 in
theorem exampleMarginLosses : firstLoss < 1 / 100 ∧ secondLoss < 1 / 32 := by decide

theorem smallerRadiusFails :
    (1 / 80 : Lean.Rat) < slopeError matchingRadius ∧
    (1 / 4 : Lean.Rat) < relativeAngular matchingRadius := by decide

example : True := by
  fail_if_success
    have : slopeError matchingRadius ≤ (1 / 80 : Lean.Rat) := by decide
  exact True.intro

#print axioms inverseAndQuadratic
#print axioms coefficientDerivativeBound
#print axioms bumpAndSlopeConstants
#print axioms normalizedMomentBounds
#print axioms stressNumerators
#print axioms exampleDenominators
#print axioms exampleErrors
#print axioms exampleMarginLosses
#print axioms smallerRadiusFails

end HeatCorrectionStress
