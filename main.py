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
