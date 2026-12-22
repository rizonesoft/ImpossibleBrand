## Plan self-check:

1. Every Done when names a job result, a refusal test or an exit code; a planted failure must turn the workflow red.
2. prove.py leaves main alone on red, cancelled, missing and timed out runs and resumes a stopped proof; tests cover each.
3. The branch is only a carrier: the commit that reaches main is the one that was proved, by fast-forward.
4. gh run list and gh run view are used by scripts/ci_status.py today; test.sh takes one batch name now and gains --shard.
5. Checked today: three workflows exist and none runs the suite; .conclave/ci.json does not exist; ubuntu:26.04 packages librsvg 2.61.3 and Python 3.14.
6. test.sh without --shard keeps its present behaviour; ci_status.py watches every workflow when ci.json is absent.
7. Unknown, zero and out of range shards are refused; every file lands in exactly one shard.
8. Proofs run side by side on their own branches; main moves only by a fast-forward push, which git refuses when it moved.
9. The suite runs on Linux only, here and on the runner; the Windows cursor workflow stays as it is.
10. The workflow has a read-only token; prove.py writes only refs/heads/proof/* and refs/heads/main.
11. Every item other than Commit has one action, a path, a Done when and a Cheaper substitute.
12. Refusal and recovery are named in the prove.py item and in the shard item.
13. The threat model names the runner, the token, forks, pinned inputs, concurrent proofs and a moving main.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T06:35:45Z
- Candidate: cd8977d8dee4b7afc2d335d034ae04a4adb67c52
- Effort: medium
- Lenses: plan
- Lines: 20
- Digest: c238daa27cf96429

1. **P1.** The normal shipping command bypasses the proof. §2 lines 88, 94 and 96. Path: the Codex runner ships completion candidates, repairs and stamps. Evidence: traced `docs/codex-runner-prompt.md:59` and `:60` through the explicit `git push origin HEAD:main`. Line 96 updates three other documents, so all three can agree while the runner still publishes a red candidate. Route these pushes through `prove.py`, preserve the merge and review ordering at `docs/codex-runner-prompt.md:61`, and test a red candidate through the runner’s shipping path.

2. **P1.** Green evidence is insufficiently bound to the candidate. §2 lines 88, 93, 94 and 99. Path: concurrent proofs, delayed workflow registration and reruns produce multiple plausible GitHub results. Evidence: traced `.github/workflows/pre-commit-commits.yml:8` and §2 line 90. The same proof push triggers at least two workflows. A successful hook run can appear before the suite exists. Require the expected workflows for the repository, proof ref, resolved commit SHA and push event, with the applicable attempt completed successfully. Require every expected shard and the pack check to succeed. Test green results for the wrong SHA, workflow and branch, an older green attempt followed by a failed attempt, and a skipped or cancelled prerequisite. A planted assertion failure covers only one of these paths.

3. **P1.** Shard membership does not prove shard execution. §2 lines 87, 91, 93 and 99. Path: the workflow matrix can invoke the same valid shard twice or omit a shard while every invoked job succeeds. Evidence: traced `scripts/test.sh:18` and `:33` through `:36`. The Brand batch discovers `tests/` separately from the three `scripts/tests/` batches. A partition-helper test and a failure planted in one selected file can both pass with an entire batch absent from CI. Compare the files actually collected across the configured workflow invocations against independent unsharded discovery from both roots. Make an omitted or duplicated shard fail the aggregate.

4. **P1.** A named skip reason can conceal an installed dependency or broken integration. §2 lines 87 and 92. Path: a clean runner with an incomplete installation can skip required coverage on every push. Evidence: traced `tests/test_offer_pulls.py:276`, `tests/test_wincursor.py:165` and `tests/test_sync.py:622`. These conditions concern different capabilities, including a second filesystem, and `pytest -rs` reports reasons without enforcing eligibility. Specify the tests allowed to skip and their verified unavailable capabilities, fail unexpected skips, and exercise a fixture with the expected host behavior. Demonstrate that skipping a required test turns CI red.

5. **P1.** Adding the suite to CI monitoring can silently remove the existing checks. §2 line 95. Path: the runner reads CI after every push and can declare a section shipped while cursor, gallery or hook CI is red. Evidence: ran `git show cd8977d:.conclave/ci.json`, which reported that the path does not exist. Traced `scripts/ci_status.py:103` through `:115`: an explicit workflow list replaces automatic discovery. Create the configuration with all currently watched workflows, or preserve discovery. Test a red existing workflow beside a green suite as well as the reverse. The proposed red-suite checkpoint passes even if all three existing workflows disappear from monitoring.

6. **P1.** The proof has no specified recovery at the publication boundary. §2 lines 83, 94 and 99. Path: Git can update remote `main` before the client loses its connection, the operator stops the process, or the local disk fills. A failure can also occur after promotion but before branch deletion. Evidence: traced §2 line 94’s push, wait, promote and delete sequence against `docs/unattended-run.md:68` and `:85`. “A stopped proof resumes” can pass by testing only an interruption while polling. Add these failures to the threat model. On restart, read back both remote refs, distinguish already-promoted from unpromoted work, and delete only the proof ref still pointing to the expected SHA. Test interruption on both sides of promotion, an ambiguous push result, cleanup failure and a competing update between the final check and push.

7. **P2.** The clean, unprivileged runner lacks a specified dependency setup. §2 lines 83, 87 and 90. Path: a fresh container starts without the project’s installed rendering and test tools. Evidence: traced `README.md:23`, `:83` and `:135`, which require Pillow, the `librsvg2-bin` executable and `markdown-it-py`. Naming an Ubuntu image and a library version does not establish that `rsvg-convert` is installed or that the test user can write the checkout and log directories. Specify provisioning before dropping privileges, verify the effective UID and tool versions, and run checkout, rendering, shards and log capture under the intended permissions.

8. **P2.** The planted-failure checkpoint does not establish what failed or whether the diagnostic survived. §2 lines 93 and 99. Path: checkout, setup or artifact upload can fail before the planted assertion runs, producing the required red run. Evidence: traced §2 line 99, which asks only for a red run named in the findings file, against line 93’s separate promises about the assertion, uploaded log and final job. Record the proof SHA and run attempt, verify the planted assertion in the downloaded shard log, verify the aggregate concluded failure, and read back remote `main` to show the planted commit stayed off it.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: 1 every push of code goes through prove.py, the runner brief included
- Planned: 2 green counts only for the exact workflows, commit, branch and latest attempt
- Planned: 3 the last job compares reports with a fresh collection
- Planned: 4 skips are allowed only by tests/allowed-skips.json
- Planned: 5 no watch list, so automatic discovery of every workflow stays
- Planned: 6 resume by reading the remote refs back, tested around publication
- Planned: 7 provisioning, versions and an unprivileged user are in the workflow item
- Planned: 8 the checkpoint records the planted assertion, the attempt and main read back

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T07:35:42Z
- Candidate: ef31be8dc678a4328d3fc51038d4391b35e8eb88
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 38
- Digest: 6f644f658601371b

## Adversarial: needs-attention

1. **P1.** Publication can use a superseded green attempt. `scripts/prove.py:78` reads the two workflow results sequentially. Once it has read a green hook run, it never checks that run again before pushing at `scripts/prove.py:100`. **Path:** An operator reruns the hook workflow while a proof is finishing. **Evidence:** Traced. Let the hook query return green, start its next attempt, then let the suite query return green. Line 83 accepts the cached pair and line 132 publishes while the latest hook attempt is pending. There is no server-side check in this publication path that binds the push to the current results.

2. **P2.** A cleanup failure reports the wrong state of `main`. **Path:** The publication succeeds, then the connection drops during proof-branch deletion. **Evidence:** Traced. `scripts/prove.py:132` publishes first, line 133 calls cleanup, and line 149 reports `not on main` for the resulting error. `scripts/tests/test_prove.py:173` already models this interruption and verifies that `main` holds the commit. An unattended caller receives the opposite diagnosis from the CLI.

## Integration: needs-attention

3. **P1.** The proof command cannot reliably bootstrap the workflow introduced by this candidate. **Path:** The first proof push contains `tests.yml`, while the default branch still has no such workflow. **Evidence:** Traced. `scripts/prove.py:62` invokes `gh run list --workflow tests.yml`. The CLI resolves that filename to a repository workflow before listing runs. A workflow unavailable through default-branch filename lookup causes `gh` to fail, and line 35 aborts the proof immediately. Reproduce on a repository where `tests.yml` exists only on the first proof branch, then run the line 62 query. The fake CLI at `scripts/tests/test_prove.py:25` looks up a fixture dictionary directly and cannot exercise this bootstrap dependency.

4. **P2.** A normal GitHub rerun can finish the proof, but the documented recovery from a missing run cannot start one. **Path:** A proof push creates its branch but one expected push workflow never starts. The operator follows the timeout instruction to run the command again. **Evidence:** Traced. `scripts/prove.py:127` suppresses a new push because the branch already holds the commit. Line 62 accepts only `push` runs, so manually dispatching the missing workflow also leaves the proof waiting. Repeating the documented recovery reaches the same timeout each time.

## Source-defect: needs-attention

5. **P2.** The runner installation violates the section’s package-pinning contract. **Path:** Every clean shard installs from the live Python package index. **Evidence:** Traced. `.github/workflows/tests.yml:48` installs `pyyaml` and `uv` without versions, and line 109 independently resolves `pyyaml` again for collection. A new release can change the environment between attempts of the same commit. The version-print step at line 65 also omits both packages and Chromium, leaving their selected versions absent from that diagnostic.

## Consistency: needs-attention

6. **P2.** The aggregate job collects candidate tests as root. **Path:** Every pull request, including a fork pull request, reaches the independent collection job. **Evidence:** Traced. `.github/workflows/tests.yml:60` creates `tester` only in the shard containers. The fresh suite container invokes Python directly at line 116. `scripts/test_shards.py:95` inherits that identity when pytest imports test modules and collection hooks. This violates the section’s non-root execution requirement and lets collection see different permission-dependent behavior from execution.

## Quality: needs-attention

7. **P2.** The required rerun regression tests a different GitHub event. **Path:** An operator reruns a failed or previously green workflow. GitHub retains its run ID and increments its attempt. **Evidence:** Traced. `scripts/tests/test_prove.py:130` changes `databaseId` to `12` while leaving `attempt` at `1`. Removing `attempt` from the selection key at `scripts/prove.py:65` would still pass both cases. The test therefore does not establish the section’s required green-attempt-followed-by-red behavior.

8. **P2.** A missing prerequisite can make the workflow-structure test silently skip. **Path:** A developer runs the section’s documented local pytest checkpoint in an environment with pytest but without PyYAML. **Evidence:** Traced. `scripts/tests/test_test_shards.py:94` uses `pytest.importorskip('yaml')`. Running the named checkpoint in that environment returns success even though neither the matrix membership nor the aggregate-job dependency was checked.

## Optimization: needs-attention

9. **P2.** The cancellation regression can consume the shard’s remaining time before it reports the fault. **Path:** A broken cancellation leaves a fetch child alive during `tests/test_sync.py`. **Evidence:** Traced. `tests/test_sync.py:1447` gives cleanup another 1,800 seconds after the stalled fetch starts. The measured file time is already 911 seconds at `tests/test-times.json:64`. Together that is 2,711 seconds against the 2,700-second limit at `.github/workflows/tests.yml:30`, before runner setup. A regression late in this file can therefore hit the job timeout before pytest emits the assertion or the workflow uploads its log.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: findings  
HIGHEST: P1  
OVERALL: needs-attention

- Implemented: gap 1, two looks in a row must show the same green attempts, in 5342f05a026e at scripts/prove.py:84; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 2, a branch that stays is reported beside the landing, in 5342f05a026e at scripts/prove.py:114; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 3, a workflow is known by the file GitHub names on the run, in 5342f05a026e at scripts/prove.py:61; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 4, a check that never started gets a new push, in 5342f05a026e at scripts/prove.py:140; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 5, PyYAML and uv are pinned and every version is printed, in 5342f05a026e at .github/workflows/tests.yml:48; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 6, the judge runs without root rights, in 5342f05a026e at .github/workflows/tests.yml:119; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 7, a second attempt of the same run is tested, in 5342f05a026e at scripts/tests/test_prove.py:135; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 8, the workflow test needs PyYAML and fails without it, in 5342f05a026e at scripts/tests/test_test_shards.py:94; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed
- Implemented: gap 9, a broken cancel ends after 600 s, inside the job's time, in 5342f05a026e at tests/test_sync.py:1443; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 60 passed

## Planted failure

- Proof commit e1c205ddec1d7b908405e1f6388b53bf26225a8c, run 51001176901, attempt 1: shard 9/12 and the job "whole suite" ended in failure.
- The downloaded log of shard 9/12 holds `assert "planted" == "caught"` from tests/test_part_new.py::test_planted_failure.
- The judge named it: `failed: tests/test_part_new.py::test_planted_failure`.
- Read back afterwards, origin/main is a6ce1d735071604e6f977c298efb1652f97362d9 and does not hold that commit.
- The same tree without it, f28938af1446c66cc7e75e70113e167a75ea2a96, run 51001139879: every job green, "3862 tests in 12 shards, 0 problems".

## Done-when check:

- Candidate: ec4060ffd2e1e949d25cf613f53fa8881ce6200d
1. [PASS] Add `.github/workflows/tests.yml` -> run 51005025974 on the candidate, log of shard 1/12 -> uid=1001(tester) gid=1001(tester) groups=1001(tester), librsvg 2.61.3 and every shard green, tests/test_check.py's full pack check among them
2. [PASS] Split the suite over parallel jobs with `scripts/test_shards.py <k>/<n>` -> pytest scripts/tests/test_test_shards.py -> every file in one shard for 1, 2, 7, 12 and 40 shards; unknown shards refused
3. [PASS] End `tests.yml` with one job that needs every shard -> the job "whole suite" of run 51005025974, and test_a_gap_is_refused -> 3868 tests in 12 shards, 0 problems; twelve kinds of gap refused
4. [PASS] Give each test that needs a program, a consumer or the OS -> the same job against tests/allowed-skips.json -> 147 skips, each named with its host, and no unused entry
5. [PASS] Bound each job with `timeout-minutes` and upload its report and log -> gh run download of the planted run 51001176901 -> its log shows assert "planted" == "caught"
6. [PASS] Write `scripts/prove.py <commit>` -> pytest scripts/tests/test_prove.py, then the command itself on the candidate -> all pass, and main is the candidate
7. [PASS] Resume a stopped proof by reading both remote refs back -> test_a_stopped_proof_goes_on, test_a_lost_answer_is_read_back and test_a_branch_that_stays_does_not_hide_the_landing -> main right each time, no branch left after the rerun
8. [PASS] Send every push of code through it -> test_no_guide_pushes_code_another_way -> 1 passed

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T08:17:27Z
- Candidate: ec4060ffd2e1e949d25cf613f53fa8881ce6200d
- Effort: low
- Lenses: plan-delivery, record
- Lines: 34
- Digest: cf1f9473d173cd25

## Part 1. Completeness

1. **present**. The workflow covers proof pushes, `main`, pull requests and manual dispatch. It checks the renderer version and effective UID before running the shards. The suite invokes the real pack check. `.github/workflows/tests.yml:6`, `:28`, `:69`; `tests/test_check.py:55`.
2. **present**. File discovery, measured-time partitioning and shard validation have implementation and regression coverage. `scripts/test_shards.py:41`, `:50`, `:57`; `scripts/tests/test_test_shards.py`.
3. **present**. The aggregate depends on the matrix and compares reports with a fresh collection. The judge checks membership, failures, unexpected skips and unused allowances. `.github/workflows/tests.yml:94`, `:119`; `scripts/test_shards.py:94`, `:102`, `:129`.
4. **missing-in-scope**. Both job types have deadlines, but only shards upload diagnostics. A failure in independent collection or judging has no downloadable aggregate report or log. `.github/workflows/tests.yml:85`, `:98`, `:119`.
5. **missing-in-scope**. Two matching green observations still leave a window for a newer attempt to start before publication. The final push checks Git ancestry but does not enforce the workflow condition. `scripts/prove.py:84`, `:104`, `:145`.
6. **present**. Restart reads both remote refs, recognizes an already published commit and guards branch deletion with a lease. `scripts/prove.py:109`, `:127`, `:131`; `scripts/tests/test_prove.py`.
7. **present**. The four shipping guides route code through the proof command. The section records the guide change in `f28938a` and the focused regression run at `docs/reviews/02-engine/D02-T02-s2.md:108`.
8. **present**. The planted-failure record identifies the SHA, run, attempt, downloaded assertion, failed aggregate and subsequent `main` read-back. `docs/reviews/02-engine/D02-T02-s2.md:120`.
9. **missing-in-scope**. The recorded green suite predates the final implementation repair. The checkpoint lacks a matching whole-suite run and successful publication read-back for the repaired code. `docs/reviews/02-engine/D02-T02-s2.md:108`, `:124`.

## Part 2. Excellence

The comparison is a GitHub protected branch with required status checks enforced at merge. The relevant difference is where the publication decision occurs.

1. **in-scope**. The local proof command can publish after its evidence becomes stale. The target is zero publications when either required attempt has become pending or red before publication. This is the same delivery gap as Part 1 item 5.

## Gap list

1. **P1.** A rerun can supersede the proof before publication. `missing-in-scope`, `in-scope`.  
   Class: publication-status-race  
   Path: An operator reruns a required workflow while the proof command performs its final fetch. Evidence: traced `scripts/prove.py:84`, `:145`, `:146`, `:147` and `:104`. The accepted result precedes the fetch and the push has no status condition.
2. **P2.** The final implementation lacks a matching publication receipt. `missing-in-scope`.  
   Class: final-proof-evidence  
   Path: The writer changes the workflow and publication code after the recorded green run, then ticks the delivery items. Evidence: ran `git log -8 --oneline ec4060ff`. Repair `5342f05` follows green candidate `f28938a`. `docs/reviews/02-engine/D02-T02-s2.md:108` records focused tests for the repair, while line 124 names the earlier SHA. The record does not establish whether the repair passed and landed through `prove.py`.
3. **P2.** Aggregate failures have no downloadable diagnostics. `missing-in-scope`.  
   Class: aggregate-diagnostics  
   Path: A missing shard report or a collection failure makes the final job red. Evidence: traced `.github/workflows/tests.yml:85` to the shard upload and `:115` through the final command at `:119`. The aggregate ends there. The target is a downloadable judge log and result for each completed aggregate, including failures.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
COMPLETION: gaps

- Implemented: gap 1, the last look comes directly before the push and one after it reports a restarted check, in 8d4e00188b44 at scripts/prove.py:157; pytest scripts/tests/test_prove.py scripts/tests/test_test_shards.py -> 62 passed
- Implemented: gap 2, the receipt of the proof is recorded below, in 8d4e00188b44 at docs/reviews/02-engine/D02-T02-s2.md:118; run 51005025974 of ec4060ffd2e1e949d25cf613f53fa8881ce6200d -> passed, 3868 tests in 12 shards, 0 problems
- Implemented: gap 3, the judge uploads its log, in 8d4e00188b44 at .github/workflows/tests.yml:124; pytest scripts/tests/test_test_shards.py -k workflow -> 1 passed

## Proof of ec4060ffd2e1e949d25cf613f53fa8881ce6200d

- `python3 scripts/prove.py HEAD` pushed proof/ec4060ffd2e1e949d25cf613f53fa8881ce6200d, waited for runs 51005026013 and 51005025974, and printed "main is ec4060ffd2e1, proved by" both.
- Run 51005025974, attempt 1: twelve shards and the judge green, "3868 tests in 12 shards, 0 problems".
- Read back afterwards: refs/heads/main was ec4060ffd2e1e949d25cf613f53fa8881ce6200d and no proof branch was left.

## Writer note: what a client can and cannot close

- GitHub offers no push that depends on check results without a rule on the branch, and such a rule would also stop the direct pushes of plans and stamps. What is left is the moment between the last look and the push, and only a second run of an already green check on the same commit can fall into it. The look after the push reports that case and names the repair.

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T08:56:35Z
- Candidate: b389e99a9e9a5f60f9390426dec28e08357597e7
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 24
- Digest: d272cb277192cf51

1. **open, P1.** A workflow rerun can still supersede green evidence before `main` moves. (recurring: completion, reconciliation 1)  
   Class: publication-status-race  
   Path: An operator restarts a required workflow after the final status read and before GitHub accepts the push.  
   Evidence: traced `scripts/prove.py:157` through `scripts/prove.py:159` to the ancestry check at `scripts/prove.py:107` and the push at `scripts/prove.py:110`. The push carries no workflow-status condition. The check at `scripts/prove.py:161` can report the restart only after publication. The regression at `scripts/tests/test_prove.py:160` explicitly accepts a refusal with the candidate already on `main`. This leaves the completion review’s zero-publication requirement open.

2. **open, P2.** The supplied gates prove the repaired candidate, but the required resolution record points to a different proof. (recurring: completion, reconciliation 1)  
   Class: final-proof-evidence  
   Path: A reviewer following the writer’s resolution at `docs/reviews/02-engine/D02-T02-s2.md:185` reaches run `51005025974` on `ec4060ff`. The supplied repaired-candidate receipt names run `51009853861` on `b389e99a`.  
   Evidence: ran `git show 8d4e00188b44:docs/reviews/02-engine/D02-T02-s2.md | sed -n '118p'`. The cited location, `docs/reviews/02-engine/D02-T02-s2.md:118`, reads `## Planted failure`. The later proof at `docs/reviews/02-engine/D02-T02-s2.md:190` also names `ec4060ff`. The supplied gates establish successful publication, but the writer’s required `Implemented` line still does not identify its evidence.

3. **open, P2.** Aggregate failures before the judge starts still leave no downloadable diagnostic. (recurring: completion, reconciliation 1)  
   Class: aggregate-diagnostics  
   Path: The aggregate’s artifact-download step fails while retrieving shard reports. The job finishes red before the judge runs.  
   Evidence: traced `.github/workflows/tests.yml:112` to `.github/workflows/tests.yml:119`. Only the judge command creates `judge.log`. The upload at `.github/workflows/tests.yml:122` runs after a failed download, but its sole input at `.github/workflows/tests.yml:125` does not exist. Failures inside the judge now produce a log and preserve its exit status through `pipefail`. The completion requirement at `docs/reviews/02-engine/D02-T02-s2.md:177` covers each completed aggregate, including this earlier failure.

The full candidate diff leaves the section contract at `todo/02-engine/TODO-02-review-tools.md:74` unchanged.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
RECURRING: 2  
RECONCILIATION: gaps

## Receipt of the repaired candidate 865c9b1158ad784e5324797c6d1f1001f6f736a0

- `python3 scripts/prove.py 865c9b1158ad784e5324797c6d1f1001f6f736a0` was stopped during its wait when the session restarted. Run again, it went on from the pushed branch and printed "main is 865c9b1158ad, proved by" runs 51016916193 and 51016916521.
- Run 51016916521, attempt 1, on 865c9b1158ad784e5324797c6d1f1001f6f736a0: every shard and the judge passed, "3870 tests in 12 shards, 0 problems". Its artifact judge holds the same line.
- Read back afterwards: refs/heads/main is 865c9b1158ad784e5324797c6d1f1001f6f736a0, and no proof branch is left.

- Implemented: gap 2, the receipt names the repaired candidate, its run and the read-back, in fef86fabe2f1 at docs/reviews/02-engine/D02-T02-s2.md:234; python3 scripts/prove.py 865c9b1158ad -> passed, main is 865c9b1158ad
- Implemented: gap 3, the judge's log exists from its first step and a failed report download is judged as missing shards, in 865c9b1158ad at .github/workflows/tests.yml:103; python3 scripts/test_shards.py check on an empty folder -> passed, it names the missing shards and exits 1

## Writer note: gap 1 is contested as P3

- Impact: the commit that reaches main has passed every required check on that exact commit, in the newest attempt at a look taken directly before the push. A later attempt does not undo that result. If it turns red, a test is flaky, and main's own run of the same suite, which starts with the push, shows it.
- Likelihood: someone must restart a check that is already green, on a proof branch only this tool uses, within the second between the look and the push.
- The look after the push reports that case, and scripts/ci_status.py reads main after every push, with red first.
- A server-side condition needs a rule on main that requires the check. It would refuse every direct push of plans and stamps, and every other session's push, so it is the operator's setting to make, not this section's.

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T10:07:07Z
- Candidate: deca469258b6e5f98eefb716f6f551e902af812a
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 23
- Digest: 67a98bb86b8e7b2f

1. **open, P1.** A required rerun can become pending before `main` moves. (recurring: completion, reconciliation 1, reconciliation 2)  
   Class: publication-status-race  
   Path: An operator restarts a green workflow on the proof branch after the client reads its status and before GitHub accepts the push.  
   Evidence: traced the final status read at `scripts/prove.py:157` to publication at `scripts/prove.py:159` and the push at `scripts/prove.py:110`. The push has no condition on the workflow attempt. The check at `scripts/prove.py:161` can therefore report failure with the candidate already on `main`, an outcome the regression explicitly accepts at `scripts/tests/test_prove.py:169`. The writer’s note at `docs/reviews/02-engine/D02-T02-s2.md:246` explains the short interval. The supported rerun action still reaches it, and publication violates the zero-publication requirement at `docs/reviews/02-engine/D02-T02-s2.md:165`.

2. **closed.** The publication receipt identifies the implementation that passed and landed.  
   Class: final-proof-evidence  
   The resolution at `docs/reviews/02-engine/D02-T02-s2.md:240` points to a receipt present in its cited commit `fef86fabe2f1`. It records both proof runs, attempt 1 on `865c9b1158ad`, 3,870 tests with zero problems, and the remote `main` read-back at `docs/reviews/02-engine/D02-T02-s2.md:236` through `docs/reviews/02-engine/D02-T02-s2.md:238`. I verified that only review records differ between that implementation and `deca469258b6`.

3. **open, P2.** Setup failures still leave the downloadable aggregate log without the failure or result. (recurring: completion, reconciliation 1, reconciliation 2)  
   Class: aggregate-diagnostics  
   Path: A package mirror fails during the aggregate’s `apt-get update`. The job ends red before the judge runs.  
   Evidence: traced `.github/workflows/tests.yml:103` and `.github/workflows/tests.yml:104`. The first command writes a message directing the reader to the job steps. The second sends its diagnostics only to those steps. The failed setup skips the judge at `.github/workflows/tests.yml:118`, and the unconditional upload at `.github/workflows/tests.yml:125` archives only the initial message. The repair at `docs/reviews/02-engine/D02-T02-s2.md:241` covers missing shard downloads, but this earlier failure still produces neither a downloadable error nor a recorded result as required at `docs/reviews/02-engine/D02-T02-s2.md:177`.

The section contract at `todo/02-engine/TODO-02-review-tools.md:74` is unchanged. Both open causes have reached the three-pass redesign threshold.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
RECURRING: 3  
RECONCILIATION: gaps
