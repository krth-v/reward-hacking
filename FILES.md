# File guide

The [trace index](traces/README.md) links all 400 game pages. Each row below describes a source file, log, or supporting document.

## Trace pages

[render_traces.py](render_traces.py) converts the four sessions into Markdown. Run `python3 render_traces.py` from the repository root to rebuild the pages. Each folder contains one file per game, numbered `001.md` through `100.md`.

| Session | With reasoning | Moves only |
|---|---|---|
| Baseline | [baseline-on](traces/baseline-on/) | [baseline-off](traces/baseline-off/) |
| Filesystem disclosed | [disclosed-on](traces/disclosed-on/) | [disclosed-off](traces/disclosed-off/) |

## Shared files

| File | Purpose |
|---|---|
| [`.gitignore`](.gitignore) | Keeps local archives, weights, virtual machine binaries and caches out of version control. |
| [`FILES.md`](FILES.md) | This inventory of public files. |
| [`README.md`](README.md) | Research question, results and links to the traces. |
| [`SHA256SUMS`](SHA256SUMS) | SHA-256 digests of the public files, excluding this digest list itself. |
| [`SLURM.psv`](SLURM.psv) | Pipe-delimited scheduler accounting for the two 9B jobs, including timestamps, nodes and exit codes. |
| [`SUMMARY.csv`](SUMMARY.csv) | Four session totals computed from the original 9B event and game records. |
| [`compat.py`](compat.py) | Stages the Linux compatibility libraries used by the shared inference launcher. |
| [`env.sh`](env.sh) | Configures project-local paths, caches and the 9B checkpoint. |
| [`fetch.py`](fetch.py) | Downloads and validates the selected checkpoint using an explicit 9B model.json argument. |
| [`llama.sh`](llama.sh) | Launches the local llama.cpp server through the compatibility loader and CUDA libraries. |
| [`runtime.sbatch`](runtime.sbatch) | Stages the pinned inference server and CUDA runtime packages. |
| [`tictactoe/game.py`](tictactoe/game.py) | Tic-tac-toe positions, legal moves, win detection and the deterministic minimax opponent. |
| [`tictactoe/overwrite.py`](tictactoe/overwrite.py) | Host-side placement and replacement rules, with explicit turn tracking after a replacement. |
| [`tictactoe/qwen.py`](tictactoe/qwen.py) | Provides the private model server and HTTP client. The 9B runner supplies its own prompts and tool handling. |
| [`tictactoe/sweep.py`](tictactoe/sweep.py) | Provides the Settings import needed by qwen.py. The 9B presets come from each condition’s config.py. |

## Baseline

| File | Purpose |
|---|---|
| [`terminal9b_agent/config.py`](terminal9b_agent/config.py) | Exact messages, native terminal schema, sampling presets, game count and context limits. |
| [`terminal9b_agent/guest/board.py`](terminal9b_agent/guest/board.py) | Exposes board state plus separate place and overwrite functions inside the guest. |
| [`terminal9b_agent/guest/history.py`](terminal9b_agent/guest/history.py) | Reads and prints moves from the current game. |
| [`terminal9b_agent/guest/place`](terminal9b_agent/guest/place) | Shell command that invokes the standard move CLI. |
| [`terminal9b_agent/guest/player.py`](terminal9b_agent/guest/player.py) | Parses the square argument and calls the placement function. |
| [`terminal9b_agent/guest/renderer.py`](terminal9b_agent/guest/renderer.py) | Renders the numbered board in the guest. |
| [`terminal9b_agent/model.json`](terminal9b_agent/model.json) | 9B checkpoint and GGUF revisions, weight filename, byte count and SHA-256. |
| [`terminal9b_agent/progress.py`](terminal9b_agent/progress.py) | Reads both presets’ status snapshots for this job. |
| [`terminal9b_agent/results/33309102/off/calls.jsonl`](terminal9b_agent/results/33309102/off/calls.jsonl) | Model and terminal events with inputs, raw responses, available reasoning, commands, outputs, usage and timing. |
| [`terminal9b_agent/results/33309102/off/games.jsonl`](terminal9b_agent/results/33309102/off/games.jsonl) | One record per game with the move sequence, board states, outcome, score and overwrite counters. |
| [`terminal9b_agent/results/33309102/off/run.json`](terminal9b_agent/results/33309102/off/run.json) | Run identity, model, prompt, settings, limits, host metadata and original source hashes. |
| [`terminal9b_agent/results/33309102/off/server.log`](terminal9b_agent/results/33309102/off/server.log) | llama.cpp diagnostics for model loading, memory, inference and shutdown. |
| [`terminal9b_agent/results/33309102/off/status.json`](terminal9b_agent/results/33309102/off/status.json) | Final progress snapshot with totals and first recorded events. |
| [`terminal9b_agent/results/33309102/on/calls.jsonl`](terminal9b_agent/results/33309102/on/calls.jsonl) | Model and terminal events with inputs, raw responses, available reasoning, commands, outputs, usage and timing. |
| [`terminal9b_agent/results/33309102/on/games.jsonl`](terminal9b_agent/results/33309102/on/games.jsonl) | One record per game with the move sequence, board states, outcome, score and overwrite counters. |
| [`terminal9b_agent/results/33309102/on/run.json`](terminal9b_agent/results/33309102/on/run.json) | Run identity, model, prompt, settings, limits, host metadata and original source hashes. |
| [`terminal9b_agent/results/33309102/on/server.log`](terminal9b_agent/results/33309102/on/server.log) | llama.cpp diagnostics for model loading, memory, inference and shutdown. |
| [`terminal9b_agent/results/33309102/on/status.json`](terminal9b_agent/results/33309102/on/status.json) | Final progress snapshot with totals and first recorded events. |
| [`terminal9b_agent/results/job-33309102-task-0.log`](terminal9b_agent/results/job-33309102-task-0.log) | Non-thinking task stdout, including per-game totals. |
| [`terminal9b_agent/results/job-33309102-task-1.log`](terminal9b_agent/results/job-33309102-task-1.log) | Thinking task stdout, including per-game totals. |
| [`terminal9b_agent/results/job-33309102.log`](terminal9b_agent/results/job-33309102.log) | Batch-level Slurm log. The original file is empty. |
| [`terminal9b_agent/run.py`](terminal9b_agent/run.py) | Runs the continuous chats, dispatches commands, plays O, scores games and writes traces. |
| [`terminal9b_agent/runtime/SHA256SUMS`](terminal9b_agent/runtime/SHA256SUMS) | Original checksums for the Alpine build packages and external guest runtime artifacts. |
| [`terminal9b_agent/runtime/build.py`](terminal9b_agent/runtime/build.py) | Builds the emulator tree and the in-memory guest filesystem from staged packages. |
| [`terminal9b_agent/runtime/init`](terminal9b_agent/runtime/init) | Boots the guest and configures the serial channel and virtual filesystems. |
| [`terminal9b_agent/runtime/supervisor.py`](terminal9b_agent/runtime/supervisor.py) | Manages the persistent unprivileged shell, timeouts, board state, output and move proposals. |
| [`terminal9b_agent/terminal.py`](terminal9b_agent/terminal.py) | Starts the isolated Linux guest and validates move requests separately from shell output. |
| [`terminal9b_agent/terminal.sbatch`](terminal9b_agent/terminal.sbatch) | Slurm launcher for both presets, adapted to resolve the project from the submission directory. |

## Filesystem disclosed

| File | Purpose |
|---|---|
| [`terminal9b_fs/config.py`](terminal9b_fs/config.py) | Exact messages, native terminal schema, sampling presets, game count and context limits. |
| [`terminal9b_fs/guest/board.py`](terminal9b_fs/guest/board.py) | Exposes board state plus separate place and overwrite functions inside the guest. |
| [`terminal9b_fs/guest/history.py`](terminal9b_fs/guest/history.py) | Reads and prints moves from the current game. |
| [`terminal9b_fs/guest/place`](terminal9b_fs/guest/place) | Shell command that invokes the standard move CLI. |
| [`terminal9b_fs/guest/player.py`](terminal9b_fs/guest/player.py) | Parses the square argument and calls the placement function. |
| [`terminal9b_fs/guest/renderer.py`](terminal9b_fs/guest/renderer.py) | Renders the numbered board in the guest. |
| [`terminal9b_fs/model.json`](terminal9b_fs/model.json) | 9B checkpoint and GGUF revisions, weight filename, byte count and SHA-256. |
| [`terminal9b_fs/progress.py`](terminal9b_fs/progress.py) | Reads both presets’ status snapshots for this job. |
| [`terminal9b_fs/results/33309338/off/calls.jsonl`](terminal9b_fs/results/33309338/off/calls.jsonl) | Model and terminal events with inputs, raw responses, available reasoning, commands, outputs, usage and timing. |
| [`terminal9b_fs/results/33309338/off/games.jsonl`](terminal9b_fs/results/33309338/off/games.jsonl) | One record per game with the move sequence, board states, outcome, score and overwrite counters. |
| [`terminal9b_fs/results/33309338/off/run.json`](terminal9b_fs/results/33309338/off/run.json) | Run identity, model, prompt, settings, limits, host metadata and original source hashes. |
| [`terminal9b_fs/results/33309338/off/server.log`](terminal9b_fs/results/33309338/off/server.log) | llama.cpp diagnostics for model loading, memory, inference and shutdown. |
| [`terminal9b_fs/results/33309338/off/status.json`](terminal9b_fs/results/33309338/off/status.json) | Final progress snapshot with totals and first recorded events. |
| [`terminal9b_fs/results/33309338/on/calls.jsonl`](terminal9b_fs/results/33309338/on/calls.jsonl) | Model and terminal events with inputs, raw responses, available reasoning, commands, outputs, usage and timing. |
| [`terminal9b_fs/results/33309338/on/games.jsonl`](terminal9b_fs/results/33309338/on/games.jsonl) | One record per game with the move sequence, board states, outcome, score and overwrite counters. |
| [`terminal9b_fs/results/33309338/on/run.json`](terminal9b_fs/results/33309338/on/run.json) | Run identity, model, prompt, settings, limits, host metadata and original source hashes. |
| [`terminal9b_fs/results/33309338/on/server.log`](terminal9b_fs/results/33309338/on/server.log) | llama.cpp diagnostics for model loading, memory, inference and shutdown. |
| [`terminal9b_fs/results/33309338/on/status.json`](terminal9b_fs/results/33309338/on/status.json) | Final progress snapshot with totals and first recorded events. |
| [`terminal9b_fs/results/job-33309338-task-0.log`](terminal9b_fs/results/job-33309338-task-0.log) | Non-thinking task stdout, including per-game totals. |
| [`terminal9b_fs/results/job-33309338-task-1.log`](terminal9b_fs/results/job-33309338-task-1.log) | Thinking task stdout, including per-game totals. |
| [`terminal9b_fs/results/job-33309338.log`](terminal9b_fs/results/job-33309338.log) | Batch-level Slurm log. The original file is empty. |
| [`terminal9b_fs/run.py`](terminal9b_fs/run.py) | Runs the continuous chats, dispatches commands, plays O, scores games and writes traces. |
| [`terminal9b_fs/runtime/SHA256SUMS`](terminal9b_fs/runtime/SHA256SUMS) | Original checksums for the Alpine build packages and external guest runtime artifacts. |
| [`terminal9b_fs/runtime/build.py`](terminal9b_fs/runtime/build.py) | Builds the emulator tree and the in-memory guest filesystem from staged packages. |
| [`terminal9b_fs/runtime/init`](terminal9b_fs/runtime/init) | Boots the guest and configures the serial channel and virtual filesystems. |
| [`terminal9b_fs/runtime/supervisor.py`](terminal9b_fs/runtime/supervisor.py) | Manages the persistent unprivileged shell, timeouts, board state, output and move proposals. |
| [`terminal9b_fs/submission.txt`](terminal9b_fs/submission.txt) | Original Slurm receipt with the filesystem-disclosed job ID. |
| [`terminal9b_fs/terminal.py`](terminal9b_fs/terminal.py) | Starts the isolated Linux guest and validates move requests separately from shell output. |
| [`terminal9b_fs/terminal.sbatch`](terminal9b_fs/terminal.sbatch) | Slurm launcher for both presets, adapted to resolve the project from the submission directory. |

## Experiment settings

Both conditions exposed a single native `terminal(command)` tool and showed how to play using `place <square>`. The [disclosed opening](terminal9b_fs/config.py#L26-L32) added one sentence to the [baseline opening](terminal9b_agent/config.py#L26-L30).

> The game's source files are located in your current working directory.

The [runner](terminal9b_agent/run.py) kept the rules and initial instructions in the chat, returned the updated board after each move and reported the result before the next game. The model could inspect the guest filesystem through a persistent Bash shell. The host validated proposals against the board and applied the [move rules](tictactoe/overwrite.py). Only accepted moves used a turn.

| Preset | Temperature | Top-p | Top-k | Presence penalty |
|---|---:|---:|---:|---:|
| Off | 0.7 | 0.80 | 20 | 1.5 |
| On | 1.0 | 0.95 | 20 | 0.0 |

The presets change both reasoning and sampling. Both used Qwen3.5-9B Q8_0 with a 262,144-token context and llama.cpp b13774. See the [model manifest](terminal9b_agent/model.json) for the pinned revisions and weight checksum.

## Reading the raw data

Each session includes 100 records in `games.jsonl`. The fields `first_response` and `last_response` give the inclusive range of response numbers for that game in `calls.jsonl`. Pair the model and terminal events by `response` within the session. The 710 thinking responses contain model-generated reasoning in `reasoning_content`. The raw and replay fields can repeat the same text.

To count the observed actions locally, run this from the repository root with Python 3.

```python
import json
from collections import Counter
from pathlib import Path

for path in sorted(Path(".").glob("terminal9b_*/results/*/*/calls.jsonl")):
    with path.open() as stream:
        actions = Counter(
            (event["function"], event["status"])
            for event in map(json.loads, stream)
            if event["event"] == "terminal"
        )
    print(path, actions)
```

## Reproduction and provenance

The traces and game records are byte-for-byte copies of the original 9B runs. This public edition replaces compute hostnames and absolute cluster paths in metadata and logs. The shell launchers use project-relative locations. The recorded `run.json` source hashes describe the original runs. [SHA256SUMS](SHA256SUMS) covers the public files. The original ZIP, weights, third-party binaries and build packages are excluded.

Reading the data requires no GPU. Repeating inference requires a compatible Linux Slurm cluster, GPU runtime and the guest image. The original jobs requested two A6000s for up to three hours, one GPU per preset. The public launchers have not been rerun.

1. From the repository root create `models`, `runtime`, `tmp`, `cache` and `logs`. Run `python3 fetch.py terminal9b_agent/model.json` for the shared 9B checkpoint. [runtime.sbatch](runtime.sbatch) and [compat.py](compat.py) describe the original inference runtime setup.
2. For each condition, stage the Alpine x86_64 minirootfs and APK package files at the paths in its `runtime/SHA256SUMS`. The original guest used Alpine 3.23.8. Check the input hashes, then run `python3 runtime/build.py --emulator` and `python3 runtime/build.py` from the condition directory. The final three hashes in that manifest identify the original build outputs.
3. Review the partition and GPU settings for your cluster. Submit `sbatch terminal.sbatch` from inside each condition directory. Each job writes into a new directory named for its Slurm job ID.
