import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def cutoff : Lean.Rat := 1 / ratPower 2 40
def comparisonScale : Lean.Rat := 1 / 20
def dampingFloor : Lean.Rat := 1 - comparisonScale
def mainShapeBound : Lean.Rat := 11 * (6 / 5)
def fittedEndFactor : Lean.Rat := 60 * 1384 * (5 / 3)
def fittedEndEtaFactor : Lean.Rat := 60 * 41 * (5 / 3)
def pulseBound : Lean.Rat := mainShapeBound + fittedEndFactor * cutoff
def pulseEtaBound : Lean.Rat := 11 / 100 + fittedEndEtaFactor * cutoff

def averageBound : Lean.Rat := 1 + 14 * (5 / 2)
def averageEtaBound : Lean.Rat := 1 + 5 / 2
def transportFactor : Lean.Rat := 2 * averageBound + 4
def sourceFactor : Lean.Rat := transportFactor * comparisonScale + 14 * (1 + comparisonScale / 2)
def entryFactor : Lean.Rat := 110 * 61
def normalizedErrorCap : Lean.Rat := 1 / 12 + 1 / 12

def controlSource : Lean.Rat := 19 / 240
def controlSteady : Lean.Rat := controlSource / dampingFloor
def controlExponent : Lean.Rat := dampingFloor * 4
def controlLower : Lean.Rat := controlSteady * controlExponent / (1 + controlExponent)

theorem pulseFactors :
    mainShapeBound = 66 / 5 ∧ fittedEndFactor = 138400 ∧ fittedEndEtaFactor = 4100 := by decide

theorem pulseEnvelopes : pulseBound < 14 ∧ pulseEtaBound < 1 := by decide

theorem averageEnvelopes :
    2 / 5 ≤ (1 / 2 : Lean.Rat) - comparisonScale ∧
    averageBound = 36 ∧ averageEtaBound ≤ 4 ∧ transportFactor = 76 := by decide

theorem sourceEnvelope : sourceFactor = 363 / 20 ∧ sourceFactor < 19 := by decide

theorem plateauAndDamping :
    dampingFloor = 19 / 20 ∧ 19 / dampingFloor = 20 ∧ 60 * dampingFloor = 57 := by decide

theorem entryBudget :
    entryFactor = 6710 ∧ entryFactor / ratPower 20 4 < 1 / 12 := by decide

theorem forcingBudget : (20 / 240 : Lean.Rat) = 1 / 12 := by decide

theorem quarterMargin :
    normalizedErrorCap = 1 / 6 ∧ normalizedErrorCap < 1 / 4 ∧
    3 / 4 - normalizedErrorCap = 7 / 12 ∧ 1 / 2 < 3 / 4 - normalizedErrorCap := by decide

theorem controlResponse :
    controlSteady = 1 / 12 ∧ controlExponent = 19 / 5 ∧ controlLower = 19 / 288 := by decide

theorem acceptedResponseCap : controlSteady ≤ normalizedErrorCap := by decide

theorem acceptedControlLower : controlLower ≤ 1 / 6 := by decide

theorem rejectedResponseCap : (1 / 16 : Lean.Rat) < controlLower := by decide

example : True := by
  fail_if_success
    have : controlLower ≤ 1 / 16 := by decide
  exact True.intro

#print axioms pulseFactors
#print axioms pulseEnvelopes
#print axioms averageEnvelopes
#print axioms sourceEnvelope
#print axioms plateauAndDamping
#print axioms entryBudget
#print axioms forcingBudget
#print axioms quarterMargin
#print axioms controlResponse
#print axioms acceptedResponseCap
#print axioms acceptedControlLower
#print axioms rejectedResponseCap

end NavierStokesNotes
