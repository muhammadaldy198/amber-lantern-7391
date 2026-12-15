import os
import tempfile
import unittest

import main

EXPECTED = "5 A.M., your alarm clock here: you peeked at 1:10, 2:45 and 4:12, so this is our fourth date."


class EntryTests(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_gate(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertTrue(main.LINE.endswith("."))
        self.assertNotIn("\n", main.LINE)

    def test_target_length(self):
        self.assertTrue(60 <= len(main.LINE) <= 95)

    def test_anchors_in_first_eight_words(self):
        opening = " ".join(main.LINE.split()[:8]).lower()
        self.assertIn("5 a.m.", opening)
        self.assertIn("alarm clock", opening)

    def test_reveal_in_last_words(self):
        self.assertTrue(main.LINE.endswith("fourth date."))

    def test_stock_phrases_absent(self):
        lowered = main.LINE.lower()
        for stock in ("snooze", "rise and shine", "early bird", "misses you",
                      "coffee", "or else", "worm"):
            self.assertNotIn(stock, lowered)

    def test_no_dialogue_or_list(self):
        self.assertNotIn('"', main.LINE)
        self.assertNotIn("\u201c", main.LINE)
        self.assertFalse(main.LINE.lstrip().startswith(("-", "*", "1.")))

    def test_rejects_bad(self):
        bad = ["", "x" * 141, "No period", "Two\nlines.", " padded.", 42]
        for value in bad:
            with self.assertRaises(ValueError):
                main.validate(value)

    def test_deterministic_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = os.path.join(tmp, "a.txt")
            b = os.path.join(tmp, "b.txt")
            main.write_entry(a)
            main.write_entry(b)
            with open(a, "rb") as fa, open(b, "rb") as fb:
                data_a, data_b = fa.read(), fb.read()
        self.assertEqual(data_a, data_b)
        self.assertEqual(data_a, EXPECTED.encode("utf-8"))
        self.assertFalse(data_a.endswith(b"\n"))

    def test_main_uses_env(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out", "entry.txt")
            old = os.environ.get("ENTRY_OUTPUT")
            os.environ["ENTRY_OUTPUT"] = path
            try:
                self.assertEqual(main.main(), 0)
            finally:
                if old is None:
                    del os.environ["ENTRY_OUTPUT"]
                else:
                    os.environ["ENTRY_OUTPUT"] = old
            with open(path, "rb") as handle:
                self.assertEqual(handle.read(), EXPECTED.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
