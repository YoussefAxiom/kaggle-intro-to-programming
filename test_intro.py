"""Tests for intro.py. Run with: python -m unittest -v"""
import pathlib
import unittest

import intro

HERE = pathlib.Path(__file__).parent


class TestIntro(unittest.TestCase):
    def test_births(self):
        self.assertEqual(intro.births_per_day(250), 360000)
        self.assertEqual(intro.births_per_year(250), 131400000)

    def test_expected_cost(self):
        self.assertEqual(intro.get_expected_cost(2, 3, False), 170000)
        self.assertEqual(intro.get_expected_cost(2, 3, True), 210000)

    def test_cost_of_project(self):
        self.assertEqual(intro.cost_of_project("Charlie+Denver", True), 240)
        self.assertEqual(intro.cost_of_project("08/10/2000", False), 120)

    def test_grade(self):
        self.assertEqual(intro.get_grade(95), "A")
        self.assertEqual(intro.get_grade(85), "B")
        self.assertEqual(intro.get_grade(70), "C")
        self.assertEqual(intro.get_grade(60), "D")
        self.assertEqual(intro.get_grade(12), "F")

    def test_titanic_fractions(self):
        rows = intro.load_passengers((HERE / "sample_titanic.csv").read_text())
        self.assertEqual(len(rows), 8)
        self.assertAlmostEqual(intro.survived_fraction(rows), 4 / 8)
        self.assertAlmostEqual(intro.minors_fraction(rows), 2 / 8)

    def test_fraction_of_empty_raises(self):
        with self.assertRaises(ValueError):
            intro.fraction_of([], lambda r: True)


if __name__ == "__main__":
    unittest.main()
