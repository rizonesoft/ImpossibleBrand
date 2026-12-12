## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:17:37Z
- Candidate: d46358fcfda17f7b1fab3283288ff74009c9fbdb
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 51
- Digest: c5cfe1cfe828d073

## adversarial

Verdict `needs-attention`

1. **P1** `scripts/codex-runner.sh:37` abandons unpushed commits on restart. **Path:** The operator stops the runner after it commits a section but before it pushes, then starts it again. **Evidence:** `traced`. A committed change leaves `git status --porcelain` empty. Lines 36-37 then move the detached HEAD to `origin/main`, leaving the commit outside the runner’s history. `install` can do the same to a live runner through line 51.
2. **P2** `scripts/codex-runner.sh:34` accepts any existing checkout as the runner’s worktree. **Path:** An operator points `CODEX_RUNNER_WORKTREE` at the main checkout, or the default sibling path already contains a separate clone. **Evidence:** `traced`. Lines 34-39 check only for `.git`. A clean main checkout gets detached at line 37. A dirty checkout proceeds to the writer launch at lines 82-85 if it contains the brief.
3. **P2** `docs/codex-runner-prompt.md:9` allows two writers to take the same row. **Path:** Claude and Codex select the first ready row before either has announced it. **Evidence:** `traced`. Both can read an empty inbox, send their announcement and pass the open-row check at line 10 while neither has shipped. `helio working` reports overlap but does not award ownership. Both writers can therefore start the same section and spend its review allowance.

## integration

Verdict `needs-attention`

1. **P1** `docs/codex-runner-prompt.md:20` tells the runner to rebase reviewed commits and immediately push their replacements. **Path:** Claude pushes an unrelated section after Codex’s review but before its push. **Evidence:** `traced`. The prescribed rebase rewrites local commit IDs while the findings file retains the reviewed IDs. The command then pushes without reviewing the new candidate. `scripts/lib/todo_graph.py:798` checks plan-candidate ancestry and `scripts/lib/todo_graph.py:706` checks completion-candidate ancestry, so rewritten evidence can also prevent the eventual stamp.
2. **P2** `scripts/codex-runner.sh:67` loses the configured worktree when launching an installed shortcut. **Path:** An operator installs with `CODEX_RUNNER_WORKTREE` set to a custom path and later opens the shortcut from Windows. **Evidence:** `traced`. The shortcut puts the path in `--cd` but does not pass the override to the new launcher. Line 25 recomputes the default `../Brand-codex`, and line 84 launches there. A space in the configured path also splits the unquoted `--cd` argument.
3. **P2** `docs/codex-runner-prompt.md:26` requires green CI even though this repository has no configured CI workflow. **Path:** Every runner section reaches the post-push check at line 21. **Evidence:** `ran` `python3 -B scripts/ci_status.py --since-last` at the candidate tip. It exited zero with `ci-status: no CI workflow in this repository (.conclave/ci.json, .github/workflows/); nothing to watch`. The runner has no green run it can truthfully report.

## source-defect

Verdict `needs-attention`

1. **P1** `scripts/review_pin.py:73` extends the owner’s Astra-only exception to every model invoked through the Codex CLI. **Path:** A maintainer changes the user-editable reviewer pin to use Sol for Codex-written work. **Evidence:** `ran` `check_route("codex", ["sol"], {"sol": {"cli": "codex", "model": "gpt-6.1-sol"}})` and `returned_review` with that reviewer and an approval footer. The route returned normally and the approval counted as `True`. The predicate receives neither the reviewer identity nor its model.
2. **P2** `docs/codex-runner-prompt.md:20` says the section skill requires one push per section. **Path:** A runner follows the brief through a normal completion review and stamp. **Evidence:** `traced`. `.codex/skills/process-todo-section/SKILL.md:131` requires a push when completion review starts and explicitly covers later pushes for a repair and the stamp. Following the brief literally either leaves the stamp local or skips the pre-stamp push.

## consistency

Verdict `needs-attention`

1. **P2** `docs/codex-runner-prompt.md:31` prohibits work that the same brief assigns. **Path:** The runner selects the pack-check section when it becomes ready. **Evidence:** `traced`. `todo/01-pack/TODO-01-contract-and-pack.md:225` requires an edit to `.conclave/unattended.json`. The ready-row selection at brief line 8 has no exclusion for that row, while line 31 forbids every `.conclave/` edit.
2. **P2** `scripts/codex-runner.sh:89` reports a successful stop even when tmux fails. **Path:** The operator uses `stop` after the runner exits, or while its tmux socket is inaccessible. **Evidence:** `traced`. The arm discards `kill-session` stderr and unconditionally executes `echo`. The caller receives the success message and the exit status of `echo`, so it cannot distinguish a completed stop from a control failure.

## quality

Verdict `needs-attention`

1. **P2** `scripts/tests/test_review_dispatch.py:489` makes the wrong reviewer a required success case. **Path:** A future change correctly restricts the own-family exception to Astra. **Evidence:** `traced`. The fixture at line 29 identifies Sol as `gpt-6.1-sol`. Lines 489-493 require both Sol’s route and its recorded completion to pass. A correct restriction would fail this test, while the present overbroad implementation satisfies it.
2. **P3** `scripts/codex-runner.sh:15` incorrectly promises that the launcher running is always main’s. Lines 18-19 copy and execute the existing script before line 33 fetches main. Start from a worktree one launcher revision behind and that invocation still executes the older copy.

## optimization

Verdict `needs-attention`

1. **P2** `docs/codex-runner-prompt.md:16` places plan advice on the section’s critical path. **Path:** A runner requests advice for an uncached section while the advisory service is slow. **Evidence:** `traced`. The brief directs a foreground invocation before building. `scripts/plan-advice.sh:34` waits for the adviser, with a default timeout of 1,800 seconds. `AGENTS.md:86` explicitly requires background execution so the build spends no time waiting for advice.

LENS adversarial: findings
LENS integration: findings
LENS source-defect: findings
LENS consistency: findings
LENS quality: findings
LENS optimization: findings
HIGHEST: P1
OVERALL: needs-attention

## Round 2: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:21:07Z
- Candidate: 5f062d46baed4362418f10cf462ee35bf1daca4b
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 35
- Digest: a9cd0d6ead5a47eb

### adversarial: needs-attention

1. **P1** `scripts/codex-runner.sh:101` can stop another session. **Path:** The runner has exited, but a sibling such as `impossible-brand-codex-debug` is still running. **Evidence:** traced. tmux accepts a unique session-name prefix. Both `has-session` at line 100 and `kill-session` at line 101 use the same unqualified target, so both select the sibling. The start and attach paths use the same lookup. Use exact tmux targets for existing sessions.
2. **P2** `scripts/codex-runner.sh:100` reports a successful stop when it cannot inspect tmux. **Path:** tmux is missing from `PATH`, or its socket is inaccessible. **Evidence:** ran the candidate’s `stop` case with `T() { return 127; }`. It printed `the Codex runner is not running (impossible-brand-codex)` and exited `0`. Line 104 likewise reports a dead session on a probe error.

### integration: needs-attention

3. **P1** `docs/codex-runner-prompt.md:17` can publish a section whose gate refused it. **Path:** Row A has local implementation commits when its gate fails. The brief directs the runner to set A aside and build row B in the same worktree. **Evidence:** traced. The rebase at line 11 retains A’s commits, B is committed on top of them, and the push at line 22 publishes all of `HEAD` to `main`. B’s successful review cannot clear A’s failed gate. The runner needs to isolate the parked commits before moving on.
4. **P1** `docs/codex-runner-prompt.md:9` assumes Claude participates in the row-claim protocol. **Path:** Claude starts the first ready row before Codex polls Helio. **Evidence:** traced. `.claude/skills/process-phase/SKILL.md:52` tells Claude to process open rows in table order. `docs/unattended-prompt.md:9` tells it to check Helio between sections. Neither requires Claude to announce the row it selected. Codex sees no earlier claim, so both writers can build the same row. The second inbox read at line 10 cannot detect an announcement that was never sent.
5. **P2** `docs/codex-runner-prompt.md:22` treats every rejected push as a concurrent push. **Path:** A server-side branch rule or pre-receive hook rejects `HEAD:main`. **Evidence:** traced. The instruction says to merge and retry. With `origin/main` already merged, that retries the identical rejected update indefinitely. Retry only a non-fast-forward rejection after the remote ref advances.

### source-defect: needs-attention

6. **P1** `docs/codex-runner-prompt.md:22` misstates the stamp’s candidate requirement. **Path:** Completion starts on commit A, another writer advances `main`, and the prescribed retry pushes conflict-free merge M while the review of A finishes. **Evidence:** traced. `scripts/lib/todo_graph.py:1096` requires the final reviewed SHA to equal the stamped SHA for an ordinary completion. A is an ancestor of M, so the brief says the review suffices, but the stamp refuses M. The schedule also accepts only one returned completion review per findings file (`.codex/skills/review-todo-section/SKILL.md:77`). The push and review instructions need to agree on the exact candidate before starting that pass.
7. **P2** `docs/codex-runner-prompt.md:33` names `.conclave/launchers.json` as the runner’s protected launcher. **Path:** A ready TODO changes `scripts/codex-runner.sh` and the writer follows the brief’s file boundary. **Evidence:** traced. `AGENTS.md:19` identifies the shell script as the launcher, and `scripts/codex-runner.sh:77` makes the shortcut invoke that script directly. The prohibition names a different file, leaving the writer free to change its own launch behavior.

### consistency: needs-attention

8. **P2** `scripts/review-dispatch.py:1` and `scripts/review_pin.py:1` lose their executable bits. **Path:** An operator or existing caller invokes either CLI directly by its shebang. **Evidence:** ran `./scripts/review-dispatch.py --help` and `./scripts/review_pin.py --check` at the candidate. Both returned `Permission denied`. `git diff --summary` confirms both modes changed from `100755` to `100644`.

### quality: needs-attention

9. **P2** `scripts/review_pin.py:79` accepts any model identifier containing `astra` as a hyphen-delimited word. **Path:** An operator edits the reviewer model in `.conclave/reviewers.toml` and validates the route before use. **Evidence:** ran `check_route("codex", ["alias"], {"alias": {"cli": "codex", "model": "not-astra-at-all"}})`. It returned normally, and `counts_as_review("codex", "codex", "not-astra-at-all")` returned `True`. This establishes a false pass in the pin validator. It does not establish that the provider would run that model. The regression cases should cover an embedded `astra` token outside a supported model identifier.
10. **P2** `scripts/codex-runner.sh:99` has no regression test for the changed stop behavior. **Path:** A future change to the shell case can report success on a failed probe or kill without failing the suite. **Evidence:** ran `git grep -n 'codex-runner' 5f062d46 -- 'scripts/tests/**'`, which returned no matches. The candidate’s added tests exercise Python review routing. A launcher test using a fake tmux would have caught finding 2 without touching a live session.

### optimization: approve

LENS adversarial: findings
LENS integration: findings
LENS source-defect: findings
LENS consistency: findings
LENS quality: findings
LENS optimization: clean
HIGHEST: P1
OVERALL: needs-attention

## Round 3: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:24:18Z
- Candidate: 783143782b836d1eab98020d7e20e6c9ac8f3014
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 45
- Digest: 60891bcc9b5235bf

## adversarial

Verdict `needs-attention`

1. **P1** `docs/codex-runner-prompt.md:17` parks only committed work. **Path:** Row A fails a gate before its implementation is committed, and the runner moves on to row B. **Evidence:** traced. The prescribed `git branch ... HEAD` records only the current commit. With `HEAD` already at `origin/main`, the following `git checkout --detach origin/main` succeeds and leaves A’s staged, unstaged, and untracked files in place. B’s next commit can therefore include A’s staged changes even if the runner stages only B’s paths. The parked branch also lacks the changes needed to resume A.
2. **P2** `scripts/codex-runner.sh:51` accepts another writer’s linked worktree. **Path:** An operator sets `CODEX_RUNNER_WORKTREE` to an existing sibling worktree on a development branch. **Evidence:** traced. The check accepts any top-level linked checkout sharing this repository’s Git directory. If its clean branch points at `origin/main`, line 59 detaches it. If it has local commits, line 55 preserves the branch attachment and line 106 starts the Codex writer on that branch. Both outcomes violate the runner’s dedicated, detached-worktree boundary.

## integration

Verdict `needs-attention`

3. **P1** `docs/codex-runner-prompt.md:22` gives an executable merge-and-push command that skips the gate rerun required on the very next line. **Path:** Claude advances `main` while Codex is preparing its completion candidate. **Evidence:** traced. Following line 22 literally runs `git push origin HEAD:main` immediately after a successful merge. A conflict-free merge can combine incompatible changes, and the resulting commit is already on `main` before line 23’s gate rerun can catch them.
4. **P1** `.claude/skills/process-phase/SKILL.md:52` coordinates row selection with Claude but leaves Claude’s push procedure incompatible with the new runner. **Path:** Codex pushes while the unattended Claude writer has locally reviewed commits awaiting its first push. **Evidence:** traced. `docs/unattended-prompt.md:11` directs Claude to run `git pull --rebase origin main` before every push. On diverged histories this rewrites Claude’s local candidates. The review record still names the old SHAs, and `scripts/lib/todo_graph.py:1085` requires successive reviewed candidates to share ancestry. Distinct row claims do not prevent this failure.
5. **P2** `docs/codex-runner-prompt.md:9` uses a repeatable notification as a fresh ownership claim. **Path:** Codex yields a contested row as instructed at line 10, then retries that row after the earlier writer leaves it open. **Evidence:** traced. Both attempts use the identical `--key 'codex-runner <row>'`. Installed `helio help` states that sending the same key again sends nothing new. The retry therefore produces no fresh announcement for a competing writer to observe, and the earlier withdrawal remains the latest Codex message about ownership.

## source-defect

Verdict `needs-attention`

6. **P2** `docs/codex-runner-prompt.md:23` incorrectly requires the last reviewed SHA to equal the stamped SHA for a capped section. **Path:** A section reaches the reconciliation cap with a final finding that needs a code fix. **Evidence:** traced. `.codex/skills/review-todo-section/SKILL.md:96` requires the writer to commit that fix after the last pass and stamp without another pass. `scripts/lib/todo_graph.py:1093` requires the fix commit to follow the reviewed commit, and line 1096 explicitly accepts that ancestry for `capped`. Following the brief’s unconditional equality rule leaves this section unable to finish.

## consistency

Verdict `needs-attention`

7. **P3** `scripts/review_pin.py:207` still tells the operator that a rejected Codex route requires a different family. Reproduce by validating a Codex-to-Sol route, as `scripts/tests/test_review_dispatch.py:514` does. The diagnostic omits Astra, the installed and intended same-family correction.

## quality

Verdict `needs-attention`

8. **P3** `scripts/tests/test_codex_runner.py:88` checks only stdout for the healthy `status` cases. Change `status` to print the expected alive or dead line and then exit `1`. Both assertions still pass, although callers now receive failure for a successful probe.

## optimization

Verdict `approve`

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

## Round 4: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:27:11Z
- Candidate: 105b4b48d9ee09fc41f52c647f60035e8467164d
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 46
- Digest: e2418189d049c389

## adversarial

Verdict `needs-attention`

1. **P1** `docs/codex-runner-prompt.md:24` sends the runner to its next row with the rejected row’s commits still on `HEAD`. **Path:** A pre-push hook rejects row A. The runner reports the refusal and starts row B. If the hook accepts B’s tip, pushing B also publishes A. **Evidence:** traced. Line 24 omits the parking procedure at line 17. The rebase at line 11 retains A’s local commits, and line 22 pushes the entire resulting history to `main`. The refusal needs the same isolation and clean-worktree check as a gate failure.

2. **P1** `docs/codex-runner-prompt.md:11` can rewrite reviewed work after a supported stop and restart. **Path:** Stop the runner after its round review and before its first push. Let Claude advance `main`, then restart the runner. **Evidence:** traced. `scripts/codex-runner.sh:59` preserves the local commits, but line 110 launches a fresh session with the row-selection brief. If that session selects a new row, line 11 tells it to rebase the existing commits. The review still names their original SHAs, and `scripts/lib/todo_graph.py:1085` requires those SHAs to remain in the review chain’s ancestry. Startup needs to resume or isolate the interrupted section before selecting another row.

## integration

Verdict `needs-attention`

3. **P2** `docs/codex-runner-prompt.md:17` depends on the failing gate succeeding in order to park the work. **Path:** The staged icon checker or TODO validator itself breaks while a row has uncommitted changes. The runner follows the documented instruction for a failure in the gate machinery. **Evidence:** traced. The parking command invokes ordinary `git commit`. `.githooks/pre-commit:6` runs the TODO hook and line 7 runs the staged icon checker. A repeated refusal stops the `&&` chain before either the parked branch or the clean checkout exists. The runner cannot continue to another ready row as instructed.

4. **P2** `.claude/skills/process-phase/SKILL.md:52` still gives repeat claims the same Helio key. **Path:** Claude announces a row, yields to an earlier claimant, then takes the still-open row again in the same session after that claimant withdraws. **Evidence:** traced. Both announcements use `<this session> <row>`. The installed `helio help` states that resending a key sends nothing new. Codex therefore cannot observe Claude’s second claim. The fresh key at `docs/codex-runner-prompt.md:9` fixes only the Codex sender.

## source-defect

Verdict `needs-attention`

5. **P2** `docs/codex-runner-prompt.md:17` instructs the writer to run `git add -A` before examining what it will commit. **Path:** An operator stops a session with an unrelated untracked file in its retained worktree. A later gate failure triggers parking. **Evidence:** traced. `AGENTS.md:60` requires inspection of every dirty file before staging, and line 61 requires the writer to stop before touching unsafe or secret-bearing changes. The parking command stages the entire worktree and commits it to a persistent local branch. Its only status check comes afterward, when the unrelated file is already in Git history.

## consistency

Verdict `needs-attention`

6. **P3** `scripts/lib/todo_graph.py:1172` still tells a Codex writer that a round must come from another model family. Reproduce with an Astra round whose footer disagrees with the claimed verdict. The combined validation emits the old family requirement even though line 1171 applies the new Astra exception. The same obsolete rule remains in the operator-facing module documentation at `scripts/review_pin.py:16`.

## quality

Verdict `needs-attention`

7. **P2** `scripts/tests/test_codex_runner.py:56` leaves the repaired worktree ownership check without a regression test. **Path:** A later launcher edit removes the branch-worktree refusal, allowing `start` to detach another writer’s clean branch worktree. **Evidence:** traced. Every launcher invocation in the test class at lines 56 through 96 uses `stop` or `status`. Removing `scripts/codex-runner.sh:54` through line 57 leaves every assertion unchanged. A `start` test should supply a branch-backed sibling worktree and verify refusal, the original branch attachment, and no `new-session` call.

## optimization

Verdict `approve`

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

## Round 5: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:30:00Z
- Candidate: 10a1e5cd923939da18a3deb4242ddcc610570fca
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 46
- Digest: 8ced64dd15d9e562

## adversarial

Verdict `needs-attention`

1. **P1** `docs/codex-runner-prompt.md:7` misses an unfinished row immediately after a successful candidate push. **Path:** Stop the runner after it pushes row A’s completion candidate but before the completion review starts. Restart it while row B is ready review debt. **Evidence:** `traced`. Line 23 requires that pre-review push. At this point the tree can be clean and `HEAD` equal to `origin/main`, so both recovery checks at line 7 are empty. Lines 9 and 10 then prioritize B while A still needs review and a stamp. Restart needs to reconcile the outstanding claim with the row’s stamp before selecting new work.

2. **P2** `scripts/codex-runner.sh:54` accepts another writer’s detached worktree as its own. **Path:** Set the supported `CODEX_RUNNER_WORKTREE` override to a detached sibling checkout being used to review an older commit. **Evidence:** `traced`. Lines 49 through 57 establish only that the directory is a linked, detached worktree of this repository. With a clean ancestor of `origin/main`, line 63 moves the reviewer’s checkout. With local edits, lines 59 and 110 instead launch the writer among those edits. Neither path establishes runner ownership.

## integration

Verdict `needs-attention`

3. **P2** `docs/codex-runner-prompt.md:12` uses the Helio inbox to decide who won a claim, but that inbox can omit the earlier claim. **Path:** Leave 99 older fresh messages in the lane, then have Claude and Codex announce the same ready row. **Evidence:** `ran` `helio help`, which describes an inbox showing the oldest 99 fresh rows and grouping held messages by kind. Both announcements can therefore fall outside the displayed rows on the second read. Both writers can proceed. The ownership decision needs a lookup that returns the claims for the specific row.

4. **P2** `scripts/codex-runner.sh:91` drops the configured session name from the desktop shortcut. **Path:** Install with both a custom worktree and `CODEX_RUNNER_SESSION=brand-second`, then open the shortcut from Windows while the default session is alive. **Evidence:** `traced`. Line 91 restores only `CODEX_RUNNER_WORKTREE`. Line 26 selects the default session name, and lines 105 through 113 attach to that existing session without consulting the configured worktree. The shortcut opens the wrong writer.

## source-defect

Verdict `needs-attention`

5. **P2** `scripts/codex-runner.sh:63` can overwrite a local file during the automatic checkout, contrary to `AGENTS.md:62`. **Path:** Keep an ignored local file in the runner worktree, then advance `origin/main` to a commit that tracks that path. Restart the runner. **Evidence:** `traced`. The porcelain check at line 59 omits ignored files. Line 63 uses Git checkout’s default overwrite-ignore behavior, so the incoming tracked copy can replace the local contents. `git checkout --no-overwrite-ignore` would make this transition refuse safely.

## consistency

Verdict `needs-attention`

6. **P3** `scripts/lib/todo_graph.py:655` and `scripts/lib/todo_graph.py:791` still tell the operator that a completion or plan review must come from another model family. Reproduce by submitting a Codex/Astra record with a malformed verdict footer. The stamp rejects the footer but its diagnostic also presents the authorized reviewer family as invalid. The stamp instructions repeat the obsolete requirement at `.codex/skills/review-todo-section/SKILL.md:171`.

## quality

Verdict `needs-attention`

7. **P2** `scripts/tests/test_codex_runner.py:163` does not verify that restart launches a session to resume preserved work. **Path:** Change the dirty-or-ahead branch of `worktree()` to print its existing preservation message and return failure before launching Codex. **Evidence:** `traced`. The first start writes `started` to the fake tmux log. The second start’s exit code is ignored, and lines 164 and 165 check only the message and unchanged SHA. The test still passes with restart broken. Assert a successful second exit and a second `new-session` call.

## optimization

Verdict `approve`

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

## Round 6: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:32:34Z
- Candidate: 17bff42ce9fe6a323044220022608442487e9938
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 43
- Digest: 0d4d603cfa4c9f38

## adversarial

Verdict `needs-attention`

1. **P1** `scripts/codex-runner.sh:65` moves an unfinished row off its pushed candidate during restart. **Path:** Stop Codex after it pushes candidate A and before its completion review. Let Claude advance `main` to B, then restart Codex. **Evidence:** `traced`. The worktree is clean and A is already reachable from `origin/main`, so both checks at line 65 are empty. Line 69 checks out B without consulting `codex-runner-row`. The marker at `docs/codex-runner-prompt.md:7` stores only the row name, while `.codex/skills/review-todo-section/SKILL.md:74` directs completion review to use the tip SHA. The restart therefore presents Claude’s B as the candidate for A’s review.
2. **P1** `scripts/codex-runner.sh:61` allows two live sessions to write in the same worktree. **Path:** Start session A, then start session B with a different `CODEX_RUNNER_SESSION` and the same `CODEX_RUNNER_WORKTREE`. **Evidence:** `traced`. Line 48 writes A’s session name to the owner marker. Line 61 checks only that the file exists. Lines 111 and 116 probe and launch B by its own name, so B starts beside A even if A has uncommitted edits. Both sessions also share the same current-row file.

## integration

Verdict `needs-attention`

3. **P2** `docs/codex-runner-prompt.md:12` filters out the events needed to settle a claim. **Path:** A claimant withdraws while the row remains open, then another writer claims it. **Evidence:** `ran` `printf '%s\n' 'R taken by A' 'R left to B by A' 'R taken by B' | grep -F 'R taken by'`. The output contains both claims and omits A’s withdrawal, making A appear to retain priority. The same filter excludes the shipping message at line 28. `.claude/skills/process-phase/SKILL.md:52` uses the same lookup.

## source-defect

Verdict `needs-attention`

4. **P2** `docs/codex-runner-prompt.md:13` can overwrite ignored local files during a normal row transition, contrary to `AGENTS.md:62`. **Path:** Keep an ignored file in the runner worktree. While the session is alive, have another writer push a commit that tracks that path, then let the runner start its next row. **Evidence:** `traced`. The clean-tree check at line 7 omits ignored files. The checkout at line 13 uses Git’s default overwrite-ignore behavior. The protection added at `scripts/codex-runner.sh:69` applies only when starting the launcher.

## consistency

Verdict `needs-attention`

5. **P3** `.codex/skills/independent-review/SKILL.md:3` still describes a different model family as unconditional. Read the skill description used for discovery, then compare it with lines 14 and 16, which authorize Astra to review Codex. The three skill mirrors retain the same contradiction.

## quality

Verdict `needs-attention`

6. **P2** `scripts/tests/test_codex_runner.py:155` leaves the pushed-candidate restart regression untested. **Path:** Run the restart test against this candidate. **Evidence:** `traced`. Lines 159 through 162 create a local commit and leave it unpushed. The test therefore exercises the preservation branch at `scripts/codex-runner.sh:65` every time. It never writes the current-row marker, pushes the candidate, or advances remote `main`, so it passes with finding 1 present.

## optimization

Verdict `approve`

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

## Round 7: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:34:34Z
- Candidate: 1f12488dd2ed5601cb3ba0d5f666a6511cd20db6
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 44
- Digest: 25635893510e8a0d

## adversarial

Verdict `needs-attention`

1. **P1** `scripts/codex-runner.sh:129` can kill an unrelated tmux session. **Path:** An operator has a live session named `impossible-brand-codex`, or sets `CODEX_RUNNER_SESSION` to the name of another project’s session, then runs `stop`. **Evidence:** `traced`. Line 33 checks only that the exact name exists. Line 129 kills it without checking the worktree, owner marker, or whether this launcher created the session. The same collision makes `start` skip the ownership check at line 119 and attach to the unrelated session at line 124.
2. **P2** `scripts/codex-runner.sh:48` can leave a newly created worktree permanently refused by the launcher. **Path:** Interrupt the first `start` after `git worktree add` succeeds but before the owner marker is written, or exhaust disk space during the marker write. **Evidence:** `traced`. On retry, the directory exists, so line 46 skips initialization. Lines 63 to 65 refuse the missing or empty marker. Both `start` and `install` then require manual recovery.

## integration

Verdict `needs-attention`

3. **P2** `.claude/skills/process-phase/SKILL.md:52` tells a losing claimant to leave the row without publishing a withdrawal. **Path:** Codex claims a row first, Claude announces a competing claim and steps aside, then Codex withdraws while the row is still open. **Evidence:** `traced`. Under the ownership rule at `docs/codex-runner-prompt.md:12`, Claude’s claim is now the earliest outstanding one. Claude has moved on, while the next writer sees the row as taken. The Codex brief specifies a withdrawal message for the loser, but the Claude procedure omits it.
4. **P2** `docs/codex-runner-prompt.md:11` gives every Codex runner the same claimant identity. **Path:** Launch two sessions with distinct `CODEX_RUNNER_SESSION` and `CODEX_RUNNER_WORKTREE` values and have both select the same ready row. **Evidence:** `traced`. `scripts/codex-runner.sh:25` and line 26 support distinct worktrees and sessions. Both claims nevertheless say `taken by the Codex runner`. Within the same second they also have identical deduplication keys. Neither runner can identify the other as the winner from the prescribed log lookup, and both can build the row.

## source-defect

Verdict `needs-attention`

5. **P2** `docs/codex-runner-prompt.md:24` leaves ignored files exposed during the other automatic Git transition. **Path:** Keep an ignored local file in the runner worktree, then have another writer push a commit that tracks that path before the runner integrates `main`. **Evidence:** `traced`. Line 13 uses `--no-overwrite-ignore` for checkout, but line 24 directs the runner to use `git merge` with its default `--overwrite-ignore` behavior. The merge can replace the local file without the confirmation required by `AGENTS.md:51`. The same issue applies to the merge-based pull at `docs/unattended-prompt.md:11`.

## consistency

Verdict `needs-attention`

6. **P3** `scripts/review-dispatch.py:147` still documents `returned_one_pass` as requiring another model family. Reproduce by comparing its docstring with the predicate at line 151 and the Codex/Astra acceptance test at `scripts/tests/test_review_dispatch.py:494`. `scripts/review_pin.py:889` repeats the obsolete contract for recorded rounds.

## quality

Verdict `needs-attention`

7. **P2** `scripts/tests/test_codex_runner.py:187` can pass when restart preserves the pushed candidate but never resumes the runner. **Path:** Make `start` return success before `new-session` whenever the current-row marker exists. **Evidence:** `traced`. Lines 187 to 190 assert exit status, the preservation message and the candidate SHA. All three still match. The fake tmux log already contains `started` from line 173, and the test never checks for a second launch. The neighboring unpushed-work test clears the log and checks that restart actually launches.

## optimization

Verdict `approve`

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

## Round 8: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T17:37:17Z
- Candidate: 6fd42d994f143a84553635108ab3c9273b8b1e90
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 44
- Digest: 039bcc019294a85c

## adversarial

**Verdict `needs-attention`**

1. **P2** `scripts/codex-runner.sh:145` can kill a replacement tmux session. **Path:** An operator runs `stop` while the checked session exits and another launcher reuses its name for a different worktree. **Evidence:** `traced`. Line 35 verifies the worktree, but line 145 resolves the session name again for `kill-session`. If the replacement appears between those calls, the kill targets the replacement. The attach calls at lines 136 and 141 have the same race. Carry the verified tmux session ID through to the action.
2. **P2** `scripts/codex-runner.sh:79` treats a failed Git query with empty stdout as proof that the worktree can move. **Path:** Restart a runner with an unpushed detached commit while an object read fails during `git rev-list`. **Evidence:** `traced`. Line 79 tests the length of command output and discards the exit status. With a clean index and no row marker, line 85 can move `HEAD` to `origin/main`, leaving the unpublished commit recoverable only through Git history such as the reflog. Reproduce by making only `rev-list` return nonzero with empty stdout on the unpushed-work restart path.

## integration

**Verdict `needs-attention`**

3. **P2** `docs/codex-runner-prompt.md:7` makes restart bypass claim arbitration. **Path:** Two writers announce the same row. The later claimant records its current row and is interrupted before it checks the claim log or publishes its withdrawal. **Evidence:** `traced`. Line 7 directs a restarted runner to resume the recorded row. Line 12 checks ownership only after a new announcement. Following the restart instruction lets the losing writer build alongside the winner. Restart must reconcile the recorded row against outstanding claims before resuming it.
4. **P2** `.claude/skills/process-phase/SKILL.md:52` can leave an open row claimed indefinitely. **Path:** Claude wins a claim, then parks the row under the documented `at_cap = "hold"` path and proceeds to another row. **Evidence:** `traced`. Line 52 prescribes withdrawal for a losing claimant but gives the winning claimant no release step when it leaves a row unstamped. Under `docs/codex-runner-prompt.md:12`, that claim still owns the row. A later runner skips it even after the condition that caused the hold clears.

## source-defect

**Verdict `needs-attention`**

5. **P2** `docs/unattended-prompt.md:11` still permits the unattended writer to overwrite ignored local data during a merge. **Path:** The main worktree has an ignored file and another writer pushes a commit that starts tracking that path. **Evidence:** `traced`. The prescribed `git pull --no-rebase --no-edit origin main` uses Git’s default overwrite behavior for ignored files. The Codex runner’s equivalent merge at `docs/codex-runner-prompt.md:24` explicitly protects them. This leaves the second writer exposed to the same data loss identified in round 7, contrary to `AGENTS.md:51`.

## consistency

**Verdict `needs-attention`**

6. **P3** `.codex/skills/independent-review/agents/openai.yaml:3` still advertises a different-family reviewer for every writer. Compare the displayed skill description with `.codex/skills/independent-review/SKILL.md:16` and the installed Codex-to-Astra route. The receipt documentation at `scripts/lib/todo_graph.py:637` and `:771` repeats the obsolete restriction.

## quality

**Verdict `needs-attention`**

7. **P2** `scripts/tests/test_codex_runner.py:120` lets the launcher omit its tmux ownership marker while every launch test stays green. **Path:** Remove `-e "CODEX_RUNNER_WORKTREE=$WT"` from `new-session` at `scripts/codex-runner.sh:132`. A real runner then starts, but subsequent `status`, `attach`, and `stop` refuse it as foreign. **Evidence:** `traced`. The launch fake at lines 120 to 124 records only `started` and discards the arguments. The control fake at line 20 supplies the expected marker from the test environment independently of launch. A start followed by status against the same fake session would exercise the broken contract.

## optimization

**Verdict `approve`**

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P2  
OVERALL: needs-attention

## Round 9: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Run: 2026-12-12T18:43:07Z
- Candidate: 4d532ce7c5884ffea595eef296ce3fc42d5fecb6
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 29
- Digest: 78abbaead61c6242

### adversarial: needs-attention

1. **P2** `scripts/codex-runner.sh:115` A reinstall deletes the icon referenced by the existing shortcut before it publishes the replacement. **Path:** The operator reinstalls the runner and the move into Windows AppData fails, or the install is interrupted between `rm` and `mv`. **Evidence:** traced. With an existing shortcut, stop execution after the `rm` on line 115. The old `.lnk` still references the deleted ICO because the shortcut is saved only at line 131. Publish the new icon and save the shortcut before removing obsolete icons.

### integration: needs-attention

2. **P2** `scripts/codex-runner.sh:112` The installer can report success after the `number` command fails, even though the installed shortcut has no lane number. **Path:** The operator runs `install` and the temporary filesystem fills while Python writes `runner.ico`. **Evidence:** traced. A nonzero exit at line 112 takes the warning branch at line 117. The installer then saves the generic WSL icon initialized at line 108 and prints `created` at line 132. Propagate the rendering failure before saving the shortcut.

### source-defect: approve

### consistency: needs-attention

3. **P2** `scripts/campaign-icon.py:67` The port embeds Inter Bold outlines without adding Inter and its licence to `CREDITS.md`, as `AGENTS.md:16` requires for third-party art. **Path:** The committed renderer distributes the outlines with every checkout. **Evidence:** ran `git show 4d532ce:CREDITS.md`. Its third-party art table lists only Adwaita. The SIL OFL comment beside the outlines does not update that table.

### quality: needs-attention

4. **P2** `scripts/tests/test_campaign_icon.py:305` The two-digit regression passes when the renderer drops the first digit. **Path:** A glyph-selection regression makes lane `16` display as `6` on the installed shortcut. **Evidence:** ran the candidate’s test in memory with `number_pill_digits` forwarded to the original renderer using `digits[-1:]`. It reported `Ran 1 test ... OK`. A single `0` has white strokes on both sides of the sampled midpoint. The command test at line 316 checks only the ICO signature, so it also permits the wrong number. Compare the rendered lane `16` pill against an expected `16` image.
5. **P3** `scripts/campaign-icon.py:534` The ported docstring refers maintainers to `number_pill` for its geometry, but that function exists only in the upstream OS renderer. Reproduce with `git grep -n 'def number_pill(' 4d532ce -- scripts/campaign-icon.py`. The module’s command examples at lines 4 to 6 also omit `number`.

### optimization: approve

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: clean  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: clean  
HIGHEST: P2  
OVERALL: needs-attention
