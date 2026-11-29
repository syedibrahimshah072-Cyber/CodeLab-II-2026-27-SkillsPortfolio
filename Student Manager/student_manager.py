import os
import sys
import tkinter as tk
from dataclasses import dataclass, field
from tkinter import ttk, messagebox

TOTAL_MARKS = 160


@dataclass
class Student:
    code: str
    name: str
    marks: list = field(default_factory=list)
    exam: int = 0

    @property
    def coursework(self):
        return sum(self.marks)

    @property
    def total(self):
        return self.coursework + self.exam

    @property
    def percentage(self):
        return self.total / TOTAL_MARKS * 100

    @property
    def grade(self):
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
    if not students:
        return 0.0
    return sum(s.percentage for s in students) / len(students)


def findStudent(students, query):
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
    return max(students, key=lambda s: s.total) if students else None


def lowestStudent(students):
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

    def showAll(self):
        self.clearContent()
        self.heading("All Student Records")

        columns = ("name", "id", "coursework", "exam", "percentage", "grade")
        headings = ("Name", "ID", "Coursework /60", "Exam /100", "Overall %", "Grade")
        widths = (200, 90, 120, 100, 100, 70)
        holder = tk.Frame(self.content, bg=BG)
        holder.pack(fill="both", expand=True)
        tree = ttk.Treeview(holder, columns=columns, show="headings", selectmode="browse")
        for column, title, width in zip(columns, headings, widths):
            tree.heading(column, text=title)
            tree.column(column, width=width, anchor="w" if column == "name" else "center")
        scrollbar = ttk.Scrollbar(holder, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for s in self.students:
            tree.insert(
                "",
                "end",
                values=(s.name, s.code, s.coursework, s.exam, f"{s.percentage:.1f}%", s.grade),
            )

        summary = tk.Frame(self.content, bg=PANEL, padx=16, pady=12)
        summary.pack(fill="x", pady=(14, 0))
        tk.Label(summary, text=f"Class size: {len(self.students)}", font=(FONT, 12, "bold"), bg=PANEL, fg=TEXT).pack(side="left")
        tk.Label(
            summary,
            text=f"Average: {averagePercentage(self.students):.1f}%",
            font=(FONT, 12, "bold"),
            bg=PANEL,
            fg=GOLD,
        ).pack(side="right")

    def showIndividual(self):
        self.clearContent()
        self.heading("Individual Student Record")

        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x", pady=(0, 16))
        tk.Label(row, text="Name or ID:", font=(FONT, 12), bg=BG, fg=MUTED).pack(side="left")
        entry = tk.Entry(row, font=(FONT, 13), width=24, bg=PANEL, fg=TEXT, insertbackground=TEXT, relief="flat")
        entry.pack(side="left", padx=10, ipady=5)
        entry.focus_set()
        result = tk.Frame(self.content, bg=BG)
        result.pack(fill="both", expand=True)

        def search():
            for widget in result.winfo_children():
                widget.destroy()
            student = findStudent(self.students, entry.get())
            if student is None:
                messagebox.showinfo("Not found", "No student matches that name or ID.")
                return
            self.renderRecord(result, student)

        entry.bind("<Return>", lambda event: search())
        self.makeButton(row, "Search", search, width=12).pack(side="left")

    def showHighest(self):
        self.clearContent()
        self.heading("Highest Total Score")
        self.renderRecord(self.content, highestStudent(self.students))

    def showLowest(self):
        self.clearContent()
        self.heading("Lowest Total Score")
        self.renderRecord(self.content, lowestStudent(self.students))

    def renderRecord(self, parent, student):
        if student is None:
            tk.Label(parent, text="No student data available.", font=(FONT, 13), bg=BG, fg=MUTED).pack(anchor="w")
            return
        card = tk.Frame(parent, bg=PANEL, padx=28, pady=24)
        card.pack(fill="x")
        tk.Label(card, text=student.name, font=(FONT, 22, "bold"), bg=PANEL, fg=GOLD).grid(row=0, column=0, columnspan=2, sticky="w")
        tk.Label(card, text=f"ID {student.code}", font=(FONT, 12), bg=PANEL, fg=MUTED).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 14))
        m1, m2, m3 = student.marks
        rows = [
            ("Coursework marks", f"{m1}, {m2}, {m3}  (each out of 20)"),
            ("Coursework total", f"{student.coursework} / 60"),
            ("Exam mark", f"{student.exam} / 100"),
            ("Total score", f"{student.total} / {TOTAL_MARKS}"),
            ("Overall percentage", f"{student.percentage:.1f}%"),
            ("Grade", student.grade),
        ]
        for index, (label, value) in enumerate(rows, start=2):
            tk.Label(card, text=label, font=(FONT, 12), bg=PANEL, fg=MUTED, width=20, anchor="w").grid(row=index, column=0, sticky="w", pady=4)
            tk.Label(card, text=value, font=(FONT, 12, "bold"), bg=PANEL, fg=TEXT, anchor="w").grid(row=index, column=1, sticky="w", pady=4)


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")


def main():
    try:
        students = loadStudents(DATA_FILE)
    except FileNotFoundError:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("File not found", "studentMarks.txt could not be found next to this script.")
        sys.exit(1)

    app = StudentApp(students)
    app.mainloop()


if __name__ == "__main__":
    main() 