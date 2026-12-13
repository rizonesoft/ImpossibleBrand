---
schema_version: 1
id: os-reconciliation
domain: 03-switchover
status: done
title: "TODO-01 -- OS Reconciliation"
depends_on: ["contract-and-pack"]
---

# TODO-01 -- OS Reconciliation

> **Goal:** Every art change Impossible OS made after the seed is carried here without overwriting work done here, the reconciled OS commit is recorded, and the OS switch-over can prove nothing changed in its copies since.

> **Current state:** Measured 2026-11-25. The seed copied the OS art at OS commit `75c468c32`. The OS kept running after the copy (its `main` was at `c84ab391e` on 2026-11-25) but changed no art path: `git diff --stat 75c468c32..c84ab391e` over `resources/icons`, `resources/brand`, `resources/cursors`, `resources/logo`, `resources/backgrounds` and `docs/design/icons.md` is empty. No reconciliation tool exists. The OS half of the switch-over (the `brand` import kind with path mappings in its `scripts/imports.py`, removing its copies, keeping the interface half of its `icons.md`) is built by the OS roadmap, never here.

## Inputs

- `docs/specs/2026-11-25-brand-split-design.md`, the phase 4 row: three-way reconciliation against the seed, deletions and renames included, the reconciled OS commit recorded and checked again at switch-over.
- D01 T01 §1: `tools/os_probe.py locate`, which finds the OS checkout.
- Impossible OS: its art paths and OS D08 T01 §12, which compares importer destinations with the pinned `reconcile/paths.json` resource pairs.

## Outcome

- `python3 tools/reconcile.py run` brings every OS art change since the last reconciled commit here, or stops naming each path both sides changed.
- `python3 tools/reconcile.py check <OS commit>` exits 0 only when that OS commit changed no art path since the recorded reconciliation, so the OS can remove its copies safely.

**Adjacency:** all=not-applicable (a one-way maintenance tool over files; its state file and refusal messages are its only surfaces, owned by its own sections)

**Adjacency rationale:** Reconciliation is a developer tool with no records, settings or users. Its only reverse is git itself: every reconciliation is one commit that can be reverted.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Path map between the OS and this repository | -- | [x] |
| 2 | §2 | Three-way reconciliation tool | §1 | [x] |
| 3 | §3 | Reconciled state and the switch-over check | §2 | [x] |
| 4 | §4 | Seed licence comparison evidence | §1 | [x] |
| 5 | §5 | Preserve ignored signals during state publication | §3 | [x] |

## 1. Path map between the OS and this repository

> **Started:** 2026-12-13T08:57:13Z

`reconcile/paths.json` names, for each art path in the OS, where it lives here; OS D08 T01 §12 owns comparing its resource mappings to the pinned map. The document stays outside the importer.

**Phase:** 4
**Needs:** none
**Surface:** no

**Build order:**

1. Write `reconcile/paths.json`. Done when: every file of the seed maps to exactly one OS path.
2. Write `tests/test_paths.py`. Done when: a seed file with no mapping fails.

- [x] Map `resources/icons/src` to `icons/src`, `resources/icons/color` to `icons/color`, `resources/cursors` to `cursors`, `resources/logo` to `identity/png`, `resources/brand` files to `identity`, `resources/brand/src` to `identity/src`, `resources/brand/shortcuts` to `identity/shortcuts` and `resources/backgrounds` to `wallpapers`, in `reconcile/paths.json`. Done when: every seeded file maps and no two pairs overlap. Cheaper substitute: mapping folders loosely so a new OS file lands nowhere.
- [x] List `CREDITS.md` as `local_only` and protect mapped `cursors/COPYING` from deletion. Done when: the identical post-seed notice is preserved, a later licence edit surfaces and neither file can be removed automatically. Cheaper substitute: none.
- [x] Map the OS `docs/design/icons.md` art sections to `docs/icons.md` as a `document` pair, reconciled by section heading. Done when: the pair is listed with its headings. Cheaper substitute: skipping docs.
- [x] Implement the path and heading rules in `tools/reconcile_paths.py`. Done when: unknown OS resources below `resources/brand` get a named refusal, additions inside known trees map, and a change in the icon-engine paragraph of the mixed rendering section surfaces for manual review while renderer-only changes stay in the OS. Cheaper substitute: assuming shared headings always belong wholly to Brand.
- [x] Write `tests/test_paths.py` over the committed tree. Done when: `python3 -m pytest tests/test_paths.py -q` passes and fails when one mapping is removed.
- [x] Commit: `reconcile: the path map`

**Corrected after plan review:** Both current cursor notices have blob `c2e01685a8c0cdf01f0e7577115691e0dbfabc48`. Protect deletion but compare content. OS D08 T01 §12 omitted the desktop preview. Heliograph finding `1797152323206022-41434f` assigns comparison of all import pairs and the exact preview path to Impossible OS. Map each direct identity file explicitly. Review the mixed rendering section’s engine paragraph manually in D03 T01 §2.

**Seed evidence and scope:** Compare OS `75c468c3263d59f4aa281f42bfdabf2098dbd529` and Brand `0a43272787bbcd741f3743672e7ad1a49146dc74` by Git tree, independent of later moves and working edits. Cover 354 files, including the desktop preview. Exclude the four Fluent CSS files, which stayed in the OS. Check destinations against OS D08 T01 §12 at `5b5db45e4601775a800721fafa99476403a56b1f`, where the importer is still planned. Check the map offline against the Brand seed and a captured OS inventory digest. Require component-safe paths, deterministic exact files and trees, both directions, removal, misrouting, overlap, local exclusions and the document headings. Leave application and state to §2 and §3.

**Test checkpoint:** `python3 -m pytest tests/test_paths.py -q` exits 0.

**Decision and evidence:** Use explicit file and directory pairs with a refusal for unlisted OS identity assets. Reversing the map costs a data edit and inventory verification before any state is written. A two-tree comparison found all 354 exact path pairs, 353 with identical blobs. Only `icons/color/LICENSE.md` has adapted links. The same nine headings and a separate 588-character engine item were present on both OS revisions. Preserve the mapped licence notice on conflict. The OS importer handoff is a finding, with no OS checkout changes here. **Corrected 2026-12-13:** The OS seed notice (`b87488d`) and Brand seed notice (`372c8d7`) keep GPL-3.0-only. Brand changes the licence target from `../../../LICENSE` to `../../LICENSE` and the spec link from `../../../docs/design/icons.md` to `../../docs/icons.md`, with the corresponding spec label. The source label changes from `resources/icons/src/` to `icons/src/` while its destination stays `../src/`. Both notices describe committed PNGs. Brand omits the OS rendering command `bash scripts/convert-icons.sh` and attributes packing `icons.ires` to Impossible OS where the OS notice names `irespack`.

> **Verified:** 2026-12-13 | §1 | 4415b6abdeef9a9bd7a6be2d599aaa0db5c05882
> **Review:** `docs/reviews/d03-t01-s1.json`

## 2. Three-way reconciliation tool

> **Started:** 2026-12-13T09:10:34Z

`tools/reconcile.py run` compares the base (the last reconciled OS commit, first `75c468c32`), the OS `origin/main` and this repository, and applies only what changed on the OS side alone.

**Phase:** 4
**Needs:** none
**Surface:** no

**Build order:**

1. Implement the three-way comparison per mapped path. Done when: added, modified, deleted and renamed files on the OS side are each applied here.
2. Implement conflicts. Done when: a path both sides changed is never written and is named.

- [x] Read the base and OS trees with `git -C <os> ls-tree -r` and `git show`, never the OS working tree. Done when: an uncommitted OS edit is ignored. Cheaper substitute: copying from the working tree.
- [x] Apply OS-only additions and modifications here. Done when: a fixture OS change appears here byte for byte. Cheaper substitute: overwriting every mapped file.
- [x] Apply OS-only deletions here. Done when: a file the OS deleted and this side never touched is deleted here. Cheaper substitute: leaving it.
- [x] Detect renames with `git diff -M` between base and OS and apply them as renames. Done when: a renamed icon keeps any change made here. Cheaper substitute: a delete plus an add, which loses local edits.
- [x] Stop on a path changed on both sides, write nothing for it, and list it as `conflict: <path>`. Done when: the fixture conflict leaves both versions untouched and exits 1. Cheaper substitute: taking the OS version.
- [x] Reconcile the `document` pair section by section. Done when: an OS edit to the Palette section is proposed for `docs/icons.md` without touching other sections. Cheaper substitute: replacing the whole file.
- [x] Write `tests/test_reconcile.py` with throwaway OS and brand repositories. Done when: `python3 -m pytest tests/test_reconcile.py -q` passes and fails when conflict detection is removed.

**Comparison policy:** Read one pinned OS tip and verify ancestry. Compare the actual local files with the mapped OS base. An equal result is already applied. Preserve local content through a pure OS rename. Refuse an occupied destination, deletion versus edit, unsafe paths or types, index divergence on touched files and ambiguous mappings. Collect conflicts before writing anything. Never change the index, the OS or the reconciliation base here. State publication and the real switch-over run belong to §3.

**Document policy:** Compare top-level headings with Markdown boundaries, preserve all unrelated local bytes, and propose a changed art section by heading. Report mixed authoring or engine changes for manual review. Changes confined to OS interface paragraphs are ignored. Exercise these paths plus protected notices, dirty OS files, post-seed additions and reruns in `tests/test_reconcile.py`. Document the command in `README.md`.

**Corrected after plan review:** Apply clean art sections and verify the result, otherwise exit nonzero naming the heading and change. For divergent edits and manual sections offer a resolution token bound to the OS base, pinned tip, path and chosen local bytes. A rerun with the exact token keeps those bytes. Never accept an unsafe target or stale token. Test the actual CLI against configured checkouts, missing inputs and unrelated history. Check all conflict names, before and after trees, index and base.

- [x] Make `tools/reconcile.py` publish complete files by atomic replacement. Done when: an injected failure after an earlier write leaves complete bytes, preserves the index and base and converges on retry. Cheaper substitute: truncate in place.
- [x] Exercise pure and changed renames in `tests/test_reconcile.py`. Done when: an edited rename applies OS bytes only over unchanged source, a pure rename carries local edits on retry and unrelated targets are refused.
- [x] Verify affected icon families against `icons/color/SOURCES.sha256` before reporting success. Done when: a stale source or render names the family needing regeneration in a source, render and fingerprint fixture. Cheaper substitute: trusting the imported list.
- [x] Commit: `reconcile: three-way reconciliation`

**Decision and evidence:** Use per-move digests in the checkout Git directory so an interrupted move can be distinguished from an occupied target on retry. Removing this mechanism would require manual verification of carried edits after interruption. Compare regular file contents regardless of Git executable mode, which occurs on seed backgrounds and Brand SVGs. Read-only planning on the real trees found only the cursor notice and icon instructions changed. The Brand fingerprint inventory matched. The CLI checkpoint passed 26 tests, including refused redirects of the document pair.

**Test checkpoint:** `python3 -m pytest tests/test_reconcile.py -q` exits 0.

> **Verified:** 2026-12-13 | §2 | b0db3a95f6314ff08c87eef81bb780fb9225adb8
> **Review:** `docs/reviews/d03-t01-s2.json`

## 3. Reconciled state and the switch-over check

> **Started:** 2026-12-13T09:30:08Z

`reconcile/state.json` records the OS commit last reconciled; `tools/reconcile.py check <commit>` is what the OS switch-over runs before it removes its copies.

**Phase:** 4
**Needs:** none
**Surface:** no

**Build order:**

1. Write `reconcile/state.json` after each successful run. Done when: it names the OS commit reconciled.
2. Implement `check`. Done when: an OS commit that changed an art path since the state exits 1 naming the paths.

- [x] Write `{"base": "<OS commit>", "reconciled": "<date>"}` to `reconcile/state.json`, starting from `75c468c32`. Done when: a run moves `base` to the OS commit it read. Cheaper substitute: a note in the commit message.
- [x] Implement `check <commit>` comparing that OS commit with `base` over every mapped path. Done when: an unchanged OS exits 0 and a changed one exits 1 naming paths. Cheaper substitute: comparing only icons.
- [x] Run the first real reconciliation against the OS `origin/main` and commit the result. Done when: `reconcile/state.json` names a commit on the OS `main`. Cheaper substitute: none.
- [x] Document the switch-over handshake in `docs/specs/2026-11-25-brand-split-design.md` phase 4 (reconcile here, then the OS runs `check` before removing its copies). Done when: the row names both commands. Cheaper substitute: none.
- [x] Write `tests/test_reconcile_state.py`. Done when: `python3 -m pytest tests/test_reconcile_state.py -q` passes and fails when `check` ignores deletions.
**Switch-over contract:** Pin the local OS remote-tracking tip once for a run. Use the seed only for a first run. Validate state schema, date, full commit and ancestry. Publish state atomically and verify it only after the complete batch succeeds. Preserve the previous state through conflicts, failed writes and reruns. Keep the same date on an unchanged rerun. A check requires existing state and a real descendant commit or the base itself. It compares the two committed snapshots, reports every changed OS path including both rename endpoints, derived copies and the document pair, and ignores unrelated files. It never writes either checkout. Exercise missing and invalid state, Git failures, stale history, conflicting changes, publication failures and retries through the fixture repositories. Record the real OS revision and manual decisions here.

**Corrected after plan review:** Run the checker from the exact Brand import pin with its map and state, match the import record to that base and check the exact pre-removal OS commit. The base self-check is a smoke test only. Exercise all change types, unknown Brand artwork, boundary renames and unrelated descendants with exact paths and unchanged trees and indexes. Refuse missing tracked or staged state before publication. Capture the full real tip, verify notice and manual decisions from the resulting Brand commit and test single-commit reversal. Run both reconciliation suites, including token retry after failed publication and refusal after success.

- [x] Commit: `reconcile: state and the switch-over check`

**First reconciliation:** Captured OS `origin/main` at `787ce02b938080853f59ae29aeac3d12ef59d0e6`. The added OS cursor notice already matched Brand byte for byte. The authoring change describes the OS literal-colour converter and OS contract generation. Kept Brand's palette resolution and tooling instructions via a heading-specific acceptance. Reversal costs one Brand commit revert and a new reconciliation. The base smoke check and a plain rerun succeeded. All 53 reconciliation tests passed together.

**Test checkpoint:** `python3 tools/reconcile.py check <the recorded base>` exits 0 and `python3 -m pytest tests/test_reconcile_state.py -q` exits 0.

> **Verified:** 2026-12-13 | §3 | 51cdc7c79cb95771cad0c7921bddbda82a7b2298
> **Review:** `docs/reviews/d03-t01-s3.json`

## 4. Seed licence comparison evidence

> **Started:** 2026-12-13T09:07:07Z

> **Spawned-by:** D03 T01 §1 (completion review)

The only unequal seed blob is the icons licence notice. Account for both changes in the §1 evidence without altering either seed or its art.

**Phase:** 4
**Needs:** none
**Surface:** no

**Build order:**

1. Compare the committed licence notices. Done when: both differences are identified from the two seed revisions.
2. Append a dated correction at the §1 evidence sentence. Done when: the link and build wording differences are explicit.

- [x] Compare `icons/color/LICENSE.md` at Brand `0a43272` with `resources/icons/color/LICENSE.md` at OS `75c468c32`. Done when: the licence and specification destinations are distinguished from the changed source label and unchanged `../src/` destination.
- [x] Check the `Rasters` lines for the renderer command and packing attribution. Done when: the two accounts of how PNGs are generated and packed are distinguished.
- [x] Record both differences at the §1 decision in `todo/03-switchover/TODO-01-os-reconciliation.md`. Done when: the record explains the sole unequal blob and preserves the historical contract. Cheaper substitute: mentioning links alone.
- [x] Commit: `docs: account for both seed notice changes`

**Test checkpoint:** `python3 -m pytest tests/test_paths.py -q` exits 0 and the §1 correction matches the two committed notices.

> **Verified:** 2026-12-13 | §4 | a5148a4957f7cde8ec51a95e1eef8664480b0ef4
> **Review:** `docs/reviews/d03-t01-s4.json`

## 5. Preserve ignored signals during state publication

> **Started:** 2026-12-13T09:47:08Z

> **Spawned-by:** D03 T01 §3 (completion review)

An operator using nohup expects a disconnect to leave reconciliation running. The state publisher currently overrides an inherited ignored hangup.

**Phase:** 4
**Needs:** none
**Surface:** no

**Build order:**

1. Reproduce a hangup with an ignored disposition in a subprocess. Done when: the regression fails on the current publisher.
2. Preserve ignored dispositions throughout publication. Done when: the update succeeds and normal cancellation still works.

- [x] Exercise inherited SIG_IGN in `tests/test_reconcile_state.py`. Done when: a hangup during publication preserves the ignored disposition and the verified state is published.
- [x] Correct `publication_signals` in `tools/reconcile.py`. Done when: ignored signals remain ignored and all other temporary handlers restore their prior dispositions on success and failure.
- [x] Set explicit baseline dispositions in the ordinary cancellation tests and exercise each managed signal as ignored in a child. Done when: a real signal after exchange preserves SIG_IGN, state advances to the pinned tip and all prior handlers including a callable are restored on both successful publication and injected failure.
- [x] Commit: `reconcile: preserve inherited ignored signals`

**Test checkpoint:** `python3 -m pytest tests/test_reconcile_state.py -q` exits 0 including supervisor cancellation and ignored hangup.

> **Verified:** 2026-12-13 | §5 | 24512e5b61b1da63ab6ba423a3679a33e943209e
> **Review:** `docs/reviews/d03-t01-s5.json`

## Verification

- `python3 tools/reconcile.py run` on the real OS reports no conflicts and `reconcile/state.json` names the OS commit read; `python3 tools/reconcile.py check` on that commit exits 0.
- `python3 scripts/todo-graph.py validate` and `python3 scripts/todo-graph.py plan --check` pass.
