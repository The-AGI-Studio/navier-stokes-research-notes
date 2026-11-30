"""Test the checker CLI with copies of the tracked notes."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile


ROOT = Path(__file__).resolve().parents[1]
FILES = ("README.md", "research-map.md", "cycle-01.md", "LICENSE", "scaling_check.py", "CITATION.cff",
         ".github/check_research_notes.py")


class ResearchCheckerTests(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory(prefix="research-notes-check-")
        self.root = Path(fixture.name).resolve()
        self.assertEqual(self.root.parent, Path(tempfile.gettempdir()).resolve())
        self.addCleanup(fixture.cleanup)
        (self.root / ".github").mkdir()
        for name in FILES:
            copyfile(ROOT / name, self.root / name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)

    def check(self, expected=None):
        cli = subprocess.run(
            [sys.executable, "-B", ".github/check_research_notes.py"],
            cwd=self.root, capture_output=True, text=True, check=False,
        )
        self.assertEqual(cli.returncode, int(expected is not None), cli.stdout + cli.stderr)
        if expected:
            self.assertIn(expected, cli.stderr)
        else:
            self.assertIn("8 listed path mentions and files", cli.stdout)

    def test_clean(self):
        self.check()

    def test_opening_bytes(self):
        readme = self.root / "README.md"
        original = readme.read_bytes()
        phrase = b"No solution is claimed."
        variants = (
            original.replace(phrase, b"<!-- " + phrase + b" -->", 1),
            original.replace(phrase, b"~~" + phrase + b"~~", 1),
            original.replace(phrase, b"<del>" + phrase + b"</del>", 1),
            original.replace(b"\n\nThe ", b"\n\n## The ", 1),
            original.replace(b"\n\nThe ", b"\n\n    The ", 1),
            b"<!-- banner -->\n" + original,
            original.replace(b"notes.\n\n", b"notes. Extra text.\n\n", 1),
        )
        for index, variant in enumerate(variants):
            with self.subTest(variant=index):
                self.assertNotEqual(original, variant)
                readme.write_bytes(variant)
                self.check("README opening differs from the expected bytes")

    def test_missing_target_file(self):
        (self.root / "LICENSE").unlink()
        self.check("README.md: missing tracked target LICENSE")

    def test_missing_citation_file(self):
        (self.root / "CITATION.cff").unlink()
        self.check("README.md: missing tracked target CITATION.cff")

    def test_missing_path_mention(self):
        page = self.root / "README.md"
        page.write_bytes(page.read_bytes().replace(b"(LICENSE)", b"(OTHER)"))
        self.check("README.md: missing mention of LICENSE")

    def test_a_mention_alone_satisfies_the_path_check(self):
        page = self.root / "README.md"
        page.write_bytes(page.read_bytes().replace(b"[MIT License](LICENSE)", b"LICENSE"))
        self.check()

    def test_arithmetic_output_mutation(self):
        script = self.root / "scaling_check.py"
        script.write_bytes(script.read_bytes() + b"\nprint('extra output')\n")
        self.check("scaling_check.py: output differs from reported numbers")


if __name__ == "__main__":
    unittest.main()
