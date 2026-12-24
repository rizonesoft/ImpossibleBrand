"""The shards hold the whole suite once, and a gap in what ran is refused."""
import importlib.util
import json
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('test_shards_tool', ROOT / 'scripts/test_shards.py')
shards = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shards)


@pytest.mark.parametrize('count', range(1, len(shards.files(ROOT)) + 1))
def test_every_file_is_in_exactly_one_shard(count):
    names = shards.files(ROOT)
    parts = shards.split(names, count, shards.times(ROOT))
    assert len(parts) == count and all(parts)
    assert sorted(name for part in parts for name in part) == names


def test_files_below_a_folder_are_found(tmp_path):
    for name in ('tests/test_a.py', 'tests/deep/test_b.py', 'scripts/tests/c_test.py', 'tests/helper.py'):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text('def test_x():\n    pass\n')
    assert shards.files(tmp_path) == ['scripts/tests/c_test.py', 'tests/deep/test_b.py', 'tests/test_a.py']
    assert {test.split('::')[0] for test in shards.collected(tmp_path)} == set(shards.files(tmp_path))


def test_long_files_do_not_share_a_shard():
    names = [f'tests/test_{letter}.py' for letter in 'abcdef']
    parts = shards.split(names, 3, dict(zip(names, (90, 5, 4, 80, 3, 70))))
    assert sorted(len({names[0], names[3], names[5]} & set(part)) for part in parts) == [1, 1, 1]


@pytest.mark.parametrize('text', ['0/3', '4/3', '1/0', '1', 'a/b', '-1/3', '1/3/5', ''])
def test_an_unknown_shard_is_refused(text, capsys):
    assert shards.main(['files', text] if not text.startswith('-') else ['files', '--', text]) == 2
    assert 'refused' in capsys.readouterr().err


def test_more_shards_than_files_is_refused(capsys):
    assert shards.main(['files', '1/9999']) == 2


def report(number, count, *tests, codes=None):
    return {'shard': [number, count], 'seconds': {}, 'codes': codes or {}, 'tests': [list(test) for test in tests]}


A, B = ('tests/test_a.py::a', 'passed', '', 'call'), ('tests/test_b.py::b', 'passed', '', 'call')
C = ('tests/test_b.py::c', 'skipped', 'no tool', 'setup')
SUITE = {A[0], B[0], C[0]}
ALLOWED = {C[0]: {'host': 'the tool', 'reason': 'no tool'}}


def test_a_whole_suite_is_accepted():
    assert shards.judge([report(1, 1, A, B, C)], SUITE, ALLOWED) == []
    assert shards.judge([report(1, 2, A), report(2, 2, B, C)], SUITE, ALLOWED) == []


@pytest.mark.parametrize('reports, allowed, said', [
    ([], ALLOWED, 'no shard reported'),
    ([report(1, 2, A, B, C)], ALLOWED, 'shard 2 reported 0 times'),
    ([report(1, 2, A), report(1, 2, A), report(2, 2, B, C)], ALLOWED, 'shard 1 reported 2 times'),
    ([report(1, 2, A), report(2, 3, B, C)], ALLOWED, 'the shards disagree'),
    ([report(1, 2, A), report(2, 2, B)], {}, f'never ran: {C[0]}'),
    ([report(1, 2, A), report(2, 2, A, B, C)], ALLOWED, f'ran 2 times: {A[0]}'),
    ([report(1, 1, A, A, B, C)], ALLOWED, f'ran 2 times: {A[0]}'),
    ([report(1, 1, A, B, C)], {}, f'skipped: {C[0]}: no tool'),
    ([report(1, 1, A, B, (C[0], 'skipped', 'a broken fixture', 'setup'))], ALLOWED, f'skipped: {C[0]}: a broken fixture'),
    ([report(1, 1, A, B, (C[0], 'passed', '', 'call'))], ALLOWED, f'names a test that ran: {C[0]}'),
    ([report(1, 1, (A[0], 'failed', '', 'call'), B, C)], ALLOWED, f'failed: {A[0]}'),
    ([report(1, 1, A, (A[0], 'failed', '', 'teardown'), B, C)], ALLOWED, f'failed: {A[0]}'),
    ([report(1, 1, A, B, C, codes={'tests/test_a.py': 2})], ALLOWED, 'tests/test_a.py: pytest ended with 2'),
    ([report(1, 1, A, B, C, ('tests/x.py::y', 'passed', '', 'call'))], ALLOWED, 'not in the suite: tests/x.py::y'),
])
def test_a_gap_is_refused(reports, allowed, said):
    assert any(said in line for line in shards.judge(reports, SUITE, allowed))


def test_a_run_and_its_check(tmp_path, capsys):
    """Two real shards of a small suite: a pass, a failure, a broken teardown and a skip."""
    (tmp_path / 'tests').mkdir()
    (tmp_path / 'scripts/tests').mkdir(parents=True)
    one = 'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        for n in range(3):\n            with self.subTest(n=n):\n                self.assertLess(n, LIMIT)\n'
    (tmp_path / 'tests/test_one.py').write_text('LIMIT = 3\n' + one)
    two = tmp_path / 'scripts/tests/test_two.py'
    two.write_text('import pytest\n@pytest.mark.skip(reason="no tool")\ndef test_b():\n    pass\n')
    skips = tmp_path / shards.SKIPS
    skips.write_text(json.dumps({'scripts/tests/test_two.py::test_b': {'host': 'the tool', 'reason': 'Skipped: no tool'}}))
    out = tmp_path / 'reports'
    assert [shards.main(['run', f'{k}/2', '--out', str(out)], tmp_path) for k in (1, 2)] == [0, 0]
    assert shards.main(['check', str(out)], tmp_path) == 0
    assert '2 tests in 2 shards, 0 problems' in capsys.readouterr().out
    skips.write_text(json.dumps({'scripts/tests/test_two.py::test_b': {'host': ' ', 'reason': 'Skipped: no tool'}}))
    assert shards.main(['check', str(out)], tmp_path) == 2
    two.write_text('import pytest\n@pytest.fixture\ndef broken():\n    yield\n    assert 0, "teardown"\ndef test_b(broken):\n    pass\n')
    skips.write_text('{}')
    shutil.rmtree(out)
    assert sorted(shards.main(['run', f'{k}/2', '--out', str(out)], tmp_path) for k in (1, 2)) == [0, 1]
    assert shards.main(['check', str(out)], tmp_path) == 1
    assert 'failed: scripts/tests/test_two.py::test_b' in capsys.readouterr().out
    (tmp_path / 'tests/test_one.py').write_text('LIMIT = 1\n' + one)
    two.write_text('def test_b():\n    pass\n')
    assert sorted(shards.main(['run', f'{k}/2', '--out', str(out)], tmp_path) for k in (1, 2)) == [0, 1]
    assert shards.main(['check', str(out)], tmp_path) == 1
    said = capsys.readouterr().out
    assert 'failed: tests/test_one.py::T::test_a' in said and ' times: ' not in said


def test_the_workflow_runs_every_shard():
    import yaml
    jobs = yaml.safe_load((ROOT / '.github/workflows/tests.yml').read_text())['jobs']
    named = jobs['shard']['strategy']['matrix']['shard']
    assert named == [f'{k}/{len(named)}' for k in range(1, len(named) + 1)]
    assert jobs['suite']['needs'] == 'shard' and jobs['suite']['if'] == 'always()'
    for job in jobs.values():
        assert job['timeout-minutes'] and any('upload-artifact' in step.get('uses', '') and step['if'] == 'always()'
                                              for step in job['steps'])


@pytest.mark.parametrize('job, folder', [('shard', '/tmp/shard'), ('suite', '/tmp/judge')])
def test_a_job_records_every_step(job, folder):
    import yaml
    steps = yaml.safe_load((ROOT / '.github/workflows/tests.yml').read_text())['jobs'][job]['steps']
    record, = [i for i, step in enumerate(steps) if '${{ toJSON(steps) }}' in str(step.get('env'))]
    assert steps[record]['if'] == 'always()' and all(step.get('id') for step in steps[:record])
    assert f'>> {folder}/' in steps[record]['run'] and steps[record + 1]['with']['path'] == folder
    assert all(f'tee -a {folder}/' in step['run'] for step in steps[:record])
    assert 'pkill -KILL -u tester' in steps[record]['run'] and '! -type f ! -type d' in steps[record]['run']


def test_the_workflows_of_a_proof_pin_their_actions():
    import re
    for name in ('tests', 'pre-commit-commits'):
        used = re.findall(r'uses: (\S+)', (ROOT / f'.github/workflows/{name}.yml').read_text())
        assert all(re.fullmatch(r'[\w./-]+@[0-9a-f]{40}', action) for action in used), name


@pytest.mark.parametrize('job, folder', [('shard', '/tmp/shard'), ('suite', '/tmp/judge')])
def test_a_proof_can_run_again_when_its_branch_is_gone(job, folder, tmp_path):
    import os
    import yaml
    steps = yaml.safe_load((ROOT / '.github/workflows/tests.yml').read_text())['jobs'][job]['steps']
    script, = [step['run'] for step in steps if step.get('id') == 'checkout']
    env = {**{k: v for k, v in os.environ.items() if not k.startswith('GIT_')}, 'HOME': str(tmp_path),
           'GIT_CONFIG_NOSYSTEM': '1', 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@example.invalid',
           'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@example.invalid'}

    def run(*args, cwd):
        done = shards.children.run(args, cwd=cwd, env=env, timeout=60)
        assert done.returncode == 0, done.stderr
        return done.stdout.strip()
    server, work, log = tmp_path / 'owner/repo', tmp_path / 'work', tmp_path / 'log'
    for path in (server, work, log):
        path.mkdir(parents=True)
    run('git', 'init', '-q', '-b', 'main', cwd=server)
    run('git', 'commit', '-q', '--allow-empty', '-m', 'the proved commit', cwd=server)
    sha = run('git', 'rev-parse', 'HEAD', cwd=server)
    run('git', 'commit', '-q', '--allow-empty', '-m', 'main went on', cwd=server)
    env |= {'GITHUB_REPOSITORY': 'owner/repo', 'GITHUB_SHA': sha, 'GITHUB_REF': f'refs/heads/proof/{sha}',
            'GIT_CONFIG_COUNT': '1', 'GIT_CONFIG_KEY_0': f'url.{tmp_path}/.insteadOf', 'GIT_CONFIG_VALUE_0': 'https://github.com/'}
    run('bash', '-eo', 'pipefail', '-c', script.replace(folder, str(log)), cwd=work)
    assert run('git', 'rev-parse', 'HEAD', cwd=work) == sha


GOOD = {'host': 'the tool', 'reason': 'Skipped: no tool'}


@pytest.mark.parametrize('text, said', [
    ('{', 'not readable as JSON'), ('[]', 'holds one object'), ('null', 'holds one object'),
    *((json.dumps({'t.py::a': entry}), f't.py::a: "{field}"') for entry, field in (
        ('the tool', 'host'), (None, 'host'), ({**GOOD, 'host': None}, 'host'), ({**GOOD, 'host': ' '}, 'host'),
        ({**GOOD, 'reason': None}, 'reason'), ({**GOOD, 'reason': 3}, 'reason'), ({'host': 'the tool'}, 'reason')))])
def test_a_malformed_skip_list_is_refused_in_words(text, said, tmp_path, capsys):
    (tmp_path / shards.SKIPS).parent.mkdir()
    (tmp_path / shards.SKIPS).write_text(text)
    assert shards.main(['check', str(tmp_path / 'reports')], tmp_path) == 2
    assert said in capsys.readouterr().err


def test_a_report_that_was_cut_short_is_refused_in_words(tmp_path, capsys):
    (tmp_path / 'shard-1-of-1.json').write_text('{"shard": [1,')
    assert shards.main(['check', str(tmp_path)], tmp_path) == 2
    assert 'shard-1-of-1.json: not readable as JSON' in capsys.readouterr().err
