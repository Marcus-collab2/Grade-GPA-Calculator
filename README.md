# Grade & GPA Calculator

A Python command-line application for students who want to track their grades, calculate GPA by credit hours, and plan for upcoming exams. It separates calculation logic from user interaction so the same functions can be tested and reused independently.

## Features

- Calculate final course grades from weighted grading categories.
- Calculate semester and cumulative GPA based on course credits.
- Find the average needed on remaining coursework to reach a target grade.
- Validate scores, category weights, credits, and GPA inputs.
- Run automated unit tests without third-party dependencies.

## Getting started

Requires Python 3.9 or later.

```bash
git clone https://github.com/Marcus-collab2/Grade-GPA-Calculator.git
cd Grade-GPA-Calculator
python3 main.py
```

On Windows, use `python` instead of `python3` if needed.

## Example

```text
Grade & GPA Calculator
1. Weighted course grade
2. Semester / cumulative GPA
3. Target grade planner
4. Exit
```

Suppose homework is worth 20% (95), the midterm is worth 30% (85), and the final is worth 50% (92).

The weighted grade is **90.50% (A)**.

For a semester with a four-credit A and a three-credit B, GPA is calculated as (4 × 4 + 3 × 3) / 7 = **3.57**.

## Grading scale and assumptions

| Percentage | Letter | Points |
| --- | --- | --- |
| 90–100 | A | 4.0 |
| 80–89.99… | B | 3.0 |
| 70–79.99… | C | 2.0 |
| 60–69.99… | D | 1.0 |
| Below 60 | F | 0.0 |

Grades are not rounded before assigning letters. The calculator uses a whole-letter 4.0 scale with no plus/minus grades. GPA is credit-weighted rather than a simple average. Cumulative GPA assumes the previous GPA and credits include only GPA-bearing attempted credits. School-specific policies for repeated classes, withdrawals, pass/fail courses, or extra credit are not modeled.

## Project structure

```text
Grade-GPA-Calculator/
├── calculator.py           # Calculation functions and validation
├── main.py                 # Interactive command-line interface
├── tests/
│   └── test_calculator.py   # Automated unit tests
└── README.md
```

## Testing

From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The tests cover typical calculations, grade boundaries, decimal weights, failed courses, invalid input, zero credits, impossible grade targets, and cumulative GPA.

## Technical design

- Immutable dataclasses represent courses and grading categories.
- Pure calculation functions make the business logic independent of the interface.
- Central validation rejects invalid numbers, including NaN and infinity.
- Python's standard library provides the CLI, numerical helpers, and unit testing.

This is an AI-assisted portfolio project built as a learning tool. The grading scale can be adapted to different institutions.
