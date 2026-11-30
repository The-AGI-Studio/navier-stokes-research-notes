import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def cutoff : Lean.Rat := 1 / ratPower 2 40
def postLengthFactor : Lean.Rat := 183 + 30 * 40
def postValue : Lean.Rat := (9 / 8) * postLengthFactor * cutoff
def postEta : Lean.Rat := ((9 / 4) * postLengthFactor + 15 / 2) * cutoff
def pulseValue : Lean.Rat := 14 * 14 / 2
def pulseEta : Lean.Rat := 2 * 14 / 2
def momentValue : Lean.Rat := pulseValue + 1
def momentEta : Lean.Rat := pulseEta + 1
def momentRawEta : Lean.Rat := momentEta + 2 * momentValue
def momentCoefficient : Lean.Rat := momentRawEta + momentValue / 20

def profileCoefficient : Lean.Rat := 76 * 14
def pressureCoefficient : Lean.Rat := 2 * (1 / 2 + 1 / 80) + 1
def combinedCoefficient : Lean.Rat := 218 + (profileCoefficient + 3) / 20
def scaledCoefficient : Lean.Rat := 272 / 240

def slabUpper : Lean.Rat := (14 * 14 - 1 / 2) / 2
def exponentialFloor : Lean.Rat := 1 + 6 + 6 * 6 / 2
def slabLower : Lean.Rat := slabUpper * (1 - 1 / exponentialFloor)

theorem postLength : postLengthFactor = 1383 := by decide

theorem postCaps : postValue < 1 ∧ postEta < 1 := by decide

theorem pulseMoments : pulseValue = 98 ∧ pulseEta = 14 := by decide

theorem normalizedMoments : momentValue = 99 ∧ momentEta = 15 := by decide

theorem rawMomentDerivative : momentRawEta = 213 := by decide

theorem radialMomentTerm : momentCoefficient = 4359 / 20 ∧ momentCoefficient < 218 := by decide

theorem profileTerm : profileCoefficient = 1064 := by decide

theorem pressureTerm : pressureCoefficient = 81 / 40 ∧ pressureCoefficient < 3 := by decide

theorem combinedTerms : combinedCoefficient = 5427 / 20 ∧ combinedCoefficient < 272 := by decide

theorem decayAndDivision :
    scaledCoefficient = 17 / 15 ∧ 2 * scaledCoefficient = 34 / 15 := by decide

theorem slabFactors :
    exponentialFloor = 25 ∧ slabUpper = 391 / 4 ∧ slabLower = 2346 / 25 := by decide

theorem acceptedSlabUpper : slabUpper ≤ momentValue := by decide

theorem acceptedSlabLower : slabLower ≤ 99 := by decide

theorem rejectedSlabCap : (90 : Lean.Rat) < slabLower := by decide

example : True := by
  fail_if_success
    have : slabLower ≤ 90 := by decide
  exact True.intro

#print axioms postLength
#print axioms postCaps
#print axioms pulseMoments
#print axioms normalizedMoments
#print axioms rawMomentDerivative
#print axioms radialMomentTerm
#print axioms profileTerm
#print axioms pressureTerm
#print axioms combinedTerms
#print axioms decayAndDivision
#print axioms slabFactors
#print axioms acceptedSlabUpper
#print axioms acceptedSlabLower
#print axioms rejectedSlabCap

end NavierStokesNotes
