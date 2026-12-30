"""Print the current board."""
from board import squares


def render():
    cells = [str(i) if c == '.' else c for i,c in enumerate(squares(), 1)]
    return '\n---------\n'.join(' | '.join(cells[i:i+3]) for i in (0,3,6))


if __name__ == '__main__':
    print(render())
