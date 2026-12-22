"""Run a command whose whole process group ends with the wait for it. Linux and WSL."""
import contextlib
import ctypes
import os
import signal
import subprocess

DEATH = 1  # PR_SET_PDEATHSIG: the kernel ends the command when its caller dies in a way nothing can catch


def run(args, *, timeout=None, capture=True, **options):
    """subprocess.run with text pipes, except that a timeout, an interrupt or a stop also ends every descendant."""
    libc = ctypes.CDLL(None)
    pipe = subprocess.PIPE if capture else None
    child = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=pipe, stderr=pipe, text=True,
                             start_new_session=True, preexec_fn=lambda: libc.prctl(DEATH, signal.SIGKILL), **options)
    try:
        out, err = child.communicate(timeout=timeout)
    except BaseException:
        with contextlib.suppress(ProcessLookupError):
            os.killpg(child.pid, signal.SIGKILL)
        child.wait()
        for stream in filter(None, (child.stdout, child.stderr)):
            stream.close()
        raise
    return subprocess.CompletedProcess(args, child.returncode, out, err)


def stop_on_signals():
    """Turn a request to end into an exception, so that run() cleans up. A signal that nohup ignores stays ignored."""
    def stopped(number, _):
        raise SystemExit(128 + number)
    for number in (signal.SIGTERM, signal.SIGHUP):
        if signal.getsignal(number) is signal.SIG_DFL:
            signal.signal(number, stopped)
