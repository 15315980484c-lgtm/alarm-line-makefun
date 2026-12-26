"""Tests for the alarm-line entry."""

import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length_within_1_to_160(self) -> None:
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 160)

    def test_one_line(self) -> None:
        self.assertNotIn("\n", ENTRY)
        self.assertNotIn("\r", ENTRY)
        self.assertEqual(len(ENTRY.splitlines()), 1)

    def test_contains_punchline_keyword(self) -> None:
        self.assertIn("gong", ENTRY)


if __name__ == "__main__":
    unittest.main()
