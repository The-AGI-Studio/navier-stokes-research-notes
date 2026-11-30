import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def scale : Lean.Rat := 1 / 20
def support : Lean.Rat := 3 / 20
def angularSlope : Lean.Rat := 1 - scale
def pressureSlopeCap : Lean.Rat := 1 + 2 * scale
def bumpHeight : Lean.Rat := 18 / (3 / 10)
def bumpSlope : Lean.Rat := 1400 / ratPower (3 / 10) 2

def gap : Lean.Rat := 2 * angularSlope
def weightUpper : Lean.Rat := 5 / 4
def firstInverseRow : Lean.Rat := weightUpper * (1 + 2 / gap)
def secondInverseRow : Lean.Rat := 2 * weightUpper / gap
def quadraticCap : Lean.Rat := bumpHeight * weightUpper
def inverseCap : Lean.Rat := 3
def inverseTestFloor : Lean.Rat := 1 / weightUpper

def damping : Lean.Rat := 1 - scale - 1 / 10
def parameterDerivativeCap : Lean.Rat := (18 / 180) * 2 / damping
def discrepancyCoefficient : Lean.Rat := 2 * 27
def coefficientCap : Lean.Rat := 2 * inverseCap * discrepancyCoefficient

def fitAllowance : Lean.Rat := 8 * (inverseCap * inverseCap) * (2 * quadraticCap) * discrepancyCoefficient
def heightAllowance : Lean.Rat := 4 * bumpHeight * inverseCap * discrepancyCoefficient
def slopeAllowance : Lean.Rat := 8 * 16000 * inverseCap * discrepancyCoefficient
def fitBudget : Lean.Rat := fitAllowance * ratPower scale 5
def heightBudget : Lean.Rat := heightAllowance * ratPower scale 4
def slopeBudget : Lean.Rat := slopeAllowance * ratPower scale 6

theorem bumpCaps : bumpHeight = 60 ∧ bumpSlope < 16000 := by decide

theorem weightArgument : pressureSlopeCap * support = 33 / 200 ∧
    pressureSlopeCap * support < 1 / 5 := by decide

theorem weightEndpoints :
    (1 : Lean.Rat) - 1 / 5 = 4 / 5 ∧ 1 / (1 - (1 / 5 : Lean.Rat)) = weightUpper := by decide

theorem slopeGap : angularSlope = 19 / 20 ∧ gap = 19 / 10 := by decide

theorem inverseRows :
    firstInverseRow = 195 / 76 ∧ firstInverseRow < inverseCap ∧
    secondInverseRow = 25 / 19 ∧ secondInverseRow < inverseCap := by decide

theorem pressureCaps : quadraticCap = 75 ∧ 2 * quadraticCap = 150 := by decide

theorem dampingCap : damping = 17 / 20 ∧ 1 / damping < 2 ∧ 1 / angularSlope < 2 := by decide

theorem derivativeCap : parameterDerivativeCap = 4 / 17 ∧ parameterDerivativeCap < 1 / 4 := by decide

theorem decayExponent : 28 ≤ 30 * angularSlope ∧ discrepancyCoefficient = 54 := by decide

theorem looseScaleCap : 1 / ratPower 2 5 < scale := by decide

theorem fittedCoefficientCap : coefficientCap = 324 := by decide

theorem budgetCoefficients :
    fitAllowance = 583200 ∧ heightAllowance = 38880 ∧ slopeAllowance = 20736000 := by decide

theorem roundedBudgets :
    fitBudget = 729 / 4000 ∧ fitBudget < 1 ∧
    heightBudget = 243 / 1000 ∧ heightBudget < 1 ∧
    slopeBudget = 81 / 250 ∧ slopeBudget < 1 := by decide

theorem acceptedInverseCap : inverseTestFloor ≤ 3 := by decide

theorem rejectedInverseCap : inverseTestFloor = 4 / 5 ∧ (3 / 4 : Lean.Rat) < inverseTestFloor := by decide

example : True := by
  fail_if_success
    have : inverseTestFloor ≤ 3 / 4 := by decide
  exact True.intro

#print axioms bumpCaps
#print axioms weightArgument
#print axioms weightEndpoints
#print axioms slopeGap
#print axioms inverseRows
#print axioms pressureCaps
#print axioms dampingCap
#print axioms derivativeCap
#print axioms decayExponent
#print axioms looseScaleCap
#print axioms fittedCoefficientCap
#print axioms budgetCoefficients
#print axioms roundedBudgets
#print axioms acceptedInverseCap
#print axioms rejectedInverseCap

end NavierStokesNotes
