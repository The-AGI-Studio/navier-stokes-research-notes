import Lean.Data.Rat

namespace NavierStokesNotes

-- These polynomials are the third- and fourth-degree truncations in Cycle 3.
def cubic (t : Lean.Rat) : Lean.Rat :=
  1 - t / 2 + (t * t) / 12 - (t * t * t) / 144

def quartic (t : Lean.Rat) : Lean.Rat :=
  cubic t + (t * t * t * t) / 2880

theorem appendixB11Endpoint : cubic (41 / 20) = (305719 : Lean.Rat) / 1152000 := by
  decide

theorem appendixB11StrictFloor : (53 : Lean.Rat) / 200 < cubic (41 / 20) := by
  decide

theorem appendixB11Margin :
    cubic (41 / 20) - (53 : Lean.Rat) / 200 = (439 : Lean.Rat) / 1152000 := by
  decide

-- At the wider endpoint even the fourth-degree truncation is below the floor.
theorem widenedEndpointValue : quartic (21 / 10) = (831809 : Lean.Rat) / 3200000 := by
  decide

theorem widenedEndpointBelowFloor : quartic (21 / 10) < (53 : Lean.Rat) / 200 := by
  decide

example : True := by
  fail_if_success
    have : (53 : Lean.Rat) / 200 < quartic (21 / 10) := by decide
  exact True.intro

#print axioms appendixB11Endpoint
#print axioms appendixB11StrictFloor
#print axioms appendixB11Margin
#print axioms widenedEndpointValue
#print axioms widenedEndpointBelowFloor

end NavierStokesNotes
