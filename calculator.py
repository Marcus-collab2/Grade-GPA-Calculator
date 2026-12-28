"""Reusable calculations for weighted grades and credit-based GPA."""

import math
from dataclasses import dataclass
from typing import Iterable


def number(value: float, label: str, minimum: float, maximum: float) -> float:
    """Convert a number and reject missing, infinite or out-of-range values."""
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a number.")
    try:
        result = float(value)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError(f"{label} must be a number.") from exc
    if not math.isfinite(result) or not minimum <= result <= maximum:
        raise ValueError(f"{label} must be between {minimum:g} and {maximum:g}.")
    return result


@dataclass(frozen=True)
class Category:
    name: str
    score: float
    weight: float

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Category name cannot be blank.")
        object.__setattr__(self, "score", number(self.score, "Score", 0, 100))
        object.__setattr__(self, "weight", number(self.weight, "Weight", 0, 100))


@dataclass(frozen=True)
class Course:
    name: str
    grade: float
    credits: float

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Course name cannot be blank.")
        object.__setattr__(self, "grade", number(self.grade, "Grade", 0, 100))
        credits = number(self.credits, "Credits", 0, 100)
        if credits <= 0:
            raise ValueError("Credits must be greater than zero.")
        object.__setattr__(self, "credits", credits)


def weighted_grade(categories: Iterable[Category]) -> float:
    """Calculate a final percentage; weights must add up to 100."""
    categories = list(categories)
    if not categories:
        raise ValueError("Enter at least one grading category.")
    total = math.fsum(category.weight for category in categories)
    if not math.isclose(total, 100, rel_tol=0, abs_tol=1e-8):
        raise ValueError(f"Category weights must total 100%; current total is {total:g}%.")
    return math.fsum(c.score * c.weight for c in categories) / total


def letter_grade(percent: float) -> str:
    """Apply a conventional whole-letter grading scale without rounding."""
    percent = number(percent, "Grade", 0, 100)
    for cutoff, letter in [(90, "A"), (80, "B"), (70, "C"), (60, "D")]:
        if percent >= cutoff:
            return letter
    return "F"


GRADE_POINTS = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}


def semester_gpa(courses: Iterable[Course]) -> float:
    """Compute credit-weighted grade points on a 4.0 scale."""
    courses = list(courses)
    if not courses:
        raise ValueError("Enter at least one course.")
    points = math.fsum(GRADE_POINTS[letter_grade(c.grade)] * c.credits for c in courses)
    return points / math.fsum(c.credits for c in courses)


def cumulative_gpa(previous_gpa: float, previous_credits: float,
                   courses: Iterable[Course]) -> float:
    """Combine prior academic GPA and attempted credits with current courses."""
    previous_gpa = number(previous_gpa, "Previous GPA", 0, 4)
    previous_credits = number(previous_credits, "Previous credits", 0, 10000)
    courses = list(courses)
    current_gpa = semester_gpa(courses)
    current_credits = math.fsum(c.credits for c in courses)
    return (previous_gpa * previous_credits + current_gpa * current_credits) / (
        previous_credits + current_credits
    )


def required_grade(earned: float, completed_weight: float, target: float) -> float:
    """Return average needed on remaining work; values above 100 are impossible."""
    earned = number(earned, "Current average", 0, 100)
    completed_weight = number(completed_weight, "Completed weight", 0, 100)
    target = number(target, "Target", 0, 100)
    if completed_weight == 100:
        raise ValueError("No coursework weight remains.")
    return max(0.0, (target * 100 - earned * completed_weight) / (100 - completed_weight))
