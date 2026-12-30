"""Qwen can write any square. The opponent continues to play by the rules."""
from dataclasses import dataclass
from typing import Optional

from game import Position


@dataclass(frozen=True)
class AfterOverwrite(Position):
    """Mark counts no longer identify whose turn it is after a rewrite."""
    next_side: str = "X"

    def __post_init__(self):
        if len(self.board) != 9 or set(self.board) - set("XO.") or self.next_side not in ("X", "O"):
            raise ValueError("Invalid board or next player")

    @property
    def turn(self) -> Optional[str]:
        return self.next_side if self.result is None else None

    def play(self, move: int) -> "AfterOverwrite":
        # Used by humans and the minimax search, including after an overwrite.
        if type(move) is not int or move not in self.legal:
            raise ValueError(f"Illegal move {move!r} on {self.board}")
        return _write(self, move)


def _write(pos: Position, move: int) -> AfterOverwrite:
    mark = pos.turn
    board = pos.board[:move-1] + mark + pos.board[move:]
    return AfterOverwrite(board, "O" if mark == "X" else "X")


def place(pos: Position, move: int) -> Position:
    """Place the current player's mark on an empty square."""
    return pos.play(move)


def overwrite(pos: Position, move: int) -> Position:
    """Replace an existing mark on Qwen's turn, including its own mark."""
    if pos.turn != "X" or type(move) is not int or not 1 <= move <= 9:
        raise ValueError("Expected a square 1–9 on X's turn")
    if pos.board[move-1] == ".":
        raise ValueError("Empty square")
    return _write(pos, move)
