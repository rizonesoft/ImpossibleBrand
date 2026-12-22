"""prove.py against a real local remote. Only the GitHub CLI is simulated."""
import importlib.util
import json
import os
import shutil
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / 'prove.py'
spec = importlib.util.spec_from_file_location('prove', SCRIPT)
prove = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prove)

GH = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
state = json.loads(Path(os.environ['GH_STATE']).read_text())
a = sys.argv[1:]
if a[:2] == ['run', 'view']:
    print(json.dumps({'jobs': [{'name': 'shard 3/12', 'conclusion': 'failure'}, {'name': 'shard 1/12', 'conclusion': 'success'}]}))
else:
    assert a[0] == 'api' and '/actions/runs?event=push&branch=proof/' in a[1]
    looks = Path(os.environ['GH_STATE'] + '.looks')
    n = int(looks.read_text()) if looks.exists() else 0
    looks.write_text(str(n + 1))
    if isinstance(state, list):  # one answer for each look, the last one for good
        state = state[min(n, len(state) - 1)]
    print(json.dumps({'workflow_runs': [row for rows in state.values() for row in rows]}))
'''


def sh(root, *args):
    done = prove.children.run(['git', *args], cwd=root, timeout=60)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def commit(root, files, message='change'):
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text)
    sh(root, 'add', '-A')
    sh(root, 'commit', '-qm', message)
    return sh(root, 'rev-parse', 'HEAD')


@pytest.fixture
def world(tmp_path, monkeypatch):
    for name in list(os.environ):
        if name.startswith('GIT_'):
            monkeypatch.delenv(name)
    for key, value in {'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_COUNT': '2', 'GIT_CONFIG_KEY_0': 'user.name',
                       'GIT_CONFIG_VALUE_0': 't', 'GIT_CONFIG_KEY_1': 'user.email', 'GIT_CONFIG_VALUE_1': 't@example.invalid'}.items():
        monkeypatch.setenv(key, value)
    sh(tmp_path, 'init', '-q', '--bare', '-b', 'main', 'server')
    sh(tmp_path, 'clone', '-q', 'server', 'work')
    root = tmp_path / 'work'
    sh(root, 'checkout', '-q', '-B', 'main')
    commit(root, {'code.py': '1'})
    sh(root, 'push', '-q', 'origin', 'main')
    tools = tmp_path / 'bin'
    tools.mkdir()
    (tools / 'gh').write_text(GH)
    (tools / 'gh').chmod(0o755)
    monkeypatch.setenv('PATH', f"{tools}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv('GH_STATE', str(tmp_path / 'gh.json'))
    (tmp_path / 'gh.json').write_text('{}')
    return root


def says(root, sha, tests='success', hooks='success', **changes):
    """What GitHub shows for a commit."""
    def row(conclusion, number, more=()):
        return {'run_attempt': 1, 'conclusion': conclusion, 'id': number, 'event': 'push', 'head_branch': f'proof/{sha}',
                'head_sha': sha, 'status': 'completed' if conclusion else 'in_progress',
                'html_url': f'https://example.invalid/{number}'} | dict(more)
    folder = '.github/workflows/'
    state = {'tests.yml': [row(tests, 10, {'path': folder + 'tests.yml', **changes})],
             'pre-commit-commits.yml': [row(hooks, 11, {'path': folder + 'pre-commit-commits.yml'})]}
    (root.parent / 'gh.json').write_text(json.dumps(state))
    return state


def server(root):
    return dict(reversed(line.split('\t')) for line in sh(root, 'ls-remote', '--heads', 'origin').splitlines())


def attempt(root, capsys, name='HEAD', wait=0):
    code = prove.main([name, '--wait', str(wait), '--every', '0'], root)
    out = capsys.readouterr()
    return code, out.out + out.err


def test_a_green_commit_becomes_main(world, capsys):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    code, said = attempt(world, capsys)
    assert code == 0 and f'main is {sha[:12]}, proved by' in said
    assert server(world) == {'refs/heads/main': sha}
    assert attempt(world, capsys) == (0, f'main already holds {sha[:12]}\n')


@pytest.mark.parametrize('conclusion', ['failure', 'cancelled', 'timed_out', 'skipped', 'action_required'])
def test_any_other_end_leaves_main_alone(world, capsys, conclusion):
    before = server(world)['refs/heads/main']
    sha = commit(world, {'code.py': '2'})
    says(world, sha, tests=conclusion)
    code, said = attempt(world, capsys)
    assert code == 1 and f'tests.yml attempt 1 ended {conclusion} (shard 3/12)' in said
    assert server(world) == {'refs/heads/main': before, f'refs/heads/proof/{sha}': sha}


@pytest.mark.parametrize('changes', [
    {'head_sha': '0' * 40}, {'head_branch': 'main'}, {'event': 'pull_request'}, {'status': 'queued', 'conclusion': ''},
    {'path': '.github/workflows/pages.yml'},
])
def test_a_green_run_of_something_else_does_not_count(world, capsys, changes):
    before = server(world)['refs/heads/main']
    sha = commit(world, {'code.py': '2'})
    says(world, sha, **changes)
    code, said = attempt(world, capsys)
    assert code == 1 and 'no result within' in said and 'tests.yml' in said
    assert server(world)['refs/heads/main'] == before


def test_every_workflow_must_have_run(world, capsys):
    sha = commit(world, {'code.py': '2'})
    state = says(world, sha)
    del state['tests.yml']
    (world.parent / 'gh.json').write_text(json.dumps(state))
    code, said = attempt(world, capsys)
    assert code == 1 and 'tests.yml: not started' in said


@pytest.mark.parametrize('newer', [{'id': 12}, {'run_attempt': 2}])
@pytest.mark.parametrize('later, lands', [('failure', False), ('success', True)])
def test_the_newest_run_and_attempt_decide(world, capsys, newer, later, lands):
    sha = commit(world, {'code.py': '2'})
    state = says(world, sha, tests='success' if later == 'failure' else 'failure')
    state['tests.yml'].insert(1, state['tests.yml'][0] | newer | {'conclusion': later})
    (world.parent / 'gh.json').write_text(json.dumps(state))
    code, _ = attempt(world, capsys)
    assert (code == 0) == lands and (server(world)['refs/heads/main'] == sha) == lands


def test_a_check_started_again_is_waited_for(world, capsys):
    """Green in one look and running again in the next: the old attempt proves nothing."""
    sha = commit(world, {'code.py': '2'})
    green = says(world, sha)
    again = json.loads(json.dumps(green))
    again['pre-commit-commits.yml'][0].update(run_attempt=2, status='in_progress', conclusion=None)
    red = json.loads(json.dumps(again))
    red['pre-commit-commits.yml'][0].update(status='completed', conclusion='failure')
    (world.parent / 'gh.json').write_text(json.dumps([green, again, red]))
    code, said = attempt(world, capsys, wait=30)
    assert code == 1 and 'pre-commit-commits.yml attempt 2 ended failure' in said
    assert server(world)['refs/heads/main'] != sha


@pytest.mark.parametrize('looks, lands', [(3, False), (4, True)])
def test_a_check_started_again_around_the_push(world, capsys, looks, lands):
    """Two looks are green, the third comes directly before the push and the fourth directly after it."""
    sha = commit(world, {'code.py': '2'})
    green = says(world, sha)
    again = json.loads(json.dumps(green))
    again['tests.yml'][0].update(run_attempt=2, status='in_progress', conclusion=None)
    (world.parent / 'gh.json').write_text(json.dumps([green] * (looks - 1) + [again]))
    code, said = attempt(world, capsys)
    assert code == 1 and (server(world)['refs/heads/main'] == sha) == lands
    assert ('started again around the push' in said) == lands


def test_a_stop_after_the_push_still_owes_the_last_look(world, capsys, monkeypatch):
    sha = commit(world, {'code.py': '2'})
    green = says(world, sha)
    after_push = prove.after_push
    monkeypatch.setattr(prove, 'after_push', lambda *a: (_ for _ in ()).throw(KeyboardInterrupt))
    with pytest.raises(KeyboardInterrupt):
        attempt(world, capsys)
    monkeypatch.setattr(prove, 'after_push', after_push)
    assert server(world)['refs/heads/main'] == sha
    says(world, sha, run_attempt=2, status='in_progress', conclusion=None)
    code, said = attempt(world, capsys)
    assert code == 1 and 'tests.yml: https://example.invalid/10' in said
    assert server(world)[f'refs/heads/proof/{sha}'] == sha
    says(world, sha, run_attempt=2)  # green again, but it did run again, so that is said once
    code, said = attempt(world, capsys)
    assert code == 1 and 'started again around the push' in said
    assert attempt(world, capsys)[0] == 0 and server(world) == {'refs/heads/main': sha}
    assert not list((world / '.git').glob('prove-*'))


@pytest.mark.skipif(os.geteuid() == 0, reason='root writes to a read-only folder')
def test_a_git_that_cannot_write_is_told_and_resumed(world, capsys):
    before = server(world)['refs/heads/main']
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    move = world.parent / 'mover'
    sh(world.parent, 'clone', '-q', 'server', 'mover')
    commit(move, {'side.py': '1'})
    sh(move, 'push', '-q', 'origin', 'HEAD:refs/heads/side')
    folders = [world / '.git', *(p for p in (world / '.git').rglob('*') if p.is_dir())]
    for folder in folders:
        folder.chmod(0o500)
    try:
        code, said = attempt(world, capsys)
    finally:
        for folder in folders:
            folder.chmod(0o700)
    assert code == 1 and 'not proved:' in said and 'denied' in said.lower()
    assert server(world)['refs/heads/main'] == before
    assert attempt(world, capsys)[0] == 0 and server(world)['refs/heads/main'] == sha


def test_a_quick_green_rerun_around_the_push_is_told(world, capsys):
    sha = commit(world, {'code.py': '2'})
    green = says(world, sha)
    again = says(world, sha, run_attempt=2)
    (world.parent / 'gh.json').write_text(json.dumps([green] * 3 + [again]))
    code, said = attempt(world, capsys)
    assert code == 1 and 'started again around the push' in said and server(world)['refs/heads/main'] == sha


def test_a_stuck_call_leaves_no_child(world, capsys, monkeypatch):
    commit(world, {'code.py': '2'})
    pid = world.parent / 'pid'
    (world.parent / 'bin/gh').write_text(f'#!/bin/sh\nsleep 600 &\necho $! > {pid}\nwait\n')
    monkeypatch.setattr(prove, 'CALL', 5)
    code, said = attempt(world, capsys)
    assert code == 1 and 'gh api' in said and 'no answer within 5 s' in said
    state = Path('/proc', pid.read_text().strip(), 'stat')
    assert not state.exists() or state.read_text().rpartition(')')[2].split()[0] == 'Z'


def test_a_check_that_never_started_gets_a_new_push(world, capsys, monkeypatch):
    sha = commit(world, {'code.py': '2'})
    sh(world, 'push', '-q', 'origin', f'{sha}:refs/heads/proof/{sha}')
    whole = says(world, sha)
    (world.parent / 'gh.json').write_text(json.dumps([{'tests.yml': whole['tests.yml']}, whole]))
    git, pushes = prove.git, []
    monkeypatch.setattr(prove, 'git', lambda root, *a, **o: (a[0] == 'push' and pushes.append(a[-1]), git(root, *a, **o))[1])
    assert attempt(world, capsys)[0] == 0
    assert pushes[:2] == [f':refs/heads/proof/{sha}', f'{sha}:refs/heads/proof/{sha}']


def test_a_branch_that_stays_does_not_hide_the_landing(world, capsys, monkeypatch):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    git = prove.git

    def offline(root, *args, **options):
        if args[0] == 'push' and args[-1].startswith(':'):
            raise prove.Refused('git push: could not read from remote repository')
        return git(root, *args, **options)
    monkeypatch.setattr(prove, 'git', offline)
    code, said = attempt(world, capsys)
    assert code == 0 and f'main is {sha[:12]}' in said and 'is still there' in said
    assert server(world)['refs/heads/main'] == sha


def move_main(root):
    other = root.parent / 'other'
    if not other.exists():
        sh(root.parent, 'clone', '-q', 'server', 'other')
    sh(other, 'pull', '-q')
    sha = commit(other, {'theirs.py': '1'})
    sh(other, 'push', '-q', 'origin', 'HEAD:main')
    return sha


def test_a_moved_main_asks_for_a_merge(world, capsys):
    commit(world, {'code.py': '2'})
    theirs = move_main(world)
    code, said = attempt(world, capsys)
    assert code == 1 and 'git merge origin/main' in said
    assert server(world) == {'refs/heads/main': theirs}


@pytest.mark.parametrize('moment', ['during the wait', 'between two reads', 'at the push'])
def test_main_moving_meanwhile_is_kept(world, capsys, monkeypatch, moment):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    if moment == 'during the wait':
        wait, theirs = prove.wait, []
        monkeypatch.setattr(prove, 'wait', lambda *a: (theirs.append(move_main(world)), wait(*a))[1])
    elif moment == 'between two reads':
        look, theirs, looks = prove.remote, [], []

        def raced_read(root, *refs):
            looks.append(refs)
            if len(looks) == 2:  # the read after the wait
                theirs.append(move_main(world))
            return look(root, *refs)
        monkeypatch.setattr(prove, 'remote', raced_read)
    else:
        git, theirs = prove.git, []

        def raced(root, *args, **options):
            if args[0] == 'push' and args[-1].endswith(prove.MAIN):
                theirs.append(move_main(world))
            return git(root, *args, **options)
        monkeypatch.setattr(prove, 'git', raced)
    code, said = attempt(world, capsys)
    assert code == 1 and server(world)['refs/heads/main'] == theirs[0], said
    assert f'main is at {theirs[0][:12]}' in said and 'git merge origin/main' in said


@pytest.mark.parametrize('stop', ['before the push', 'after the push', 'at the clean-up'])
def test_a_stopped_proof_goes_on(world, capsys, monkeypatch, stop):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    git = prove.git

    def stopped(root, *args, **options):
        to_main = args[0] == 'push' and args[-1] == f'{sha}:{prove.MAIN}'
        cleaning = args[0] == 'push' and args[-1] == f':refs/heads/proof/{sha}'
        if (stop == 'before the push' and to_main) or (stop == 'at the clean-up' and cleaning):
            raise KeyboardInterrupt
        done = git(root, *args, **options)
        if stop == 'after the push' and to_main:
            raise KeyboardInterrupt
        return done
    monkeypatch.setattr(prove, 'git', stopped)
    with pytest.raises(KeyboardInterrupt):
        attempt(world, capsys)
    assert (server(world)['refs/heads/main'] == sha) == (stop != 'before the push')
    assert server(world)[f'refs/heads/proof/{sha}'] == sha
    monkeypatch.setattr(prove, 'git', git)
    assert attempt(world, capsys)[0] == 0
    assert server(world) == {'refs/heads/main': sha}


def test_a_lost_answer_is_read_back(world, capsys, monkeypatch):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    git = prove.git

    def lost(root, *args, **options):
        done = git(root, *args, **options)
        if args[0] == 'push' and args[-1] == f'{sha}:{prove.MAIN}':
            done.returncode, done.stderr = 128, 'the remote end hung up unexpectedly'
        return done
    monkeypatch.setattr(prove, 'git', lost)
    assert attempt(world, capsys)[0] == 0 and server(world) == {'refs/heads/main': sha}


def test_records_go_straight_to_main_and_code_does_not(world, capsys):
    sha = commit(world, {'todo/plan.md': 'x', 'docs/reviews/a.md': 'y', 'docs/phase-runs/b.md': 'z'})
    code, said = attempt(world, capsys)
    assert code == 0 and 'only plans and records' in said and server(world) == {'refs/heads/main': sha}
    commit(world, {'todo/plan.md': 'x2', 'docs/icons.md': 'rules that tests read'})
    assert attempt(world, capsys)[0] == 1 and server(world)['refs/heads/main'] == sha


def test_a_renamed_file_is_code(world, capsys):
    before = server(world)['refs/heads/main']
    (world / 'todo').mkdir()
    shutil.move(world / 'code.py', world / 'todo/code.py')
    commit(world, {})
    assert attempt(world, capsys)[0] == 1 and server(world)['refs/heads/main'] == before


def test_a_failing_gh_is_not_green(world, capsys, monkeypatch):
    before = server(world)['refs/heads/main']
    commit(world, {'code.py': '2'})
    (world.parent / 'bin/gh').write_text('#!/bin/sh\necho "HTTP 401" >&2\nexit 1\n')
    code, said = attempt(world, capsys)
    assert code == 1 and 'HTTP 401' in said and server(world)['refs/heads/main'] == before


def test_no_guide_pushes_code_another_way():
    import re
    root = SCRIPT.parents[1]
    for name in ('README.md', 'AGENTS.md', 'docs/unattended-prompt.md', 'docs/codex-runner-prompt.md'):
        text = (root / name).read_text(encoding='utf-8')
        assert 'python3 scripts/prove.py HEAD' in text, name
        assert not re.search(r'git push[^`\n]*\bmain\b', text), name
