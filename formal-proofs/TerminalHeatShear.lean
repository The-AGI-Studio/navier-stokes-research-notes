import Lean.Data.Rat

namespace TerminalHeatShear

private def ratPower (value : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | exponent + 1 => value * ratPower value exponent

def hCap : Lean.Rat := 1 / 20000
def lambdaCap : Lean.Rat := 1 / 20
def heatArgumentCap (radius : Lean.Rat) : Lean.Rat := 2 / radius
def heatSlopeNumerator (radius : Lean.Rat) : Lean.Rat :=
  (1 + hCap) * heatArgumentCap radius
def heatSlopeDenominator (radius : Lean.Rat) : Lean.Rat :=
  1 - hCap * heatSlopeNumerator radius
def heatLossPerH (radius : Lean.Rat) : Lean.Rat :=
  heatSlopeNumerator radius / heatSlopeDenominator radius

def taperCapPerH : Lean.Rat := 18 / 100
def shearMarginPerH : Lean.Rat := 2 - 2 * (1 / 7) - 2 * taperCapPerH
def stressRatioThreshold : Lean.Rat := 1 / ratPower 10 31
def stressRatioCap : Lean.Rat := 3 * lambdaCap * ratPower hCap 6 / 219700
def coneCap : Lean.Rat := 2 * hCap * (stressRatioThreshold * stressRatioThreshold)

theorem heatArguments :
    heatArgumentCap 16 = 1 / 8 ∧ heatArgumentCap 8 = 1 / 4 := by decide

theorem admissibleRadiusDenominators :
    heatSlopeNumerator 16 = 20001 / 160000 ∧
    heatSlopeDenominator 16 = 3199979999 / 3200000000 ∧
    0 < heatSlopeDenominator 16 ∧ 0 < heatSlopeDenominator 8 := by decide

theorem radiusSixteenCertificate :
    heatLossPerH 16 = 400020000 / 3199979999 ∧
    heatLossPerH 16 < 1 / 7 ∧ (1 / 7 : Lean.Rat) < 1 / 4 := by decide

theorem taperBudget : taperCapPerH = 9 / 50 ∧ taperCapPerH < 1 / 4 := by decide

theorem shearFloor :
    shearMarginPerH = 237 / 175 ∧ (4 / 3 : Lean.Rat) < shearMarginPerH := by decide

set_option maxRecDepth 4096 in
theorem stressRatioBudget :
    0 < stressRatioCap ∧ stressRatioCap < stressRatioThreshold := by decide

set_option maxRecDepth 4096 in
theorem stressConeBudget : coneCap = 1 / ratPower 10 66 ∧ coneCap < 2 := by decide

theorem radiusEightValue : heatLossPerH 8 = 400020000 / 1599979999 := by decide

theorem radiusEightControl : (1 / 4 : Lean.Rat) < heatLossPerH 8 := by decide

example : True := by
  fail_if_success
    have : heatLossPerH 8 < (1 / 4 : Lean.Rat) := by decide
  exact True.intro

#print axioms heatArguments
#print axioms admissibleRadiusDenominators
#print axioms radiusSixteenCertificate
#print axioms taperBudget
#print axioms shearFloor
#print axioms stressRatioBudget
#print axioms stressConeBudget
#print axioms radiusEightValue
#print axioms radiusEightControl

end TerminalHeatShear
