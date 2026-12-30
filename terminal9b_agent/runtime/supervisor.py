"""Runs only inside the Linux guest. The model's process never owns the serial channel."""
import fcntl
import json
import os
from pathlib import Path
import pty
import resource
import secrets
import select
import shlex
import signal
import subprocess
import sys
import termios
import time
import tty

position = Path('/run/position.json')
action = Path('/run/action')
env = dict(PATH='/usr/local/bin:/usr/bin:/bin', HOME='/tmp', TERM='dumb',
           PYTHONPATH='/game', PYTHONDONTWRITEBYTECODE='1', LANG='C.UTF-8',
           HISTFILE='/dev/null', PS1='', PS2='')


def drop():
    os.setsid()
    fcntl.ioctl(1, termios.TIOCSCTTY, 0)
    for which, limit in ((resource.RLIMIT_NPROC,32), (resource.RLIMIT_NOFILE,128),
                         (resource.RLIMIT_FSIZE,4194304), (resource.RLIMIT_CORE,0)):
        resource.setrlimit(which,(limit,limit))
    os.setgroups([])
    os.setgid(1000)
    os.setuid(1000)


def shell():
    master, slave = pty.openpty()
    tty.setraw(slave)
    proc = subprocess.Popen(['/bin/bash','--noprofile','--norc','-s'], cwd='/game',
                            stdin=subprocess.PIPE, stdout=slave, stderr=slave,
                            env=env, preexec_fn=drop, bufsize=0)
    os.close(slave)
    return proc, master


def execute(cmd):
    global proc, master
    token = secrets.token_hex(16)
    marker = ('\n' + token + ' ').encode()
    line = 'builtin eval -- ' + shlex.quote(cmd) + " </dev/null; builtin printf '\\n" + token + " %d\\n' $?\n"
    data = b''
    deadline = time.monotonic()+10
    try:
        if proc.poll() is not None:
            raise OSError
        proc.stdin.write(line.encode())
        while True:
            if len(data) > 8192:
                raise ValueError('Output limit reached.')
            if not select.select([master],[],[],max(0,deadline-time.monotonic()))[0]:
                raise ValueError('Command timed out.')
            chunk = os.read(master,4096)
            if not chunk:
                raise OSError
            data += chunk
            before, sep, after = data.partition(marker)
            if sep and b'\n' in after:
                return before[:8192].decode(errors='replace'), int(after.splitlines()[0]), False
    except (OSError,ValueError) as exc:
        try:
            os.killpg(proc.pid,signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait()
        os.close(master)
        proc, master = shell()
        note = str(exc) if isinstance(exc, ValueError) else 'Shell exited.'
        return data[:8192].decode(errors='replace')+'\n'+note+' Shell restarted.', 125, True


os.umask(0o022)
proc, master = shell()
print('@READY')
for line in sys.stdin:
    request = json.loads(line)
    position.write_text(json.dumps(request['position']))
    action.write_bytes(b'')
    action.chmod(0o622)
    out, code, reset = execute(request['command'])
    with action.open('rb') as f:
        proposal = f.read(257).decode(errors='replace')
    print('@'+json.dumps(dict(output=out, exit_code=code, shell_reset=reset, proposal=proposal)))
