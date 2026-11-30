import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def middleBound : Lean.Rat := (ratPower 70 3 + 3 * 70 * 582 + 6600) / 4
def endpointFactor : Lean.Rat := ratPower (9 / 4) 3 + 3 * (9 / 4) * (51 / 8) / 9 + 25 / 81
def endpointBound : Lean.Rat := (17 / 3) * 120 * ratPower (4 / 3) 5
def bumpWidthCubed : Lean.Rat := ratPower (3 / 10) 3
def bumpCurvatureBound : Lean.Rat := 4400000
def midpointStepThird : Lean.Rat := (1 / 4) * (1 - 6 * (1 / 4)) * ratPower 32 3 + (1 / 4) * 1536
def midpointCurvature : Lean.Rat := -midpointStepThird / bumpWidthCubed
def cutoff : Lean.Rat := 1 / ratPower 2 40
def rateAtCutoff : Lean.Rat := (1500 + 200 * 40) * cutoff
def endCurvatureFactor : Lean.Rat := 1384 * bumpCurvatureBound
def endEtaCurvatureFactor : Lean.Rat := 41 * bumpCurvatureBound
def exponentialFactor : Lean.Rat := 6 * ratPower (5 / 3) 3
def endRatioFactor : Lean.Rat :=
  (192 * endCurvatureFactor + (320 / 7) * endEtaCurvatureFactor) * exponentialFactor
def mainRatioFactor : Lean.Rat := 192 * (98016 / 5) + (320 / 7) * (16336 / 100)
def endRatioCap : Lean.Rat := ratPower 2 45 * ratPower cutoff 2

theorem middleRegion :
    (24 * (243 + 32) : Lean.Rat) = 6600 ∧ middleBound = 117955 ∧
    middleBound < 118000 := by decide

theorem endpointDerivativeFactors :
    (24 * (1 + 1 / 32) : Lean.Rat) ≤ 25 ∧ endpointFactor < 17 := by decide

theorem endpointRegion :
    endpointBound = 696320 / 243 ∧ endpointBound < 3000 := by decide

theorem shapeRescaling :
    118000 / bumpWidthCubed = 118000000 / 27 ∧
    118000 / bumpWidthCubed < bumpCurvatureBound := by decide

theorem midpointEvaluation :
    midpointStepThird = -3712 ∧ midpointCurvature = 3712000 / 27 := by decide

theorem amplitudeRateAndCoefficient :
    rateAtCutoff = 9500 * cutoff ∧ rateAtCutoff < 1 / 100 ∧
    40 * (1 + 28 * rateAtCutoff) < 41 := by decide

theorem fittedCurvature :
    endCurvatureFactor = 6089600000 ∧ endEtaCurvatureFactor = 180400000 := by decide

theorem taylorFactors :
    64 * endCurvatureFactor = 389734400000 ∧
    64 * endEtaCurvatureFactor = 11545600000 := by decide

theorem cubicExponentialFactor : exponentialFactor = 250 / 9 := by decide

theorem stressRatioFactors :
    endRatioFactor = 2060537600000000 / 63 ∧ endRatioFactor < ratPower 2 45 ∧
    mainRatioFactor = 26398976 / 7 ∧ mainRatioFactor < ratPower 2 22 := by decide

theorem conditionalStressCaps :
    endRatioCap = 1 / ratPower 2 35 ∧ endRatioCap < 1 / 30000000000 ∧
    ratPower 2 22 * cutoff + endRatioCap < 1 / ratPower 2 17 := by decide

theorem acceptedMidpointCap : midpointCurvature ≤ 4400000 := by decide

theorem rejectedMidpointCap : (135000 : Lean.Rat) < midpointCurvature := by decide

example : True := by
  fail_if_success
    have : midpointCurvature ≤ 135000 := by decide
  exact True.intro

#print axioms middleRegion
#print axioms endpointDerivativeFactors
#print axioms endpointRegion
#print axioms shapeRescaling
#print axioms midpointEvaluation
#print axioms amplitudeRateAndCoefficient
#print axioms fittedCurvature
#print axioms taylorFactors
#print axioms cubicExponentialFactor
#print axioms stressRatioFactors
#print axioms conditionalStressCaps
#print axioms acceptedMidpointCap
#print axioms rejectedMidpointCap

end NavierStokesNotes
