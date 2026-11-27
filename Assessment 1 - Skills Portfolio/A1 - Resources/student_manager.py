# Day 1: Student data model, file loading, and score query helpers

import os
import sys
from dataclasses import dataclass, field

TOTAL_MARKS = 160


@dataclass
class Student:
    # Holds a student's ID, name, coursework scores, and exam mark
    code: str
    name: str
    marks: list = field(default_factory=list)
    exam: int = 0

    @property
    def coursework(self):
        # Sum of the three coursework assessments (out of 60)
        return sum(self.marks)

    @property
    def total(self):
        # Combined coursework and exam total (out of 160)
        return self.coursework + self.exam

    @property
    def percentage(self):
        # Overall percentage across all 160 marks
        return self.total / TOTAL_MARKS * 100

    @property
    def grade(self):
        # Letter grade threshold based on overall percentage
        pct = self.percentage
        if pct >= 70:
            return "A"
        if pct >= 60:
            return "B"
        if pct >= 50:
            return "C"
        if pct >= 40:
            return "D"
        return "F"


def loadStudents(path):
    # Read student records from disk and skip malformed lines
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    with open(path, encoding="utf-8") as handle:
        lines = [line.strip() for line in handle if line.strip()]
    students = []
    for line in lines[1:]:
        parts = [part.strip() for part in line.split(",")]
        if len(parts) != 6:
            continue
        try:
            marks = [int(parts[2]), int(parts[3]), int(parts[4])]
            exam = int(parts[5])
        except ValueError:
            continue
        students.append(Student(parts[0], parts[1], marks, exam))
    return students


def averagePercentage(students):
    # Return the mean percentage across all students
    if not students:
        return 0.0
    return sum(s.percentage for s in students) / len(students)


def findStudent(students, query):
    # Match an exact ID or name first, then fall back to a partial name match
    query = query.strip().lower()
    if not query:
        return None
    for student in students:
        if student.code.lower() == query or student.name.lower() == query:
            return student
    for student in students:
        if query in student.name.lower():
            return student
    return None


def highestStudent(students):
    # Return the student with the highest total score
    return max(students, key=lambda s: s.total) if students else None


def lowestStudent(students):
    # Return the student with the lowest total score
    return min(students, key=lambda s: s.total) if students else None


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")


if __name__ == "__main__":
    # Verify data loading from the terminal on day 1
    try:
        loaded = loadStudents(DATA_FILE)
        print(f"Loaded {len(loaded)} students | Class average: {averagePercentage(loaded):.1f}%")
    except FileNotFoundError:
        print("studentMarks.txt not found next to script.")
        sys.exit(1)