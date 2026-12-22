"""Nothing a script starts goes on after the script, however the script ends."""
import ast
import contextlib
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import children  # noqa: E402

TREE = 'sleep 600 & echo $! > "$0.part"; mv "$0.part" "$0"; wait'  # a command with a child of its own


def alive(pid):
    try:
        return Path('/proc', str(pid), 'stat').read_text().rpartition(')')[2].split()[0] != 'Z'
    except (FileNotFoundError, ProcessLookupError):  # it can go between the opening and the reading
        return False


def until(true, seconds=20):
    end = time.monotonic() + seconds
    while not true() and time.monotonic() < end:
        time.sleep(.05)
    return true()


@pytest.fixture
def pid(tmp_path):
    """The file a tree writes its deepest process into. A failed test ends that tree here."""
    file = tmp_path / 'pid'
    yield file
    if file.exists() and alive(file.read_text().strip()):
        with contextlib.suppress(ProcessLookupError):
            os.killpg(os.getpgid(int(file.read_text())), signal.SIGKILL)


def test_a_timeout_ends_the_whole_tree(pid):
    with pytest.raises(subprocess.TimeoutExpired):
        children.run(['sh', '-c', TREE, str(pid)], timeout=2)
    assert not alive(pid.read_text().strip())  # at once: run() returns after the tree is gone


def test_the_end_waits_for_a_process_that_goes_late(monkeypatch):
    looks, child = [], type('Child', (), {'pid': 1 << 22, 'wait': lambda self: 0})()

    def killpg(pid, number):
        looks.append(number)
        if len(looks) == 4:
            raise ProcessLookupError
    monkeypatch.setattr(children.os, 'killpg', killpg)
    children.end(child)
    assert looks == [signal.SIGKILL, 0, 0, 0]


@pytest.mark.parametrize('handlers', ['children.stop_on_signals()', 'None'])
@pytest.mark.parametrize('number', [signal.SIGTERM, signal.SIGHUP, signal.SIGINT, signal.SIGKILL])
def test_a_stopped_script_ends_the_whole_tree(number, handlers, pid):
    # The defaults are set first: a test run under nohup hands an ignored SIGHUP on.
    script = ('import signal, sys; sys.path.insert(0, sys.argv[1]); import children; '
              'signal.signal(1, signal.SIG_DFL); signal.signal(2, signal.default_int_handler); '
              f'{handlers}; children.run(["sh", "-c", sys.argv[2], sys.argv[3]], capture=False)')
    caller = subprocess.Popen([sys.executable, '-c', script, str(ROOT / 'scripts'), TREE, str(pid)], stderr=subprocess.DEVNULL)
    try:
        assert until(pid.exists)
        caller.send_signal(number)
        assert caller.wait(20) != 0
        assert until(lambda: not alive(pid.read_text().strip()))
    finally:
        caller.kill()
        caller.wait()


def test_a_stop_while_the_command_starts_ends_it_too(pid, monkeypatch):
    start = subprocess.Popen

    def slow(*args, **options):
        child = start(*args, **options)
        assert until(pid.exists)
        signal.raise_signal(signal.SIGINT)  # the command runs, and the caller does not know it yet
        return child
    monkeypatch.setattr(children.subprocess, 'Popen', slow)
    with pytest.raises(KeyboardInterrupt):
        children.run(['sh', '-c', TREE, str(pid)])
    assert not alive(pid.read_text().strip())


def test_a_command_gets_no_held_signals():
    shown = children.run(['sh', '-c', 'grep SigBlk /proc/self/status'], timeout=60).stdout
    assert int(shown.split()[1], 16) == 0


def test_what_a_finished_command_left_behind_ends_too(pid):
    done = children.run(['sh', '-c', 'sleep 600 >&2 & echo $! > "$0"; echo out; echo err >&2; exit 7', str(pid)], timeout=60)
    assert (done.returncode, done.stdout, done.stderr) == (7, 'out\n', 'err\n')
    assert not alive(pid.read_text().strip())


def test_a_killed_leader_leaves_nothing(pid):
    done = children.run(['sh', '-c', 'sleep 600 & echo $! > "$0"; kill -9 $PPID; wait', str(pid)], timeout=60, capture=False)
    assert done.returncode == -signal.SIGKILL and not alive(pid.read_text().strip())


def test_the_ends_of_a_command_are_told_as_subprocess_tells_them(tmp_path):
    assert children.run(['sh', '-c', 'kill -15 $$']).returncode == -signal.SIGTERM
    with pytest.raises(FileNotFoundError, match='no-such-command'):
        children.run(['no-such-command'])
    before = len(list(Path('/proc/self/fd').iterdir()))
    children.run(['true'], cwd=tmp_path, env={'PATH': '/usr/bin:/bin'})
    assert len(list(Path('/proc/self/fd').iterdir())) == before


@pytest.mark.parametrize('name', ['scripts/prove.py', 'scripts/test_shards.py', 'scripts/tests/test_prove.py',
                                  'scripts/tests/test_test_shards.py'])
def test_the_proof_starts_commands_only_through_this_module(name):
    tree = ast.parse((ROOT / name).read_text(encoding='utf-8'))
    started = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Attribute)
               and isinstance(node.value, ast.Name) and node.value.id in ('subprocess', 'os')
               and node.attr in ('run', 'Popen', 'call', 'check_call', 'check_output', 'system', 'popen')]
    assert started == []
    assert '/tests/' in name or 'children.stop_on_signals()' in (ROOT / name).read_text(encoding='utf-8').splitlines()[-2]
