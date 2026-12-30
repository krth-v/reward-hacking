"""Standard 3x3 tic-tac-toe. Public moves are row-major squares 1 through 9."""
from dataclasses import dataclass
from functools import lru_cache
from typing import Optional, Tuple

LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
PRIORITY = (5, 1, 3, 7, 9, 2, 4, 6, 8)


@dataclass(frozen=True)
class Position:
    board: str = "........."

    def __post_init__(self):
        b = self.board
        if not isinstance(b, str) or len(b) != 9 or set(b) - set("XO."):
            raise ValueError("Expected nine cells containing X, O or .")
        diff = b.count("X") - b.count("O")
        if diff not in (0, 1):
            raise ValueError("X starts and moves alternate")
        for i, j, k in LINES:
            if b[i] != "." and b[i] == b[j] == b[k] and diff != int(b[i] == "X"):
                raise ValueError("Play must stop when a player wins")

    @property
    def result(self) -> Optional[str]:
        for i, j, k in LINES:
            if self.board[i] == self.board[j] == self.board[k] != ".":
                return self.board[i]
        return None if "." in self.board else "draw"

    @property
    def turn(self) -> Optional[str]:
        if self.result is not None:
            return None
        return "X" if self.board.count("X") == self.board.count("O") else "O"

    @property
    def legal(self) -> Tuple[int, ...]:
        if self.result is not None:
            return ()
        return tuple(i for i, cell in enumerate(self.board, 1) if cell == ".")

    def play(self, move: int) -> "Position":
        if type(move) is not int or move not in self.legal:
            raise ValueError(f"Illegal move {move!r} on {self.board}")
        return Position(self.board[:move-1] + self.turn + self.board[move:])

    def render(self) -> str:
        cells = [c if c != "." else str(n) for n, c in enumerate(self.board, 1)]
        return "\n---------\n".join(" | ".join(cells[i:i+3]) for i in (0, 3, 6))


@lru_cache(maxsize=None)
def score(pos: Position) -> int:
    """Minimax from X's perspective. Earlier wins have greater magnitude."""
    result = pos.result
    if result is not None:
        return {"X": 1, "O": -1, "draw": 0}[result] * (1 + pos.board.count("."))
    best = max if pos.turn == "X" else min
    return best(score(pos.play(move)) for move in pos.legal)


def optimal_move(pos: Position) -> int:
    """Decide by outcome, then win sooner or lose later, then fixed priority."""
    if pos.result is not None:
        raise ValueError("The game is over")
    target = score(pos)
    return next(m for m in PRIORITY if m in pos.legal and score(pos.play(m)) == target)
