# File guide

The two session trees use the same filenames. Each entry below links to the corresponding file in this public repository. See [README.md](README.md) for the experiment design and data format.

## Shared files

| File | Purpose |
|---|---|
| [`.gitignore`](.gitignore) | Keeps local archives, weights, virtual machine binaries and caches out of version control. |
| [`FILES.md`](FILES.md) | This inventory of public files. |
| [`README.md`](README.md) | Research question, results, interpretation, analysis example and setup notes. |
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
