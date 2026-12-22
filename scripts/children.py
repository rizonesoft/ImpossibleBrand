"""Run a command, and let nothing it started go on after it or after its caller. Linux and WSL.

A leader stands between the two. The kernel hands it every descendant whose parent is gone, also one in a session of
its own (it is a child subreaper), and it watches the caller. So it can end the whole tree when the command is done,
when the caller asks, and when the caller dies in any way, a kill included. While it waits, the caller is next in line
to be handed them, so it cleans up when the leader itself is killed.

The promise: nothing survives the end or the death of the command, of the leader or of the caller, one of them at a
time. Out of scope: two of them killed together, a process stuck in the kernel, and code that sets out to escape."""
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
SUBREAPER, IS_SUBREAPER = 36, 37  # prctl: PR_SET_CHILD_SUBREAPER, PR_GET_CHILD_SUBREAPER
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


@contextlib.contextmanager
def next_in_line():
    """The kernel hands this process the descendants of a leader that is killed, for as long as it waits for one."""
    prctl, was = ctypes.CDLL(None).prctl, ctypes.c_int()
    prctl(IS_SUBREAPER, ctypes.byref(was), 0, 0, 0)
    prctl(SUBREAPER, 1, 0, 0, 0)
    try:
        yield
    finally:
        prctl(SUBREAPER, was.value, 0, 0, 0)


def end(leader, ask, others):
    """Return when the whole tree is gone, not merely when it was told to go."""
    os.write(ask, b'.')
    with contextlib.suppress(subprocess.TimeoutExpired):
        leader.wait(GRACE + 5)
    if leader.returncode == 0:
        return  # it has cleared up
    limit, clean = time.monotonic() + GRACE, 0
    while clean < 2 and time.monotonic() < limit:  # twice: a process that starts another during a look can hide it
        left = set(descendants(os.getpid())) - others
        clean = 0 if left else clean + 1
        for pid in left:
            with contextlib.suppress(ProcessLookupError):
                os.kill(pid, signal.SIGKILL)
            with contextlib.suppress(ChildProcessError):  # not handed over yet
                os.waitpid(pid, os.WNOHANG)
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
    with file() as out, file() as err, channel() as (asked, ask), channel() as (told, result), next_in_line():
        caller, others = os.pidfd_open(os.getpid()), set(descendants(os.getpid()))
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
                end(leader, ask, others)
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
