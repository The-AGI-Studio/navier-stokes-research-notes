import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def scaleCap : Lean.Rat := 1 / 20
def halfWidth : Lean.Rat := 3 / 20
def angularWeight : Lean.Rat := 1 / 2
def inletDiscrepancy : Lean.Rat := 54
def transportedDiscrepancy : Lean.Rat := 2 * inletDiscrepancy
def correctionCoefficient : Lean.Rat := 324
def bumpHeight : Lean.Rat := 60

def baselineError : Lean.Rat := (1 + angularWeight) * transportedDiscrepancy
def heightError : Lean.Rat := correctionCoefficient * bumpHeight
def integratedError : Lean.Rat := 2 * correctionCoefficient
def editError : Lean.Rat := 2 * ((1 + angularWeight) * integratedError + 3 * heightError)
def totalError : Lean.Rat := baselineError + editError
def roundingAllowance : Lean.Rat := 1 / 1000
def normalizedFloor : Lean.Rat := 999 / 1000 - roundingAllowance

def controlH : Lean.Rat := scaleCap / 1000
def controlBaselineRatio : Lean.Rat := 1 / (1 - scaleCap)
def controlIntegratedEdit : Lean.Rat := scaleCap / 4
def oversizedEdit : Lean.Rat := 2 * scaleCap

def controlSource (relativeEdit : Lean.Rat) : Lean.Rat :=
  -1 + (1 - controlH) * (controlBaselineRatio + controlIntegratedEdit) / (1 + relativeEdit)

theorem transportFactor : 1 / (1 - halfWidth) = 20 / 17 ∧
    (20 / 17 : Lean.Rat) < 2 := by decide

theorem baselineRatioCap : controlBaselineRatio = 20 / 19 ∧
    controlBaselineRatio < 2 := by decide

theorem transportedCap : transportedDiscrepancy = 108 ∧
    transportedDiscrepancy * ratPower scaleCap 28 < 1 := by decide

theorem baselineBudget : baselineError = 162 ∧
    ((2 : Lean.Rat) + angularWeight) < 3 := by decide

theorem bumpBudgets : heightError = 19440 ∧ integratedError = 648 := by decide

theorem divisorSafety : heightError * ratPower scaleCap 28 < (1 / 2 : Lean.Rat) := by decide

theorem perturbationBudget : editError = 118584 := by decide

theorem totalBudget : totalError = 118746 := by decide

theorem roundingBudget : totalError * ratPower scaleCap 7 = 59373 / 640000000 ∧
    totalError * ratPower scaleCap 7 < roundingAllowance := by decide

theorem positiveFloor : (1 : Lean.Rat) - roundingAllowance = 999 / 1000 ∧
    normalizedFloor = 499 / 500 ∧ 0 < normalizedFloor := by decide

theorem controlDivisor : 1 + oversizedEdit = 11 / 10 ∧
    0 < 1 + oversizedEdit := by decide

theorem cleanControl : controlSource 0 = 1978381 / 30400000 ∧
    0 < controlSource 0 := by decide

theorem oversizedControl : controlSource oversizedEdit = -(1061619 / 33440000) ∧
    controlSource oversizedEdit < 0 := by decide

example : True := by
  fail_if_success
    have : 0 < controlSource oversizedEdit := by decide
  exact True.intro

#print axioms transportFactor
#print axioms baselineRatioCap
#print axioms transportedCap
#print axioms baselineBudget
#print axioms bumpBudgets
#print axioms divisorSafety
#print axioms perturbationBudget
#print axioms totalBudget
#print axioms roundingBudget
#print axioms positiveFloor
#print axioms controlDivisor
#print axioms cleanControl
#print axioms oversizedControl

end NavierStokesNotes
