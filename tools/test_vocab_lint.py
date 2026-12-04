#!/usr/bin/env python3
"""Tests for tools/vocab_lint.py, on temporary repositories with a fake vocabulary.

Run from the repository root:  python3 -I tools/test_vocab_lint.py
"""

import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vocab_lint  # noqa: E402

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vocab_lint.py")

FAKE_VOCABULARY = """# Vocabulary

## 4. Senses of general words

- `origin:chemical`: the first formation of a replicating system.
- `new:to-nature`: it did not exist before.
- `independent:detection`: no found link, for now.

## 5. Unresolved
"""


class VocabLintTests(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "docs"))
        for folder in vocab_lint.FOLDERS:
            os.makedirs(os.path.join(self.root, folder))
        self.write("docs/VOCABULARY.md", FAKE_VOCABULARY)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = os.path.join(self.root, *rel.split("/"))
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def test_valid_ids_are_parsed(self):
        self.assertEqual(vocab_lint.valid_ids(self.root),
                         {"origin:chemical", "new:to-nature", "independent:detection"})

    def test_unannotated_general_word_warns(self):
        path = self.write("claims/clue-a.md",
                          "# A\n\nThe origin of the cell is unknown, and the origin is old.\n")
        result = vocab_lint.lint(self.root, [path])
        self.assertEqual(result["warnings"], [(os.path.join("claims", "clue-a.md"), {"origin": 2})])
        self.assertEqual(result["errors"], [])

    def test_sense_note_line_silences_warning(self):
        path = self.write("claims/clue-b.md",
                          "# B\n\n*Sense note: `origin:chemical` is meant here.\n\n"
                          "The origin is unclear.\n")
        result = vocab_lint.lint(self.root, [path])
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["with_uses"], 1)

    def test_citing_a_valid_id_silences_warning(self):
        path = self.write("register/r-1.md", "The origin `origin:chemical` is claimed.\n")
        self.assertEqual(vocab_lint.lint(self.root, [path])["warnings"], [])

    def test_invalid_id_is_reported_and_strict_exits_1(self):
        path = self.write("conjectures/c-1.md", "Line one.\n\nRead `origin:nonsense` here.\n")
        result = vocab_lint.lint(self.root, [path])
        self.assertEqual(result["errors"],
                         [(os.path.join("conjectures", "c-1.md"), 3, "origin:nonsense")])
        with redirect_stdout(io.StringIO()):
            self.assertEqual(vocab_lint.main(["--strict", "--files", path], root=self.root), 1)
            self.assertEqual(vocab_lint.main(["--files", path], root=self.root), 0)

    def test_invalid_id_strict_exit_code_end_to_end(self):
        path = self.write("claims/clue-e.md", "Read `origin:nonsense` here.\n")
        proc = subprocess.run([sys.executable, "-I", SCRIPT, "--strict", "--files", path],
                              cwd=self.root, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        self.assertIn("origin:nonsense is not a valid sense ID", proc.stdout)

    def test_struck_text_is_ignored(self):
        path = self.write("claims/clue-s.md",
                          "~~The origin~~ of life is open.\n~~Read `origin:nonsense` here.~~\n")
        result = vocab_lint.lint(self.root, [path])
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["with_uses"], 0)


if __name__ == "__main__":
    unittest.main()
