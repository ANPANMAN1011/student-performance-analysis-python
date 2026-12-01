"""
Student Performance Analysis System
Course: Computational Thinking and Programming (2026CSAE100)
"""

import csv
import os

FILE_NAME = "students.csv"
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Programming"]
students = {}


def get_valid_marks(subject):
    """Prompt the user until a valid numeric mark between 0 and 100 is entered."""
    while True:
        raw_input = input(f"  Enter marks in {subject} (0-100): ").strip()
        try:
            mark = float(raw_input)
        except ValueError:
            print("  Invalid input. Please enter a numeric value.")
            continue

        if 0 <= mark <= 100:
            return mark
        else:
            print("  Marks must be between 0 and 100.")


def add_student():
    """Add a new student record with validated roll number, name, and marks."""
    roll = input("Enter Roll Number: ").strip().upper()
    if not roll:
        print("Roll number cannot be empty.")
        return
    if roll in students:
        print("This roll number already exists.")
        return

    name = input("Enter Student Name: ").strip().title()
    if not name:
        print("Student name cannot be empty.")
        return

    marks = []
    for subject in SUBJECTS:
        marks.append(get_valid_marks(subject))

    students[roll] = [name, marks]
    print(f"Student '{name}' ({roll}) added successfully.")


def update_marks():
    """Update marks for an existing student."""
    roll = input("Enter Roll Number to update: ").strip().upper()
    if roll not in students:
        print("Roll number not found.")
        return

    name = students[roll][0]
    print(f"Updating marks for {name} ({roll}):")
    new_marks = []
    for subject in SUBJECTS:
        new_marks.append(get_valid_marks(subject))

    students[roll][1] = new_marks
    print("Marks updated successfully.")


def save_data():
    """Save all student records to students.csv."""
    with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["roll_no", "name"] + SUBJECTS)
        for roll, data in students.items():
            writer.writerow([roll, data[0]] + data[1])
    print(f"Data saved successfully to '{FILE_NAME}'.")


def load_data():
    """Load existing student records from students.csv if available."""
    if not os.path.exists(FILE_NAME):
        print("No existing CSV file found. Starting with an empty database.")
        return

    students.clear()
    with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            if len(row) == 2 + len(SUBJECTS):
                roll = row[0].strip().upper()
                name = row[1].strip()
                marks = [float(m) for m in row[2:]]
                students[roll] = [name, marks]
    print(f"Loaded {len(students)} student records from '{FILE_NAME}'.")


def calculate_student_average(roll):
    """Return the average marks of a single student."""
    marks = students[roll][1]
    return sum(marks) / len(marks)


def calculate_subject_average(subject_index):
    """Return the class average for a specific subject index."""
    total = 0.0
    for roll in students:
        total += students[roll][1][subject_index]
    return total / len(students)


def assign_grade(avg):
    """Return letter grade based on average marks."""
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


def view_all_students():
    """Display all students along with their average marks and grade."""
    print(f"\n{'Roll No':<14} {'Name':<22} {'Average':<10} {'Grade'}")
    print("-" * 54)
    for roll, data in students.items():
        name = data[0]
        avg = calculate_student_average(roll)
        grade = assign_grade(avg)
        print(f"{roll:<14} {name:<22} {avg:<10.2f} {grade}")


def view_subject_averages():
    """Display class average for each subject."""
    print("\nSubject-Wise Class Averages:")
    print("-" * 32)
    for i, subject in enumerate(SUBJECTS):
        avg = calculate_subject_average(i)
        print(f"{subject:<16}: {avg:.2f}")


def show_top_and_lowest():
    """Identify and display the highest and lowest scoring students."""
    best_roll = None
    lowest_roll = None

    for roll in students:
        avg = calculate_student_average(roll)
        if best_roll is None or avg > calculate_student_average(best_roll):
            best_roll = roll
        if lowest_roll is None or avg < calculate_student_average(lowest_roll):
            lowest_roll = roll

    print(f"\nHighest Performer : {students[best_roll][0]} ({best_roll}) - {calculate_student_average(best_roll):.2f}")
    print(f"Lowest Performer  : {students[lowest_roll][0]} ({lowest_roll}) - {calculate_student_average(lowest_roll):.2f}")


def show_weak_subjects():
    """Display subjects where the class average is below 60."""
    print("\nWeak Subjects (Class Average < 60):")
    found = False
    for i, subject in enumerate(SUBJECTS):
        avg = calculate_subject_average(i)
        if avg < 60:
            print(f"  - {subject}: {avg:.2f}")
            found = True
    if not found:
        print("  None. All subjects have a class average of 60 or above.")


def show_student_summary():
    """Display detailed subject-wise report for a single student."""
    roll = input("Enter Roll Number: ").strip().upper()
    if roll not in students:
        print("Roll number not found.")
        return

    name, marks = students[roll]
    print(f"\n--- Performance Summary: {name} ({roll}) ---")
    for i, subject in enumerate(SUBJECTS):
        status = "Pass" if marks[i] >= 40 else "Fail"
        print(f"  {subject:<15}: {marks[i]:<6.1f} [{status}]")

    avg = calculate_student_average(roll)
    print("-" * 40)
    print(f"  Overall Average : {avg:.2f}")
    print(f"  Final Grade     : {assign_grade(avg)}")


def show_class_summary():
    """Display overall class statistics, top/bottom performers, and weak subjects."""
    total_avg = 0.0
    passed_count = 0

    for roll in students:
        avg = calculate_student_average(roll)
        total_avg += avg
        if avg >= 40:
            passed_count += 1

    print("\n========== CLASS PERFORMANCE SUMMARY ==========")
    print(f"Total Students   : {len(students)}")
    print(f"Class Average    : {total_avg / len(students):.2f}")
    print(f"Passed Students  : {passed_count} / {len(students)}")
    show_top_and_lowest()
    show_weak_subjects()


def main():
    """Run the main menu-driven interface."""
    load_data()
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYSIS SYSTEM =====")
        print("1. Add new student")
        print("2. Update student marks")
        print("3. View all students & grades")
        print("4. View subject-wise averages")
        print("5. View top & lowest performers")
        print("6. View weak subjects")
        print("7. Individual student summary")
        print("8. Overall class summary")
        print("9. Save data to CSV")
        print("0. Exit")

        choice = input("Enter your choice (0-9): ").strip()

        if choice == "0":
            print("Exiting system. Thank you!")
            break
        elif choice == "1":
            add_student()
        elif choice not in ["2", "3", "4", "5", "6", "7", "8", "9"]:
            print("Invalid choice. Please enter a number between 0 and 9.")
        elif len(students) == 0:
            print("No student records found. Please add a student first (Option 1).")
        elif choice == "2":
            update_marks()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            view_subject_averages()
        elif choice == "5":
            show_top_and_lowest()
        elif choice == "6":
            show_weak_subjects()
        elif choice == "7":
            show_student_summary()
        elif choice == "8":
            show_class_summary()
        elif choice == "9":
            save_data()


if __name__ == "__main__":
    main()
