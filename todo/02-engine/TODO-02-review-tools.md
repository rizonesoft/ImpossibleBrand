---
schema_version: 1
id: review-tools
domain: 02-engine
status: active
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
| 2 | §2 | Test suite on GitHub runners | -- | [ ] |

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

> **Started:** 2026-12-22T06:32:00Z

`README.md` says the suite runs in CI, and since accf5e3 the start check relies on that. Measured 2026-12-22: no workflow runs it. The three workflows cover the hook checks, the Windows cursors and the gallery. A full local run took 2 hours 58 minutes beside eight other runs, and time limits failed 11 sound tests because one pack check got 4 percent of a CPU. The repository is public, so standard GitHub runners cost nothing.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** GitHub `ubuntu-latest` running the `ubuntu:26.04` image pinned by digest, Python 3.14; a read-only token and no secrets; pull requests from forks run the same read-only job; actions pinned by full commit SHA and Python packages by version; no Impossible OS or consumer checkout beside the repository; several proofs at once on branches of their own; on this machine Linux and WSL, one writer, and `main` moving while a proof runs.

**Build order:**

1. Run the suite on a clean runner. Done when: every test passes there, or skips with a reason that names the missing host.
2. Prove a commit before it reaches `main`. Done when: `scripts/prove.py` puts a green commit on `main` and leaves a red one off it.

- [ ] Add `.github/workflows/tests.yml` for pushes to `main` and `proof/**`, pull requests and dispatch, in the pinned `ubuntu:26.04` image, which carries the librsvg 2.61.3 the committed renders came from, as a user without root rights. Done when: `python3 tools/check.py` passes in the job, so the renders match byte for byte. Cheaper substitute: skipping the render tests.
- [ ] Split the four batches of `scripts/test.sh` over parallel jobs with `--shard <k>/<n>`, by file and measured time. Done when: a test in `scripts/tests/` shows that the shards of any count hold every test file exactly once, and an unknown or empty shard is refused. Cheaper substitute: one long job.
- [ ] Give each test that needs a program, a consumer or the OS beside the repository a fixture, or a skip that names that host. Done when: `pytest -rs` in the job log lists only such reasons. Cheaper substitute: ignoring whole files.
- [ ] Bound each job with `timeout-minutes`, upload its log when it fails, and end with one job that needs all the others. Done when: a planted failure shows its assertion in the log and turns that last job red. Cheaper substitute: a job that is skipped when another fails.
- [ ] Write `scripts/prove.py <commit>`: push the commit to `proof/<sha>`, wait for its runs, and on green fast-forward `main` to that same commit, then delete the branch. Done when: tests with a local remote and a fake `gh` show that a red, cancelled, missing or timed out run leaves `main` alone and names the failed jobs, that a moved `main` is refused with the merge to make, and that a stopped proof resumes. Cheaper substitute: pushing to `main` and reading the result later.
- [ ] Watch the workflow through `.conclave/ci.json`. Done when: `python3 scripts/ci_status.py --since-last` exits 1 on a red suite on `main`. Cheaper substitute: reading the web page.
- [ ] State in `README.md`, `AGENTS.md` and `docs/unattended-prompt.md` that a section runs its own tests here and the whole suite on GitHub through `scripts/prove.py`. Done when: the three texts agree with the workflow and none asks for a full local run. Cheaper substitute: leaving the old sentence.
- [ ] Commit: `ci: run the whole test suite on GitHub runners`

**Test checkpoint:** `python3 scripts/prove.py HEAD` ends with every job of `tests.yml` green on this section's commit, `python3 -m pytest -q scripts/tests/test_prove.py scripts/tests/test_test_shards.py` exits 0, and the run of a planted failure, named in the findings file, is red.

## Verification

- [x] The test checkpoint of §1 passes on `main` with green CI (fc0f99b, runs 49790368317 and 49790368328).
