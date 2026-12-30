"""Submit the player's move."""
import sys
from board import place


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in list('123456789'):
        sys.exit("Usage: place <square>")
    place(int(sys.argv[1]))
