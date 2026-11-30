"""Locate declarations supporting six checks in the published Lean source."""

import argparse
from urllib.request import urlopen


REVISION = "8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538"
BASE = f"https://raw.githubusercontent.com/openai/NavierStokesAndEuler/{REVISION}/NavierStokes/"
CHECKS = {
    "future-domain smoothness": {
        "ComparatorDefinitions.lean": (
            "structure ForceCondition (f", "smooth : ContDiffOn ℝ ∞ (↿f) (Set.univ ×ˢ Set.Ici 0)"
        ),
        "ComparatorR3Theorem.lean": ("rescale_smooth h.force_smooth",),
        "ComparatorTheorem.lean": ("rescale_smooth h.force_smooth",),
    },
    "whole-space decay": {
        "ComparatorDefinitions.lean": ("structure ForceConditionDecay", "C / (1 + ‖x‖ + t) ^ K"),
        "ComparatorR3Theorem.lean": (
            "h.force_support", "CompactSpatialForceDecay.forceConditionDecay", "h.force_time_support"
        ),
        "CompactSpatialForceDecay.lean": (
            "theorem jet_decay", "exists_bound_of_continuousOn", "jet_zero_after", "jet_zero_outside"
        ),
    },
    "periodic force": {
        "ComparatorDefinitions.lean": ("isOnePeriodic : ∀ t ≥ 0, IsOnePeriodic (f · t)",),
        "ComparatorTheorem.lean": ("rescale_periodic h.force_periodic",),
    },
    "periodic time decay": {
        "ComparatorDefinitions.lean": ("structure ForceConditionPeriodic", "C / (1 + t) ^ K"),
        "ComparatorTheorem.lean": ("h.force_time_support", "CandidateConsequences.futureJet_decay"),
        "CandidateConsequences.lean": (
            "theorem futureJet_decay", "periodic_bound_on_slab", "iteratedFDeriv_eq_zero_after"
        ),
        "ComparatorBridge.lean": ("theorem forceConditionPeriodic_of_decay", "toComparator_jet_norm"),
    },
    "Clay erratum pressure clause": {
        "ComparatorDefinitions.lean": ("isOnePeriodic_pressure : ∀ t ≥ 0, IsOnePeriodic (p · t)",),
    },
    "public comparator entry points": {
        "ComparatorSolution.lean": (
            "theorem navier_stokes_breakdown_R3", "theorem navier_stokes_breakdown_periodic",
            "exact ComparatorBridge.navier_stokes_breakdown_R3",
            "exact ComparatorBridge.navier_stokes_breakdown_periodic",
        ),
    },
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", action="store_true", help="remove the periodic pressure clause in memory")
    args = parser.parse_args()

    names = sorted({name for requirements in CHECKS.values() for name in requirements})
    sources = {}
    for name in names:
        with urlopen(BASE + name, timeout=15) as response:
            blob = response.read(65537)
        if len(blob) > 65536:
            raise SystemExit(f"Source unexpectedly exceeds 64 KiB: {name}")
        sources[name] = blob.decode("utf-8")

    if args.negative:
        name = "ComparatorDefinitions.lean"
        clause = CHECKS["Clay erratum pressure clause"][name][0]
        if sources[name].count(clause) != 1:
            raise SystemExit("Negative control could not identify one pressure clause")
        sources[name] = sources[name].replace(clause, "", 1)

    passed = 0
    for check, requirements in CHECKS.items():
        missing = [name for name, markers in requirements.items()
                   if any(marker not in sources[name] for marker in markers)]
        if missing:
            print(f"FAIL {check} in {', '.join(missing)}")
        else:
            print(f"PASS {check}")
            passed += 1
    print(f"{passed}/{len(CHECKS)} checks across {len(names)} files at {REVISION}")
    return int(passed != len(CHECKS))


if __name__ == "__main__":
    raise SystemExit(main())
