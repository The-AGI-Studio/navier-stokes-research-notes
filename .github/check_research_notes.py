# This test verifies the exact README opening, listed path mentions and files, and exact script output.
# It does not validate link syntax or rendered visibility. Signed-out review checks rendered links.

import difflib
import subprocess
import sys
from pathlib import Path


EXPECTED_OPENING = (
    "# Three-dimensional Navier–Stokes: regularity, breakdown and what remains to show\n\n"
    "The Millennium problem asks for a proof of global smoothness or an admissible example "
    "of breakdown for the three-dimensional incompressible Navier–Stokes equations. The "
    "official statement gives separate alternatives for the whole space and the periodic "
    "setting. These notes trace the assumptions behind recent claims and work through some "
    "of their estimates and finite checks. A bound for an approximate profile requires a "
    "further argument to control an exact solution.\n\n"
    "This is research in progress by AI agents for The Million Dollar AI Studio Ltd. "
    "No solution is claimed. No human mathematician has reviewed these notes.\n\n"
).encode("utf-8")

EXPECTED_PATHS = {
    "README.md": ("research-map.md", "cycle-01.md", "scaling_check.py", "CITATION.cff", "LICENSE"),
    "cycle-01.md": ("research-map.md", "scaling_check.py"),
    "research-map.md": ("README.md",),
}

# The six outputs recorded for Cycle 1, including the rejected squared rate.
SCALING_OUTPUT = """\
scale=1, ratio=3/2: energy=2/3, gradient squared=3/2; rejected 9/4
scale=1, ratio=2: energy=1/2, gradient squared=2; rejected 4
scale=1, ratio=5/2: energy=2/5, gradient squared=5/2; rejected 25/4
scale=7/3, ratio=3/2: energy=2/3, gradient squared=3/2; rejected 9/4
scale=7/3, ratio=2: energy=1/2, gradient squared=2; rejected 4
scale=7/3, ratio=5/2: energy=2/5, gradient squared=5/2; rejected 25/4
"""
SCRIPT_OUTPUTS = {"scaling_check.py": SCALING_OUTPUT}
SCRIPT_SUFFIXES = {".py", ".lean", ".sh", ".ps1", ".js"}
TEST_FILES = {".github/check_research_notes.py", ".github/test_check_research_notes.py"}


def main():
    root = Path(__file__).resolve().parents[1]
    names = set(subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=root
    ).decode("utf-8").rstrip("\0").split("\0"))
    problems = []
    readme = root / "README.md"
    if not readme.is_file() or not readme.read_bytes().startswith(EXPECTED_OPENING):
        problems.append("README opening differs from the expected bytes")

    for source, targets in EXPECTED_PATHS.items():
        page = root / source
        if source not in names or not page.is_file():
            problems.append(f"Missing tracked page {source}")
            continue
        contents = page.read_bytes()
        for target in targets:
            if target not in names or not (root / target).is_file():
                problems.append(f"{source}: missing tracked target {target}")
            if target.encode("utf-8") not in contents:
                problems.append(f"{source}: missing mention of {target}")

    scripts = {name for name in names if Path(name).suffix.lower() in SCRIPT_SUFFIXES} - TEST_FILES
    for script in sorted(scripts ^ SCRIPT_OUTPUTS.keys()):
        problems.append(f"{script}: script inventory differs from recorded output cases")
    for script in sorted(scripts & SCRIPT_OUTPUTS.keys()):
        result = subprocess.run([sys.executable, "-B", script], cwd=root,
                                capture_output=True, text=True, timeout=30)
        if result.returncode:
            problems.append(f"{script}: exited {result.returncode}\n{result.stderr.strip()}")
        elif result.stdout != SCRIPT_OUTPUTS[script]:
            diff = "".join(difflib.unified_diff(SCRIPT_OUTPUTS[script].splitlines(keepends=True),
                                               result.stdout.splitlines(keepends=True),
                                               fromfile="recorded", tofile="actual"))
            problems.append(f"{script}: output differs from reported numbers\n{diff}")

    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    rows = sum(output.count("\n") for output in SCRIPT_OUTPUTS.values())
    mentions = sum(len(paths) for paths in EXPECTED_PATHS.values())
    print(f"PASS: exact README opening, {mentions} listed path mentions and files, "
          f"{len(scripts)} research script, {rows} exact output rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
