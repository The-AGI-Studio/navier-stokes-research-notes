import Lean.Data.Rat

namespace NavierStokesNotes

def axisSigma : Lean.Rat := 1 / 10000

def cauchyEnvelope : Lean.Rat :=
  1 + (axisSigma * axisSigma) / ((axisSigma / 2) * (axisSigma / 2))

def convolutionEnvelope : Lean.Rat := 8 * 2

def axisMultiplierEnvelope : Lean.Rat := cauchyEnvelope * convolutionEnvelope

def inverseInputEnvelope : Lean.Rat := 40 * axisMultiplierEnvelope

def firstDerivativeWeight (radiusRatio : Lean.Rat) : Lean.Rat :=
  (2 * 2) * radiusRatio

theorem cauchyEnvelopeValue : cauchyEnvelope = 5 := by decide
theorem convolutionEnvelopeValue : convolutionEnvelope = 16 := by decide
theorem axisMultiplierEnvelopeValue : axisMultiplierEnvelope = 80 := by decide
theorem inverseInputEnvelopeValue : inverseInputEnvelope = 3200 := by decide

theorem standardFirstDerivativeWeight : firstDerivativeWeight (1 / 4) = 1 := by decide
theorem standardRatioAccepted : firstDerivativeWeight (1 / 4) ≤ 1 := by decide
theorem doubledFirstDerivativeWeight : firstDerivativeWeight (1 / 2) = 2 := by decide
theorem doubledRatioRejected : 1 < firstDerivativeWeight (1 / 2) := by decide

example : True := by
  fail_if_success
    have : firstDerivativeWeight (1 / 2) ≤ 1 := by decide
  exact True.intro

#print axioms cauchyEnvelopeValue
#print axioms convolutionEnvelopeValue
#print axioms axisMultiplierEnvelopeValue
#print axioms inverseInputEnvelopeValue
#print axioms standardFirstDerivativeWeight
#print axioms standardRatioAccepted
#print axioms doubledFirstDerivativeWeight
#print axioms doubledRatioRejected

end NavierStokesNotes
