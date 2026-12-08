"""
Student Grade Manager - Week 1, Day 2
A terminal program that stores student marks, works out grades,
and prints a neatly aligned results table.
"""

# Storage choice: a DICTIONARY keyed by roll number.
#   students = {"101": {"name": "Priya", "mark": 92}, ...}
# - A name is NOT unique (a class can have two students called Priya),
#   so the name cannot be the identity of a student.
# - The roll number IS unique, so it is the key. A dictionary makes the
#   duplicate check instant ("101" in students) and can never hold the
#   same roll number twice.
# - Python dictionaries keep insertion order, so the table prints students
#   in the order they were added.
students = {}

MIN_MARK = 0
MAX_MARK = 100


def get_grade(mark):
    """Convert a mark (0-100) to a grade A-E. Boundaries are inclusive."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def ask_roll_number():
    """Ask for a roll number until a valid one is entered. Returns None to cancel."""
    while True:
        raw = input("Roll number (or press Enter to cancel): ").strip()
        if raw == "":
            return None
        roll = raw.upper()                      # "cs01" and "CS01" are the same roll number
        if not roll.replace("-", "").isalnum():
            print(f"  '{raw}' is not a valid roll number. Use only letters, digits "
                  "or '-', e.g. 101 or CS-01.")
            continue
        if len(roll) > 10:
            print("  Roll number is too long. Please use 10 characters or fewer.")
            continue
        return roll


def ask_name():
    """Ask for a name until a non-empty one is entered."""
    while True:
        name = input("Student name: ").strip()
        if name:
            return " ".join(name.split()).title()   # tidy spaces, "priya" -> "Priya"
        print("  Name cannot be empty. Please type the student's name.")


def ask_mark():
    """Ask for a mark until a valid number between 0 and 100 is entered."""
    while True:
        raw = input(f"Mark ({MIN_MARK}-{MAX_MARK}): ").strip()
        if raw == "":
            print("  Mark cannot be empty. Please enter a number.")
            continue
        try:
            mark = float(raw)
        except ValueError:
            print(f"  '{raw}' is not a number. Please enter digits only, e.g. 78.")
            continue
        if mark != mark or mark in (float("inf"), float("-inf")):   # nan / inf
            print("  Please enter a real number.")
            continue
        if mark < MIN_MARK or mark > MAX_MARK:
            print(f"  {raw} is out of range. Marks must be between {MIN_MARK} and {MAX_MARK}.")
            continue
        # Show whole numbers as 92, not 92.0
        return int(mark) if mark.is_integer() else round(mark, 1)


def handle_existing_roll(roll):
    """
    The roll number is already taken. Let the user decide what to do.
    Returns "done" if the situation was handled, or "retry" to ask for
    a different roll number.
    """
    existing = students[roll]
    print(f"\n  Roll number {roll} already belongs to {existing['name']} "
          f"(mark {existing['mark']}, grade {get_grade(existing['mark'])}).")
    while True:
        print("  What would you like to do?")
        print("    1. Update this student's mark")
        print("    2. Enter a different roll number")
        print("    3. Cancel")
        choice = input("  Choose 1, 2 or 3: ").strip()
        if choice == "1":
            old_mark = existing["mark"]
            new_mark = ask_mark()
            existing["mark"] = new_mark
            print(f"Updated {existing['name']} (Roll {roll}): "
                  f"{old_mark} -> {new_mark}, Grade {get_grade(new_mark)}")
            return "done"
        elif choice == "2":
            return "retry"
        elif choice == "3" or choice == "":
            print("Cancelled. Nothing was changed.")
            return "done"
        else:
            print(f"  '{choice}' is not a valid option.")


def add_student():
    """Ask for roll number, name and mark, validate all three, and store them."""
    print("\n--- Add a student ---")

    # Step 1: a roll number that is not taken yet
    while True:
        roll = ask_roll_number()
        if roll is None:
            print("Cancelled. No student added.")
            return
        if roll not in students:
            break
        if handle_existing_roll(roll) == "done":
            return
        # "retry" -> loop round and ask for another roll number

    # Step 2: name. Same name with a different roll number is allowed
    # (they are different students), but we point it out to the user.
    name = ask_name()
    same_name = [r for r, s in students.items() if s["name"].lower() == name.lower()]
    if same_name:
        print(f"  Note: {name} is also the name of Roll {', '.join(same_name)}. "
              "Different roll numbers, so both are kept.")

    # Step 3: mark
    mark = ask_mark()

    students[roll] = {"name": name, "mark": mark}
    print(f"Added {name} (Roll {roll}): {mark} -> Grade {get_grade(mark)}")


def show_results():
    """Print an aligned table of all students plus average, highest and lowest."""
    if not students:
        print("\nNo students added yet. Choose 1 to add a student first.")
        return

    roll_width = max(len("Roll No"), max(len(r) for r in students)) + 3
    name_width = max(len("Name"), max(len(s["name"]) for s in students.values())) + 3
    line = "-" * (roll_width + name_width + 13)

    print()
    print(f"{'Roll No':<{roll_width}}{'Name':<{name_width}}{'Mark':>5}{'Grade':>8}")
    print(line)
    for roll, s in students.items():
        print(f"{roll:<{roll_width}}{s['name']:<{name_width}}"
              f"{s['mark']:>5}{get_grade(s['mark']):>8}")
    print(line)

    marks = [s["mark"] for s in students.values()]
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")
    print(f"Total students: {len(students)}")


def main():
    """Menu loop: keeps running until the user chooses to quit."""
    print("=" * 34)
    print("      STUDENT GRADE MANAGER")
    print("=" * 34)

    while True:
        print("\nMenu:")
        print("  1. Add student")
        print("  2. Show results")
        print("  3. Quit")
        choice = input("Choose 1, 2 or 3: ").strip().lower()

        if choice in ("1", "add", "a"):
            add_student()
        elif choice in ("2", "show", "s"):
            show_results()
        elif choice in ("3", "quit", "q", "exit"):
            print("Goodbye!")
            break
        elif choice == "":
            print("Please type a choice (1, 2 or 3).")
        else:
            print(f"'{choice}' is not a valid option. Please choose 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+D should exit politely, not show a crash trace
        print("\nGoodbye!")
