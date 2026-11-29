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

    def startQuiz(self, level):  # reset state and begin quiz
        self.level = level  # remember chosen difficulty
        self.score = 0  # reset score
        self.question_number = 0  # reset question counter
        self.nextQuestion()  # show first question

    def randomInt(self):  # random number based on difficulty
        if self.level == 1:
            return random.randint(0, 9)  # single digit
        elif self.level == 2:
            return random.randint(10, 99)  # two digits
        return random.randint(1000, 9999)  # four digits

    def nextQuestion(self):  # prepare and show next question
        if self.question_number >= TOTAL_QUESTIONS:  # quiz finished
            self.displayResults()
            return
        self.question_number += 1  # advance counter
        self.attempt = 1  # reset attempts
        self.num1 = self.randomInt()  # left operand
        self.num2 = self.randomInt()  # right operand
        self.operation = random.choice(["+", "-"])  # pick operator
        if self.operation == "+":  # compute expected answer
            self.answer = self.num1 + self.num2
        else:
            self.answer = self.num1 - self.num2
        self.displayProblem()  # draw question screen

    def displayProblem(self):  # render the question screen
        self.clearFrame()

        top = tk.Frame(self.main, bg=BG)  # progress header
        top.pack(fill="x")
        tk.Label(
            top, text=f"Question {self.question_number}/{TOTAL_QUESTIONS}",
            font=(FONT, 13), bg=BG, fg=MUTED,
        ).pack(side="left")
        tk.Label(
            top, text=f"Score: {self.score}", font=(FONT, 13, "bold"),
            bg=BG, fg=GOOD,
        ).pack(side="right")

        card = tk.Frame(self.main, bg=PANEL, padx=30, pady=30)  # question card
        card.pack(pady=30, fill="x")

        tk.Label(
            card, text=f"{self.num1} {self.operation} {self.num2} =",
            font=(FONT, 32, "bold"), bg=PANEL, fg=FG,
        ).pack(pady=(0, 16))

        self.entry = tk.Entry(
            card, font=(FONT, 20), justify="center", width=12,
            bg=BG, fg=FG, insertbackground=FG, relief="flat",
        )
        self.entry.pack(ipady=6)
        self.entry.focus_set()  # ready to type
        self.entry.bind("<Return>", lambda e: self.checkAnswer())  # Enter submits

        self.feedback = tk.Label(
            card, text="", font=(FONT, 13, "italic"), bg=PANEL, fg=BAD,
        )
        self.feedback.pack(pady=(12, 0))

        self.submit_btn = self.makeButton(self.main, "Submit", self.checkAnswer, width=16)
        self.submit_btn.pack()

    def checkAnswer(self):  # validate the user's answer
        if str(self.entry.cget("state")) == "disabled":  # ignore Enter while locked
            return
        text = self.entry.get().strip()
        try:
            guess = int(text)  # must be a whole number
        except ValueError:
            self.feedback.config(text="Please enter a whole number.", fg=BAD)
            return

        if guess == self.answer:  # correct
            points = 10 if self.attempt == 1 else 5  # fewer points on 2nd try
            self.score += points
            self.feedback.config(text=f"Correct! +{points} points", fg=GOOD)
            self.lockAndContinue()
        elif self.attempt == 1:  # first wrong guess: try again
            self.attempt = 2
            self.feedback.config(text="Wrong - try once more.", fg=BAD)
            self.entry.delete(0, tk.END)
            self.entry.focus_set()
        else:  # second wrong guess: reveal answer
            self.feedback.config(text=f"Wrong. The answer was {self.answer}.", fg=BAD)
            self.lockAndContinue()

    def lockAndContinue(self):  # disable input briefly, then move on
        self.entry.config(state="disabled")
        self.submit_btn.config(state="disabled")
        self.root.after(1200, self.nextQuestion)

    def getGrade(self):  # convert score to a letter grade
        if self.score > 90:
            return "A+"
        elif self.score > 80:
            return "A"
        elif self.score > 70:
            return "B"
        elif self.score > 60:
            return "C"
        elif self.score > 50:
            return "D"
        return "F"

    def displayResults(self):  # final screen
        self.clearFrame()
        grade = self.getGrade()

        tk.Label(
            self.main, text="QUIZ COMPLETE", font=(FONT, 28, "bold"), bg=BG, fg=FG
        ).pack(pady=(20, 10))

        card = tk.Frame(self.main, bg=PANEL, padx=40, pady=30)
        card.pack(pady=20)
        tk.Label(
            card, text=f"Score: {self.score} / {TOTAL_QUESTIONS * 10}",
            font=(FONT, 20), bg=PANEL, fg=FG,
        ).pack()
        tk.Label(
            card, text=f"Grade: {grade}", font=(FONT, 36, "bold"),
            bg=PANEL, fg=GOOD if grade != "F" else BAD,
        ).pack(pady=(10, 0))

        self.root.update_idletasks()  # make sure results show before the popup
        if messagebox.askyesno("Play again?", "Would you like to play again?"):
            self.displayMenu()  # back to difficulty select
        else:
            self.makeButton(self.main, "Play Again", self.displayMenu).pack(pady=6)
            self.makeButton(self.main, "Quit", self.root.destroy).pack(pady=6)


if __name__ == "__main__":  # run only when executed directly
    root = tk.Tk()  # create main window
    app = MathsQuiz(root)  # build the quiz
    root.mainloop()  # start the event loop