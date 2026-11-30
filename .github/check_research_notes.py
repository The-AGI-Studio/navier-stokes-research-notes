"""Check the public research notes and their recorded calculations."""

import difflib
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


DISCLOSURES = (
    "research in progress by AI agents for The Million Dollar AI Studio Ltd.",
    "This project claims no solution.",
    "No human mathematician has reviewed these notes.",
)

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
DESTINATION = r"(?:<([^>\n]+)>|([^\s)]+))"
MARKDOWN_LINK = re.compile(r"\]\(\s*" + DESTINATION)
REFERENCE_LINK = re.compile(r"(?m)^[ ]{0,3}\[[^]]+\]:[ \t]*" + DESTINATION)
HTML_LINK = re.compile(r"""(?i)<(?:a|img)\b[^>]*?\s(?:href|src)=["']([^"']+)["']""")


def links(text):
    for pattern in (MARKDOWN_LINK, REFERENCE_LINK, HTML_LINK):
        for match in pattern.finditer(text):
            yield next(group for group in match.groups() if group is not None)


def heading_ids(text):
    counts = {}
    for heading in re.findall(r"(?m)^#{1,6}[ \t]+(.+)$", text):
        slug = re.sub(r"[^\w -]", "", heading.lower().strip()).replace(" ", "-")
        index = counts.get(slug, 0)
        counts[slug] = index + 1
        yield f"{slug}-{index}" if index else slug


def main():
    root = Path(__file__).resolve().parents[1]
    names = set(subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=root
    ).decode("utf-8").rstrip("\0").split("\0"))
    documents = {name: (root / name).read_text(encoding="utf-8")
                 for name in sorted(names) if name.lower().endswith(".md")}
    problems = []
    opening = re.split(r"\n\s*\n", documents["README.md"], maxsplit=2)[1]
    for disclosure in DISCLOSURES:
        if disclosure not in opening:
            problems.append(f"README opening lacks disclosure: {disclosure}")

    local_links = 0
    for name, document in documents.items():
        for target in links(document):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
                continue
            local_links += 1
            destination = (posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(parsed.path)))
                           if parsed.path else name)
            exists = destination in names or any(path.startswith(destination + "/") for path in names)
            fragment = unquote(parsed.fragment)
            if not exists or (fragment and destination in documents
                              and fragment not in set(heading_ids(documents[destination]))):
                problems.append(f"{name}: unresolved relative link {target}")

    scripts = {name for name in names if Path(name).suffix.lower() in SCRIPT_SUFFIXES}
    scripts.discard(Path(__file__).resolve().relative_to(root).as_posix())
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
    print(f"PASS: {len(DISCLOSURES)} opening disclosures, {local_links} relative links, "
          f"{len(scripts)} research script, {rows} exact output rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
