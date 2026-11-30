import Lean.Data.Rat

namespace TerminalStressSixthPower

private def ratPower (value : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | exponent + 1 => value * ratPower value exponent

def smoothStepFloor : Lean.Rat := (1 / 2) * 8
def angularFloor : Lean.Rat := 2 * smoothStepFloor
def physicalRatio : Lean.Rat := (3 / 4) / angularFloor
def rescaledRatio : Lean.Rat := 2 * physicalRatio
def amplitudeRatio : Lean.Rat := 2 * rescaledRatio
def shearFloor : Lean.Rat := 1 - 2 * (1 / 20000)

def comparisonRadius : Lean.Rat := 64
def distance : Lean.Rat := 1 / 4
def cubicCap : Lean.Rat := ratPower distance 3
def sixthCap : Lean.Rat := (amplitudeRatio / 3) * comparisonRadius / shearFloor * ratPower distance 6

theorem boundaryFactors :
    smoothStepFloor = 4 ∧ angularFloor = 8 ∧ 0 < angularFloor := by decide

theorem ratioFactors :
    physicalRatio = 3 / 32 ∧ rescaledRatio = 3 / 16 ∧ amplitudeRatio = 3 / 8 := by decide

theorem positiveShearFloor : shearFloor = 9999 / 10000 ∧ 0 < shearFloor := by decide

theorem exampleCaps :
    cubicCap = 1 / 64 ∧ ratPower distance 6 = 1 / 4096 ∧ sixthCap = 625 / 319968 := by decide

theorem relativeCap :
    sixthCap / cubicCap = 1250 / 9999 ∧ sixthCap / cubicCap < 1 / 7 := by decide

theorem ratioAtUnitDistance :
    (amplitudeRatio / 3) * comparisonRadius / shearFloor = 80000 / 9999 ∧
    1 < (amplitudeRatio / 3) * comparisonRadius / shearFloor := by decide

theorem cubicOnlyControl : sixthCap < cubicCap := by decide

example : True := by
  fail_if_success
    have : cubicCap ≤ sixthCap := by decide
  exact True.intro

#print axioms boundaryFactors
#print axioms ratioFactors
#print axioms positiveShearFloor
#print axioms exampleCaps
#print axioms relativeCap
#print axioms ratioAtUnitDistance
#print axioms cubicOnlyControl

end TerminalStressSixthPower
