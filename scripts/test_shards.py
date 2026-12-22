"""Run the whole test suite in shards, and prove afterwards that together they ran all of it.

    python3 scripts/test_shards.py files 2/12              the test files of one shard
    python3 scripts/test_shards.py run 2/12 --out reports  run them, one pytest each, and write reports/shard-2-of-12.json
    python3 scripts/test_shards.py check reports           collect the suite afresh and judge every report

A file goes whole to one shard, by the seconds in tests/test-times.json. `check` refuses a shard that is missing or
present twice, a test that no report holds or that ran twice, a failure, and a skip that tests/allowed-skips.json does
not name with the same reason; an entry there that no longer skips is refused too. `run` also serves pytest as a plugin, which records each test id."""
import argparse
import json
import os
import re
import statistics
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import children  # noqa: E402
FOLDERS = ('tests', 'scripts/tests')
TIMES = 'tests/test-times.json'
SKIPS = 'tests/allowed-skips.json'
RECORD = 'TEST_SHARD_RECORD'


class Refused(ValueError):
    pass


def pytest_runtest_logreport(report):
    """The plugin half: one line for each phase that decides a test."""
    if path := os.environ.get(RECORD):
        if report.when == 'call' or report.outcome != 'passed':
            reason = str(report.longrepr[2]) if report.skipped and isinstance(report.longrepr, tuple) else ''
            when = 'subtest' if hasattr(report, 'context') else report.when  # pytest reports each subtest as a call
            with open(path, 'a', encoding='utf-8') as out:
                print(json.dumps([report.nodeid, report.outcome, reason, when]), file=out)


def files(root):
    """What pytest collects by its default names, folders below included."""
    return sorted({path.relative_to(root).as_posix() for folder in FOLDERS for name in ('test_*.py', '*_test.py')
                   for path in (root / folder).rglob(name)})


def times(root):
    path = root / TIMES
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


def shard(text):
    match = re.fullmatch(r'([1-9][0-9]*)/([1-9][0-9]*)', text)
    if not match or int(match[1]) > int(match[2]):
        raise Refused(f'{text}: a shard is <k>/<n> with 1 <= k <= n')
    return int(match[1]), int(match[2])


def split(names, count, seconds):
    """The files of every shard: the longest file first, each to the shard with the least work so far."""
    if count > len(names):
        raise Refused(f'{count} shards for {len(names)} test files would leave one empty')
    usual = statistics.median(seconds.values()) if seconds else 1
    shards = [[0, index, []] for index in range(count)]
    for name in sorted(names, key=lambda n: (-seconds.get(n, usual), n)):
        least = min(shards)
        least[0] += max(1, seconds.get(name, usual))  # so that no empty shard ties with a filled one
        least[2].append(name)
    return [sorted(chosen) for _, _, chosen in sorted(shards, key=lambda s: s[1])]


def pytest(root, *args, env=None):
    path = os.pathsep.join([str(ROOT / 'scripts'), *filter(None, [os.environ.get('PYTHONPATH')])])
    return children.run([sys.executable, '-m', 'pytest', *args], cwd=root, capture=False,
                        env={**os.environ, 'PYTHONPATH': path, **(env or {})})


def run(root, number, count, out):
    out.mkdir(parents=True, exist_ok=True)
    record = out.resolve() / f'shard-{number}-of-{count}.jsonl'
    record.unlink(missing_ok=True)
    spent, codes = {}, {}
    for name in split(files(root), count, times(root))[number - 1]:
        started = time.monotonic()
        print(f'== {name}', flush=True)
        codes[name] = pytest(root, '-q', '-rs', '--durations=5', '-p', 'test_shards', name,
                             env={RECORD: str(record)}).returncode
        spent[name] = round(time.monotonic() - started, 1)
    tests = [json.loads(line) for line in record.read_text(encoding='utf-8').splitlines()] if record.exists() else []
    record.unlink(missing_ok=True)
    report = {'shard': [number, count], 'seconds': spent, 'codes': codes, 'tests': tests}
    record.with_suffix('.json').write_text(json.dumps(report, indent=1) + '\n', encoding='utf-8')
    return int(any(codes.values()))


def collected(root):
    done = children.run([sys.executable, '-m', 'pytest', '-q', '--collect-only', *FOLDERS], cwd=root)
    if done.returncode:
        raise Refused('the suite cannot be collected:\n' + done.stdout[-2000:])
    return {line for line in done.stdout.splitlines() if '::' in line}


def judge(reports, suite, allowed):
    """Every reason why these reports do not prove the suite, in words."""
    problems = []
    if not reports:
        return ['no shard reported']
    counts = {report['shard'][1] for report in reports}
    if len(counts) != 1:
        return [f'the shards disagree on their number: {sorted(counts)}']
    seen = Counter(report['shard'][0] for report in reports)
    for number in range(1, counts.pop() + 1):
        if seen[number] != 1:
            problems.append(f"shard {number} reported {seen[number]} times")
    ran, skipped, bad = Counter(), {}, set()
    for report in reports:
        for name, code in report['codes'].items():
            if code:
                problems.append(f'{name}: pytest ended with {code}')
        for test, outcome, reason, when in report['tests']:
            if outcome == 'skipped':
                skipped[test] = reason
            elif outcome != 'passed':
                bad.add(test)
            ran[test] += when in ('call', 'setup')  # one of them decides a test: a set-up is kept only when it skips or fails
    problems += [f'failed: {test}' for test in sorted(bad)]
    problems += [f'never ran: {test}' for test in sorted(suite - ran.keys())]
    problems += [f'ran {n} times: {test}' for test, n in sorted(ran.items()) if n > 1]
    problems += [f'not in the suite: {test}' for test in sorted(ran.keys() - suite)]
    problems += [f'skipped: {test}: {reason}' for test, reason in sorted(skipped.items())
                 if test not in allowed or allowed[test]['reason'] != reason]
    problems += [f'{SKIPS} names a test that ran: {test}' for test in sorted(allowed.keys() - skipped.keys())]
    return problems


def load(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except ValueError as error:  # cut short, or not UTF-8
        raise Refused(f'{path}: not readable as JSON: {error}') from None


def allowed_skips(root):
    allowed = load(root / SKIPS) if (root / SKIPS).exists() else {}
    if not isinstance(allowed, dict):
        raise Refused(f'{SKIPS}: holds one object, from the id of a test to its host and reason')
    for test, entry in allowed.items():
        for field in ('host', 'reason'):
            value = entry.get(field) if isinstance(entry, dict) else None
            if not isinstance(value, str) or not value.strip():
                raise Refused(f'{SKIPS}: {test}: "{field}" is missing or no text; every entry names the host its test '
                              'needs and the reason pytest gives')
    return allowed


def check(root, folder):
    reports = [load(path) for path in sorted(folder.rglob('shard-*-of-*.json'))]
    allowed = allowed_skips(root)
    suite = collected(root)
    problems = judge(reports, suite, allowed)
    for line in problems[:200]:
        print(line)
    spent = {name: seconds for report in reports for name, seconds in report['seconds'].items()}
    print(json.dumps(dict(sorted(spent.items())), indent=1))
    print(f'{len(suite)} tests in {len(reports)} shards, {len(problems)} problems')
    return int(bool(problems))


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('files', 'run'):
        command = commands.add_parser(name)
        command.add_argument('shard')
        if name == 'run':
            command.add_argument('--out', type=Path, required=True)
    commands.add_parser('check').add_argument('reports', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'check':
            return check(root, args.reports)
        number, count = shard(args.shard)
        if args.command == 'run':
            return run(root, number, count, args.out)
        print('\n'.join(split(files(root), count, times(root))[number - 1]))
        return 0
    except Refused as error:
        print(f'refused: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    children.stop_on_signals()
    sys.exit(main())
