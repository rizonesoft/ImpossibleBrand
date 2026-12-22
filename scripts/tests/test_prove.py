"""prove.py against a real local remote. Only the GitHub CLI is simulated."""
import importlib.util
import json
import os
import shutil
import subprocess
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
    assert a[:2] == ['run', 'list'] and a[a.index('--event') + 1] == 'push'
    print(json.dumps(state.get(a[a.index('--workflow') + 1], [])))
'''


def sh(root, *args):
    return subprocess.run(['git', *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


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
        return {'attempt': 1, 'conclusion': conclusion, 'databaseId': number, 'event': 'push', 'headBranch': f'proof/{sha}',
                'headSha': sha, 'status': 'completed' if conclusion else 'in_progress', 'url': f'https://example.invalid/{number}'} | dict(more)
    state = {'tests.yml': [row(tests, 10, changes)], 'pre-commit-commits.yml': [row(hooks, 11)]}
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
    {'headSha': '0' * 40}, {'headBranch': 'main'}, {'event': 'pull_request'}, {'status': 'queued', 'conclusion': ''},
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


@pytest.mark.parametrize('later, lands', [('failure', False), ('success', True)])
def test_the_newest_run_decides(world, capsys, later, lands):
    sha = commit(world, {'code.py': '2'})
    state = says(world, sha, tests='success' if later == 'failure' else 'failure')
    state['tests.yml'].insert(1, state['tests.yml'][0] | {'databaseId': 12, 'conclusion': later})
    (world.parent / 'gh.json').write_text(json.dumps(state))
    code, _ = attempt(world, capsys)
    assert (code == 0) == lands and (server(world)['refs/heads/main'] == sha) == lands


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


@pytest.mark.parametrize('moment', ['during the wait', 'at the push'])
def test_main_moving_meanwhile_is_kept(world, capsys, monkeypatch, moment):
    sha = commit(world, {'code.py': '2'})
    says(world, sha)
    if moment == 'during the wait':
        wait, theirs = prove.wait, []
        monkeypatch.setattr(prove, 'wait', lambda *a: (theirs.append(move_main(world)), wait(*a))[1])
    else:
        git, theirs = prove.git, []

        def raced(root, *args, **options):
            if args[0] == 'push' and args[-1].endswith(prove.MAIN):
                theirs.append(move_main(world))
            return git(root, *args, **options)
        monkeypatch.setattr(prove, 'git', raced)
    code, said = attempt(world, capsys)
    assert code == 1 and server(world)['refs/heads/main'] == theirs[0], said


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
