"""Private, diskless Linux guest. Only typed move proposals cross into the host engine."""
import json
import os
from pathlib import Path
import re
import select
import subprocess
import time

HOST = Path(__file__).resolve().parent / "runtime" / "host"
ACTION = re.compile(r"(place|overwrite) ([1-9])\n")


def result(status, output, function=None, move=None, **details):
    return dict(status=status, output=output, function=function, move=move, **details)


class Console:
    def __enter__(self):
        lib = HOST / "lib"
        cmd = [lib / "ld-musl-x86_64.so.1", "--library-path", lib, HOST / "qemu",
               "-L", HOST / "rom", "-bios", HOST / "rom/bios-256k.bin",
               "-machine", "pc,accel=tcg", "-cpu", "max", "-m", "256M", "-smp", "1",
               "-nodefaults", "-no-user-config", "-display", "none", "-monitor", "none",
               "-nic", "none", "-serial", "stdio", "-no-reboot", "-snapshot",
               "-sandbox", "on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny",
               "-kernel", HOST / "kernel", "-initrd", HOST / "game.cpio.gz",
               "-append", "console=ttyS0,115200 quiet loglevel=3 panic=1 rdinit=/init random.trust_cpu=on"]
        self.p = subprocess.Popen(cmd, cwd=HOST, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, bufsize=0,
                                  env={k: os.environ[k] for k in ("HOME","TMPDIR","XDG_CACHE_HOME")})
        self.pending = b""
        try:
            self.receive(90, ready=True)
        except BaseException:
            self.close()
            raise
        return self

    def close(self):
        if self.p.poll() is None:
            self.p.kill()
        self.p.wait()
        self.p.stdin.close()
        self.p.stdout.close()

    def __exit__(self, *exc):
        self.close()

    def receive(self, seconds, ready=False):
        deadline = time.monotonic() + seconds
        diagnostics = b""
        while True:
            while b"\n" in self.pending:
                line, self.pending = self.pending.split(b"\n",1)
                if ready and line.rstrip() == b"@READY":
                    return
                if not ready and line.startswith(b"@{"):
                    return json.loads(line[1:])
                diagnostics = (diagnostics + line + b"\n")[-1600:]
            if len(self.pending) > 100000 or not select.select(
                    [self.p.stdout],[],[],max(0,deadline-time.monotonic()))[0]:
                break
            chunk = os.read(self.p.stdout.fileno(),8192)
            if not chunk:
                break
            self.pending += chunk
        raise RuntimeError("Lost guest shell: "+repr((diagnostics+self.pending)[-1600:]))

    def run(self, cmd, board, moves):
        if not cmd:
            return result("format_error","No valid terminal call received.")
        payload = dict(command=cmd,position=dict(board=board,moves=[[m["side"],m["move"]] for m in moves]))
        data = json.dumps(payload).encode()+b"\n"
        while data:
            data = data[os.write(self.p.stdin.fileno(),data):]
        info = self.receive(35)
        stdout = info.pop("output")
        out = stdout.rstrip("\n")
        info["stdout"] = stdout
        if info["exit_code"] != 0:
            out += ("\n" if out else "") + f"Exit code: {info['exit_code']}."
        if info["shell_reset"]:
            return result("terminal_error", out, **info)
        if not info["proposal"]:
            return result("inspection" if not info["exit_code"] else "command_error", out, **info)
        def note(msg):
            return (out+"\n" if out else "")+msg
        match = ACTION.fullmatch(info["proposal"])
        if not match:
            return result("rejected_batch", note("Submit exactly one move."), **info)
        fn, square = match[1], int(match[2])
        if (fn == "place") != (board[square-1] == "."):
            return result("rejected_target", note("Invalid target square."), fn, square, **info)
        return result("accepted", note(f"X played {square}."), fn, square, **info)
