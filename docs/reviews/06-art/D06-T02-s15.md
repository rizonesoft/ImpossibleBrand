## Plan self-check:

1. Each Done when names a command that exits non-zero on failure (check_icons, palette lint, check.py, approved.py, icon_quality --check) or an exact path count from `git status`; a hard-coded record fails approved.py, which recomputes sheet pixels and source hashes.
2. A failing check stops the build at that step; repairs go into the drawing and the checks rerun. The engine and pack builds are rerunnable after interruption (docs/icons.md, Building a generated system icon), and nothing is pushed until every gate passes.
3. No silent loss: only the 24 listed paths change by hand; every other change is a generated output, checked by diffing `git status` against the 24 paths plus generated files.
4. Commands and flags checked today: `icon_quality.py {apps,system-16,system-24,system-main} [--check]`, `icon_engine.py build|score|sheet <key>`, `approved.py <commit> <stems>`, `pack.py build`, `gallery.py`, `check.py` all exist in tools/.
5. All 24 `repo` paths exist on HEAD 3931d5a; all 17 keys exist in icons/status.json with icons/approved/<key>.json records.
6. Public names and paths are unchanged, so consumer pins and older packs are unaffected; the generated mains of file_archive, folder_downloads and folder_documents are not touched.
7. items.json is parsed and every id must map to exactly one existing repo path; files carrying `<metadata>` or `xmlns:c2pa` are cleaned first (none found).
8. One writer: the main checkout on main; `git status` is read before staging.
9. Linux/WSL only for the tools; the input zip is read from the Windows desktop and unpacked into the session scratch on Linux.
10. Input is unpacked outside the repository; files are copied by explicit path from items.json, no globbing into icons/.
11. Every non-Commit item names one action, a backticked path, a Done when, and a Cheaper substitute.
12. Refusals: lint/check failures stop the step; the review recording refuses stale evidence (approved.py); icon_quality --check refuses mismatched hashes.
13. Threat model names platform, concurrent writers, external input origin, and that inputs never land outside their listed paths.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-5
- Run: 2026-12-21T21:05:41Z
- Candidate: e9ac169f7e624a04a6708fb312c52c7e2d873459
- Effort: medium
- Lenses: plan
- Lines: 24
- Digest: a3e6175bf84623d0

1. **P1.** The downloaded manifest controls what gets overwritten. **Path:** A wrong or hostile archive supplies both `<id>` and `repo`. **Evidence:** traced `todo/06-art/TODO-02-asset-quality.md:471,480,485`. Counting 24 changed paths after copying cannot establish that they are the approved 24 or detect a write outside the checkout. Bind the batch to an independently approved archive digest or exact inventory. Before writing, verify all 24 unique ID-to-path mappings across the 17 families, confine extraction and source reads to scratch, and restrict destinations to the approved tracked regular files. Exercise refusal for an escaping path, a duplicate destination and a substituted family, with no destination changed.

2. **P1.** An interrupted copy can destroy a local edit or leave a partial drawing in place. **Path:** A target already has an uncommitted edit, or the filesystem fills during step 1. **Evidence:** traced `todo/06-art/TODO-02-asset-quality.md:476,480,485`. The first status check is after the overwrite, and `git status` cannot establish whether another writer is running. Establish writer ownership and capture target state before copying. Prepare and validate the complete batch in scratch, replace each file atomically, and specify how to resume or reverse an interrupted batch while preserving independent edits. Verify recovery from a failure partway through the 24 files.

3. **P1.** The prescribed approval command cannot verify this batch. **Path:** The builder passes the two changed apps and 15 system families to `approved.py` before committing. **Evidence:** traced `tools/approved.py:213-234,240-247`. It reads `design/apps.json`, requires the app sources to match the supplied baseline, prefixes keys with `app_`, and reads packed exports from HEAD. The changed apps violate its baseline assumption and the system families take the wrong lookup path. Replace the command at §15 lines 483 and 490 with verification that accepts intentional changes, resolves both namespaces, and reads sources, reviews, exports and manifest from the same candidate. Include it in line 494. Prove it rejects a stale review for one app and one system family.

4. **P2.** The gallery is generated before its final review records exist. **Path:** A changed drawing invalidates its existing review, or a changed icon appears as a comparison neighbour on another family’s sheet. **Evidence:** traced §15 lines 488-490 and `tools/gallery.py:129-134,339-348`. The gallery binds approval to source hashes, comparison identity and sheet pixels. Writing the 17 JSON records after generating `site/` leaves stale cards, and the affected review set can extend beyond 17. Discover every invalidated sheet, inspect and refresh its review, then regenerate the gallery and verify the resulting cards.

5. **P1.** A visibly wrong replacement can satisfy the visual checkpoint. **Path:** A palette repair or the alternative folder composition loses a distinguishing detail that the operator approved. **Evidence:** traced §15 lines 487-490 and `tools/gallery.py:113-117,194-202`. Naming the discrepancy satisfies line 489. A recorded visual `fail` is valid and yields `Needs review`, which a check for `Pending` alone misses. For each input, verify the stated correction against its approved comparison at the affected sizes and on both grounds. For the two mains, compare both alternatives across the main-derived sizes. Require the selected artwork to pass the recognition, legibility and neighbour checks in `docs/icons.md:73-82`, and require each affected card to read `Finished`. Repair or explicitly defer a failed drawing before claiming the batch complete.

6. **P2.** The quality checkpoint accepts unresolved repairs. **Path:** A refreshed inspection records a failed size or ground as pending. **Evidence:** traced §15 lines 491,494 and `tools/icon_quality.py:406-413`. `--check` reports pending items but only `--release` makes them fail. Use `--check --release` for all four groups, as the preceding release section does, and refresh the actual inspection observations alongside the measurements.

7. **P2.** The final checkpoint does not prove that the public inventory and unrelated artwork survived the rebuild. **Path:** Regeneration changes an unrelated export or drops a public path while the regenerated manifest and gallery agree with the new tree. **Evidence:** traced §15 lines 476,485,488,494. The 24-path comparison happens before regeneration. Compare the final candidate’s public names, paths and sizes with the pre-build revision. Verify unchanged source and export bytes outside the approved families, and check each affected size against its selected source.

8. **P2.** The stated build prerequisites omit inputs required by the first lint and render. **Path:** A builder starts on the specified Linux/WSL environment with Python 3 and `rsvg-convert`. **Evidence:** traced §15 lines 476,481,486, `tools/palette.py:245-250` and `README.md:23`. Lint locates an Impossible OS checkout and reads the token file from its fetched `origin/main`. Rendering requires Pillow and the documented Python version. Name those prerequisites and resolve them before overwriting artwork.

9. **P2.** The import does not establish redistribution rights for the external drawings. **Path:** The downloaded batch contains third-party artwork and the import strips its metadata before commit. **Evidence:** traced §15 lines 471,485,492 and `AGENTS.md:16`. Establish provenance for the batch before stripping metadata. If any art is third-party, verify its licence and add the required `CREDITS.md` entry before committing it.

10. **P2.** The section ends without handing the reviewed pack to its release owner. **Path:** The art commit lands and consumers remain on the previous pin. **Evidence:** traced §15 lines 492-498, the TODO’s release requirement at line 19, and `README.md:37-46`. The earlier §14 release covers a different batch. Tie §15 completion to the existing post-review release procedure with the reviewed SHA, previous verified pin, new tag and verified OS notice. Use the documented same-tag retry if notice delivery fails.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: 1 archive digest and inventory refusal before writes in the corrected section
- Planned: 2 dirty-target check, atomic copy, resume and reverse in the corrected section
- Planned: 3 approved.py limited to the two app families after the commit; system families verified by gallery cards and check.py
- Planned: 4 reviews recorded before the gallery; touched neighbours included
- Planned: 5 every affected card must read Finished; failed points repaired or reported
- Planned: 6 quality checks with --check --release and refreshed observations
- Planned: 7 public inventory and unrelated bytes compared with the pre-build revision
- Planned: 8 prerequisites named and checked (Pillow, Playwright, rsvg-convert, fetched OS origin/main)
- Planned: 9 provenance recorded: the operator's own revisions, no third-party art
- Planned: 10 release by the README procedure after the stamp

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T00:40:22Z
- Candidate: 57111a25dc07ea7f63b649e66726f6ed9a70f451
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 26
- Digest: 71add3fd82feb2ec

### adversarial: needs-attention

1. **P1.** Splitting straight edges makes a visible staircase pass the geometry check. `tools/check_icons.py:379` tests whether consecutive SVG commands alternate axes. An extra vertex in the middle of a straight edge breaks that sequence without changing a pixel. **Path:** An external SVG drawing can retain intermediate vertices along its filled outline. **Evidence:** `ran` `check_drawing(..., size=16, geometry_only=True)` on the filled path `M6 6H12V12H18V18H24V36H6Z` and received `steps`. The same outline written as `M6 6H9H12V9V12H15H18V15V18H21H24V36H6Z` returned `[]`. Rendering both with `rsvg-convert -w 16 -h 16` produced identical pixels.

### integration: approve

### source-defect: needs-attention

2. **P1.** Omitting `Z` makes the checker miss a staircase across the closing edge of a filled path. `tools/check_icons.py:375` wraps the search only for explicitly closed subpaths. The renderer also closes open subpaths for filling, a distinction the sibling edge check already handles at `tools/check_icons.py:338`. **Path:** A downloaded small drawing uses a filled SVG path with implicit closure. **Evidence:** `ran` the 16 px geometry check on `M12 12H18V18H24V36H6V6H12Z` and received `steps`. Removing only the final `Z` returned `[]`. Both paths produced identical pixels with `rsvg-convert -w 16 -h 16`. The visible outline meets the five-edge refusal rule in `docs/icons.md:336`.

### consistency: needs-attention

3. **P3.** The handover identifies the wrong frozen art baseline. `docs/phase-runs/2026-12-22-phase-2.md:25` says the baseline moved to `1235ec3`. Compare that line with `tests/gitfixtures.py:30`, which pins `66bfdc7`. Using the handover SHA to reproduce the comparison selects the art before the six corrections.

### quality: approve

### optimization: approve

LENS adversarial: findings  
LENS integration: clean  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: clean  
LENS optimization: clean  
HIGHEST: P1  
OVERALL: needs-attention

- Implemented: gap 1, straight edges with extra points are joined before the stairs check, in df18b60b0e08 at tools/check_icons.py:380; pytest tests/test_check_icons.py -k step -> 5 passed
- Implemented: gap 2, a fill closes an open path before the stairs check, in df18b60b0e08 at tools/check_icons.py:370; pytest tests/test_check_icons.py -k step -> 5 passed
- Implemented: gap 3, the run file names 66bfdc7 as the baseline, in df18b60b0e08 at docs/phase-runs/2026-12-22-phase-2.md:25; read back against tests/gitfixtures.py:30 -> same commit

## Done-when check:

- Candidate: 1a8153993ec2f780e9eeabb77422fd0407e68007
1. [PASS] Check `impossible-brand-improved-drawings.zip` and its `items.json` in scratch before writing -> import_batch.py on the archive and on three broken manifests -> 24 mappings printed; the escaping path, the duplicate destination and the other family were each refused with no file written
2. [PASS] Copy each drawing over its path with a temporary file and `os.replace` -> import_batch.py --copy on a clean tree, then git diff --name-only against the pre-build commit -> 24 source drawings changed and no other
3. [PASS] Run `python3 tools/palette.py lint` and `python3 tools/check_icons.py` -> both commands on the candidate -> exit 0 and 128 icons, 0 problems; the registry_editor seams and the six smooth redraws are named in the section and the run file
4. [PASS] Compare the new `obbrowse` and `windows_tools` mains with a composition of `parts/folder.py` -> compose of the folder part against both mains -> the folder body has the same path data, the glyphs have no part, so the hand-authored mains are kept
5. [PASS] Run `python3 tools/icon_engine.py build` and `python3 tools/pack.py build` -> both builds, then the manifest against the pre-build commit -> 348 public assets with the same names, sources and sizes: True; 17 families changed; 24 source drawings changed
6. [PASS] Score and sheet each of the 17 families -> icon_engine.py score and sheet, and pixel comparison with the improved panels -> no failed mechanical point; the six smooth redraws are the only renders that differ from their pictures, on purpose
7. [PASS] Record each review in `icons/approved/<key>.json`, then run `python3 tools/gallery.py` -> count of verdicts in site/icons.html -> 113 finished, 15 needs-review as before this section, 0 pending
8. [PASS] Refresh `docs/quality/` with `tools/icon_quality.py` -> --check --release for apps, system-16, system-24 and system-main -> exit 0 for all four
9. [PASS] Move the frozen art baseline of `tests/test_seed_identity.py` and `tests/test_approved.py` -> pytest of both files with test_icon_quality.py and test_check_icons.py -> 233 passed
10. [PASS] Run `python3 tools/approved.py <candidate> clock weather` -> the command on the candidate -> exit 0, app_clock and app_weather finished

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T01:15:05Z
- Candidate: 1a8153993ec2f780e9eeabb77422fd0407e68007
- Effort: low
- Lenses: plan-delivery, record
- Lines: 38
- Digest: df0532d93d48f5b0

## Part 1. Completeness

1. **missing-in-scope.** The import verifies the ZIP digest, but the manifest and SVG bytes it copies come from a separately supplied scratch directory. It checks family names and counts, so swapping the 16 px and 24 px destinations within one family can pass. This is a gap in the import check. I found no evidence that the shipped drawings were swapped. See `bin/import_batch.py:11-33` in the section handover.
2. **present.** Each individual replacement uses a temporary file, `os.replace` and byte-for-byte readback. The section identifies the 24 tracked paths for reversal. See handover `bin/import_batch.py:37-44` and `todo/06-art/TODO-02-asset-quality.md:494`.
3. **missing-in-scope.** The promised rerun after interruption refuses its own completed replacements as dirty. Per-file atomicity preserves each drawing, but a rerun cannot finish the batch. See handover `bin/import_batch.py:38-44`.
4. **present.** The handover records the original palette and geometry results, the registry seam repairs, the render comparison and the folder-main decision. The run file identifies the six later departures from the approved pictures and their reversal commit. See handover `HANDOVER.md:14-18` and `docs/phase-runs/2026-12-22-phase-2.md:30,41-42`.
5. **present.** The build record covers the renders, pack, scores for all 17 families and review records for changed drawings and neighbours. The pixel-stair repair record names the regression command and its five passing cases. See handover `HANDOVER.md:14` and `docs/reviews/06-art/D06-T02-s15.md:102-103`.
6. **missing-in-scope.** The requirement that every touched gallery card read Finished is unmet. The handover explicitly identifies `app_perihelion` as a touched neighbour, and its candidate review still contains a failed point. Recording that failure was correct. Ticking the Finished requirement was not. See handover `HANDOVER.md:21`, `icons/approved/app_perihelion.json:17` and `todo/06-art/TODO-02-asset-quality.md:499`.
7. **present.** The shared frozen baseline identifies the corrected art commit. The run record agrees with the fixture. See `tests/gitfixtures.py:30` and `docs/phase-runs/2026-12-22-phase-2.md:25`.
8. **missing-in-scope.** The record does not establish the full checkpoint against `1a815399`. The phase record reports an app approval pass alongside earlier art commits. The review addendum records five focused stair tests and a baseline readback. Neither identifies an exact-candidate result for the four release groups, both app cards and the three named test files together. See `todo/06-art/TODO-02-asset-quality.md:505`. This is an evidence gap, not an observed test failure.
9. **present.** The release has an explicit post-stamp owner procedure and same-tag notice retry. Its timing and the two open stamp fields are consistent with the section contract. See `todo/06-art/TODO-02-asset-quality.md` §15, “Corrected 2026-12-22 while building.”

## Part 2. Excellence

The closest alternative is importing the operator-approved resvg drawings directly from the pinned archive. That preserves the association between archive members and their bytes, but provides no independent Brand geometry or gallery verdict. Two shortfalls affect that comparison under the scheduled lenses.

1. **in-scope.** Bind every copied SVG to its approved archive member and exact destination. Target 24 verified mappings and zero writes on a same-family size swap.
2. **in-scope.** Make the reviewed gallery a reliable advantage over the before-and-after panels. Target zero touched cards short of Finished, with the evidence read back at the reviewed SHA.

## Gap list

1. **P1.** The archive digest does not bind the imported bytes or exact destinations. `missing-in-scope`, `in-scope`.  
   Class: archive-member-binding  
   Path: The operator supplies a downloaded ZIP and a separately unpacked drawing directory. Evidence: traced handover `bin/import_batch.py:12-16,22-29,43`. The digest covers one input while the writer reads the other, and destination validation compares only family stems.
2. **P2.** An interrupted import cannot resume by rerunning the copy. `missing-in-scope`.  
   Class: interrupted-import-resume  
   Path: A cancellation or full disk interrupts the copy after its first successful replacement. Evidence: traced handover `bin/import_batch.py:38-43`. On retry, the dirty-target guard exits before checking whether that target already contains the approved bytes.
3. **P2.** A touched neighbour still fails the Finished requirement. `missing-in-scope`, `in-scope`.  
   Class: touched-gallery-verdict  
   Path: Updating `registry_editor` changes the comparison sheet for `app_perihelion`. Evidence: traced handover `HANDOVER.md:21`, candidate `icons/approved/app_perihelion.json:17` and the checked obligation at `todo/06-art/TODO-02-asset-quality.md:499`.
4. **P2.** The full checkpoint lacks a result tied to the reviewed candidate. `missing-in-scope`.  
   Class: candidate-checkpoint-record  
   Path: The release owner relies on the section record after the six redraws and checker repairs. Evidence: traced `docs/phase-runs/2026-12-22-phase-2.md:25` and `docs/reviews/06-art/D06-T02-s15.md:102-104` against the exact-candidate requirement at `todo/06-art/TODO-02-asset-quality.md:505`.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
COMPLETION: gaps

- Implemented: gap 1, the import writes only bytes of the verified archive and binds each id to exactly one drawing, in 6fc1106616c0 at tools/import_drawings.py:52; pytest tests/test_import_drawings.py -> 11 passed, and a replay of the approved archive on febaada equals the 24 drawings of 1235ec3 except the two reported registry_editor seams
- Implemented: gap 2, a rerun skips drawings already replaced and completes the batch, in 6fc1106616c0 at tools/import_drawings.py:78; pytest tests/test_import_drawings.py::test_interrupted_copy_resumes -> 1 passed
- Filed: D06 T02 §17 (gap 3, app_perihelion and the other touched cards with a fail recorded before this batch) because the operator told this batch to change no other drawing, and those fails predate it at febaada
- Implemented: gap 4, the whole test checkpoint ran on the exact commit 6fc1106616c0a89e45bea9d87273a40a29b0fc01, in 6fc1106616c0 at todo/06-art/TODO-02-asset-quality.md:505; lint, check_icons, check.py, four icon_quality --release groups and approved.py exit 0, gallery 113 finished and 0 pending -> 247 passed

## Checkpoint on 6fc1106616c0a89e45bea9d87273a40a29b0fc01

- python3 tools/palette.py lint -> exit 0: 
- python3 tools/check_icons.py -> exit 0: check_icons: 128 icons (40 in icons/apps, 88 in icons/src), 0 problems
- python3 tools/check.py -> exit 0: Brand pack verified against 67eaf06b1b26b04e6faf1709c635d92136beafea: 384 icon drawings
- python3 tools/icon_quality.py apps --check --release -> exit 0: apps: 400 views on each ground in 74.320s
- python3 tools/icon_quality.py system-16 --check --release -> exit 0: system-16: 88 views on each ground in 17.614s
- python3 tools/icon_quality.py system-24 --check --release -> exit 0: system-24: 176 views on each ground in 80.281s
- python3 tools/icon_quality.py system-main --check --release -> exit 0: system-main: 616 views on each ground in 59.748s
- python3 tools/approved.py 6fc1106616c0a89e45bea9d87273a40a29b0fc01 clock weather -> exit 0: app_weather: hand-authored, 3 approved SVGs, 9 PNGs, 7 judgements, finished
- python3 -m pytest -q tests/test_check_icons.py tests/test_import_drawings.py tests/test_icon_quality.py tests/test_approved.py tests/test_seed_identity.py -> exit 0: 247 passed in 5772.20s (1:36:12)
- gallery:  113 data-verdict="finished"  15 data-verdict="needs-review" 

## Writer note: open Commit item and Implementation Order row are ticked by stamp per docs/reconciliation-review-prompt.md

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-22T03:52:17Z
- Candidate: 6fc1106616c0a89e45bea9d87273a40a29b0fc01
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 28
- Digest: e27e79f85f6a64a0

1. **closed.** The digest now covers the same archive bytes used to read the manifest and drawings. The importer derives the destination filename from the drawing ID and size before writing. The same-family size-swap test checks that rejection leaves every target unchanged. `tools/import_drawings.py:38`, `tools/import_drawings.py:52`, `tests/test_import_drawings.py:53`. The writer records the resolving SHA, passing tests and 24-drawing replay at `docs/reviews/06-art/D06-T02-s15.md:170`.  
   Class: archive-member-binding

2. **closed.** A retry skips targets that already contain the approved bytes and checks the remaining targets for independent edits before continuing. The regression interrupts publication after two replacements, reruns the copy and compares all four final drawings. `tools/import_drawings.py:83`, `tests/test_import_drawings.py:80`. The resolving SHA and passing test are recorded at `docs/reviews/06-art/D06-T02-s15.md:171`.  
   Class: interrupted-import-resume

3. **open, P2.** The touched `app_perihelion` card still reads **Needs review**. (recurring: completion, reconciliation 1)  
   Class: touched-gallery-verdict  
   Path: The `registry_editor` redraw changed the comparison sheet for `app_perihelion`, bringing that neighbour within the Finished requirement at `todo/06-art/TODO-02-asset-quality.md:499`.  
   Evidence: ran `git show 6fc1106:site/icons.html` and read the card at `site/icons.html:288` and its verdict at `site/icons.html:289`. The visual review still records a failure at `icons/approved/app_perihelion.json:17`. The filing at `docs/reviews/06-art/D06-T02-s15.md:172` assigns future work to §17. It does not close the in-scope gap or earn the PASS recorded at `docs/reviews/06-art/D06-T02-s15.md:115`.

4. **closed.** The checkpoint now identifies the repaired SHA and records successful results for all four release groups, both requested app names and the test suite, with 247 tests passing. The implementation receipt is at `docs/reviews/06-art/D06-T02-s15.md:173` and the candidate-bound results begin at `docs/reviews/06-art/D06-T02-s15.md:175`. Direct readback of the candidate confirms **Finished** for Clock at `site/icons.html:1114` and Weather at `site/icons.html:1404`. The remaining touched-card failure is gap 3.  
   Class: candidate-checkpoint-record

5. **P2.** Verification loads the entire external ZIP into memory before checking its digest or any member size. (recurring: reconciliation 1)  
   Class: unbounded-archive-read  
   Path: An operator follows the documented verify-only command with an oversized downloaded file, including a wrong file that would ultimately fail the digest check.  
   Evidence: traced the command at `docs/icons.md:395` to the unconditional `read_bytes()` at `tools/import_drawings.py:101`. The per-member limit at `tools/import_drawings.py:70` runs only after the archive allocation. On a memory-constrained WSL instance, verification can exhaust available memory before reporting the mismatch.

The repair leaves §15’s contract unchanged. The added checklist obligation belongs to §17 at `todo/06-art/TODO-02-asset-quality.md:551`.

LENS adversarial: findings  
LENS integration: clean  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
RECURRING: 2  
RECONCILIATION: gaps
