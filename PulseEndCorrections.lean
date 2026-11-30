import Lean.Data.Rat

namespace NavierStokesNotes

def decay : Lean.Rat := 1 / 20
def slopeFloor : Lean.Rat := 1 / 2 - 2 * decay
def bumpFloor : Lean.Rat := 1 - (1 / 2) * (3 / 20)
def firstInverseFactor : Lean.Rat := 6 / (2 * bumpFloor)
def secondInverseFactor : Lean.Rat := 2 / (2 * bumpFloor)
def offsetFactor : Lean.Rat := 4 * 10
def amplitudeFactor : Lean.Rat := offsetFactor * 28
def bracketBound : Lean.Rat := offsetFactor + amplitudeFactor * (6 / 5)

def testA : Lean.Rat := 29 / 10
def testB : Lean.Rat := 14 / 5
def testDeterminantSize : Lean.Rat := bumpFloor * bumpFloor * (testA - testB)
def testFirstRowSum : Lean.Rat := (testA + testB) / (bumpFloor * (testA - testB))
def testSecondRowSum : Lean.Rat := 2 / (bumpFloor * (testA - testB))
def inverseCap (factor : Lean.Rat) : Lean.Rat := factor / decay

theorem slopeAndBumpFloor :
    slopeFloor = 2 / 5 ∧ bumpFloor = 37 / 40 ∧ 1 / bumpFloor = 40 / 37 := by decide
theorem inverseFactors :
    firstInverseFactor = 120 / 37 ∧ secondInverseFactor = 40 / 37 ∧
    firstInverseFactor < 4 ∧ secondInverseFactor < 4 := by decide
theorem rightHandSideFactors :
    11 / slopeFloor = 55 / 2 ∧ 11 / slopeFloor < 28 ∧
    slopeFloor * (2 - 3 * decay) = 37 / 50 ∧ 7 / 10 < slopeFloor * (2 - 3 * decay) := by
  decide
theorem exponentAndIncomingDerivative :
    (7 / 10 - 1 / 10 : Lean.Rat) = 3 / 5 ∧ (4 * 4 / 16 : Lean.Rat) = 1 := by decide
theorem endCorrectionFactors :
    offsetFactor = 40 ∧ amplitudeFactor = 1120 ∧ bracketBound = 1384 := by decide
theorem taylorContribution : 64 * bracketBound = 88576 := by decide
theorem syntheticEntries :
    1 ≤ testB ∧ testB < testA ∧ testA < 3 ∧ testA - testB = 2 * decay := by decide
theorem syntheticDeterminant : testDeterminantSize = 1369 / 16000 := by decide
theorem syntheticMaximum :
    testFirstRowSum = 2280 / 37 ∧ testSecondRowSum < testFirstRowSum := by decide
theorem acceptedInverseCap : testFirstRowSum ≤ inverseCap 4 := by decide
theorem failedInverseCap :
    inverseCap 3 = 60 ∧ inverseCap 4 = 80 ∧ testFirstRowSum - inverseCap 3 = 60 / 37 := by
  decide

example : True := by
  fail_if_success
    have : testFirstRowSum ≤ inverseCap 3 := by decide
  exact True.intro

#print axioms slopeAndBumpFloor
#print axioms inverseFactors
#print axioms rightHandSideFactors
#print axioms exponentAndIncomingDerivative
#print axioms endCorrectionFactors
#print axioms taylorContribution
#print axioms syntheticEntries
#print axioms syntheticDeterminant
#print axioms syntheticMaximum
#print axioms acceptedInverseCap
#print axioms failedInverseCap

end NavierStokesNotes
