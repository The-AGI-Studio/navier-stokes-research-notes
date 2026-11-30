"""Exercise the research checker through its CLI in disposable Git fixtures."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile


ROOT = Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
DISCLOSURES = (
    "research in progress by AI agents for The Million Dollar AI Studio Ltd.",
    "This project claims no solution.",
    "No human mathematician has reviewed these notes.",
)
OPENING = "This is " + " ".join(DISCLOSURES)


class ResearchCheckerTests(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory(prefix="research-notes-check-")
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name).resolve()
        self.assertEqual(self.root.parent, Path(tempfile.gettempdir()).resolve())
        self.assertTrue(self.root.name.startswith("research-notes-check-"))
        (self.root / ".github").mkdir()
        copyfile(ROOT / ".github/check_research_notes.py", self.root / ".github/check_research_notes.py")
        copyfile(ROOT / "scaling_check.py", self.root / "scaling_check.py")
        (self.root / "notes.md").write_text("# Notes\n", encoding="utf-8")
        (self.root / "notes(with-parens).md").write_text("# Notes\n", encoding="utf-8")
        (self.root / "README.md").touch()
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)

    def check_readme(self, readme):
        (self.root / "README.md").write_text(readme, encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-B", ".github/check_research_notes.py"],
            cwd=self.root, capture_output=True, text=True, check=False,
        )

    def test_clean(self):
        result = self.check_readme(
            f"# Notes\n\n<!-- excerpt -->\n{OPENING}\n\n"
            '<a href = notes.md>notes</a> <img src = "notes.md">\n\n'
            '[notes](notes(with-parens).md) <!-- <a href="missing.md">hidden</a> -->\n'
            '~~~html\n<img src=missing.md>\n~~~\n'
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("3 relative links", result.stdout)

    def test_hidden_disclosures(self):
        wrappers = (
            "<!-- {} -->",
            "<span hidden>{}</span>",
            '<span title="{}">visible title</span>',
            "<details><summary>More</summary>{}</details>",
            '[public](notes.md "{}")',
            "\n[metadata]: notes.md \"{}\"\n",
            "\n~~~text\n{}\n~~~\n",
        )
        for phrase in DISCLOSURES:
            for pattern in wrappers:
                with self.subTest(phrase=phrase, wrapper=pattern):
                    opening = OPENING.replace(phrase, pattern.format(phrase))
                    result = self.check_readme(f"# Notes\n\n{opening}\n\n[Notes](notes.md)\n")
                    self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                    self.assertIn("README opening lacks disclosure: " + phrase, result.stderr)

    def test_broken_links(self):
        variants = {
            '<a href = "missing.md">quoted</a>': "missing.md",
            '<A HREF = missing.md>unquoted</A>': "missing.md",
            "<img src\n = 'missing&#46;md'>": "missing.md",
            '<video poster = missing.md></video>': "missing.md",
            '<source srcset = "notes.md 1x, missing.md 2x">': "missing.md",
            "[broken](<missing file.md>)": "missing file.md",
            "[broken](missing(with-parens).md)": "missing(with-parens).md",
        }
        for link, target in variants.items():
            with self.subTest(link=link):
                result = self.check_readme(f"# Notes\n\n{OPENING}\n\n{link}\n")
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(f"unresolved relative link {target}\n", result.stderr)


if __name__ == "__main__":
    unittest.main()
