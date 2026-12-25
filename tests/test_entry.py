"""Gate tests: one UTF-8 line, 1-180 characters, written to entry.txt."""

import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from main import ENTRY  # noqa: E402


class EntryTest(unittest.TestCase):
    def test_single_line(self):
        self.assertNotIn("\n", ENTRY)
        self.assertNotIn("\r", ENTRY)

    def test_length_within_gate(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 180)

    def test_not_only_whitespace(self):
        self.assertTrue(ENTRY.strip())

    def test_utf8_round_trip(self):
        self.assertEqual(ENTRY.encode("utf-8").decode("utf-8"), ENTRY)

    def test_mentions_2030(self):
        self.assertIn("2030", ENTRY)

    def test_program_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(ROOT, "main.py")],
                check=True,
                env=env,
            )
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                written = fh.read()
            self.assertEqual(written, ENTRY)


if __name__ == "__main__":
    unittest.main()
