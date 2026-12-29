"""Kaggle Learn: Intro to Programming — the course's exercises as small functions.

Covers the five lessons: arithmetic and variables, functions, data types,
conditionals and lists, plus the Titanic exercise reduced to a tiny CSV.
"""
import csv
import io


def births_per_day(births_per_min: int) -> int:
    return births_per_min * 60 * 24


def births_per_year(births_per_min: int) -> int:
    return births_per_day(births_per_min) * 365


def get_expected_cost(beds, baths, has_basement):
    """From the Functions and Data Types exercises."""
    value = 80000 + 30000 * beds + 10000 * baths
    if has_basement:
        value = value + 40000
    return value


def cost_of_project(engraving: str, solid_gold: bool) -> float:
    if solid_gold:
        return 100 + 10 * len(engraving)
    return 50 + 7 * len(engraving)


def get_grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


def fraction_of(rows: list, predicate) -> float:
    if not rows:
        raise ValueError("no rows")
    return sum(1 for r in rows if predicate(r)) / len(rows)


def load_passengers(text: str) -> list:
    return list(csv.DictReader(io.StringIO(text)))


def survived_fraction(rows: list) -> float:
    return fraction_of(rows, lambda r: r["Survived"] == "1")


def minors_fraction(rows: list) -> float:
    def is_minor(row):
        age = row["Age"]
        return age != "" and float(age) < 18
    return fraction_of(rows, is_minor)
