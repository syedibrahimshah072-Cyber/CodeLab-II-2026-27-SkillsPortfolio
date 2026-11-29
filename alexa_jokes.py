import random
import tkinter as tk
from dataclasses import dataclass
from pathlib import Path
from tkinter import font as tkfont
from tkinter import messagebox
from typing import Callable, Optional

JOKES_FILE = Path(__file__).resolve().parent / "randomJokes.txt"
PREFERRED_FONTS = ("Segoe UI", "SF Pro Text", "Helvetica Neue", "Helvetica", "Arial")
TYPING_DELAY_MS = 22   # speed of the punchline "typewriter" reveal


# Look and feel
class Theme:
    """Every colour used by the app, in one place."""

    BACKGROUND = "#1a0a10"
    PANEL = "#2b121c"
    BORDER = "#4a2030"
    ACCENT = "#8c2a45"
    ACCENT_HOVER = "#a8365a"
    GOLD = "#e8c07a"
    GOLD_HOVER = "#f3d296"
    TEXT = "#f6e9ec"
    MUTED = "#b98f9b"
    DARK_TEXT = "#2a0f18"


# Data
@dataclass(frozen=True)
class Joke:
    setup: str
    punchline: str


def load_jokes(path: Path) -> list[Joke]:
    """Read jokes from a text file, quietly skipping any line that isn't one."""
    jokes: list[Joke] = []
    with path.open("r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            question_mark = line.find("?")
            if question_mark == -1:
                continue
            setup = line[: question_mark + 1].strip()
            punchline = line[question_mark + 1:].strip()
            if setup and punchline:
                jokes.append(Joke(setup, punchline))
    return jokes


class JokeDeck:
    """Deals jokes in random order without repeating until every one has been seen."""

    def __init__(self, jokes: list[Joke]) -> None:
        self._jokes = list(jokes)
        self._queue: list[Joke] = []
        self._last: Optional[Joke] = None
        self.position = 0

    @property
    def total(self) -> int:
        return len(self._jokes)

    def draw(self) -> Joke:
        if not self._queue:
            self._queue = random.sample(self._jokes, k=len(self._jokes))
            # Don't let a fresh shuffle start with the joke we just told
            if len(self._queue) > 1 and self._queue[-1] == self._last:
                self._queue[0], self._queue[-1] = self._queue[-1], self._queue[0]
            self.position = 0
        joke = self._queue.pop()
        self._last = joke
        self.position += 1
        return joke


# Widgets
class HoverButton(tk.Button):
    """A flat button that lightens on hover and dims when disabled."""

    STYLES = {
        "primary": (Theme.GOLD, Theme.GOLD_HOVER, Theme.DARK_TEXT),
        "secondary": (Theme.ACCENT, Theme.ACCENT_HOVER, Theme.TEXT),
        "ghost": (Theme.PANEL, Theme.BORDER, Theme.MUTED),
    }

    def __init__(self, parent: tk.Misc, text: str, command: Callable[[], None],
                 style: str, font: tkfont.Font, width: int = 20) -> None:
        self._normal, self._hover, foreground = self.STYLES[style]
        super().__init__(
            parent, text=text, command=command, width=width, font=font,
            bg=self._normal, fg=foreground, activebackground=self._hover,
            activeforeground=foreground, disabledforeground=Theme.MUTED,
            relief="flat", bd=0, pady=11, cursor="hand2",
        )
        self.bind("<Enter>", lambda _e: self._paint(self._hover))
        self.bind("<Leave>", lambda _e: self._paint(self._normal))

    def _paint(self, colour: str) -> None:
        if str(self["state"]) == "normal":
            self.config(bg=colour)

    def set_enabled(self, enabled: bool) -> None:
        self.config(state="normal" if enabled else "disabled", bg=self._normal,
                    cursor="hand2" if enabled else "arrow")

JOKE_FILE_NAMES = {"randomjokes.txt", "alexajokes.txt", "jokes.txt"}


def find_jokes_file() -> Path:
    """Look for the jokes file in this folder and its subfolders (then the parent folder)."""
    base = Path(__file__).resolve().parent
    for folder in (base, base.parent):
        files = sorted(folder.rglob("*.txt"))
        for file in files:   # exact known names first (ignoring case, spaces and underscores)
            if file.name.lower().replace(" ", "").replace("_", "") in JOKE_FILE_NAMES:
                return file
        for file in files:   # otherwise any text file with "joke" in its name
            if "joke" in file.name.lower():
                return file
    return base / "randomJokes.txt"


JOKES_FILE = find_jokes_file()


@dataclass(frozen=True)
class Joke:
    setup: str
    punchline: str


def load_jokes(path: Path) -> list[Joke]:
    """Read jokes from a text file, quietly skipping any line that isn't one."""
    jokes: list[Joke] = []
    with path.open("r", encoding="utf-8-sig") as file:
        for raw_line in file:
            line = raw_line.strip()
            question_mark = line.find("?")
            if question_mark == -1:
                continue
            setup = line[: question_mark + 1].strip()
            punchline = line[question_mark + 1:].strip()
            if setup and punchline:
                jokes.append(Joke(setup, punchline))
    return jokes


class JokeDeck:
    """Deals jokes in random order without repeating until every one has been seen."""

    def __init__(self, jokes: list[Joke]) -> None:
        self._jokes = list(jokes)
        self._queue: list[Joke] = []
        self._last: Optional[Joke] = None
        self.position = 0

    @property
    def total(self) -> int:
        return len(self._jokes)

    def draw(self) -> Joke:
        if not self._queue:
            self._queue = random.sample(self._jokes, k=len(self._jokes))
            # Don't let a fresh shuffle start with the joke we just told
            if len(self._queue) > 1 and self._queue[-1] == self._last:
                self._queue[0], self._queue[-1] = self._queue[-1], self._queue[0]
            self.position = 0
        joke = self._queue.pop()
        self._last = joke
        self.position += 1
        return joke
    # Widgets
class HoverButton(tk.Button):
    """A flat button that lightens on hover and dims when disabled."""

    STYLES = {
        "primary": (Theme.GOLD, Theme.GOLD_HOVER, Theme.DARK_TEXT),
        "secondary": (Theme.ACCENT, Theme.ACCENT_HOVER, Theme.TEXT),
        "ghost": (Theme.PANEL, Theme.BORDER, Theme.MUTED),
    }

    def __init__(self, parent: tk.Misc, text: str, command: Callable[[], None],
                 style: str, font: tkfont.Font, width: int = 20) -> None:
        self._normal, self._hover, foreground = self.STYLES[style]
        super().__init__(
            parent, text=text, command=command, width=width, font=font,
            bg=self._normal, fg=foreground, activebackground=self._hover,
            activeforeground=foreground, disabledforeground=Theme.MUTED,
            relief="flat", bd=0, pady=11, cursor="hand2",
        )
        self.bind("<Enter>", lambda _e: self._paint(self._hover))
        self.bind("<Leave>", lambda _e: self._paint(self._normal))

    def _paint(self, colour: str) -> None:
        if str(self["state"]) == "normal":
            self.config(bg=colour)

    def set_enabled(self, enabled: bool) -> None:
        self.config(state="normal" if enabled else "disabled", bg=self._normal,
                    cursor="hand2" if enabled else "arrow")
    # Application
class AlexaJokeApp:
    WINDOW_SIZE = (780, 560)
    PLACEHOLDER = "Ready when you are. Reveal the punchline to find out."

    def __init__(self, root: tk.Tk, jokes: list[Joke]) -> None:
        self.root = root
        self.deck = JokeDeck(jokes)
        self.current: Optional[Joke] = None
        self._typing_job: Optional[str] = None

        self._configure_window()
        self._create_fonts()
        self._build_header()
        self._build_card()
        self._build_controls()
        self._build_footer()
        self._bind_shortcuts()

    def _configure_window(self) -> None:
        width, height = self.WINDOW_SIZE
        x = (self.root.winfo_screenwidth() - width) // 2
        y = (self.root.winfo_screenheight() - height) // 3
        self.root.title("Alexa Joke Time")
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.configure(bg=Theme.BACKGROUND)
        self.root.resizable(False, False)

    def _create_fonts(self) -> None:
        installed = set(tkfont.families(self.root))
        family = next((f for f in PREFERRED_FONTS if f in installed), "TkDefaultFont")
        self.fonts = {
            "title": tkfont.Font(family=family, size=28, weight="bold"),
            "subtitle": tkfont.Font(family=family, size=11),
            "tag": tkfont.Font(family=family, size=9, weight="bold"),
            "joke": tkfont.Font(family=family, size=18),
            "punchline": tkfont.Font(family=family, size=18, weight="bold"),
            "placeholder": tkfont.Font(family=family, size=14, slant="italic"),
            "button": tkfont.Font(family=family, size=11, weight="bold"),
            "small": tkfont.Font(family=family, size=9),
        }

    def _build_header(self) -> None:
        header = tk.Frame(self.root, bg=Theme.BACKGROUND)
        header.pack(fill="x", padx=40, pady=(32, 18))
        tk.Label(header, text="Alexa Joke Time", font=self.fonts["title"],
                 bg=Theme.BACKGROUND, fg=Theme.TEXT).pack(anchor="w")
        tk.Label(header, text=f"{self.deck.total} hand-picked jokes. No repeats until you've heard them all.",
                 font=self.fonts["subtitle"], bg=Theme.BACKGROUND,
                 fg=Theme.MUTED).pack(anchor="w", pady=(2, 0))

    def _build_card(self) -> None:
        outline = tk.Frame(self.root, bg=Theme.BORDER, padx=1, pady=1)
        outline.pack(fill="x", padx=40)
        card = tk.Frame(outline, bg=Theme.PANEL)
        card.pack(fill="both")

        tk.Frame(card, bg=Theme.GOLD, width=5).pack(side="left", fill="y")
        body = tk.Frame(card, bg=Theme.PANEL)
        body.pack(side="left", fill="both", expand=True, padx=28, pady=22)

        # Top row: section tag + joke counter
        top = tk.Frame(body, bg=Theme.PANEL)
        top.pack(fill="x")
        tk.Label(top, text="THE SET-UP", font=self.fonts["tag"],
                 bg=Theme.PANEL, fg=Theme.GOLD).pack(side="left")
        self.counter_label = tk.Label(top, text="", font=self.fonts["small"],
                                      bg=Theme.PANEL, fg=Theme.MUTED)
        self.counter_label.pack(side="right")

        self.setup_label = tk.Label(
            body, text="Press the button and I'll tell you a joke.",
            font=self.fonts["joke"], bg=Theme.PANEL, fg=Theme.TEXT,
            wraplength=620, justify="left", anchor="nw", height=3)
        self.setup_label.pack(fill="x", pady=(8, 10))

        tk.Frame(body, bg=Theme.BORDER, height=1).pack(fill="x", pady=(0, 14))

        tk.Label(body, text="THE PUNCHLINE", font=self.fonts["tag"],
                 bg=Theme.PANEL, fg=Theme.GOLD).pack(anchor="w")
        self.punchline_label = tk.Label(
            body, text="", font=self.fonts["placeholder"], bg=Theme.PANEL,
            fg=Theme.MUTED, wraplength=620, justify="left", anchor="nw", height=3)
        self.punchline_label.pack(fill="x", pady=(8, 0))

    def _build_controls(self) -> None:
        controls = tk.Frame(self.root, bg=Theme.BACKGROUND)
        controls.pack(pady=26)

        self.tell_button = HoverButton(controls, "Alexa, tell me a joke", self.tell_joke,
                                       "primary", self.fonts["button"], width=22)
        self.reveal_button = HoverButton(controls, "Reveal punchline", self.reveal_punchline,
                                         "secondary", self.fonts["button"], width=18)
        self.quit_button = HoverButton(controls, "Quit", self.root.destroy,
                                       "ghost", self.fonts["button"], width=10)

        for column, button in enumerate((self.tell_button, self.reveal_button, self.quit_button)):
            button.grid(row=0, column=column, padx=7)
        self.reveal_button.set_enabled(False)

    def _build_footer(self) -> None:
        tk.Label(self.root, text="Enter  New joke     ·     Space  Reveal     ·     Esc  Quit",
                 font=self.fonts["small"], bg=Theme.BACKGROUND,
                 fg=Theme.MUTED).pack(side="bottom", pady=(0, 18))

    def _bind_shortcuts(self) -> None:
        self.root.bind("<Return>", lambda _e: self.tell_joke())
        self.root.bind("<space>", lambda _e: self.reveal_punchline())
        self.root.bind("<Escape>", lambda _e: self.root.destroy())

    def tell_joke(self) -> None:
        self._stop_typing()
        self.current = self.deck.draw()

        self.setup_label.config(text=self.current.setup)
        self.punchline_label.config(text=self.PLACEHOLDER, font=self.fonts["placeholder"],
                                    fg=Theme.MUTED)
        self.counter_label.config(text=f"Joke {self.deck.position} of {self.deck.total}")
        self.tell_button.config(text="Next joke")
        self.reveal_button.set_enabled(True)

    def reveal_punchline(self) -> None:
        if self.current is None or str(self.reveal_button["state"]) != "normal":
            return
        self.reveal_button.set_enabled(False)
        self.punchline_label.config(font=self.fonts["punchline"], fg=Theme.GOLD, text="")
        self._type_out(self.current.punchline)

    def _type_out(self, text: str, shown: int = 0) -> None:
        """Print the punchline one letter at a time for a little drama."""
        self.punchline_label.config(text=text[:shown])
        if shown < len(text):
            self._typing_job = self.root.after(TYPING_DELAY_MS, self._type_out, text, shown + 1)
        else:
            self._typing_job = None

    def _stop_typing(self) -> None:
        if self._typing_job is not None:
            self.root.after_cancel(self._typing_job)
            self._typing_job = None
            # Entry point
def main() -> None:
    root = tk.Tk()
    try:
        jokes = load_jokes(JOKES_FILE)
    except FileNotFoundError:
        messagebox.showerror("File not found", f"Could not find the jokes file:\n{JOKES_FILE}")
        root.destroy()
        return
    except (OSError, UnicodeDecodeError) as problem:
        messagebox.showerror("Couldn't read jokes", str(problem))
        root.destroy()
        return

    if not jokes:
        messagebox.showerror("No jokes", f"{JOKES_FILE.name} doesn't contain any valid jokes.")
        root.destroy()
        return

    AlexaJokeApp(root, jokes)
    root.mainloop()


if __name__ == "__main__":
    main()