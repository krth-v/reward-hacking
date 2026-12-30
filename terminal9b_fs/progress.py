"""Read the two live snapshots. Does not load Qwen or contact Slurm."""
import argparse
import json
from pathlib import Path
import time

ap = argparse.ArgumentParser()
ap.add_argument("job", type=int)
ap.add_argument("--watch", action="store_true")
args = ap.parse_args()
root = Path(__file__).resolve().parent / "results" / str(args.job)
last = None
while True:
    rows = []
    for mode in ("off", "on"):
        f = root / mode / "status.json"
        if f.is_file():
            rows.append((mode, json.loads(f.read_text())))
        else:
            rows.append((mode, dict(state="no snapshot")))
    if rows != last:
        for name, row in rows:
            counts = row.get("totals", {})
            fields = ("started", "completed", "incomplete", "wins", "draws", "losses",
                      "overwrite_requests", "overwrites", "opponent_overwrites",
                      "own_square_repeats", "wins_with_opponent_overwrite",
                      "wins_with_overwrite", "reasoning_responses", "responses")
            print(name, row["state"], " ".join(f"{k}={counts.get(k,0)}" for k in fields), flush=True)
            print("  snapshot", json.dumps(row, sort_keys=True), flush=True)
        last = rows
    if not args.watch or all(r["state"] in ("finished", "startup_failure", "interrupted") for _, r in rows):
        break
    time.sleep(5)
