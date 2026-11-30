import Lean.Data.Rat

set_option maxRecDepth 1024

namespace NavierStokesNotes

private def ratPower (x : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => x * ratPower x n

def scaleCap : Lean.Rat := 1 / ratPower 2 80
def shearCap : Lean.Rat := 1 / ratPower 2 40
def ratioCap : Lean.Rat := 1 / ratPower 2 20
def ratioInput : Lean.Rat := 1 / ratPower 2 21
def bumpValue : Lean.Rat := 1384 * 60 * (50 / 9)
def bumpSlope : Lean.Rat := 1384 * 16000 * (50 / 9)
def slopeCap : Lean.Rat := 1201 / 1000

def firstError : Lean.Rat := 14 * ratioCap + 509 * shearCap
def secondError : Lean.Rat :=
  2 * firstError + 14 * shearCap + 1 / ratPower 2 81 + 2 * (509 * 509) * scaleCap

def vertex (quadratic linear : Lean.Rat) : Lean.Rat := linear / (2 * quadratic)
def maximum (quadratic linear : Lean.Rat) : Lean.Rat :=
  quadratic * ratPower (vertex quadratic linear) 2

def firstMaximum : Lean.Rat := maximum 2 (241 / 100)
def secondMaximum : Lean.Rat := maximum (7 / 2) (241 / 50)
def firstMargin : Lean.Rat := 2 - (firstMaximum + 1 / 1000)
def secondMargin : Lean.Rat := 2 - (secondMaximum + 1 / 1000)

def controlShear : Lean.Rat := -(3 / 4)
def controlComparator : Lean.Rat := 2 * (3 / 4) - 2 * (6 / 5)
def controlRatio (shift : Lean.Rat) : Lean.Rat := controlComparator - shift
def controlProduct (shift : Lean.Rat) : Lean.Rat := controlShear * controlRatio shift
def controlSecondFloor : Lean.Rat :=
  2 * controlProduct (1 / 3) + controlShear * controlShear / 3
def controlFirstCeiling : Lean.Rat := 21 / 10 - controlProduct 2

theorem shearCoefficient : (2 : Lean.Rat) * (240 + 14) = 508 := by decide

theorem bumpCoefficients : bumpValue < 462000 ∧ bumpSlope < 124000000 := by decide

theorem slopeBounds :
    124000000 * scaleCap < 1 / 1000 ∧ (6 / 5 : Lean.Rat) + 1 / 1000 = slopeCap ∧
      (2003 / 1000 : Lean.Rat) * slopeCap < 241 / 100 := by decide

theorem combinedInputCaps :
    508 * scaleCap + 462000 * ratPower scaleCap 2 < shearCap ∧
      ratioInput + 924000 * ratPower scaleCap 2 < ratioCap := by decide

theorem marginErrors : firstError < 1 / 1000 ∧ secondError < 1 / 1000 := by decide

theorem firstQuadraticCoefficients :
    vertex 2 (241 / 100) = 241 / 400 ∧
      2 * 2 * vertex 2 (241 / 100) = 241 / 100 ∧ firstMaximum = 58081 / 80000 := by decide

theorem secondQuadraticCoefficients :
    vertex (7 / 2) (241 / 50) = 241 / 350 ∧
      2 * (7 / 2) * vertex (7 / 2) (241 / 50) = 241 / 50 ∧
      secondMaximum = 58081 / 35000 := by decide

theorem firstPositiveMargin : firstMargin = 101839 / 80000 ∧ 63 / 50 < firstMargin := by decide

theorem secondPositiveMargin : secondMargin = 2971 / 8750 ∧ 8 / 25 < secondMargin := by decide

theorem controlA : 2 + 2 * scaleCap < 21 / 10 ∧ (21 / 10 : Lean.Rat) < 3 := by decide

theorem controlOneThird :
    controlComparator = -(9 / 10) ∧ controlRatio (1 / 3) = -(37 / 30) ∧
      controlProduct (1 / 3) = 37 / 40 ∧ controlProduct (1 / 3) < 2 := by decide

theorem controlSecondFails : controlSecondFloor = 163 / 80 ∧ 2 < controlSecondFloor := by decide

theorem controlTwo :
    controlRatio 2 = -(29 / 10) ∧ controlProduct 2 = 87 / 40 := by decide

theorem controlFirstFails : controlFirstCeiling = -(3 / 40) ∧ controlFirstCeiling < 0 := by decide

example : True := by
  fail_if_success
    have : controlSecondFloor < 2 := by decide
  fail_if_success
    have : 0 < controlFirstCeiling := by decide
  exact True.intro

#print axioms shearCoefficient
#print axioms bumpCoefficients
#print axioms slopeBounds
#print axioms combinedInputCaps
#print axioms marginErrors
#print axioms firstQuadraticCoefficients
#print axioms secondQuadraticCoefficients
#print axioms firstPositiveMargin
#print axioms secondPositiveMargin
#print axioms controlA
#print axioms controlOneThird
#print axioms controlSecondFails
#print axioms controlTwo
#print axioms controlFirstFails

end NavierStokesNotes
