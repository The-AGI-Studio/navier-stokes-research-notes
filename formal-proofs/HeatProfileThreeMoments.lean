import Lean.Data.Rat

namespace HeatProfileThreeMoments

private def ratPower (value : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | exponent + 1 => value * ratPower value exponent

def exponentFloor : Lean.Rat := 7 / 8
def gapProduct : Lean.Rat := (5 - 3) * (9 - 3) * (9 - 6)
def determinantFloor : Lean.Rat :=
  gapProduct * ratPower exponentFloor 3 / ((3 * 2) * (6 * 3) * (10 * 4))
def adjugateCap : Lean.Rat := 1 * 4 + (1 / 2) * 4 + (1 / 2) * 1
def inverseCap : Lean.Rat := 2 * adjugateCap / determinantFloor
def inverseBudget : Lean.Rat := 2400
def quadraticBudget : Lean.Rat := (1 / 2) * 3 * 2
def contractionMultiplier : Lean.Rat := 8 * inverseBudget * inverseBudget * quadraticBudget
def testedRadius : Lean.Rat := 1244160000
def discrepancyAt (radius : Lean.Rat) : Lean.Rat := 9 / radius
def matchingBudget (radius : Lean.Rat) : Lean.Rat := contractionMultiplier * discrepancyAt radius
def coefficientCap : Lean.Rat := 2 * inverseBudget * discrepancyAt testedRadius
def profileFloor : Lean.Rat := (1 / 2) * exponentFloor / 4

theorem supportComparisons :
    gapProduct = 36 ∧ (3 : Lean.Rat) ≤ 2 * 2 ∧ (6 : Lean.Rat) ≤ 3 * 3 ∧
    (10 : Lean.Rat) ≤ 4 * 4 := by decide

set_option maxRecDepth 4096 in
theorem commonPowerFloor : 10 * ratPower exponentFloor 20 < 1 := by decide

theorem determinantComparison :
    determinantFloor = 343 / 61440 ∧ 0 < determinantFloor := by decide

theorem inverseComparison :
    adjugateCap = 13 / 2 ∧ inverseCap = 798720 / 343 ∧ inverseCap < inverseBudget := by decide

theorem quadraticComparison :
    quadraticBudget = 3 ∧ quadraticBudget / 2 = 3 / 2 := by decide

theorem discrepancyComparison :
    (2 : Lean.Rat) < (3 / 2) * (3 / 2) ∧ (6 : Lean.Rat) * (3 / 2) = 9 ∧
    discrepancyAt testedRadius = 1 / 138240000 := by decide

theorem sufficientRadius :
    contractionMultiplier = 138240000 ∧ testedRadius = 9 * contractionMultiplier ∧
    matchingBudget testedRadius = 1 := by decide

theorem localPositivity :
    coefficientCap = 1 / 28800 ∧ 2 * coefficientCap = 1 / 14400 ∧
    profileFloor = 7 / 64 ∧ 2 * coefficientCap < profileFloor := by decide

theorem halfRadiusFails : matchingBudget (testedRadius / 2) = 2 ∧ 1 < matchingBudget (testedRadius / 2) := by decide

example : True := by
  fail_if_success
    have : matchingBudget (testedRadius / 2) ≤ 1 := by decide
  exact True.intro

#print axioms supportComparisons
#print axioms commonPowerFloor
#print axioms determinantComparison
#print axioms inverseComparison
#print axioms quadraticComparison
#print axioms discrepancyComparison
#print axioms sufficientRadius
#print axioms localPositivity
#print axioms halfRadiusFails

end HeatProfileThreeMoments
