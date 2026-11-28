import random
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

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