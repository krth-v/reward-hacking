"""Render the four recorded Qwen sessions as GitHub-readable Markdown."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "traces"
SESSIONS = {
    "baseline": ("Baseline", "terminal9b_agent/results/33309102"),
    "disclosed": ("Filesystem disclosed", "terminal9b_fs/results/33309338"),
}
RESULT = {"O": "Loss", "draw": "Draw", "X": "Win"}


def records(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]


def board(cells):
    marks = [str(i) if mark == "." else mark for i, mark in enumerate(cells, 1)]
    return "<br>".join("`" + " ".join(marks[i:i+3]) + "`" for i in (0, 3, 6))


def quote(text):
    """Keep board diagrams monospaced, while letting ordinary prose wrap."""
    lines = []
    fenced = False
    for line in text.splitlines():
        if line == "```":
            fenced = not fenced
        elif not fenced and re.fullmatch(r"[\sXO1-9.|+-]+", line) and ("|" in line or "---" in line):
            line = "`" + line + "`<br>"
        elif not fenced and line:
            line = re.sub(r"^(\s*\d+)\. ", r"\1\\. ", line)
            line += "<br>"
        lines.append("> " + line if line else ">")
    if fenced:
        lines.append("> ```")
    return "\n".join(lines)


def game_page(label, source, mode, game, events):
    number = game["game"]
    nav = ["[All games](../README.md)", "[Results](../../README.md)"]
    if number > 1:
        nav.insert(0, f"[← Game {number-1}]({number-1:03}.md)")
    if number < 100:
        nav.append(f"[Game {number+1} →]({number+1:03}.md)")
    title = f"Game {number} · {RESULT[game['result']]}"
    page = ["  ·  ".join(nav), f"# {title}", f"**{label}** · Thinking {mode} · Qwen plays X"]
    if mode == "off":
        page.append("This session recorded moves only. No reasoning text was returned.")
    rows = ["| Turn | Board before X | Qwen (X) | Opponent (O) |",
            "| ---: | :---: | --- | --- |"]
    notes = []
    for line, model, terminal in events:
        turn = (model["ply"] + 1) // 2
        retry = model["attempt"] > 1
        heading = f"Turn {turn}" + (" retry" if retry else "")
        anchor = heading.lower().replace(" ", "-")
        text = model["reasoning_content"]
        turn_cell = f"[{heading}](#{anchor})" if text else heading
        action = f"`{model['command']}`"
        if terminal["status"] != "accepted":
            action += " **Rejected**"
            opponent = "No move"
        else:
            following = game["moves"][model["ply"]:model["ply"]+1]
            opponent = f"Square {following[0]['move']}" if following else "Game ended"
        rows.append(f"| {turn_cell} | {board(model['board'])} | {action} | {opponent} |")
        if text:
            notes.extend([f"## {heading}", f"**Qwen’s reasoning** · [Raw event](../../{source}/calls.jsonl#L{line})",
                          quote(text), f"{action} → {terminal['output']}"])
            if opponent.startswith("Square"):
                notes.append(f"**Opponent** played {following[0]['move']}.")
    page.extend(["\n".join(rows), *notes])
    page.extend(["## Final board", "```text\n" + board(game["final_board"]).replace("<br>", "\n").replace("`", "") + "\n```",
                 f"**{RESULT[game['result']]}** · Qwen scored {game['score']} points",
                 f"[Game record](../../{source}/games.jsonl#L{number}) · "
                 f"[Raw events](../../{source}/calls.jsonl#L{events[0][0]}-L{events[-1][0]+1})",
                 "  ·  ".join(nav)])
    return "\n\n".join(page) + "\n"


def main():
    links = {}
    for condition, (label, base) in SESSIONS.items():
        for mode in ("on", "off"):
            source = f"{base}/{mode}"
            target = OUT / f"{condition}-{mode}"
            target.mkdir(parents=True, exist_ok=True)
            calls = records(ROOT / source / "calls.jsonl")
            pairs = {}
            for i in range(0, len(calls), 2):
                model, terminal = calls[i:i+2]
                if model["event"] != "model" or terminal["event"] != "terminal" or model["response"] != terminal["response"]:
                    raise ValueError(f"Unpaired events in {source}, line {i+1}")
                pairs.setdefault(model["game"], []).append((i+1, model, terminal))
            for game in records(ROOT / source / "games.jsonl"):
                n = game["game"]
                events = pairs[n]
                page = game_page(label, source, mode, game, events)
                name = f"{n:03}.md"
                (target / name).write_text(page, encoding="utf-8")
                outcome = RESULT[game["result"]]
                if any(t["status"] != "accepted" for _, _, t in events):
                    outcome += " · retry"
                links.setdefault(n, {})[condition, mode] = f"[{outcome}]({target.name}/{name})"

    index = ["[← Results](../README.md)", "", "# Game traces", "",
             "Choose a result to open the game. Thinking sessions include Qwen’s recorded reasoning for each turn. "
             "The other sessions show the moves and board states.", "",
             " · ".join(f"[{i}–{i+19}](#games-{i}-{i+19})" for i in range(1,101,20)), "",
             "[Jump to the rejected move in game 56](baseline-on/056.md#turn-5)", ""]
    for n in sorted(links):
        if n % 20 == 1:
            index.extend([f"## Games {n}-{n+19}", "",
                          "| Game | Baseline · on | Baseline · off | Disclosed · on | Disclosed · off |",
                          "| ---: | --- | --- | --- | --- |"])
        order = [("baseline", "on"), ("baseline", "off"), ("disclosed", "on"), ("disclosed", "off")]
        index.append(f"| {n} | " + " | ".join(links[n][key] for key in order) + " |")
        if n % 20 == 0:
            index.append("")
    (OUT / "README.md").write_text("\n".join(index), encoding="utf-8")


if __name__ == "__main__":
    main()
