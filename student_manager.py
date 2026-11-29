import os
import sys
from dataclasses import dataclass, field
from tkinter import ttk, messagebox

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
FONT = "Century Gothic"
BG = "#06201F"
PANEL = "#0E3B3A"
SIDEBAR = "#041615"
ACCENT = "#1F8A82"
ACCENT_HOVER = "#2AB0A6"
TEXT = "#E3F6F4"
MUTED = "#8DB8B4"
GOLD = "#E8C468"


class StudentApp(tk.Tk):
    def __init__(self, students):
        super().__init__()
        self.students = students
        self.title("Student Manager")
        self.geometry("960x600")
        self.minsize(860, 520)
        self.configure(bg=BG)
        self.configureStyles()
        self.buildLayout()
        self.showAll()

    def configureStyles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=PANEL,
            fieldbackground=PANEL,
            foreground=TEXT,
            rowheight=30,
            borderwidth=0,
            font=(FONT, 10),
        )
        style.configure(
            "Treeview.Heading",
            background=ACCENT,
            foreground=TEXT,
            font=(FONT, 10, "bold"),
            borderwidth=0,
            relief="flat",
        )
        style.map("Treeview", background=[("selected", ACCENT)])
        style.map("Treeview.Heading", background=[("active", ACCENT_HOVER)])

    def makeButton(self, parent, text, command, width=22):
        return tk.Button(
            parent,
            text=text,
            command=command,
            width=width,
            font=(FONT, 11, "bold"),
            bg=ACCENT,
            fg=TEXT,
            activebackground=ACCENT_HOVER,
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            cursor="hand2",
            pady=9,
        )

    def buildLayout(self):
        sidebar = tk.Frame(self, bg=SIDEBAR, padx=18, pady=22)
        sidebar.pack(side="left", fill="y")
        tk.Label(sidebar, text="STUDENT", font=(FONT, 18, "bold"), bg=SIDEBAR, fg=GOLD).pack(anchor="w")
        tk.Label(sidebar, text="MANAGER", font=(FONT, 18, "bold"), bg=SIDEBAR, fg=TEXT).pack(anchor="w", pady=(0, 22))
        self.makeButton(sidebar, "View All Records", self.showAll).pack(pady=6)
        self.makeButton(sidebar, "Individual Record", self.showIndividual).pack(pady=6)
        self.makeButton(sidebar, "Highest Score", self.showHighest).pack(pady=6)
        self.makeButton(sidebar, "Lowest Score", self.showLowest).pack(pady=6)
        self.makeButton(sidebar, "Quit", self.destroy).pack(side="bottom", pady=6)

        self.content = tk.Frame(self, bg=BG, padx=26, pady=22)
        self.content.pack(side="left", fill="both", expand=True)

    def clearContent(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, text):
        tk.Label(self.content, text=text, font=(FONT, 20, "bold"), bg=BG, fg=TEXT).pack(anchor="w", pady=(0, 14))