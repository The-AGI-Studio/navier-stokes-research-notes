import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def cutoff : Lean.Rat := 1 / ratPower 2 40
def bumpAllowance : Lean.Rat := ratPower 2 31
def angularBranchRadius : Lean.Rat := 1 / 120
def angularBumpSlope : Lean.Rat := 4 / 5
def incomingAxialFactor : Lean.Rat := 16 * 3 / 256

def squaredBumpFactor : Lean.Rat := 2 * 60 * ratPower 1384 2 * (25 / 9)
def bumpEtaFactor : Lean.Rat := 4 * 60 * 1384 * 40 * (25 / 9)
def bumpAmplitudeFactor : Lean.Rat := 4 * 60 * 1384 * 1120 * (25 / 9)

def remainderValueConstant : Lean.Rat := 3 / 4 + (3 / 2) * 3 + (9 / 8) * 183 + 1
def remainderValueLog : Lean.Rat := (3 / 2) * 60 + (9 / 8) * 30
def remainderEtaConstant : Lean.Rat := 3 + ((9 / 2) * 183 + 15) / 2 + 1
def remainderEtaLog : Lean.Rat := (9 / 4) * 30
def remainderValueCap : Lean.Rat := 222 * cutoff + 125 / ratPower 2 19

def leftPrincipalEnvelope : Lean.Rat := ratPower (9 / 10) 2 / 4 - (1 - 1 / 1000) / 4
def rightPrincipalEnvelope : Lean.Rat := ratPower (6 / 5) 2 / 5 - 1 / 4
def permittedSlopeLoss : Lean.Rat := 1 / 100
def slopeFloor : Lean.Rat := 2 * (9 / 10) / 5 - permittedSlopeLoss
def syntheticSlope : Lean.Rat := 2 * (9 / 10) * (201 / 1000) - permittedSlopeLoss

theorem incomingBounds :
    (1442 / 4096 : Lean.Rat) < 1 ∧ incomingAxialFactor = 3 / 16 ∧
    incomingAxialFactor * 4 = 3 / 4 ∧ incomingAxialFactor * 16 = 3 := by decide

theorem angularSmallBranch :
    (54 / ratPower 20 4 : Lean.Rat) < angularBumpSlope * angularBranchRadius ∧
    angularBumpSlope * angularBranchRadius = 1 / 150 ∧ 2 / angularBumpSlope = 5 / 2 := by
  decide

theorem exteriorAndBumpMass :
    (1 + 1 / 2 + 2 / 3 : Lean.Rat) < 3 ∧ 180 + (3 : Lean.Rat) = 183 ∧
    (2 * (3 / 2) * (5 / 2) * 2 : Lean.Rat) = 15 := by decide

theorem squaredBumpFactors :
    squaredBumpFactor < bumpAllowance ∧ bumpEtaFactor < bumpAllowance ∧
    bumpAmplitudeFactor < bumpAllowance := by decide

theorem cubicSmallness :
    bumpAllowance * ratPower cutoff 2 < 1 ∧ bumpAllowance * ratPower cutoff 3 < permittedSlopeLoss := by
  decide

theorem remainderValueRounding :
    remainderValueConstant ≤ 220 ∧ remainderValueLog ≤ 125 := by decide

theorem remainderEtaRounding :
    remainderEtaConstant ≤ 500 ∧ remainderEtaLog ≤ 70 := by decide

theorem remainderAtCutoff :
    remainderValueCap = 131072111 / 549755813888 ∧ remainderValueCap < permittedSlopeLoss := by
  decide

theorem endpointSigns :
    leftPrincipalEnvelope < -(47 / 1000) ∧ rightPrincipalEnvelope = 38 / 1000 ∧
    leftPrincipalEnvelope + permittedSlopeLoss < 0 ∧
    0 < rightPrincipalEnvelope - permittedSlopeLoss := by decide

theorem slopeAndRate :
    slopeFloor = 7 / 20 ∧ 500 / slopeFloor ≤ 1500 ∧ 70 / slopeFloor = 200 := by decide

theorem acceptedSyntheticFloor : (7 / 20 : Lean.Rat) ≤ syntheticSlope := by decide

theorem rejectedSyntheticFloor :
    syntheticSlope = 1759 / 5000 ∧ syntheticSlope < 9 / 25 := by decide

example : True := by
  fail_if_success
    have : (9 / 25 : Lean.Rat) ≤ syntheticSlope := by decide
  exact True.intro

#print axioms incomingBounds
#print axioms angularSmallBranch
#print axioms exteriorAndBumpMass
#print axioms squaredBumpFactors
#print axioms cubicSmallness
#print axioms remainderValueRounding
#print axioms remainderEtaRounding
#print axioms remainderAtCutoff
#print axioms endpointSigns
#print axioms slopeAndRate
#print axioms acceptedSyntheticFloor
#print axioms rejectedSyntheticFloor

end NavierStokesNotes
