"""Check the public research notes and their recorded calculations."""

import difflib
import html
import posixpath
import re
import subprocess
import sys
from html.parser import HTMLParser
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
DESTINATION = r"(?:<(?P<angle>[^>\n]+)>|(?P<bare>(?:[^\s()<>]+|\([^\s()<>]*\))+))"
MARKDOWN_LINK = re.compile(
    r"(?P<image>!?)\[(?P<label>[^]\n]*)\]\(\s*" + DESTINATION
    + r"""(?:\s+(?:"[^"]*"|'[^']*'|\([^)]*\)))?\s*\)"""
)
REFERENCE_LINK = re.compile(r"(?m)^[ ]{0,3}\[[^]\n]+\]:[ \t]*" + DESTINATION + r"[^\n]*")
COMMENT = re.compile(r"<!--[\s\S]*?(?:-->|\Z)")
CODE_SPAN = re.compile(r"(?s)(?<!\x60)(\x60+)(?!\x60).*?\1(?!\x60)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
             "param", "source", "track", "wbr"}
HTML_LINK_ATTRIBUTES = {
    "a": ("href",), "area": ("href",), "audio": ("src",), "embed": ("src",),
    "iframe": ("src",), "img": ("src", "srcset"), "object": ("data",),
    "source": ("src", "srcset"), "track": ("src",), "video": ("src", "poster"),
}


def prose(text):
    """Remove comments and code examples before interpreting links and disclosures."""
    lines = []
    opened = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if opened:
            if match and not match[2].strip() and match[1].startswith(opened):
                opened = None
            lines.append("")
        elif match:
            opened = match[1]
            lines.append("")
        else:
            lines.append(line)
    text = COMMENT.sub("", "\n".join(lines))
    return CODE_SPAN.sub("", text)


def srcset_urls(value):
    while value.strip(" ,\t\r\n"):
        value = value.lstrip(" ,\t\r\n")
        url = re.match(r"\S+", value).group()
        yield url.rstrip(",")
        value = value[len(url):]
        if not url.endswith(","):
            _, _, value = value.partition(",")


class DocumentHTML(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.urls = []
        self.anchors = set()
        self.visible = []
        self.hidden = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for attribute in HTML_LINK_ATTRIBUTES.get(tag, ()):
            value = attributes.get(attribute)
            if value:
                self.urls.extend(srcset_urls(value) if attribute == "srcset" else [value.strip()])
        anchor = attributes.get("id") or (attributes.get("name") if tag == "a" else None)
        if anchor:
            self.anchors.add(anchor)
        style = (attributes.get("style") or "").lower()
        suppressed = (
            "hidden" in attributes or (attributes.get("aria-hidden") or "").lower() == "true"
            or tag in {"script", "style", "template", "noscript"}
            or (tag == "details" and "open" not in attributes)
            or re.search(r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0)(?:\s*[;!]|\s*$)", style)
        )
        if tag not in VOID_TAGS and (self.hidden or suppressed):
            self.hidden.append(tag)

    def handle_endtag(self, tag):
        if tag in self.hidden:
            while self.hidden.pop() != tag:
                pass

    def handle_data(self, data):
        if not self.hidden:
            self.visible.append(data)


def document_links(text):
    for pattern in (MARKDOWN_LINK, REFERENCE_LINK):
        for match in pattern.finditer(text):
            yield html.unescape(match["angle"] or match["bare"])
    yield from DocumentHTML(MARKDOWN_LINK.sub("", text)).urls


def opening_text(readme):
    readme = REFERENCE_LINK.sub("", readme).lstrip()
    blocks = re.split(r"\n\s*\n", readme, maxsplit=2)
    block = blocks[1] if len(blocks) > 1 else ""
    block = MARKDOWN_LINK.sub(lambda match: "" if match["image"] else match["label"], block)
    return " ".join("".join(DocumentHTML(block).visible).split())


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
    documents = {name: prose((root / name).read_text(encoding="utf-8"))
                 for name in sorted(names) if name.lower().endswith(".md")}
    problems = []
    opening = opening_text(documents.get("README.md", ""))
    for disclosure in DISCLOSURES:
        if disclosure not in opening:
            problems.append(f"README opening lacks disclosure: {disclosure}")

    local_links = 0
    for name, document in documents.items():
        for target in document_links(document):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
                continue
            local_links += 1
            destination = (posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(parsed.path)))
                           if parsed.path else name)
            exists = destination in names or any(path.startswith(destination + "/") for path in names)
            fragment = unquote(parsed.fragment)
            if not exists or (fragment and destination in documents
                              and fragment not in set(heading_ids(documents[destination]))
                              and fragment not in DocumentHTML(documents[destination]).anchors):
                problems.append(f"{name}: unresolved relative link {target}")

    scripts = {name for name in names if Path(name).suffix.lower() in SCRIPT_SUFFIXES}
    scripts.difference_update({".github/check_research_notes.py", ".github/test_check_research_notes.py"})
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
