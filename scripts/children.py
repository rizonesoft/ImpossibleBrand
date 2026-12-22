"""Run a command whose whole process group ends with the wait for it. Linux and WSL."""
import contextlib
import ctypes
import os
import signal
import subprocess
import time

DEATH = 1  # PR_SET_PDEATHSIG: the kernel ends the command when its caller dies in a way nothing can catch
STOPS = (signal.SIGTERM, signal.SIGHUP, signal.SIGINT)


def end(child, grace=10):
    """Kill the group and return when nothing of it is left, not merely when it was told to go."""
    limit = time.monotonic() + grace
    with contextlib.suppress(ProcessLookupError):
        os.killpg(child.pid, signal.SIGKILL)
        child.wait()
        while time.monotonic() < limit:  # a killed process under load, or one that init has yet to collect
            os.killpg(child.pid, 0)
            time.sleep(.01)
    child.wait()


def run(args, *, timeout=None, capture=True, **options):
    """subprocess.run with text pipes, except that a timeout, an interrupt or a stop also ends every descendant."""
    libc = ctypes.CDLL(None)
    pipe = subprocess.PIPE if capture else None
    before = signal.pthread_sigmask(signal.SIG_BLOCK, STOPS)  # held until the clean-up below can see the child

    def prepare():
        libc.prctl(DEATH, signal.SIGKILL)
        signal.pthread_sigmask(signal.SIG_SETMASK, before)
    try:
        child = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=pipe, stderr=pipe, text=True,
                                 start_new_session=True, preexec_fn=prepare, **options)
    except BaseException:
        signal.pthread_sigmask(signal.SIG_SETMASK, before)
        raise
    try:
        signal.pthread_sigmask(signal.SIG_SETMASK, before)
        out, err = child.communicate(timeout=timeout)
    except BaseException:
        end(child)
        for stream in filter(None, (child.stdout, child.stderr)):
            stream.close()
        raise
    return subprocess.CompletedProcess(args, child.returncode, out, err)


def stop_on_signals():
    """Turn a request to end into an exception, so that run() cleans up. A signal that nohup ignores stays ignored."""
    def stopped(number, _):
        raise SystemExit(128 + number)
    for number in STOPS[:2]:  # Python raises for the third by itself
        if signal.getsignal(number) is signal.SIG_DFL:
            signal.signal(number, stopped)
