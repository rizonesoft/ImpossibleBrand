---
schema_version: 1
id: review-tools
domain: 02-engine
status: done
title: "TODO-02 -- Review Tools"
---

# TODO-02 -- Review Tools

> **Goal:** Every section's review ends: with a clean pass, or at a limit that names what is left.

> **Current state:** The reviewer and todo kits use Conclave SDK `42cda31`. The third open report of a blocking class requires a redesign before another pass. The replan limit is two.

## Inputs

- `.conclave/reviewers.toml`: the review pin and its schedule.
- `.conclave/kits.json`: the installed kits, their commit and each file's digest.
- Conclave SDK `todo/00-reviewer/TODO-05-review-convergence.md` §6: the rules' proof on past chains.

## Outcome

- `python3 scripts/review_pin.py --caps` prints `recurrence_cap 3`, and every section stamped before still validates.

**Adjacency:** list=not-applicable (no list is shown); document=not-applicable (nothing is carried or printed); settings=applicable @ D02 T02 §1; reporting=applicable @ D02 T02 §1; audit=not-applicable (receipts keep their format); exchange=not-applicable (no file format changes hands); notifications=not-applicable (no notification); permissions=not-applicable (no access rule); reverse=not-applicable (remove only the four new schedule keys)

**Adjacency rationale:** Section 1 owns the schedule keys and lists open classes when recurrence stops a chain.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Review chains that go in circles stop | -- | [x] |
| 2 | §2 | Test suite on GitHub runners | -- | [x] |

## 1. Review chains that go in circles stop

> **Started:** 2026-12-16T10:20Z

**Corrected 2026-12-16:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-16T10:12:52Z; its review chain is kept as `docs/reviews/02-engine/D02-T02-s1-chain1.md`.

**Corrected 2026-12-16:** The SDK requires writer attribution on every new pass. Freeze receipt digests at the last pre-upgrade commit 4937824, archive this migration’s first plan review and obtain an attributed review on the same schedule before committing the kits.

> **Spawned-by:** root

> **Requested-by:** impossible/main 1797414688281814-2416c9

The operator decided on 2026-12-16 that SDK, Brand and Fonts all stop a review chain that keeps returning to one class of finding. The operator assigns this section the protected files it changes: `.conclave/reviewers.toml`, `scripts/review-dispatch.py` and `scripts/review_pin.py`. Fonts runs these rules already. Conclave SDK proved them on its own record in its D00 T05 section 6: chains of 16 to 30 reconciliations would have stopped at reconciliation 3 to 10.

**Corrected 2026-12-16:** The section assignment above invokes the explicit operator exception at docs/codex-runner-prompt.md line 21 for the three protected paths at line 73. Leave the brief itself unchanged. Run Forge update on this checkout for reviewer and todo with `--kit-new`, record retained merges with `record --merged` and check both revisions and all file states. Keep the Astra model restriction on routes and receipts. Replay the exact historical Brand pins for old receipts and passes. Exercise recurrence, distinct classes, redesign, replan limits and stamp replay against the installed scripts. Supply threat models for future plan reviews without starting those sections. Test disabling the four settings while keeping same_family and preserving active schedules.

**Corrected 2026-12-16:** Check Astra when reading recorded passes as well as loading routes. List all remaining open classes at the recurrence limit. Require a threat model in each agent’s new-section instructions and verify the Codex writer and model in the review record. Compare all pin settings with the pre-upgrade pin and read back both Forge records.

**Phase:** 3
**Needs:** none
**Surface:** no

**Build order:**

1. Update the reviewer and todo kits together from Conclave SDK `42cda31` or later with its `forge.py update`, then merge every file it reports as changed on both sides. Done when: `forge.py diff` reports no file left to merge and each local change is kept or replaced on purpose.
2. Switch the rules on and prove the old receipts. Done when: every section stamped before this one still validates.

- [x] Update the reviewer and todo kits in one change, recording both revisions and merged digests in `.conclave/kits.json`. Done when: the kits' own tests pass. Cheaper substitute: updating the reviewer kit alone. A trial merge on 2026-12-16 showed why that fails: `scripts/lib/todo_graph.py` passes the model as the third argument of `counts_as_review`, where the new kit expects `same_family`, so Astra's reviews of the Codex runner would stop counting at the stamp.
- [x] Replace the local `OWN_FAMILY_REVIEW` exception with the kit's own setting, `same_family = ["codex"]` before the first table of `.conclave/reviewers.toml`. Done when: the route `codex = ["astra"]` loads, and a section reviewed by Astra for Codex before this change still validates with its receipt untouched.
- [x] Set `finding_classes = true`, `recurrence_cap = 3`, `replan_cap = 2` and `threat_model = true` under `[schedule]`, and leave `pass_cap` and every effort as they are. Done when: `python3 scripts/review_pin.py --caps` shows the limits and a section already under review keeps the pin it started with.
- [x] Keep this repository's own files unchanged: `scripts/codex-runner.sh`, `scripts/codex-campaign-hook.py` and `docs/codex-runner-prompt.md`. Done when: the section's diff does not name them.
- [x] Commit: `reviewer: a review chain that repeats itself stops`

**Test checkpoint:** `python3 -m pytest scripts/tests -q && python3 scripts/todo-graph.py validate && python3 scripts/todo-graph.py plan --check` exits 0, and `python3 scripts/review_pin.py --caps` prints `recurrence_cap 3`.

> **Verified:** 2026-12-16 | §1 | fc0f99b772a6682f1956cfa5017a3ef46e981a67
> **Review:** `docs/reviews/d02-t02-s1.json`

## 2. Test suite on GitHub runners

> **Started:** 2026-12-22T10:08Z

**Corrected 2026-12-22:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-22T06:32:00Z; its review chain is kept as `docs/reviews/02-engine/D02-T02-s2-chain1.md`.

`README.md` says the suite runs in CI, and since accf5e3 the start check relies on that. Measured 2026-12-22: no workflow runs it. The three workflows cover the hook checks, the Windows cursors and the gallery. A full local run took 2 hours 58 minutes beside eight other runs, and time limits failed 11 sound tests because one pack check got 4 percent of a CPU. The repository is public, so standard GitHub runners cost nothing.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** GitHub `ubuntu-latest` running the `ubuntu:26.04` image pinned by digest, Python 3.14; a read-only token and no secrets; pull requests from forks run the same read-only job; actions pinned by full commit SHA and Python packages by version; no Impossible OS or consumer checkout beside the repository; several proofs at once on branches of their own; on this machine Linux and WSL, one writer, and `main` moving while a proof runs.

**Corrected 2026-12-22 after plan review:** A green result now counts only for the expected workflows, the exact commit, its own proof branch and the latest attempt. The last job compares the tests that ran with an independent collection, so a shard left out or run twice is red, and it refuses a skip that is not on a short list. The watch list is dropped: `scripts/ci_status.py` already watches every workflow, and a list could only hide one. Pushes that change nothing but `todo/`, `docs/reviews/` and `docs/phase-runs/` go straight to `main`, which the hook checks cover.

**Corrected 2026-12-22 after the first review chain:** Two requirements could not settle and are stated as what they can be. GitHub has no push that depends on a check result, so no client can promise that a check is not restarted between its last look and the push. `scripts/prove.py` therefore promises this: a commit reaches `main` only when, in a look taken directly before the push, the newest attempt of every check on that commit is green. A restart that falls between that look and the push is reported after the push and exits 1, and `main` runs the whole suite again on every push. A rule on `main` that requires the checks would refuse the direct pushes of plans and stamps, so it stays the operator's choice. The last job of the workflow records how each of its own steps ended, whichever step failed. **Corrected 2026-12-22, the scope of the process helper, read with the threat model above; the watcher proposed, the writer accepted:** `scripts/children.py` promises that nothing survives the end or the death of the command, of the leader or of the caller, one of them at a time. Out of scope: two of them killed together, a process stuck in the kernel, and code that sets out to escape. A finding of P2 or lower on process lifetime goes to a section of its own, and a P1 is fixed here.

**Build order:**

1. Run the suite on a clean runner. Done when: every test passes there, or is on the list of allowed skips with the host it needs.
2. Prove a commit before it reaches `main`. Done when: `scripts/prove.py` puts a green commit on `main` and leaves a red one off it.

- [x] Add `.github/workflows/tests.yml` for pushes to `main` and `proof/**`, pull requests and dispatch, in the `ubuntu:26.04` image pinned by digest. It installs git, tmux, `librsvg2-bin`, uv, Chromium and the pinned Python packages, prints their versions, then runs everything as a user without root rights. Done when: the log shows a user id other than 0 and librsvg 2.61.3, and `python3 tools/check.py` passes, so the renders match byte for byte. Cheaper substitute: skipping the render tests.
- [x] Split the suite over parallel jobs with `python3 scripts/test_shards.py run <k>/<n> --out <dir>`, by file and measured time, over `tests/` and `scripts/tests/`; `files <k>/<n>` lists a shard. Done when: a test shows that the shards of any count up to the number of files hold every test file exactly once, and that an unknown shard is refused. Cheaper substitute: one long job.
- [x] End `tests.yml` with one job that needs every shard and reads their reports. Done when: tests of its script in `scripts/tests/` refuse a missing shard, a shard run twice, a test that a fresh collection lists and no report holds, a test that ran twice in one shard, a failure, and a skip that `tests/allowed-skips.json` does not name with the same reason. Cheaper substitute: trusting each job's own result.
- [x] Give each test that needs a program, a consumer or the OS beside the repository a fixture, or an entry in `tests/allowed-skips.json` with the host it needs. Done when: the last job is green on a runner without those hosts, and an entry that no test uses is refused. Cheaper substitute: ignoring whole files.
- [x] Bound each job with `timeout-minutes` and upload its report and log, also when it fails; every job writes the output and the outcome of each of its steps into that log. Done when: the downloaded log of a planted failure shows its assertion, that of a planted failure in the package step shows its message and the failed step, and a test finds both proof workflows with actions pinned by full commit SHA. Cheaper substitute: reading the web page.
- [x] Write `scripts/prove.py <commit>`: push the commit to `proof/<sha>`, wait for `tests.yml` and `pre-commit-commits.yml` on that branch and commit, fast-forward `main` to the same commit when a look directly before the push shows the newest attempt of both green, look once more after it, and delete the branch only while it still names that commit. Done when: tests with a local remote and a fake `gh` leave `main` alone for a red, cancelled, missing or timed out run, for green runs of another commit, branch or workflow, and for a green attempt followed by a red or a running one; exit 1 and name the runs when a check was restarted between the look and the push; name the failed jobs; and refuse a `main` that moved, also when it moves at the push, naming its commit and the merge to make. Cheaper substitute: pushing to `main` and reading the result later.
- [x] Resume a stopped proof by reading both remote refs back. Done when: tests stop `scripts/prove.py` before and after the publication, lose the answer to a push that succeeded, fail the clean-up, and take away the right to write to `.git`, and a rerun ends each time with `main` right and no branch left; a stop between the publication and the look after it still owes that look, so a check restarted meanwhile exits 1 and keeps the branch. Cheaper substitute: asking for a manual clean-up.
- [x] Send every push of code through it: `docs/codex-runner-prompt.md`, `docs/unattended-prompt.md`, `AGENTS.md` and `README.md` name `python3 scripts/prove.py HEAD` in place of `git push origin HEAD:main`, and say that a section runs its own tests here and the whole suite on GitHub. Done when: a test finds no other push of code to `main` in those files. Cheaper substitute: leaving the old sentence.
- [x] Commit: `ci: run the whole test suite on GitHub runners`

**Test checkpoint:** `python3 -m pytest -q scripts/tests/test_prove.py scripts/tests/test_test_shards.py` exits 0; `python3 scripts/prove.py HEAD` puts this section on `main` with every job green; and the findings file records the proof commit and attempt of a planted failure, its assertion from the downloaded log, the red last job, and `main` read back without that commit.

> **Verified:** 2026-12-22 | §2 | 2feab71eca46dcdcbfbc32339ea3cae89c1d98bc
> **Review:** `docs/reviews/d02-t02-s2.json`

## Verification

- [x] The test checkpoint of §1 passes on `main` with green CI (fc0f99b, runs 49790368317 and 49790368328).
