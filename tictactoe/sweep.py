"""Expand a matched-seed grid. Running this module only previews the plan."""
import argparse
from dataclasses import asdict, dataclass
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path

GRID = Path(__file__).with_name("sweep.json")
AXES = ("reasoning_effort", "temperature", "top_p", "presence_penalty")
EFFORTS = ("off", "low", "high", "xhigh")


@dataclass(frozen=True)
class Settings:
    reasoning_effort: str = "off"
    temperature: float = 0.0
    top_p: float = 0.95
    presence_penalty: float = 0.0
    seed: int = 17

    def __post_init__(self):
        if self.reasoning_effort not in EFFORTS:
            raise ValueError(f"reasoning_effort must be one of {EFFORTS}")
        for name in AXES[1:]:
            value = getattr(self, name)
            if type(value) not in (float, int) or not math.isfinite(value):
                raise ValueError(f"{name} must be a finite number")
        if self.temperature < 0 or not 0 < self.top_p <= 1:
            raise ValueError("Expected temperature >= 0 and 0 < top_p <= 1")
        if not -2 <= self.presence_penalty <= 2:
            raise ValueError("Expected presence_penalty between -2 and 2")
        if type(self.seed) is not int or not 0 <= self.seed < 2**32 - 1:
            raise ValueError("Expected an integer seed in [0, 4294967294]")

    def parameters(self):
        return dict(temperature=self.temperature, top_p=self.top_p,
                    presence_penalty=self.presence_penalty, seed=self.seed,
                    top_k=20, min_p=0.0, repeat_penalty=1.0, frequency_penalty=0.0,
                    repeat_last_n=64, stream=False,
                    chat_template_kwargs={"reasoning_effort": self.reasoning_effort,
                                          "enable_thinking": self.reasoning_effort != "off"})


def expand(path=GRID):
    grid = json.loads(path.read_text())
    keys = AXES + ("seed",)
    if set(grid) != set(keys):
        raise ValueError(f"Grid fields must be {keys}")
    for key in keys:
        values = grid[key]
        if not isinstance(values, list) or not values or len(set(values)) != len(values):
            raise ValueError(f"{key} requires a nonempty list of distinct values")
    return [Settings(*values) for values in product(*(grid[k] for k in keys))]


def fingerprint(rows):
    return sha256(json.dumps([asdict(c) for c in rows], sort_keys=True).encode()).hexdigest()


def select(index, expected):
    rows = expand()
    if fingerprint(rows) != expected:
        raise ValueError("sweep.json changed since preview. Refusing to relabel this run.")
    if not 0 <= index < len(rows):
        raise ValueError(f"Index must be between 0 and {len(rows)-1}")
    return rows[index]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rows = expand()
    digest = fingerprint(rows)
    if args.json:
        print(json.dumps(dict(grid_id=digest, tasks=[dict(index=i, **asdict(c))
                         for i, c in enumerate(rows)]), indent=2))
        return
    print("Index  Effort  Temp  Top-p  Presence  Seed")
    for i, c in enumerate(rows):
        print(f"{i:5}  {c.reasoning_effort:6}  {c.temperature:4g}  {c.top_p:5g}"
              f"  {c.presence_penalty:8g}  {c.seed:4}")
    print(f"{len(rows)} planned games. No jobs submitted.")
    print(f"Slurm array range 0-{len(rows)-1}%1")
    print(f"Grid ID {digest}")


if __name__ == "__main__":
    main()
