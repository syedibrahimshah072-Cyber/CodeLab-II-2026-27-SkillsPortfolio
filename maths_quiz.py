import random  # needed for random numbers and operations
import tkinter as tk  # main gui library
from tkinter import messagebox  # popup dialogs at the end

BG = "#0a1930"  # dark navy background
PANEL = "#12295a"  # card and panel surface
ACCENT = "#1d4ba3"  # default button fill
ACCENT_HOVER = "#2a63d0"  # button hover fill
FG = "#e6edfa"  # main light text color
MUTED = "#8fa6d1"  # softer secondary text
GOOD = "#5fd38d"  # green for right answers and grades
BAD = "#ff7a7a"  # red for errors and wrong answers
FONT = "Palatino Linotype"  # base font family across views

TOTAL_QUESTIONS = 10  # questions per quiz


class MathsQuiz:  # holds quiz state and screens
    def __init__(self, root):  # build main window and state
        self.root = root  # store root window reference
        self.root.title("Maths Quiz")  # window title bar text
        self.root.geometry("520x460")  # fixed window dimensions
        self.root.configure(bg=BG)  # apply dark background
        self.root.resizable(False, False)  # lock window size

        self.main = tk.Frame(self.root, bg=BG)  # outer container frame
        self.main.pack(fill="both", expand=True, padx=24, pady=24)  # pad inside window

        self.level = 1  # current difficulty tier
        self.score = 0  # running point total
        self.question_number = 0  # tracks current question index
        self.attempt = 1  # first or second try per question
        self.num1 = 0  # left operand
        self.num2 = 0  # right operand
        self.operation = "+"  # current math operator
        self.answer = 0  # expected result

        self.displayMenu()  # show start menu first

    def clearFrame(self):  # remove old screen widgets
        for widget in self.main.winfo_children():  # loop through active children
            widget.destroy()  # delete each widget cleanly

    def makeButton(self, parent, text, command, width=22):  # styled reusable button helper
        button = tk.Button(
            parent,
            text=text,
            command=command,
            width=width,
            font=(FONT, 13, "bold"),
            bg=ACCENT,
            fg=FG,
            activebackground=ACCENT_HOVER,
            activeforeground=FG,
            relief="flat",
            bd=0,
            pady=8,
            cursor="hand2",
        )
        button.bind("<Enter>", lambda e: button.config(bg=ACCENT_HOVER))  # highlight on hover
        button.bind("<Leave>", lambda e: button.config(bg=ACCENT))  # restore color on leave
        return button

    # ---------------- MENU ----------------
    def displayMenu(self):  # render difficulty selection screen
        self.clearFrame()  # wipe previous view

        tk.Label(
            self.main, text="MATHS QUIZ", font=(FONT, 30, "bold"), bg=BG, fg=FG
        ).pack(pady=(10, 4))
        tk.Label(
            self.main, text="Choose a difficulty", font=(FONT, 14, "italic"),
            bg=BG, fg=MUTED,
        ).pack(pady=(0, 24))

        menu = tk.Frame(self.main, bg=PANEL, padx=30, pady=26)  # menu button box
        menu.pack()

        options = [
            ("Easy  (1 digit)", 1),
            ("Moderate  (2 digits)", 2),
            ("Advanced  (4 digits)", 3),
        ]
        for text, level in options:  # create one button per level
            self.makeButton(menu, text, lambda l=level: self.startQuiz(l)).pack(pady=8)

    # ---------------- QUIZ LOGIC ----------------
    def startQuiz(self, level):  # reset state and begin quiz
        self.level = level  # remember chosen difficulty
        self.score = 0  # reset score
        self.question_number = 0  # reset question counter
        self.nextQuestion()  # show first question

    def randomInt(self):  # random number based on difficulty
        if self.level == 1:
            return random.randint(0, 9)  # single digit