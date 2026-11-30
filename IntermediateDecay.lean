import Lean.Data.Rat
import Lean.Elab.Tactic.Omega

namespace NavierStokesNotes

def rampPrefactor : Nat := 1000 * 240
def plateauPrefactor : Nat := 1000 * 480 / 2
def dyadicPrefactor : Nat := 3 * (60 + 1) * plateauPrefactor
def exponentIndex (b offset : Nat) : Nat := 6 * b + offset
def decayExponent (b offset : Nat) : Nat := 4 * exponentIndex b offset
def weightedEnvelope (offset : Nat) : Lean.Rat := Lean.mkRat (Int.ofNat (2 ^ 26)) (2 ^ offset)
def secondEnvelope (offset : Nat) : Lean.Rat :=
  2 * weightedEnvelope offset * weightedEnvelope offset

theorem angularRetentions :
    (4 / 2048 : Lean.Rat) < 1 / 2 ∧ (1 / 120 - 1 / 240 : Lean.Rat) = 1 / 240 ∧
    (1 / 1000 : Lean.Rat) < 1 / 240 ∧ (1 / 240 : Lean.Rat) / 4 ≤ 1 / 480 ∧
    (1 / 240 : Lean.Rat) ≤ 49 / 100 := by decide

theorem angularSourceCaps :
    (3 * (3 / 5) + 7 / 100 + 9 : Lean.Rat) ≤ 11 ∧
    ((3 / 5) * 16 + 16 / 100 + 16 + 18 : Lean.Rat) ≤ 45 := by decide

theorem angularErrorCaps :
    ((11 + 45) / (3 / 4) : Lean.Rat) ≤ 100 ∧
    ((1 / 4 + 1 + 2) / (3 / 4) : Lean.Rat) ≤ 5 ∧
    (4 * (1 + 4 / 100) : Lean.Rat) ≤ 5 ∧
    100 + 5 ≤ 110 ∧ (5 / 4 : Lean.Rat) ≤ 110 := by decide

theorem differentiatedPressureCaps :
    (28 + 70 + 70 + 25 / 4 : Lean.Rat) ≤ 175 ∧ 16 + 40 + 40 + 5 ≤ 110 := by decide

theorem differentiatedAxialCaps :
    19 + 92 + 34 ≤ 150 ∧ (175 + 150 / 100 : Lean.Rat) ≤ 177 ∧
    177 * 8 = 1416 ∧ (1416 + 150 / 256 : Lean.Rat) ≤ 1500 ∧ 110 ≤ 1500 := by decide

theorem intermediateAxialCaps :
    3 * (250 + 17) ≤ 1000 ∧ 17 ≤ 1000 ∧ 3 * (1500 + 110) ≤ 5000 ∧
    110 ≤ 5000 ∧ 5000 + 2 * 1000 ≤ 10000 := by decide

theorem ratioPrefactors : rampPrefactor = 240000 ∧ plateauPrefactor = rampPrefactor := by decide

theorem dyadicPrefactorValue : dyadicPrefactor = 43920000 ∧ dyadicPrefactor < 2 ^ 26 := by decide

theorem dyadicBaseComparisons :
    (240 : Nat) < 2 ^ 8 ∧ (3 : Nat) ^ 3 < 2 ^ 6 ∧ (4 : Nat) * 4 = 2 ^ 4 ∧
    (30 : Nat) < 2 ^ 12 := by decide

theorem cleanDecayExponent (b : Nat) : decayExponent b 28 = 24 * b + 112 := by
  unfold decayExponent exponentIndex
  omega

theorem earlierLambdaRestriction (b : Nat) : 2 * b + 8 ≤ decayExponent b 28 := by
  unfold decayExponent exponentIndex
  omega

theorem cleanOffsetGap (b : Nat) : exponentIndex b 28 - (6 * b + 26) = 2 := by
  unfold exponentIndex
  omega

theorem controlOffsetGap (b : Nat) : (6 * b + 26) - exponentIndex b 25 = 1 := by
  unfold exponentIndex
  omega

theorem verifiedWeightedRatio : weightedEnvelope 28 < 1 := by decide
theorem cleanEnvelopes : weightedEnvelope 28 = 1 / 4 ∧ secondEnvelope 28 = 1 / 8 := by decide
theorem controlEnvelopes :
    weightedEnvelope 25 = 2 ∧ secondEnvelope 25 = 8 ∧ 1 < weightedEnvelope 25 := by decide

example : True := by
  fail_if_success
    have : weightedEnvelope 25 < 1 := by decide
  exact True.intro

#print axioms angularRetentions
#print axioms angularSourceCaps
#print axioms angularErrorCaps
#print axioms differentiatedPressureCaps
#print axioms differentiatedAxialCaps
#print axioms intermediateAxialCaps
#print axioms ratioPrefactors
#print axioms dyadicPrefactorValue
#print axioms dyadicBaseComparisons
#print axioms cleanDecayExponent
#print axioms earlierLambdaRestriction
#print axioms cleanOffsetGap
#print axioms controlOffsetGap
#print axioms verifiedWeightedRatio
#print axioms cleanEnvelopes
#print axioms controlEnvelopes

end NavierStokesNotes
