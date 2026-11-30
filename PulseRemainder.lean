import Lean.Data.Rat

namespace NavierStokesNotes

def endpointDecay : Lean.Rat := 1 / 4
def endpointBeta : Lean.Rat := 1 / 2 - endpointDecay
def moment0 : Lean.Rat := 1 / endpointBeta
def moment1 : Lean.Rat := moment0 / endpointBeta
def moment2 : Lean.Rat := 2 * moment1 / endpointBeta
def kernelMultiplier : Lean.Rat := moment2 / 2
def quadraticError : Lean.Rat := endpointDecay * endpointDecay * kernelMultiplier
def proposedError (multiplier : Lean.Rat) : Lean.Rat :=
  endpointDecay * endpointDecay * multiplier

def middleStepBound : Lean.Rat := (70 * 70 + 6 * (81 + 16)) / 4
def edgeStepBound : Lean.Rat := (81 / 16 + 17 / 24) / (9 / 128)
def stepSecondCap : Lean.Rat := 1400
def pulseShapeBound : Lean.Rat := 50 * 18 + 2 * 18 + 11 * stepSecondCap
def weightedPulseShapeBound : Lean.Rat := (6 / 5) * pulseShapeBound
def firstNominalMax : Lean.Rat := (241 / 100) * (241 / 100) / 8
def secondNominalMax : Lean.Rat := (241 / 50) * (241 / 50) / 14

theorem endpointBetaValue : endpointBeta = 1 / 4 := by decide
theorem endpointMoments : moment0 = 4 ∧ moment1 = 16 ∧ moment2 = 128 := by decide
theorem kernelMultiplierValue : kernelMultiplier = 64 := by decide
theorem quadraticErrorValue : quadraticError = 4 := by decide
theorem acceptedKernelCap : quadraticError ≤ proposedError 64 := by decide
theorem failedKernelCap :
    proposedError 63 = 63 / 16 ∧ quadraticError - proposedError 63 = 1 / 16 := by decide

theorem smoothStepSecondCaps :
    middleStepBound = 2741 / 2 ∧ middleStepBound < stepSecondCap ∧
    edgeStepBound = 2216 / 27 ∧ edgeStepBound < stepSecondCap := by decide

theorem pulseShapeCaps :
    pulseShapeBound = 16336 ∧ weightedPulseShapeBound = 98016 / 5 ∧
    kernelMultiplier * weightedPulseShapeBound = 6273024 / 5 := by decide

theorem stressContributionCoefficients :
    3 * kernelMultiplier = 192 ∧ (5 / 7) * kernelMultiplier = 320 / 7 := by decide

theorem firstNominalComparison :
    firstNominalMax = 58081 / 80000 ∧ 37 / 50 - firstNominalMax = 1119 / 80000 ∧
    firstNominalMax < 37 / 50 := by decide

theorem secondNominalComparison :
    secondNominalMax = 58081 / 35000 ∧ 42 / 25 - secondNominalMax = 719 / 35000 ∧
    secondNominalMax < 42 / 25 := by decide

example : True := by
  fail_if_success
    have : quadraticError ≤ proposedError 63 := by decide
  exact True.intro

#print axioms endpointBetaValue
#print axioms endpointMoments
#print axioms kernelMultiplierValue
#print axioms quadraticErrorValue
#print axioms acceptedKernelCap
#print axioms failedKernelCap
#print axioms smoothStepSecondCaps
#print axioms pulseShapeCaps
#print axioms stressContributionCoefficients
#print axioms firstNominalComparison
#print axioms secondNominalComparison

end NavierStokesNotes
