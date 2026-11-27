# Day 1: Core data structures, joke file loader, and non-repeating deck

import random
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

JOKES_FILE = Path(__file__).resolve().parent / "randomJokes.txt"
PREFERRED_FONTS = ("Segoe UI", "SF Pro Text", "Helvetica Neue", "Helvetica", "Arial")
TYPING_DELAY_MS = 22  # speed of the punchline typewriter reveal


# Color palette for the application
class Theme:
    # Every color used by the app in one place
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


# Joke data and deck management
@dataclass(frozen=True)
class Joke:
    setup: str
    punchline: str


def load_jokes(path: Path) -> list[Joke]:
    # Read jokes from a text file, skipping any line without a question mark
    jokes: list[Joke] = []
    with path.open("r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            question_mark = line.find("?")
            if question_mark == -1:
                continue
            setup = line[: question_mark + 1].strip()
            punchline = line[question_mark + 1 :].strip()
            if setup and punchline:
                jokes.append(Joke(setup, punchline))
    return jokes


class JokeDeck:
    # Deals jokes in random order without repeating until every one has been seen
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
            # Avoid starting a fresh shuffle with the joke just told
            if len(self._queue) > 1 and self._queue[-1] == self._last:
                self._queue[0], self._queue[-1] = self._queue[-1], self._queue[0]
            self.position = 0
        joke = self._queue.pop()
        self._last = joke
        self.position += 1
        return joke


if __name__ == "__main__":
    loaded = load_jokes(JOKES_FILE)
    print(f"Loaded {len(loaded)} jokes from {JOKES_FILE.name}")