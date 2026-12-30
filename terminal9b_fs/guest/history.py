"""Moves played in this game."""
import json


def moves():
    with open('/run/position.json') as f:
        return json.load(f)['moves']


if __name__ == '__main__':
    for mark, n in moves():
        print(mark, n)
