"""Interactive command-line interface for the grade calculator."""

from calculator import (
    Category, Course, cumulative_gpa, letter_grade, number,
    required_grade, semester_gpa, weighted_grade,
)


def prompt_number(prompt, minimum, maximum):
    while True:
        try:
            return number(input(prompt), "Value", minimum, maximum)
        except ValueError as error:
            print(error)


def prompt_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Please enter a name.")


def prompt_count(prompt):
    while True:
        count = prompt_number(prompt, 1, 100)
        if count.is_integer():
            return int(count)
        print("Please enter a whole number.")


def grade_flow():
    count = prompt_count("How many grading categories? ")
    categories = []
    for index in range(count):
        print(f"\nCategory {index + 1}")
        name = prompt_name("Name: ")
        score = prompt_number("Average (0-100): ", 0, 100)
        weight = prompt_number("Weight (%): ", 0, 100)
        categories.append(Category(name, score, weight))
    result = weighted_grade(categories)
    print(f"Final grade: {result:.2f}% ({letter_grade(result)})")


def gpa_flow():
    count = prompt_count("How many courses? ")
    courses = []
    for index in range(count):
        print(f"\nCourse {index + 1}")
        name = prompt_name("Name: ")
        grade = prompt_number("Final grade (0-100): ", 0, 100)
        while True:
            credits = prompt_number("Attempted credits: ", 0, 100)
            if credits > 0:
                break
            print("Credits must be greater than zero.")
        courses.append(Course(name, grade, credits))

    print("\nCourse summary")
    for course in courses:
        print(f"{course.name}: {letter_grade(course.grade)} | {course.credits:g} credits")
    print(f"Semester GPA: {semester_gpa(courses):.2f}/4.00")
    if input("Calculate cumulative GPA too? (y/n): ").strip().lower() == "y":
        prior_gpa = prompt_number("Previous cumulative GPA: ", 0, 4)
        prior_credits = prompt_number("Previous GPA credits: ", 0, 10000)
        print(f"Cumulative GPA: {cumulative_gpa(prior_gpa, prior_credits, courses):.2f}/4.00")


def target_flow():
    current = prompt_number("Current graded-work average: ", 0, 100)
    weight = prompt_number("Completed grading weight (%): ", 0, 100)
    target = prompt_number("Target final grade (%): ", 0, 100)
    needed = required_grade(current, weight, target)
    if needed > 100:
        print(f"You would need {needed:.2f}%, which exceeds the maximum score.")
    else:
        print(f"Average needed on remaining work: {needed:.2f}%")


def main():
    options = {"1": grade_flow, "2": gpa_flow, "3": target_flow}
    while True:
        print("\nGrade & GPA Calculator")
        print("1. Weighted course grade")
        print("2. Semester / cumulative GPA")
        print("3. Target grade planner")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "4":
            print("Goodbye!")
            return
        if choice not in options:
            print("Choose 1, 2, 3 or 4.")
            continue
        try:
            options[choice]()
        except ValueError as error:
            print(f"Cannot calculate: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
