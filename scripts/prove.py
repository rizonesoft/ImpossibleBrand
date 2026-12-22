"""Prove a commit on GitHub, then put that same commit on main.

    python3 scripts/prove.py HEAD

Pushes the commit to proof/<sha>, waits for its workflows there, and fast-forwards main to it when the latest attempt
of each is green. A red, cancelled, missing or late result leaves main alone, names the failed jobs and keeps the
branch for a rerun on GitHub. Stopped at any point, run it again: it reads both branches back and goes on from there.
It counts only the newest attempt of each check, and looks directly before and after the push. GitHub has no push that
depends on a check, so a check restarted in between is reported after the push; main runs the whole suite again anyway.
A commit that changes only plans and review records goes straight to main, where the hook checks run on it."""
import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = 'rizonesoft/ImpossibleBrand'
WORKFLOWS = tuple(f'.github/workflows/{name}.yml' for name in ('pre-commit-commits', 'tests'))
RECORDS = ('todo/', 'docs/reviews/', 'docs/phase-runs/')
MAIN = 'refs/heads/main'
WAIT, EVERY, CALL = 3 * 3600, 60, 600  # seconds: for GitHub's result, between two looks, for one git or gh


class Refused(Exception):
    pass


def run(*args, root, ok=(0,)):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_') or k.startswith('GIT_CONFIG_')}
    child = subprocess.Popen(args, cwd=root, env={**env, 'GIT_TERMINAL_PROMPT': '0', 'GH_PROMPT_DISABLED': '1'},
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                             start_new_session=True)
    try:
        out, err = child.communicate(timeout=CALL)
    except BaseException as error:  # git's own helpers end with it, whatever stopped the wait
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        child.communicate()
        if isinstance(error, subprocess.TimeoutExpired):
            raise Refused(f"{' '.join(args[:3])}: no answer within {CALL} s") from None
        raise
    if child.returncode not in ok:
        raise Refused(f"{' '.join(args[:3])}: {(err or out).strip()[-600:]}")
    return subprocess.CompletedProcess(args, child.returncode, out, err)


def git(root, *args, ok=(0,)):
    return run('git', *args, root=root, ok=ok)


def remote(root, *refs):
    """What the server holds now, never a local copy of it."""
    found = dict.fromkeys(refs)
    for line in git(root, 'ls-remote', 'origin', *refs).stdout.splitlines():
        sha, _, ref = line.partition('\t')
        if ref in found:
            found[ref] = sha
    return found


def current(root, *refs):
    """remote(), with main's commit in this repository, however often main moves meanwhile."""
    while True:
        there = remote(root, MAIN, *refs)
        if not there[MAIN]:
            raise Refused('origin has no main')
        if git(root, 'cat-file', '-e', there[MAIN] + '^{commit}', ok=(0, 1, 128)).returncode == 0:
            return there
        git(root, 'fetch', '-q', 'origin', MAIN)


def holds(root, ancestor, commit):
    return git(root, 'merge-base', '--is-ancestor', ancestor, commit, ok=(0, 1)).returncode == 0


def results(root, branch, commit):
    """{workflow: its newest run for this very commit, branch and push, or None}, all from one answer. The workflow is
    known by its file, which GitHub names on the run itself, so one that main does not have yet counts too."""
    query = f'repos/{REPO}/actions/runs?event=push&branch={branch}&head_sha={commit}&per_page=100'
    rows = [r for r in json.loads(run('gh', 'api', query, root=root).stdout)['workflow_runs']
            if (r['head_sha'], r['head_branch'], r['event']) == (commit, branch, 'push')]
    return {workflow: max((r for r in rows if r['path'].partition('@')[0] == workflow),
                          key=lambda r: (r['id'], r['run_attempt']), default=None) for workflow in WORKFLOWS}


def failed_jobs(root, row):
    jobs = json.loads(run('gh', 'run', 'view', str(row['id']), '--repo', REPO, '--json', 'jobs', root=root).stdout)
    return [j['name'] for j in jobs['jobs'] if j['conclusion'] not in ('success', 'skipped', '', None)]


def attempt(row):
    return [row['id'], row['run_attempt']]


def same(before, now):
    """Whether the green attempts of `before` are still the newest and green."""
    return all(row and row['conclusion'] == 'success' and attempt(row) == attempt(before[workflow])
               for workflow, row in now.items())


def wait(root, branch, commit, limit, every):
    """Return when two looks in a row show every workflow green in the same attempts, so one that is started again
    meanwhile is waited for. Anything else is a refusal that says what happened."""
    end, told, green = time.monotonic() + limit, None, None
    while True:
        rows = results(root, branch, commit)
        for workflow, row in rows.items():
            if row and row['status'] == 'completed' and row['conclusion'] != 'success':
                names = ', '.join(failed_jobs(root, row)) or 'no job named'
                raise Refused(f"{workflow} attempt {row['run_attempt']} ended {row['conclusion']} ({names}): {row['html_url']}")
        done = all(row and row['status'] == 'completed' for row in rows.values())
        attempts = [(row['id'], row['run_attempt']) for row in rows.values()] if done else None
        if done and attempts == green:
            return rows
        green = attempts
        if done:
            continue
        state = ', '.join(f"{w}: {row['status'] if row else 'not started'}" for w, row in rows.items())
        if state != told:
            print(state, flush=True)
            told = state
        if time.monotonic() >= end:
            raise Refused(f'no result within {limit} s ({state}); run this again to go on waiting')
        time.sleep(every)


def moved(tip):
    return (f'main is at {tip[:12]}, which this commit does not hold: git fetch origin main && git merge origin/main, '
            "run the section's own tests, then prove the merge")


def publish(root, commit, base):
    """Fast-forward main to the commit. The server takes no other push, so a main that moved is refused there, and a lost
    answer is settled by reading main back."""
    if not holds(root, base, commit):
        raise Refused(moved(base))
    done = git(root, 'push', 'origin', f'{commit}:{MAIN}', ok=range(256))
    if done.returncode and (tip := current(root)[MAIN]) != commit:
        raise Refused(f'main was not moved: {done.stderr.strip()[-600:]}' if tip == base else moved(tip))


def memory(root, commit):
    return Path(root, git(root, 'rev-parse', '--git-path', f'prove-{commit}.json').stdout.strip())


def after_push(root, branch, commit):
    """main holds the commit now. Say so loudly when one of its checks ran again since the look that allowed the push;
    its branch then stays. The attempts of that look are kept in the repository, so a stopped proof still compares."""
    kept, rows = memory(root, commit), results(root, branch, commit)
    before = json.loads(kept.read_text(encoding='utf-8')) if kept.exists() else {}
    again = [f"{workflow}: {row['html_url'] if row else 'its run is gone'}" for workflow, row in rows.items()
             if not row or row['conclusion'] != 'success' or before.get(workflow, attempt(row)) != attempt(row)]
    if again:
        if all(row and row['conclusion'] == 'success' for row in rows.values()):
            kept.unlink(missing_ok=True)  # it is green again and now told, so the next run finishes
        raise Refused(f'main is {commit[:12]}, but a check was started again around the push. Repair main if it turns '
                      f"red, and run this again when it is green: {', '.join(again)}")
    kept.unlink(missing_ok=True)


def delete(root, ref, commit):
    if remote(root, ref)[ref] == commit:
        git(root, 'push', f'--force-with-lease={ref}:{commit}', 'origin', f':{ref}')


def clean_up(root, ref, commit):
    """main already holds the commit, so a branch that stays is only worth a word."""
    try:
        delete(root, ref, commit)
        return ''
    except (Refused, OSError, subprocess.TimeoutExpired) as error:
        return f'\n{ref} is still there; run this again to remove it ({error})'


def prove(root, name, limit=WAIT, every=EVERY):
    commit = git(root, 'rev-parse', '--verify', '--end-of-options', f'{name}^{{commit}}').stdout.strip()
    branch = f'proof/{commit}'
    ref = 'refs/heads/' + branch
    there = current(root, ref)
    if there[MAIN] == commit or holds(root, commit, there[MAIN]):
        if there[ref] == commit:  # stopped after the push: the look that follows it is still owed
            after_push(root, branch, commit)
        return f'main already holds {commit[:12]}' + clean_up(root, ref, commit)
    if not holds(root, there[MAIN], commit):
        publish(root, commit, there[MAIN])  # says what to merge
    changed = git(root, 'diff', '--name-only', '--no-renames', there[MAIN], commit).stdout.splitlines()
    if changed and all(path.startswith(RECORDS) for path in changed):
        publish(root, commit, there[MAIN])
        return f'main is {commit[:12]}: only plans and records changed'
    if there[ref] == commit and None in results(root, branch, commit).values():
        delete(root, ref, commit)  # GitHub never started one of them, and only a push does
        there[ref] = None
    if there[ref] != commit:
        git(root, 'push', '-q', 'origin', f'{commit}:{ref}')
        print(f'{branch} pushed', flush=True)
    end = time.monotonic() + limit
    while True:
        rows = wait(root, branch, commit, max(0, end - time.monotonic()), every)
        base = current(root)[MAIN]
        # GitHub cannot tie the push to the checks, so the last look comes directly before it and one more after it.
        if same(rows, results(root, branch, commit)):
            break
    memory(root, commit).write_text(json.dumps({name: attempt(row) for name, row in rows.items()}), encoding='utf-8')
    publish(root, commit, base)
    proof = ' and '.join(row['html_url'] for row in rows.values())
    after_push(root, branch, commit)
    return f'main is {commit[:12]}, proved by {proof}' + clean_up(root, ref, commit)


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('commit')
    parser.add_argument('--wait', type=int, default=WAIT, help='seconds to wait for GitHub')
    parser.add_argument('--every', type=int, default=EVERY, help='seconds between two looks')
    args = parser.parse_args(argv)
    if not re.fullmatch(r'[^\s-]\S*', args.commit):
        parser.error('name one commit')
    try:
        print(prove(root, args.commit, args.wait, args.every))
        return 0
    except (Refused, OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(f'not proved: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
