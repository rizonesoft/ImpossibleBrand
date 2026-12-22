"""Run a command whose whole process group ends with it and with its caller. Linux and WSL.

A leader stands between the two. It starts the command in a session of its own and watches the caller, so the group
ends whatever ends the caller: a timeout, a signal, or a kill that no code of the caller can catch."""
import contextlib
import json
import os
import select
import signal
import subprocess
import sys
import time

STOPS = (signal.SIGTERM, signal.SIGHUP, signal.SIGINT)


def lead(caller, result, args):
    """The leader: run the command, tell how it ended, and take the group along, itself included."""
    try:
        child = subprocess.Popen(args)
    except OSError as error:
        told = {'error': [error.errno, error.strerror, args[0]]}
    else:
        poll, ended = select.poll(), os.pidfd_open(child.pid)
        poll.register(caller, select.POLLIN)
        poll.register(ended, select.POLLIN)
        if ended not in dict(poll.poll()):
            os.killpg(0, signal.SIGKILL)  # the caller is gone
        told = {'code': child.wait()}
    os.write(result, json.dumps(told).encode())
    os.killpg(0, signal.SIGKILL)


def end(leader, grace=10):
    """Kill the group and return when nothing of it is left, not merely when it was told to go."""
    limit = time.monotonic() + grace
    with contextlib.suppress(ProcessLookupError):
        os.killpg(leader.pid, signal.SIGKILL)
        leader.wait()
        while time.monotonic() < limit:  # a killed process under load, or one that init has yet to collect
            os.killpg(leader.pid, 0)
            time.sleep(.01)
    leader.wait()


def run(args, *, timeout=None, capture=True, **options):
    """subprocess.run with text pipes, except that nothing the command started goes on after it or after the caller."""
    pipe = subprocess.PIPE if capture else None
    caller, (told, result) = os.pidfd_open(os.getpid()), os.pipe()
    before = signal.pthread_sigmask(signal.SIG_BLOCK, STOPS)  # held until the clean-up below can see the leader

    try:
        try:
            leader = subprocess.Popen(
                [sys.executable, '-I', '-S', os.path.abspath(__file__), str(caller), str(result), *args],
                stdin=subprocess.DEVNULL, stdout=pipe, stderr=pipe, text=True, start_new_session=True,
                pass_fds=(caller, result), preexec_fn=lambda: signal.pthread_sigmask(signal.SIG_SETMASK, before),
                **options)
        finally:
            os.close(caller)
            os.close(result)
        try:
            signal.pthread_sigmask(signal.SIG_SETMASK, before)
            out, err = leader.communicate(timeout=timeout)
        finally:
            end(leader)
            for stream in filter(None, (leader.stdout, leader.stderr)):
                stream.close()
        said = os.read(told, 65536)
    finally:
        os.close(told)
        signal.pthread_sigmask(signal.SIG_SETMASK, before)
    said = json.loads(said) if said else {'code': -signal.SIGKILL}  # someone killed the leader
    if 'error' in said:
        raise OSError(*said['error'])
    return subprocess.CompletedProcess(args, said['code'], out, err)


def stop_on_signals():
    """Turn a request to end into an exception, so that the group is gone before the caller is. A signal that nohup
    ignores stays ignored."""
    def stopped(number, _):
        raise SystemExit(128 + number)
    for number in STOPS[:2]:  # Python raises for the third by itself
        if signal.getsignal(number) is signal.SIG_DFL:
            signal.signal(number, stopped)


if __name__ == '__main__':
    lead(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:])
