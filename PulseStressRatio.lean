import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def looseCutoff : Lean.Rat := 1 / ratPower 2 40
def betaInverse : Lean.Rat := 5 / 2
def decayCoefficient : Lean.Rat := 2 * ratPower (5 / 3) 2
def slopeEnvelope : Lean.Rat :=
  (6 / 5) * 199 + 1384 * 16000 * decayCoefficient * looseCutoff
def numeratorCap : Lean.Rat :=
  14 + (3 / 2) * (14 * betaInverse + (240 / 20) * ratPower betaInverse 2)
def reciprocalFactor : Lean.Rat := (1 / 6) / ((1 / 2) * (3 / 4))
def mainEtaFactor : Lean.Rat := 11 * betaInverse + 199 * ratPower betaInverse 2 * looseCutoff
def endEtaFactor : Lean.Rat := 41 * (60 * betaInverse + 16000 * ratPower betaInverse 2)
def endRatioFactor : Lean.Rat := (5 / 7) * endEtaFactor * decayCoefficient
def uniformEnvelope : Lean.Rat :=
  20 * (1500 + 200 * 80) / ratPower 2 40 + 1 / ratPower 2 57
def coefficientCap : Lean.Rat := 2003 / 1000
def coefficientEnvelope : Lean.Rat := (1000 / 999) * (1 / 2) / ratPower (4999 / 10000) 2

def testDecay : Lean.Rat := 1 / 10000
def testHeight : Lean.Rat := testDecay / 1000
def testBeta : Lean.Rat := 1 / 2 - testDecay
def testCoefficient : Lean.Rat :=
  testDecay * (1 / 2 - testHeight) * (1 - testDecay) /
    (ratPower testBeta 2 * (testDecay - testHeight))

theorem entryDecay : (60 : Lean.Rat) * (1 / 2 - 1 / 20) = 27 := by decide

theorem entryCaps :
    (4 : Lean.Rat) * 4 / 16 = 1 ∧ (2 : Lean.Rat) * (3 / 2 + 1 / 2) = 4 := by decide

theorem replacementCoefficient : betaInverse * 14 = 35 := by decide

theorem slopeFactors :
    decayCoefficient = 50 / 9 ∧ 1400 * ratPower (10 / 3) 2 < 16000 := by decide

theorem slopeCap : slopeEnvelope < 240 := by decide

theorem swirlFactors :
    numeratorCap = 179 ∧ numeratorCap < 180 ∧ 180 * reciprocalFactor = 80 := by decide

theorem mainEtaFactors : mainEtaFactor < 28 ∧ (5 / 7 : Lean.Rat) * 28 = 20 := by decide

theorem endEtaFactors :
    endEtaFactor = 4106150 ∧ endRatioFactor = 1026537500 / 63 ∧
      endRatioFactor < ratPower 2 24 := by decide

theorem linearRemainder :
    ratPower 2 24 / ratPower 2 20 = 16 ∧
      ratPower 2 45 * looseCutoff = 32 ∧ (80 : Lean.Rat) + 34 / 15 < 83 ∧
      ratPower 2 22 + 35 + 16 + 32 + 4 + 83 < ratPower 2 23 := by decide

theorem uniformError :
    uniformEnvelope = 45875200001 / 144115188075855872 ∧
      uniformEnvelope < 1 / ratPower 2 21 := by decide

theorem leadingAndAbsoluteCaps :
    coefficientEnvelope < coefficientCap ∧
      2 * 14 + coefficientCap * 240 + 1 / ratPower 2 21 < 509 := by decide

theorem exactTestCoefficient : testCoefficient = 5554998889 / 2773890111 := by decide

theorem acceptedCoefficientCap : testCoefficient ≤ 2003 / 1000 := by decide

theorem rejectedCoefficientCap : (2 : Lean.Rat) < testCoefficient := by decide

example : True := by
  fail_if_success
    have : testCoefficient ≤ 2 := by decide
  exact True.intro

#print axioms entryDecay
#print axioms entryCaps
#print axioms replacementCoefficient
#print axioms slopeFactors
#print axioms slopeCap
#print axioms swirlFactors
#print axioms mainEtaFactors
#print axioms endEtaFactors
#print axioms linearRemainder
#print axioms uniformError
#print axioms leadingAndAbsoluteCaps
#print axioms exactTestCoefficient
#print axioms acceptedCoefficientCap
#print axioms rejectedCoefficientCap

end NavierStokesNotes
