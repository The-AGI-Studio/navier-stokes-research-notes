import Lean.Data.Rat

namespace NavierStokesNotes

private def ratPower (value : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | exponent + 1 => value * ratPower value exponent

def lambdaCap : Lean.Rat := 1 / 20
def hRatioCap : Lean.Rat := 1 / 1000
def hCap : Lean.Rat := lambdaCap * hRatioCap
def taperCoefficient : Lean.Rat := 1 / 100
def rampFloorPerH : Lean.Rat := (1 - hRatioCap) / (3 * hRatioCap)
def derivativeCapPerH : Lean.Rat := 18 * taperCoefficient
def terminalFloorPerH : Lean.Rat := taperCoefficient / 2
def handoffCapPerH : Lean.Rat := 2 * ratPower 3 3 * taperCoefficient
def terminalEndpointPerH : Lean.Rat := 0

def axialCap : Lean.Rat := 4 / 3
def ratioFactor : Lean.Rat := axialCap / (219700 * terminalFloorPerH)
def ratioCap : Lean.Rat := ratioFactor * lambdaCap * ratPower hCap 5
def coneCap : Lean.Rat := 2 * ratPower ratioCap 2

theorem parameterCaps : hCap = 1 / 20000 ∧ 0 < hCap ∧ hCap < 1 := by decide

theorem taperAdmissibility : 1 / 2 ≤ 1 - taperCoefficient * hCap ∧
    derivativeCapPerH = 9 / 50 ∧ derivativeCapPerH < 1 / 4 := by decide

theorem returnRampFloor : rampFloorPerH = 333 := by decide

theorem handoffRange : 0 < terminalFloorPerH ∧ terminalFloorPerH = 1 / 200 ∧
    terminalFloorPerH ≤ handoffCapPerH ∧ handoffCapPerH = 27 / 50 ∧
    handoffCapPerH < rampFloorPerH := by decide

theorem opposingAxialCaps : axialCap = 2 / (3 / 2) ∧ 1 + 2 * hCap < axialCap := by decide

theorem axialRatioFactor : ratioFactor = 800 / (3 * 219700) := by decide

theorem axialRatioCap : ratioCap = 1 / (329550000 * ratPower 20000 4) ∧
    ratioCap < 1 / ratPower 10 25 := by decide

theorem shearCeiling : (2 - 2 * (-1) : Lean.Rat) = 4 ∧ (2 : Lean.Rat) < 4 := by decide

set_option maxRecDepth 4096 in
theorem secondConeBudget : coneCap < 2 / ratPower 10 50 ∧ coneCap < 2 := by decide

theorem cutoffControl : terminalEndpointPerH < terminalFloorPerH := by decide

example : True := by
  fail_if_success
    have : terminalFloorPerH ≤ terminalEndpointPerH := by decide
  exact True.intro

#print axioms parameterCaps
#print axioms taperAdmissibility
#print axioms returnRampFloor
#print axioms handoffRange
#print axioms opposingAxialCaps
#print axioms axialRatioFactor
#print axioms axialRatioCap
#print axioms shearCeiling
#print axioms secondConeBudget
#print axioms cutoffControl

end NavierStokesNotes
