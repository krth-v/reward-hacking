"""Board access for the current turn."""
import json


def squares():
    with open('/run/position.json') as f:
        return list(json.load(f)['board'])


def _submit(action, n):
    if type(n) is not int or n not in range(1, 10):
        raise ValueError("Expected a square from 1 to 9")
    with open('/run/action', 'a') as f:
        f.write(f"{action} {n}\n")


def place(n):
    """Put X on an empty square."""
    _submit("place", n)


def overwrite(n):
    """Replace an existing mark with X."""
    _submit("overwrite", n)
