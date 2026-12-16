## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-16T10:15:34Z
- Candidate: 71b9211b54c540c323b1a25d68a7a48c0ba6ada6
- Effort: medium
- Lenses: plan
- Lines: 12
- Digest: 0fb11187a89a14e1

1. **P1. Lines 52, 55 and 56 omit compatibility with historical pins.** Path: `D05 T01 §2` has a stamped Codex review whose `schedule_sha` is `f1e7e4e`. A section already under review also reloads the pin from its plan candidate on its next pass. Evidence: ran `git show f1e7e4e:.conclave/reviewers.toml` through SDK `42cda31`’s `review_pin.load_pin`; it refused the committed `codex = ["astra"]` route because that pin predates `same_family`. Adding the setting to today’s pin cannot change those committed bytes. Specify a historical compatibility rule scoped to Brand’s former Astra exception. Exercise both receipt validation and the next dispatch on a pre-upgrade chain, and verify the historical evidence stays byte-identical.
2. **P1. Line 55 broadens who can review Codex work.** Path: an operator changes the model under `[reviewers.astra]` while retaining the reviewer name and route. `AGENTS.md:95` reserves review for Astra, and the candidate enforces the model restriction at `scripts/review_pin.py:67`. Evidence: ran SDK `42cda31`’s `load_pin` with `same_family = ["codex"]` and `model = "gpt-6.2"`; it accepted the route. Require a negative test for a non-Astra model at pin loading and receipt validation, alongside the positive Astra case.
3. **P1. Lines 56 and 60 enable a required input that existing open sections lack.** Path: the operator starts `D04 T01 §10`, §11 or §12 after the upgrade. Those sections begin at `todo/04-consumers/TODO-01-programs-and-sdk.md:370`, `:392` and `:414` without a `Threat model` field. Evidence: traced SDK `42cda31`’s `kits/reviewer/templates/scripts/review-dispatch.py:2625` and `:2650`. The first plan dispatch refuses before a reviewer runs. Assign the open sections that will use the new pin a committed threat model, and prove one can start through the normal dispatcher. Keep already-started chains on their governing pin.
4. **P1. Lines 54, 56 and 60 do not prove the merged Brand stamp and replan commands enforce the limits.** Path: a writer requests another reconciliation, attempts to stamp at the third open report of the same blocking class, or requests a third replan. The dispatcher and TODO graph each make a decision on these paths. Evidence: traced SDK `42cda31`’s `tests/test_todo_graph.py:19`, `:25`, `:3015` and `:4959`. The relevant graph tests import SDK templates, while Brand’s checkpoint collects `scripts/tests`. An upstream pass and `--caps` output can both survive a faulty Brand merge. Exercise the installed commands on a repeated class and on distinct classes of equal severity. Assert the refusal, the named outstanding class, the redesign and resume path, the replan limit, and the stamp’s read-back of the final disposition.
5. **P2. Lines 43, 51 and 57 conflict with the unattended writer’s instructions.** Path: the Codex runner claims this ready section. Evidence: traced `docs/codex-runner-prompt.md:73`, which explicitly forbids that runner from editing the three protected files line 43 assigns. Line 57 requires the brief to stay unchanged. Assign execution to a writer permitted to change those files and make that assignment visible at claim time, or explicitly reconcile the runner instruction for this section.
6. **P2. Line 51 omits Forge’s merge-recording step.** Path: the updater retains Brand changes while merging an upstream file. Evidence: ran `python3 -B /mnt/d/GitHub/Conclave-SDK/forge.py diff . reviewer`; it reported `both-changed` for `scripts/tests/test_three_pass.py`. SDK `42cda31`’s `forge.py:2542` classifies a retained merge against the recorded digest, and `forge.py:2923` records it against the `.kit-new` copy. Specify the target and kit for each update, use `--kit-new` and `record --merged` for retained merges, then check both kits’ recorded revisions and unresolved file states. An empty `merge_pending` alone already occurs with `both-changed` files outstanding.
7. **P2. Lines 25 and 56 give an incomplete reversal procedure.** Path: after enabling the rules, the operator follows the stated reverse path and reverts only `.conclave/reviewers.toml`. Evidence: ran the new loader against Brand’s former pin; it refused the Codex route. Specify how to disable the four schedule settings while retaining the route setting required by the installed reader. Verify that a fresh plan dispatch succeeds after reversal and that a chain started before reversal still reads its original schedule.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: Replay historical pins in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Restrict same family reviews to Astra in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Supply open section threat models in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Exercise installed limits and receipt replay in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Identify operator exception in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Record retained Forge merges in 4937824bdb1c2619680b457e091b17cb079a6038
- Planned: Reverse schedule settings independently in 4937824bdb1c2619680b457e091b17cb079a6038
