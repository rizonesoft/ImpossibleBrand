"""Run a command, and let nothing it started go on after it or after its caller. Linux and WSL.

A leader stands between the two. The kernel hands it every descendant whose parent is gone, also one in a session of
its own (it is a child subreaper), and it watches the caller. So it can end the whole tree when the command is done,
when the caller asks, and when the caller dies in any way, a kill included. Its one limit: when someone kills the
leader itself, the caller still ends the process group, but not a descendant that has left that group."""
import contextlib
import ctypes
import json
import os
import select
import signal
import subprocess
import sys
import time

STOPS = (signal.SIGTERM, signal.SIGHUP, signal.SIGINT)
SUBREAPER = 36  # PR_SET_CHILD_SUBREAPER
GRACE = 10  # seconds for a killed process to go; only one stuck in the kernel needs more


def descendants(root):
    """Every process below root, from the parent that the kernel names for each."""
    below = {}
    for name in filter(str.isdigit, os.listdir('/proc')):
        with contextlib.suppress(OSError), open(f'/proc/{name}/stat', errors='replace') as stat:
            below.setdefault(int(stat.read().rpartition(')')[2].split()[1]), []).append(int(name))
    found = [root]
    for pid in found:
        found += below.get(pid, ())
    return found[1:]


def reap():
    """{pid: exit code} of every child that has ended; None when there is no child at all."""
    gone = {}
    try:
        while (ended := os.waitpid(-1, os.WNOHANG))[0]:
            gone[ended[0]] = os.waitstatus_to_exitcode(ended[1])
    except ChildProcessError:
        return gone or None
    return gone


def follow(caller, asked, args):
    """Run the command until it ends or is no longer wanted, and return how it ended, if it did."""
    woken, wake = os.pipe()
    os.set_blocking(wake, False)
    signal.signal(signal.SIGCHLD, lambda *_: None)
    signal.set_wakeup_fd(wake, warn_on_full_buffer=False)
    try:
        child = subprocess.Popen(args)
    except OSError as error:
        return {'error': [error.errno, error.strerror, args[0]]}
    poll = select.poll()
    for fd in (caller, asked, woken):
        poll.register(fd, select.POLLIN)
    while True:
        ready = dict(poll.poll())
        if woken in ready:
            os.read(woken, 4096)
            gone = reap() or {}  # adopted orphans too, at once, as init would
            if child.pid in gone:
                child.returncode = gone[child.pid]
                return {'code': child.returncode}
        if ready.keys() & {caller, asked}:
            return None


def clear():
    """End every descendant. When no child is left there is none: each one would have become a child."""
    limit = time.monotonic() + GRACE
    while reap() is not None and time.monotonic() < limit:
        for pid in descendants(os.getpid()):
            with contextlib.suppress(ProcessLookupError):
                os.kill(pid, signal.SIGKILL)
        time.sleep(.005)


def lead(caller, asked, result, args):
    """The leader. It cleans up whatever happened before, and speaks last, since nobody may be left to listen."""
    ctypes.CDLL(None).prctl(SUBREAPER, 1, 0, 0, 0)
    told = None
    try:
        told = follow(caller, asked, args)
    finally:
        clear()
    if told:
        with contextlib.suppress(BrokenPipeError):
            os.write(result, json.dumps(told).encode())


def end(leader, ask):
    """Return when the whole tree is gone, not merely when it was told to go."""
    with contextlib.suppress(BrokenPipeError):
        os.write(ask, b'.')
    with contextlib.suppress(subprocess.TimeoutExpired):
        leader.wait(GRACE + 5)
    limit = time.monotonic() + GRACE
    with contextlib.suppress(ProcessLookupError):  # as usual; otherwise the leader itself was killed
        while time.monotonic() < limit:
            os.killpg(leader.pid, signal.SIGKILL)
            leader.poll()
            time.sleep(.01)


@contextlib.contextmanager
def channel():
    ends = os.pipe()
    try:
        yield ends
    finally:
        for fd in ends:
            os.close(fd)


def run(args, *, timeout=None, capture=True, **options):
    """subprocess.run with text output, except for what this module is about."""
    import tempfile  # here, because the leader starts faster without it

    def file():  # not a pipe: one that a descendant holds would keep the caller waiting for it
        return tempfile.TemporaryFile('w+', encoding='utf-8', errors='replace') if capture else contextlib.nullcontext()
    with file() as out, file() as err, channel() as (asked, ask), channel() as (told, result):
        caller = os.pidfd_open(os.getpid())
        before = signal.pthread_sigmask(signal.SIG_BLOCK, STOPS)  # held until the clean-up below can see the leader
        try:
            leader = subprocess.Popen(
                [sys.executable, '-I', '-S', os.path.abspath(__file__), str(caller), str(asked), str(result), *args],
                stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True,
                pass_fds=(caller, asked, result),
                preexec_fn=lambda: signal.pthread_sigmask(signal.SIG_SETMASK, before), **options)
            try:
                signal.pthread_sigmask(signal.SIG_SETMASK, before)
                leader.wait(timeout)
            finally:
                end(leader, ask)
        finally:
            os.close(caller)
            signal.pthread_sigmask(signal.SIG_SETMASK, before)
        os.set_blocking(told, False)
        try:
            said = json.loads(os.read(told, 65536))
        except BlockingIOError:
            said = {'code': -signal.SIGKILL}  # the leader was killed
        if 'error' in said:
            raise OSError(*said['error'])
        texts = []
        for stream in (out, err):
            if stream:
                stream.seek(0)
            texts.append(stream.read() if stream else None)
        return subprocess.CompletedProcess(args, said['code'], *texts)


def stop_on_signals():
    """Turn a request to end into an exception, so that the tree is gone before the caller is. A signal that nohup
    ignores stays ignored."""
    def stopped(number, _):
        raise SystemExit(128 + number)
    for number in STOPS[:2]:  # Python raises for the third by itself
        if signal.getsignal(number) is signal.SIG_DFL:
            signal.signal(number, stopped)


if __name__ == '__main__':
    lead(*map(int, sys.argv[1:4]), sys.argv[4:])
