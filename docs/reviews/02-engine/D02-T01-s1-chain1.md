## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T09:59:25Z
- Candidate: ef7d98aa138d8752f4965be356b3ce415aea8e55
- Effort: medium
- Lenses: plan
- Lines: 22
- Digest: edd140a29e88d398

1. **P1, §1 lines 65, 68, 74.** The prescribed palette command rejects committed app artwork before rasterization. **Path:** A cold build reaches `icons/apps/browser.svg`. **Evidence:** `ran` `python3 tools/palette.py resolve icons/apps/browser.svg --theme light`. It exited with `stop-color unknown paint #6BD3FA`. Specify how the renderer selects literal-paint handling for apps and the historical seed while retaining strict resolution for current system drawings and the generated-bin mapping. Test that an unknown system paint still fails.

2. **P1, §1 lines 69, 70, 74.** The alternate-output and theme rules leave the canonical light pack exposed. Line 70 names the canonical fingerprint file even when `--out` selects another directory. Nothing defines what happens when someone selects `contrast` and omits `--out`. **Path:** An author previews a contrast rendition in the same checkout used to build the pack. **Evidence:** `traced` `tools/pack.py:69` and `tools/pack.py:111`. The pack reads the canonical hashes and PNGs and checks their agreement and dimensions. A consistently re-fingerprinted contrast export can pass. Specify the renderer’s `--theme` choices, require a separate destination for non-light output, write `SOURCES.sha256` inside the selected destination, and test that the canonical PNGs and manifest remain byte-identical.

3. **P1, §1 line 76.** Preserving only the fingerprint file on failure permits a mixture of old, new and truncated PNGs under the old manifest. **Path:** A renderer timeout or full disk occurs after some sizes have been written. **Evidence:** `traced` `tools/pack.py:71` and `tools/pack.py:112`. The next pack build hashes those files against the preserved manifest and refuses the family. Require staged writes, publish cache success only after output publication succeeds, and specify recovery from an interrupted publication. Fail a render after at least one size succeeds, then retry and verify every PNG and hash against a clean build.

4. **P1, §1 lines 68, 74, 76.** The plan does not distinguish an intentionally single-drawing seed family from a current family whose required drawing is missing. **Path:** An author moves or deletes `browser.16.svg` during an edit. A renderer can silently substitute the main drawing and fingerprint the wrong 16 px export. **Evidence:** `traced` `tools/pack.py:77` and `tools/pack.py:105`. The current pack requires the approved files and reads both native overrides. Require preflight refusal naming the missing current drawing, with a test that preserves existing outputs. Keep the single-drawing behavior for the historical fixture.

5. **P2, §1 lines 70, 76.** No rule reconciles outputs when a family is removed or renamed. **Path:** An approved rename leaves nine PNGs under the former name in a warm destination. **Evidence:** `traced` `tools/reconcile.py:183` and `tools/reconcile.py:191`. Reconciliation enumerates physical PNGs as well as manifest entries, so dropping only the old hash rows leaves a stale family. Specify removal of previously managed exports and cache entries, preserve unrelated files, and test a rename against the exact inventory of a clean build.

6. **P2, §1 lines 71, 74, 76.** The non-default-theme test can pass with a renderer hardwired to light. **Path:** An implementer chooses `dark` for the required alternate render. **Evidence:** `ran` a comparison of the 315 roles in `palette.json`. None differ between light and dark, while 314 differ between light and contrast. `git grep -il 'var(--' HEAD -- icons/src icons/apps` found no committed token-bearing drawing. Assert actual contrast pixels for a known role and exercise a token-bearing fixture through the renderer, including the pinned fallback. Change a used token in a warm destination and verify the affected output.

7. **P2, §1 lines 65, 66, 70, 73, 80.** The final checkpoint passes on a successful no-op, and identical PNG bytes cannot prove that unaffected families were skipped. **Path:** A stub returns zero over the populated checkout, or an incremental build rerenders every family to identical bytes. **Evidence:** `ran` `git diff --exit-code -- icons/color` on the untouched candidate. It exited zero without rendering. Make the checkpoint run `tests/test_render.py`, require an exact path-and-hash comparison from an empty destination, and observe actual rasterizer calls on a warm run. Assert zero calls for a no-op and exactly the affected family’s nine sizes after an edit.

8. **P2, §1 lines 69, 72.** The refusal checks do not require a failing exit status and an untouched destination. **Path:** A caller invokes the renderer without `rsvg-convert`, receives the installation hint, and continues because the command returned success. **Evidence:** `traced` `todo/02-engine/TODO-01-icon-engine.md:72` and `:80`. The first criterion checks the message, while the checkpoint’s `&&` relies on exit status. Require a nonzero exit, the relevant diagnostic, and no writes for a missing executable, escaped output path, or duplicate output name.

9. **P3, §1 line 76.** The authoring-document update omits `AGENTS.md:14`, which directs agents to edit icons in Impossible OS while Brand lacks a renderer. Update that instruction alongside `README.md` and `docs/icons.md`, preserving the separate phase 4 reconciliation rule.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: Resolve current system art strictly and support seed and app literals in 549545a
- Planned: Isolate themed previews and their fingerprints in 549545a
- Planned: Stage output before publishing and exercise failure recovery in 549545a
- Planned: Refuse incomplete native families in 549545a
- Planned: Prune managed output on rename in 549545a
- Planned: Test real contrast and token pixels in 549545a
- Planned: Count actual rasterizer calls and require cold verification in 549545a
- Planned: Assert refusal diagnostics, status and unchanged output in 549545a
- Planned: Correct renderer instructions alongside the art rules in 549545a

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:08:17Z
- Candidate: e3d28d5127f3d00387581580bc5f3d0aff058d0b
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 38
- Digest: 5a344efb457998a5

### adversarial: needs-attention

1. **P1** `tools/render.py:83` can turn a directory read error into mass deletion. **Path:** A render runs while `icons/apps` is inaccessible or temporarily moved. `Path.glob()` yields no app drawings, the remaining system drawings satisfy the nonempty check, and lines 176 and 186 treat the missing app exports as obsolete. **Evidence:** `ran` `render.inventory('light')` with `os.scandir` raising `PermissionError` only for `icons/apps`, then evaluated the renderer’s stale-output calculation against the committed manifest. It accepted 88 families and marked **360 committed PNGs** for deletion.
2. **P1** `tools/render.py:192` leaves a race that can discard an unrelated file. **Path:** An editor atomically saves a file in the preview directory after the final snapshot and before the directory exchange. **Evidence:** `traced` lines 183 and 192–197. The staged directory retains the earlier inode, the exchange moves the newly saved file into the old directory, and `rmtree` deletes it. To reproduce deterministically, pause immediately before `rename_atomic`, save an existing preview note by replacement, then resume.
3. **P2** `tools/render.py:59` allows a converter to survive cancellation of the renderer. **Path:** CI cancels the render, or the test harness times out and kills its process group. **Evidence:** `traced` `tests/gitfixtures.py:27` and `:33` and `tools/render.py:59–69`. The converter starts a separate session. Killing the renderer’s group does not reach it, and a terminated renderer cannot execute its exception handler. The timeout test covers the inner `communicate()` timeout only.

### integration: needs-attention

4. **P1** `tools/render.py:194` publishes the PNGs and fingerprint file before a fallible cache write. **Path:** An author changes a family and runs the renderer with a readable but unwritable `build/render-cache/`, or the disk fills while saving the cache. **Evidence:** `traced` lines 194–200 and 215–217. The exchange commits the changed outputs, cleanup removes the previous directory, then the cache error returns exit 1. This violates the explicit requirement to preserve the fingerprint file on failure. Making just the existing cache directory read-only reproduces the ordering without interfering with output staging.
5. **P2** `tools/render.py:93` bypasses the pinned-contract reader. **Path:** A render follows an interrupted contract pull, or a pull changes the pin during a render of token-bearing families. **Evidence:** `traced` `tools/contract.py:424–433`, `:441–450`, `tools/pack.py:153` and `tools/palette.py:308`. The pack reader recovers interrupted publication and verifies that `os.json` belongs to `source.json`. The renderer opens `os.json` directly, then opens it again for each token-bearing drawing. It can fail on a recoverable pin, accept a damaged pair, or resolve one output set against two pin revisions.
6. **P2** `tools/render.py:158` does not fully identify the rasterizer used for a cached family. **Path:** A system update changes Cairo or libpng while leaving `/usr/bin/rsvg-convert` unchanged. **Evidence:** `ran` `ldd /usr/bin/rsvg-convert`, which showed dynamic dependencies on both `libcairo.so.2` and `libpng16.so.16`. Lines 158–168 hash only the executable and the existing outputs. A library update that changes rasterization or PNG encoding therefore leaves a warm build serving old bytes while a cold build uses the new implementation.

### source-defect: needs-attention

7. **P1** `tools/render.py:118` accepts system paints that bypass palette resolution. **Path:** An SVG editor saves a system drawing with `style="fill:#abcdef"`. **Evidence:** `ran` the exact `palette.resolve` and `render.convert` calls used for system drawings on a rectangle with that style. Conversion succeeded and produced RGB `(171, 205, 239)`. `tools/palette.py:298` skips the `style` attribute, so an unknown literal can enter the published PNG despite the strict system-paint contract.
8. **P2** `tools/render.py:93` requires the OS packed sizes to equal all nine Brand fallback sizes. **Path:** A new OS pin drops a packed size while Brand still covers every size the OS requests. **Evidence:** `ran` `render.inventory('light')` with only the last size removed from the contract in memory. It refused with `pinned OS sizes differ from the nine export sizes`. The governing design at `docs/specs/2026-11-25-brand-split-design.md:43` assigns the nine fallback sizes to Brand and requires them to *cover* the OS sizes.

### consistency: needs-attention

9. **P2** `tools/render.py:101` accepts family names that the repository’s icon checker rejects. **Path:** An author adds a complete triple named `New-Icon`. **Evidence:** `traced` the renderer’s `[A-Za-z0-9_-]+` check against `tools/check_icons.py:56` and `:642–645`. Rendering publishes all nine exports and their fingerprints, then the required checker rejects each source filename. The shared naming rule requires lowercase components separated by single underscores.

### quality: needs-attention

10. **P2** `tests/test_render.py:40` couples the moving `HEAD` fixture to today’s fixed count of 1,152 PNGs. **Path:** The next approved icon adds one triple and nine correctly committed exports. **Evidence:** `traced` lines 40–54. The test archives the new `HEAD`, counts 1,161 PNGs plus the manifest, and fails before invoking the renderer. Pin the historical count to its revision or derive the moving inventory’s expected count from its families.
11. **P3** `tools/render.py:71` drops the family name from conversion errors. Reproduce with the failing converter in `tests/test_render.py:93`: the renderer reports `rsvg-convert failed at 24px`. In a full build that leaves the author without the input name promised by `README.md:61`.

### optimization: needs-attention

12. **P3** `tools/render.py:115` rebuilds the full palette lookup for every drawing, including on a warm no-op. **Evidence:** `ran` `render.inventory('light')` with a call counter around `palette.theme_lookup`. The current 128 families caused **384 lookup constructions** before any cache decision. The theme and role map are fixed for the run, with only the generated-bin lookup differing. No wall-clock target is specified.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: findings  
HIGHEST: P1  
OVERALL: needs-attention

## Writer note: round 1

The inventory enumerates source directories with error propagation and refuses a missing current app tree. Output exchange compares the displaced directory before cleanup and reverses a conflicting save. The renderer now monitors the caller and the converter from a separate Linux process group. Timeout and caller death both terminate that group. Cache persistence is optional after verified output publication and reports any write failure. The checker and renderer share the validated OS contract reader, SVG profile and filename rules. The contract may request a subset of the nine sizes. Resolution uses one token snapshot and two paint lookups. The converter key includes linked libraries, failures name the input, and the moving inventory test derives its count from the archived families. The 22 renderer cases passed in 51.82s, followed by a linked-library identity test.

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:18:26Z
- Candidate: 195e8705331a86cd6739e38362b120d99592c2ee
- Effort: low
- Lenses: plan-delivery, record
- Lines: 31
- Digest: c286e20ef8dac128

## Part 1. Completeness at `195e8705`

1. `present` Nine-size reproduction, native overrides and fingerprint ordering have byte-for-byte coverage. `tests/test_render.py:40` renders the historical seed and current inventory into an empty destination, then compares every PNG and the manifest against Git.
2. `present` The CLI defaults to the canonical light pack, accepts separate theme previews and gives the install command when the converter is missing. `tools/render.py:49` and `:296` implement those paths. `tests/test_render.py:133` checks contrast pixels, token fallback, token invalidation and canonical-pack isolation. `tests/test_render.py:151` covers destination escapes, symlinks, duplicate names and missing drawings.
3. `present` Per-family incremental rendering and repair have converter-call coverage. `tests/test_render.py:112` checks zero calls on a warm run, nine after a native override changes, eighteen after damage to two families, and the effects of shared and unused palette entries.
4. `present` Mid-family failure, retry, rename and ordinary unrelated-file retention have end-to-end coverage. `tests/test_render.py:186` compares the recovered output to a clean build and checks the retained note. Process timeout and caller cancellation have separate tests at `tests/test_render.py:204` and `:314`. The authoring entry points are documented at `README.md:59` and `docs/icons.md:256`.
5. `missing-in-scope` **P1. A preview can overwrite an unrelated file on its first render.** Path: An author chooses an existing preview directory containing a hand-exported `16/browser.png` or its own `SOURCES.sha256`. Evidence: traced `tools/render.py:206`, `:237`, `:257` and `:264`. Previous ownership is consulted only to prune stale paths. Staging copies the existing file, replaces it with Brand output, and cleanup deletes the displaced directory. The note in `tests/test_render.py:189` exercises only a noncolliding name. The section promises to retain unrelated files.
6. `missing-in-scope` **P1. A successful build can publish stale source fingerprints.** Path: An author saves a drawing while a cold render is converting the 1,152 PNGs. Evidence: traced `tools/render.py:137`, `:221`, `:250` and `:266`. The manifest uses source bytes read before conversion. Both publication checks inspect only the output directory. The command can exit zero with a manifest that already disagrees with the stored SVG. The next pack check or render is where the author discovers the mismatch.
7. `missing-in-scope` **P2. Four refusal tests accept a silent failure.** Path: An author renders with a missing app tree, an invalid family name, an unsupported style or a damaged contract pin. Evidence: traced `tests/test_render.py:248` and `:261`. The shared helper at `tests/test_render.py:31` accepts exit 1 with empty stderr. These four cases discard its returned text. A regression removing their diagnostics would pass despite the explicit requirement at `todo/02-engine/TODO-01-icon-engine.md:78`.
8. `missing-in-scope` **P2. The recorded test run does not establish the checkpoint for the reviewed tip.** Path: The section is stamped using the recorded suite result after the linked-library test was added. Evidence: ran `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --collect-only -p no:cacheprovider -s -q tests/test_render.py` at `195e8705` and collected **23** cases. `docs/reviews/02-engine/D02-T01-s1.md:95` records **22** passing in 51.82 seconds, followed by the additional test, without a full-suite result covering all 23. `todo/02-engine/TODO-01-icon-engine.md:84` claims the checkpoint passes. Collection establishes the count only. I did not execute the write-producing suite in this read-only review.

## Part 2. Excellence

The directly comparable alternative is Impossible OS’s `scripts/convert-icons.sh` at `75c468c32`. It uses `rsvg-convert` at the same nine sizes and writes the OS tree. Brand’s intended advantage is a one-command, incremental build with a fingerprinted pack and an isolated preview destination. The two delivery gaps below limit that advantage.

1. `in-scope` **P1. Preview isolation must include the author’s existing exports.** Target: Starting with an unowned colliding PNG or manifest, one preview command must preserve its bytes and report the collision before publishing. Path and traced evidence are in Part 1, item 5.
2. `in-scope` **P1. A successful incremental build must agree with the source tree it reports.** Target: Save one SVG after conversion starts and before publication. The renderer must either include the edit or refuse publication with the prior pack intact. Path and traced evidence are in Part 1, item 6.

## Consolidated gaps

1. `missing-in-scope` P1. First publication can replace an unowned preview PNG or manifest.
2. `missing-in-scope` P1. A source edit during conversion can leave a successful build with stale fingerprints.
3. `missing-in-scope` P2. Four required refusal cases can pass without a diagnostic.
4. `missing-in-scope` P2. The recorded 22-case run does not verify the 23-case candidate checkpoint.
5. `in-scope` P1. Preserve colliding user files when rendering into an existing preview directory.
6. `in-scope` P1. Detect source changes before publishing a fingerprinted pack.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
COMPLETION: gaps

## Writer note: renderer completion checkpoint

At 195e870 the full renderer suite passed 23 tests in 56.13s. The canonical build rendered 1,152 PNGs and then zero on repeat. Neither run changed icons/color or added untracked files there. The preview collision and edit-during-render regressions then failed on both hand-exported targets and the edited input. The renderer now recognizes the previous source and output sets before replacing any PNG, rechecks the complete input inventory at publication and retains the prior pack on conflict. All six focused cases passed. The four malformed-input tests now require specific diagnostics.

- Implemented: refuse unrelated colliding files before staging in 732022b
- Implemented: recheck the raw and resolved source inventory during publication in 732022b
- Implemented: require four specific refusal diagnostics in 732022b
- Implemented: record all 23 tests for candidate 195e870 in 732022b
- Implemented: preserve hand exports and unknown fingerprint lists in 732022b
- Implemented: exercise a drawing edit during rasterization in 732022b

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:23:25Z
- Candidate: b9be97f441c664fcbe34dfd470b3e9651dffdbf2
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 22
- Digest: db14ca0ba2b1c0c4

1. **open, P1.** Path: An author uses a preview directory containing a copy of the canonical fingerprint list and a hand-exported `16/browser.png`. Evidence: `ran` a read-only call to `render.previous_outputs()` with the committed manifest as its input. It reported `copied manifest claims hand export: True`. The parser checks the inventory’s shape at `tools/render.py:223` and grants ownership at `tools/render.py:225` without establishing that this renderer managed that destination. The collision check at `tools/render.py:237` therefore permits replacement at `tools/render.py:285`. The test covers an unrecognized manifest, but not a recognizable one belonging to another export, at `tests/test_render.py:373`. Writer claim: `docs/reviews/02-engine/D02-T01-s1.md:143`.

2. **open, P1.** Path: An author saves a drawing during the first render to a new preview directory, after the final inventory scan has read that drawing and before publication. Evidence: `traced`. The scan reads each drawing once at `tools/render.py:137`, then resolves and validates the inventory at `tools/render.py:174`. On a new destination, the prepublication check at `tools/render.py:287` is the last source check. The rename at `tools/render.py:303` can publish the earlier bytes and report success at `tools/render.py:320`. The edit-during-conversion test uses an existing destination and makes its edit before verification at `tests/test_render.py:385`. Writer claim: `docs/reviews/02-engine/D02-T01-s1.md:144`.

3. **closed.** All four refusal cases now require their specific diagnostic and an unchanged output snapshot at `tests/test_render.py:269` and `tests/test_render.py:272`. Writer record: `docs/reviews/02-engine/D02-T01-s1.md:145`.

4. **closed.** The record identifies the original candidate and its full 23-test run at `docs/reviews/02-engine/D02-T01-s1.md:141`, with the implementation entry at `docs/reviews/02-engine/D02-T01-s1.md:146`. The supplied gate separately reports 26 passing tests on the repaired candidate. I did not rerun the write-producing suite.

5. **open, P1.** Path: The first preview render encounters the hand export and copied inventory from gap 1. Evidence: `ran` the ownership check described there. It accepts the colliding name, so the renderer gives no collision diagnostic before replacement. The preservation claim at `docs/reviews/02-engine/D02-T01-s1.md:147` remains open against the explicit first-publication target at `docs/reviews/02-engine/D02-T01-s1.md:122`.

6. **open, P1.** Path: The author saves an already-scanned SVG before the first preview is published. Evidence: `traced` the new-destination rename at `tools/render.py:303`, which has no postpublication input check. The test recorded at `docs/reviews/02-engine/D02-T01-s1.md:148` covers an earlier save, leaving the before-publication target at `docs/reviews/02-engine/D02-T01-s1.md:123` unmet.

**New finding, P2.** Path: During an existing preview’s post-exchange verification, an editor saves an unrelated file into the live preview and verification fails, for example because a drawing also changed. Evidence: `traced`. The exchange exposes the new directory at `tools/render.py:291`. On verification failure, `tools/render.py:298` moves that live directory, including the editor’s save, back to staging. Cleanup deletes it at `tools/render.py:307`. This loses the unrelated save on an uncommon concurrent-edit path.

The section resolved successfully, and the commit-to-commit diff of its TODO file was empty. The preservation promise at `todo/02-engine/TODO-01-icon-engine.md:78` is unchanged.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P1  
RECONCILIATION: gaps

## Writer note: preview publication

The first successful preview marks its directory with the destination, directory identity and published inventory digest in a user extended attribute. A copied list or a moved directory cannot grant ownership. Keep the canonical Git destination independent of preview metadata. Check the inputs after the publication rename for new and existing destinations alike. Roll back on conflict and retain the returned staging directory if an editor saved anything into it. The refusal reports its recovery path. All three new cases failed before the change. Eight focused tests passed. Losing preview metadata costs a cold build in a fresh destination.

- Implemented: bind the inventory to the published preview directory in 71e56ac
- Implemented: verify inputs after a first publication in 71e56ac
- Implemented: refuse a copied inventory over a hand export in 71e56ac
- Implemented: roll back an edit across the first publication boundary in 71e56ac
- Implemented: retain and report concurrent saves during rollback in 71e56ac

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:26:58Z
- Candidate: a0446f6a0b9dc784b0c2c15b8b0c359f497fae58
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 19
- Digest: a58422cc9d67855d

1. **Closed, first-publication collision.** A copied manifest cannot claim a preview directory. Ownership is bound to the destination path, directory identity and manifest bytes at `tools/render.py:209` and checked at `tools/render.py:226`. A regression pairs a copied manifest with a hand export and verifies both survive refusal at `tests/test_render.py:409`. Writer entries are at `docs/reviews/02-engine/D02-T01-s1.md:143` and `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **Closed, stale source fingerprints at publication.** The renderer compares the input inventory again after the publication rename at `tools/render.py:316` and `tools/render.py:318`. This covers a drawing saved after the prepublication scan but before the rename, including on first publication. The regression injects that save at the rename boundary at `tests/test_render.py:434`. Writer entries are at `docs/reviews/02-engine/D02-T01-s1.md:144` and `docs/reviews/02-engine/D02-T01-s1.md:188`.
3. **Closed, refusal diagnostics.** Each of the four cases now requires its own diagnostic and an unchanged output snapshot at `tests/test_render.py:269`. The writer records the repair at `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **Closed, checkpoint record.** The writer records the 23-test run for `195e8705` at `docs/reviews/02-engine/D02-T01-s1.md:141` and `docs/reviews/02-engine/D02-T01-s1.md:146`. The supplied gate separately reports 29 passing tests for `a0446f6a`. I verified the section resolves and its contract has no diff between those candidates. I did not rerun the write-producing suite.
5. **Closed, preservation of hand exports on first publication.** An unowned PNG collision is refused at `tools/render.py:258`. The tests verify unchanged bytes for both a colliding PNG and an unrelated manifest at `tests/test_render.py:374`, and for the recognizable copied manifest at `tests/test_render.py:415`. Writer entries are at `docs/reviews/02-engine/D02-T01-s1.md:147` and `docs/reviews/02-engine/D02-T01-s1.md:189`.
6. **Closed, rollback of a source edit across first publication.** A failed postpublication check moves a newly published directory back to staging at `tools/render.py:325`. The test verifies the previously absent destination is absent again at `tests/test_render.py:453`. Writer entries are at `docs/reviews/02-engine/D02-T01-s1.md:148` and `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **Closed, concurrent save during rollback.** After restoring the earlier directory, the renderer retains the displaced directory and reports its recovery path when its contents changed at `tools/render.py:323` and `tools/render.py:326`. The test checks the saved note’s contents and the reported location at `tests/test_render.py:448`. The writer records the repair at `docs/reviews/02-engine/D02-T01-s1.md:191`.

**New findings**

8. **P2, a managed preview cannot repair a stale PNG.** Path: An author reruns `--out` after a previously published preview PNG was truncated. Evidence: `traced`. Even with a valid directory ownership mark, a digest mismatch raises at `tools/render.py:239`, before the family repair at `tools/render.py:279`. The stale-PNG test exercises the canonical destination at `tests/test_render.py:128`. Requiring a fresh directory at `README.md:63` narrows the repair promise at `todo/02-engine/TODO-01-icon-engine.md:76`.
9. **P2, an ordinary publication race leaks a full staging directory.** Path: Two render commands target the same new preview. Both observe an absent destination, then one publishes before the other attempts its rename. Evidence: `traced`. The losing command disables cleanup at `tools/render.py:315` before its no-replace rename at `tools/render.py:316`. That rename fails before the rollback handler starts, so `tools/render.py:332` leaves the complete staged pack on disk. Repeated concurrent automation can accumulate one pack per lost race.

LENS adversarial: findings
LENS integration: findings
LENS plan-delivery: findings
LENS record: clean
HIGHEST: P2
RECONCILIATION: gaps

## Writer note: renderer verification

The directory mark and inventory determine ownership. A stale managed PNG triggers regeneration of its family. A lost no-replace race removes the unchanged staging tree only after checking its inode and contents. Two regressions failed first and all five focused publication tests passed.

- Implemented: repair any stale managed preview family in f84aab9
- Implemented: verify and remove the losing stage after a publication race in f84aab9

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:30:10Z
- Candidate: 41835d422a255864dec7ad95c0a02d3e093195dd
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 20
- Digest: 85c6a329fb67595b

1. **Closed.** First publication refuses a copied manifest because the preview ownership mark binds the manifest to the destination and directory identity. The regression verifies that the copied manifest and hand export both survive. `tools/render.py:209`, `tools/render.py:226`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:143`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **Closed.** The renderer rereads the source inventory before and after publication. The tests change a drawing during conversion and at the rename boundary. `tools/render.py:258`, `tools/render.py:308`, `tools/render.py:321`, `tests/test_render.py:385`, `tests/test_render.py:420`, `docs/reviews/02-engine/D02-T01-s1.md:144`, `docs/reviews/02-engine/D02-T01-s1.md:188`.
3. **Closed.** Each of the four refusal cases requires its specific diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **Closed.** The record identifies the full 23-test run at the failed completion candidate. The supplied gate separately reports 31 passes and a zero-render canonical run at `41835d4`. The section resolved successfully, and its TODO file has no diff across the repair. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **Closed.** An existing unowned PNG triggers refusal before staging. The tests compare the preview bytes before and after refusal for both PNG and manifest collisions. `tools/render.py:255`, `tests/test_render.py:375`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:147`, `docs/reviews/02-engine/D02-T01-s1.md:189`.
6. **Closed.** A source edit across the first publication rename triggers rollback. The regression verifies that the previously absent destination is absent again. `tools/render.py:321`, `tools/render.py:328`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:148`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **Closed.** On the reviewed rollback path, the concurrent note survives and the error identifies its recovery directory. The test checks both the saved text and the reported path. `tools/render.py:329`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **Closed.** A truncated managed preview PNG reaches the family rebuild. The regression checks all nine converter calls and byte-for-byte restoration of the preview. `tools/render.py:275`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **Closed.** A lost first-publication rename now cleans up its verified staging directory. The regression checks that the winner’s note survives and no staging directory remains. `tools/render.py:318`, `tools/render.py:335`, `tests/test_render.py:466`, `docs/reviews/02-engine/D02-T01-s1.md:228`.

10. **Open, new finding, P2.** An earlier render can roll back a later render that already returned success. **Path:** Two automation jobs publish different themes to the same existing preview. Job A pauses after its exchange. Job B reads A’s published directory, completes its own exchange and returns success. **Evidence:** `traced`. When A resumes, its live-output comparison detects B’s directory at `tools/render.py:322`. A then unconditionally exchanges its old directory back into the destination at `tools/render.py:326`. The recovery check at `tools/render.py:329` can preserve B’s output under a staging name, but B’s caller has already received success for a destination that now contains the pre-A output. The new race regression covers competing first publication only at `tests/test_render.py:466`.

11. **Open, P2.** A directory symlink introduced during conversion can redirect writes outside the selected output. **Path:** While a preview render runs, another tool replaces a size directory with a symlink to an external export directory. **Evidence:** `traced`. The initial snapshot rejects existing links at `tools/render.py:199`, but the later copy preserves newly introduced links at `tools/render.py:296`. For an updated family, `mkdir(exist_ok=True)` accepts the linked directory at `tools/render.py:302`, and `tools/palette.py:408` replaces the PNG through that parent. The staged-tree check at `tools/render.py:307` detects the link only after the external write. This violates the containment and refusal requirements at `todo/02-engine/TODO-01-icon-engine.md:76` and `todo/02-engine/TODO-01-icon-engine.md:78`.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

Two deterministic failures reproduced a successful overlapping render during verification and an external write through a linked size directory injected while copying. Use an exclusive nonblocking lock on the checkout directory from the first inventory through publication, rollback and cache publication. Validate the entire private staging tree before any replacement or removal. Both regressions passed.

- Implemented: serialize render transactions until rollback is no longer possible in 8f05752
- Implemented: reject links copied into staging before writing or pruning exports in 8f05752

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:33:14Z
- Candidate: a3944df3e722c97a596d9c88f133541552f8cd5a
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 20
- Digest: df8fc38d92d10d6b

1. **Closed.** First publication refuses a copied fingerprint list because its ownership mark must match the destination path, directory inode and list contents. The regression verifies that both the copied list and the hand export survive refusal. `tools/render.py:210`, `tools/render.py:227`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **Closed.** The renderer rereads the source inventory before and after publication. The conversion-time edit regression verifies that the prior pack survives. `tools/render.py:271`, `tools/render.py:323`, `tools/render.py:336`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **Closed.** All four refusal cases require a case-specific diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **Closed.** The record identifies the 23-test run on `195e8705`. The supplied gate separately reports 33 passes and zero PNGs rendered on `a3944df3`. I verified that the section resolves and its TODO file has no diff across the repair. I did not rerun the write-producing suite. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **Closed.** An unowned PNG collision triggers refusal before staging. The tests compare the preview contents before and after refusal for both a colliding PNG and a manifest. `tools/render.py:268`, `tests/test_render.py:374`, `docs/reviews/02-engine/D02-T01-s1.md:147`.
6. **Closed.** A source edit across the first publication rename triggers rollback. The regression verifies that the previously absent destination is absent again. `tools/render.py:336`, `tools/render.py:343`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **Closed.** On the reviewed rollback path, the concurrent save survives and the diagnostic identifies its recovery directory. The test verifies both. `tools/render.py:344`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **Closed.** A truncated managed preview PNG triggers all nine conversions for its family. The regression checks the converter calls and byte-for-byte restoration. `tools/render.py:289`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **Closed.** A lost first-publication rename cleans up the verified losing stage. The regression checks that the winner’s note survives and no staging directory remains. `tools/render.py:333`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **Closed.** The checkout lock covers publication, verification and rollback. The regression attempts a second render after the first exchange, checks its refusal and verifies the first render’s contrast pixel. `tools/render.py:252`, `tools/render.py:257`, `tests/test_render.py:496`, `tests/test_render.py:506`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **Closed for the reported size-directory race.** The renderer checks the copied tree before pruning or replacing any staged export. The regression injects the linked size directory during the copy and verifies the external file’s bytes. `tools/render.py:309`, `tools/render.py:313`, `tests/test_render.py:523`, `tests/test_render.py:532`, `docs/reviews/02-engine/D02-T01-s1.md:266`.

12. **Open, new finding, P2.** A concurrent change to the *parent* of a new preview can still publish outside the repository. **Path:** An author renders into a new nested preview while another tool relocates its parent and leaves a directory symlink at the old location. **Evidence:** `traced`. Destination ancestors are checked once at `tools/render.py:43`. After conversion, staging uses the parent pathname again at `tools/render.py:305`. The stage scan at `tools/render.py:199` examines descendants only. If the selected preview is absent under both the original and relocated parent, the empty destination comparison at `tools/render.py:325` passes, and the rename at `tools/render.py:331` publishes under the external parent. Both postpublication checks can succeed. This leaves the output-containment promise at `todo/02-engine/TODO-01-icon-engine.md:76` open on an uncommon concurrent path.

LENS adversarial: findings  
LENS integration: clean  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

Replace pathname-based publication with a parent directory descriptor opened from the checkout one component at a time without symlink traversal. Use this anchored location for staging, exchange, rollback, cleanup and cache publication. Check the selected path against the held inode on both sides of publication. Both relocation regressions failed first, then ten publication cases passed.

- Implemented: pin output parents and verify containment across the atomic rename in 8677dc3

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:36:55Z
- Candidate: 6fcd26cb4e74092c89cb38067bb6d1ed0c0794cf
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 20
- Digest: f5448c8069a56676

1. **closed** First publication refuses an existing preview manifest unless its ownership mark matches the destination, directory inode and manifest bytes. The copied-manifest regression verifies that the hand export survives. `tools/render.py:211`, `tools/render.py:228`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **closed** The renderer rereads the source inventory before and after publication. The conversion-time edit test verifies that the command refuses the stale result and preserves the prior pack. `tools/render.py:272`, `tools/render.py:368`, `tools/render.py:382`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed** All four refusal cases now require a case-specific diagnostic and unchanged output. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed** The record identifies the full 23-test run on `195e8705`. The supplied gate separately reports 35 passes and zero PNGs rendered on `6fcd26cb`. I verified that the section resolves and its TODO file is unchanged across the repair. I did not rerun the write-producing suite. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **closed** An unowned PNG collision triggers refusal before staging. The tests compare the preview contents before and after refusal for a colliding PNG, an unrelated manifest and a copied Brand manifest. `tools/render.py:269`, `tests/test_render.py:374`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:147`, `docs/reviews/02-engine/D02-T01-s1.md:189`.
6. **closed** An edit across the first publication rename triggers rollback. The test verifies that a previously absent destination is absent again. `tools/render.py:382`, `tools/render.py:390`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed** Rollback retains a concurrent save in the displaced directory and reports its recovery path. The regression checks both the saved contents and the diagnostic. `tools/render.py:388`, `tools/render.py:392`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed** A truncated managed preview PNG triggers all nine conversions for its family. The test verifies the converter calls and byte-for-byte restoration. `tools/render.py:290`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed** A lost first-publication rename cleans up the verified losing stage. The regression checks that the winner’s note survives and no staging directory remains. `tools/render.py:377`, `tools/render.py:379`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed** The checkout lock spans publication, verification and rollback. The overlap regression requires the second render to refuse and checks the first render’s contrast pixel. `tools/render.py:253`, `tools/render.py:256`, `tests/test_render.py:496`, `tests/test_render.py:506`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed** The renderer checks the copied tree for symlinks before pruning or writing exports. The regression injects a linked size directory during the copy and verifies the external file’s bytes. `tools/render.py:358`, `tools/render.py:363`, `tests/test_render.py:523`, `tests/test_render.py:532`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed** The parent-symlink substitution reported in the last review no longer redirects publication. The renderer opens ancestors without following links, uses the held parent for rename and rollback, and rechecks its identity after exchange. The regression covers substitution during conversion and at rename. `tools/render.py:323`, `tools/render.py:337`, `tools/render.py:383`, `tests/test_render.py:535`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **open, new finding, P2.** Rebuilding an outer preview invalidates a nested preview’s ownership mark. **Path:** An author renders a light preview with `--out previews`, renders a contrast variant with `--out previews/contrast`, then edits an icon and rebuilds the light preview. Both destinations pass `tools/render.py:51`. **Evidence:** `traced`. The outer rebuild recreates the nested directory during the staging copy at `tools/render.py:354`. Its copied mark still identifies the old nested directory inode because the renderer refreshes only the outer mark at `tools/render.py:366`. After exchange at `tools/render.py:377`, the next contrast render computes ownership using the new inode at `tools/render.py:213` and refuses its own previously managed preview at `tools/render.py:228`. The files survive, but the supported destination loses incremental rendering and repair until the author chooses a fresh directory.

LENS adversarial: clean  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

The nested-preview regression reproduced a lost ownership mark. The staging copy now rebinds a nested mark only if the original directory, destination and listing validate. A parent update preserves the nested bytes, the next child update converts only its affected family, both warm reruns skip conversion and an unrelated copied list still grants no ownership.

- Implemented: rebind verified nested preview marks across parent rebuilds in 429ba5e

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:39:44Z
- Candidate: 42b679a847c0f3f584cff4c4ba133254e257f472
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 21
- Digest: 2a19d6ea2748dcbb

1. **closed** A copied manifest cannot establish preview ownership. The renderer checks the destination, directory identity and manifest bytes. The regression verifies that both the copied manifest and the hand export survive refusal. `tools/render.py:212`, `tools/render.py:229`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **closed** A drawing saved during conversion invalidates the input inventory before publication. The regression checks that the prior pack survives. `tools/render.py:273`, `tools/render.py:389`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed** Each of the four refusal cases requires its own diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed** The corrected record identifies the full 23-test run on `195e8705`. The supplied gate separately reports 36 passes and zero PNGs rendered on `42b679a8`. I verified that the section resolves and its text has no diff across the repair. I did not rerun the write-producing suite. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **closed** First publication refuses an unowned colliding PNG or manifest before staging. The regressions compare the existing files before and after refusal. `tools/render.py:266`, `tools/render.py:270`, `tests/test_render.py:374`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:147`, `docs/reviews/02-engine/D02-T01-s1.md:189`.
6. **closed** A source edit at the first rename triggers postpublication verification and rollback. The test checks that the previously absent destination is absent again. `tools/render.py:403`, `tools/render.py:411`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed** When rollback displaces a concurrent save, the changed directory survives and the diagnostic gives its recovery path. The test checks both the saved text and the path. `tools/render.py:409`, `tools/render.py:413`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed** A truncated PNG in a marked preview triggers all nine conversions for its family. The test verifies the calls and byte-for-byte restoration. `tools/render.py:290`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed** A lost first-publication rename cleans up the verified losing stage. The test checks that the winner’s file survives and the staging directory is gone. `tools/render.py:400`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed** The checkout lock spans publication, verification and rollback. The overlap regression checks that the second render is refused and the first render’s contrast pixel survives. `tools/render.py:254`, `tools/render.py:259`, `tests/test_render.py:496`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed** The renderer validates the copied tree before pruning or replacing exports. The regression introduces a linked size directory during copying and verifies that the external file retains its bytes. `tools/render.py:202`, `tools/render.py:378`, `tests/test_render.py:523`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed** Publication uses a held parent directory descriptor and checks the selected parent’s identity on both sides of the rename. The regression covers parent substitution during conversion and at publication. `tools/render.py:333`, `tools/render.py:390`, `tools/render.py:404`, `tests/test_render.py:535`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **closed** An outer rebuild rebinds a nested preview’s mark after validating it against the original directory. The regression checks that the nested bytes survive, the child rebuilds only the changed family, and both subsequent renders are warm. `tools/render.py:365`, `tests/test_render.py:568`, `tests/test_render.py:572`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **open, new finding, P2.** Existing previews created by the failed completion candidate lose incremental rendering after upgrade. **Path:** An author builds a preview with `195e8705`, updates the checkout, then reruns the same `--out` command. **Evidence:** `traced`. The original renderer wrote the manifest and published the directory without setting an ownership attribute at `tools/render.py:265` in `195e8705`. On `42b679a8`, the missing attribute causes unconditional refusal at `tools/render.py:229`, before the renderer reads the existing per-destination cache at `tools/render.py:278`. Even an intact preview with its original cache requires a fresh destination. This affects previews produced by the supported command and narrows the per-destination incremental behavior at `todo/02-engine/TODO-01-icon-engine.md:76`.

LENS adversarial: clean  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

An older unmarked preview is eligible for migration only with the earlier cache for its destination, exact family and size inventories and every cached and recorded output digest matching the actual PNGs. An intact preview with warm inputs acquires its mark without any conversion. An edited hand export is refused. The upgrade regression failed first and five focused tests passed.

- Implemented: verify older preview caches and published bytes before adoption in 6ec6ccb

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:43:00Z
- Candidate: c86b5d0c49d05cd4932cd9f41c4202dc33628d2e
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 22
- Digest: 32116ae88f2580dd

1. **closed** A copied manifest over a hand export is refused. The regression checks that both files survive with their original bytes. `tools/render.py:257`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **closed** A drawing edit during conversion invalidates the input inventory. The regression verifies refusal and preservation of the prior pack. `tools/render.py:305`, `tools/render.py:417`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed** All four refusal tests require a case-specific diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed** The corrected record identifies the full 23-test run on `195e8705`. The supplied gate reports 37 passes and zero PNGs rendered on `c86b5d0`. I verified that the section resolves and its TODO file is identical across the repair. I did not rerun the write-producing suite. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **closed** A colliding unowned PNG or unrelated manifest triggers refusal before staging. Both regression cases compare the destination bytes before and after refusal. `tools/render.py:298`, `tools/render.py:302`, `tests/test_render.py:375`, `docs/reviews/02-engine/D02-T01-s1.md:147`.
6. **closed** An edit across the first publication rename triggers a second input check and rollback. The regression verifies that the previously absent destination is absent again. `tools/render.py:431`, `tools/render.py:439`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed** Rollback preserves a concurrent save and reports its recovery directory. The test checks both the contents and the reported path. `tools/render.py:440`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed for marked previews** A truncated managed PNG triggers all nine conversions for its family and byte-for-byte restoration. `tools/render.py:319`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed** A losing first publication removes its own verified stage. The regression checks that the winner’s file survives and no stage remains. `tools/render.py:428`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed** The checkout lock covers publication, verification, and rollback. The overlap regression checks the second render’s refusal and the first render’s resulting pixel. `tools/render.py:282`, `tests/test_render.py:486`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed** The renderer checks the staged tree for links before writing or pruning exports. The regression verifies that a linked external target retains its bytes. `tools/render.py:202`, `tools/render.py:406`, `tests/test_render.py:509`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed** Publication uses a held parent directory descriptor and verifies its identity on both sides of the rename. The regression covers parent substitution during conversion and publication. `tools/render.py:361`, `tools/render.py:418`, `tools/render.py:432`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **closed** An outer rebuild rebinds a verified nested preview mark. The test checks preservation of the child’s bytes, its incremental rebuild, and subsequent warm runs of both previews. `tools/render.py:393`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **closed for the reported intact preview** An older preview with its original cache, manifest, and PNGs acquires the ownership mark without conversion. `tools/render.py:240`, `tools/render.py:333`, `tests/test_render.py:575`, `docs/reviews/02-engine/D02-T01-s1.md:378`.
15. **open, new finding, P2.** Upgrade prevents recovery of a missing PNG in an older preview. **Path:** An author deletes one generated PNG from a preview built by `195e8705`, updates the checkout, and reruns the same preview command. The original cache and manifest still agree, and every surviving PNG can match its recorded digest. **Evidence:** `traced`. The absent file alone makes legacy verification fail at `tools/render.py:242`. The command then reports an unowned inventory at `tools/render.py:258` before reaching the missing-output rebuild at `tools/render.py:319`. The upgrade test covers intact files and a modified hand export at `tests/test_render.py:583` and `tests/test_render.py:587`. The contract expressly requires missing-PNG repair at `todo/02-engine/TODO-01-icon-engine.md:76`. Recreating an absent file requires no overwrite of a hand export.

LENS adversarial: clean  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

Legacy migration now checks ownership of every surviving managed file. A missing path needs no overwrite and goes through the ordinary family regeneration logic. The regression removed all nine exports of one family and one of another. It failed first, then verified exactly 18 conversions, byte reproduction and a warm no-op. All three upgrade and copied-inventory cases passed.

- Implemented: validate surviving legacy exports and regenerate missing families in f6d95bb

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:46:23Z
- Candidate: 97dd753f77850260230637fc1b7b85e9d729355c
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 23
- Digest: c255e1cef0c03e9a

1. **Closed.** A copied manifest over a hand-exported PNG fails ownership verification. The regression checks that both files keep their original bytes. `tools/render.py:263`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **Closed.** A drawing saved during conversion invalidates the input inventory before publication. The regression checks that the prior pack survives. `tools/render.py:312`, `tools/render.py:424`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **Closed.** Each of the four malformed-input cases requires its own diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **Closed.** The corrected record identifies the full 23-test run on `195e8705`. The supplied gate reports 38 passes and zero PNGs rendered on `97dd753f`. I independently verified that the section resolves and its TODO text is identical across the repair. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`, `todo/02-engine/TODO-01-icon-engine.md:84`.
5. **Closed.** First publication refuses both an unowned colliding PNG and an unrelated manifest before staging. The regression checks the existing bytes in both cases. `tools/render.py:264`, `tools/render.py:309`, `tests/test_render.py:374`, `docs/reviews/02-engine/D02-T01-s1.md:147`.
6. **Closed.** A source edit across the first publication rename triggers a second input check and rollback. The regression verifies that the previously absent destination is absent again. `tools/render.py:438`, `tools/render.py:446`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **Closed.** When rollback displaces a concurrent save, the renderer preserves it and reports its recovery path. The test checks both. `tools/render.py:447`, `tests/test_render.py:451`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **Closed.** A truncated PNG in a marked preview triggers nine conversions for its family and byte-for-byte restoration. `tools/render.py:325`, `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **Closed.** A losing first publication removes its own verified stage and preserves the winner’s file. `tools/render.py:433`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **Closed.** The checkout lock spans publication, verification and rollback. The overlap test verifies refusal of the second render and checks the first render’s resulting pixel. `tools/render.py:289`, `tests/test_render.py:486`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **Closed.** The renderer checks the staged copy for links before pruning or writing exports. The regression verifies that a link introduced during copying leaves the external target intact. `tools/render.py:202`, `tools/render.py:413`, `tests/test_render.py:509`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **Closed.** Publication holds the selected parent directory open and checks its identity on both sides of the rename. The regression substitutes the parent during conversion and during publication. `tools/render.py:373`, `tools/render.py:425`, `tools/render.py:439`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **Closed.** An outer rebuild rebinds a verified nested preview mark. The regression checks the child’s bytes, its incremental rebuild and subsequent warm runs of both destinations. `tools/render.py:400`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **Closed for the reported warm upgrade.** An intact legacy preview with its original cache acquires the ownership mark without conversion. The test also checks refusal after a hand edit. `tools/render.py:263`, `tools/render.py:340`, `tests/test_render.py:575`, `docs/reviews/02-engine/D02-T01-s1.md:378`.
15. **Closed.** Legacy verification checks every surviving PNG and permits absent exports. The new regression removes all nine PNGs of one family and one PNG of another, requires exactly 18 conversions, compares the restored bytes and verifies a warm repeat. `tools/render.py:242`, `tools/render.py:326`, `tests/test_render.py:594`, `docs/reviews/02-engine/D02-T01-s1.md:417`.
16. **Open, new finding, P2. A legacy preview cannot cold-rebuild after disposal of its cache.** **Path:** An author keeps a preview produced by `195e8705`, clears the ignored build cache, upgrades and reruns the same `--out` command. The section explicitly promises regeneration from source on a cold cache, and the README promises the same. `todo/02-engine/TODO-01-icon-engine.md:76`, `README.md:61`. **Evidence:** `traced`. A missing cache becomes `{}` at `tools/render.py:301`. Legacy verification rejects it immediately at `tools/render.py:221`, before comparing any surviving file with the manifest. The command then refuses the destination at `tools/render.py:264` before reaching the cold-render branch at `tools/render.py:326`. The new README qualification requiring the original cache documents the narrowed behavior at `README.md:63`. Both upgrade regressions retain that cache at `tests/test_render.py:575` and `tests/test_render.py:594`.

LENS adversarial: clean  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps

## Writer note: renderer verification

Redesigned legacy adoption so the disposable cache has no role in output ownership. One inventory reader validates the family and size set and rejects duplicate entries. An unmarked destination must match every surviving PNG digest before any write. Cached or uncached rendering then follows the same path as a fresh destination. The cacheless upgrade regression failed first and six focused tests passed, including the hand-export refusals.

- Implemented: cold render legacy previews after verifying their published inventory in b81f10e

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:50:23Z
- Candidate: bd2caa9ff1db51a004f7ed9cc3b2395be8e8c680
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 25
- Digest: 7ab1ad5502dc5fa1

1. **open, P1.** First publication can still overwrite an unrelated fingerprint list. **Path:** An author keeps a copy of the canonical `SOURCES.sha256` in a comparison directory, then selects that directory for a contrast preview. **Evidence:** `ran` a read-only `python3 -B` probe of `render.previous_outputs()` using the committed manifest, an absent ownership mark and no PNGs. It returned `1152 True`, claiming all 1,152 paths. Every absent PNG skips verification, so even zero matching files suffice for adoption. Publication then replaces the saved list with the contrast fingerprints. `tools/render.py:254`, `tools/render.py:260`, `tools/render.py:264`, `tools/render.py:403`. This reopens the ownership repair recorded at `docs/reviews/02-engine/D02-T01-s1.md:187`.
2. **closed.** A drawing changed during conversion invalidates the input inventory before publication. The regression verifies that the prior pack survives. `tools/render.py:295`, `tools/render.py:407`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed.** The four malformed-input cases each assert a specific diagnostic and compare the output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed.** The corrected record identifies the full 23-test run on the failed completion candidate. The supplied gate separately reports 39 passes and zero PNGs rendered on `bd2caa9`. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`.
5. **open, P1.** The first-publication requirement explicitly covers an unowned manifest. **Path:** The author selects the comparison directory in gap 1. **Evidence:** `traced`. The collision check examines PNG names only. The publisher writes the new manifest without reporting a collision. The tests cover an unrecognized manifest and a copied manifest accompanied by a mismatching PNG. Neither covers the copied list alone. `tools/render.py:289`, `tools/render.py:403`, `tests/test_render.py:374`, `tests/test_render.py:408`, `docs/reviews/02-engine/D02-T01-s1.md:122`, `docs/reviews/02-engine/D02-T01-s1.md:147`.
6. **closed.** A source edit across the first publication rename triggers revalidation and rollback. The regression checks that the previously absent destination is absent again. `tools/render.py:421`, `tools/render.py:429`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed.** Rollback retains a concurrent save and reports its recovery directory. The regression checks both the saved bytes and the diagnostic. `tools/render.py:430`, `tests/test_render.py:449`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed.** A truncated PNG in a marked preview triggers all nine conversions for its family and byte-for-byte restoration. `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed.** A losing first publication removes its own stage and preserves the winner’s file. `tools/render.py:418`, `tests/test_render.py:482`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed.** The checkout lock covers publication, verification and rollback. The overlap test checks refusal of the second render and the first render’s resulting pixel. `tools/render.py:272`, `tests/test_render.py:499`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed.** The staged copy is checked for links before pruning or writing. The regression verifies that the external target retains its bytes. `tools/render.py:202`, `tools/render.py:396`, `tests/test_render.py:532`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed.** Publication holds the selected parent directory open and checks its identity on both sides of the rename. The regression substitutes the parent during conversion and publication. `tools/render.py:356`, `tools/render.py:408`, `tools/render.py:422`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **closed.** Rebuilding an outer preview rebinds the verified child mark. The regression checks the child’s bytes, its incremental rebuild and warm runs of both destinations. `tools/render.py:383`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **closed.** An intact legacy preview with its original cache upgrades without conversion. A mismatching hand export is refused and preserved. `tests/test_render.py:575`, `docs/reviews/02-engine/D02-T01-s1.md:378`.
15. **closed.** A partial legacy preview rebuilds the two affected families. The regression requires 18 conversions, restored bytes and a warm no-op. `tests/test_render.py:599`, `docs/reviews/02-engine/D02-T01-s1.md:417`.
16. **closed.** A legacy preview can cold-rebuild after cache disposal. The regression also deletes one PNG, requires all three fixture families to regenerate, compares the restored inventory and verifies a warm repeat. `tests/test_render.py:607`, `docs/reviews/02-engine/D02-T01-s1.md:457`.

The section resolved successfully. Its TODO file is byte-identical across the repair, including the obligation to retain unrelated files at `todo/02-engine/TODO-01-icon-engine.md:78`. The supplied gate results are candidate-specific. I did not rerun the write-producing suite.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P1  
RECONCILIATION: gaps

## Writer note: renderer verification

The legacy policy now distinguishes absence of evidence from a verified match. Adoption needs actual matching exports with no mismatches or, when all exports were deleted, a complete matching destination receipt. The exact copied-list-only case failed first. The contrast regression now preserves the comparison file. A separate test deletes every PNG from a known preview and verifies full recovery with the original destination cache.

- Implemented: require positive ownership evidence beyond a list alone in cb45e74
- Implemented: preserve a comparison list when contrast output would replace it in cb45e74

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T10:54:19Z
- Candidate: 1dc2e2b5e096741836d436bd7fb0bd127d73313e
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 25
- Digest: f1c8b95090663d71

1. **open, P1. First publication can still claim an author’s comparison files.** Path: An author copies the canonical fingerprint list and one matching `16/browser.png` into a comparison directory, then selects that directory for a contrast preview. Evidence: `ran` a read-only `PYTHONPATH=tools python3 -B` probe of `previous_outputs()` with the committed list and PNG bytes, an absent ownership mark and an empty cache. It returned `1152 True True`: all 1,152 paths claimed, the browser PNG included, and adoption enabled. One matching file bypasses the receipt check at `tools/render.py:265`, and `tools/render.py:275` returns the entire inventory. The writer repaired the list-only case at `docs/reviews/02-engine/D02-T01-s1.md:499`.
2. **closed.** The renderer rechecks the source inventory before publication. The mid-conversion edit regression requires refusal and preservation of the prior pack. `tools/render.py:306`, `tools/render.py:418`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed.** Each of the four malformed-input cases requires a specific diagnostic and an unchanged output snapshot. `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed.** The corrected checkpoint records all 23 tests on `195e8705`. The supplied gate separately reports 41 passes and zero PNGs rendered on `1dc2e2b5`. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`.
5. **open, P1. First publication still replaces colliding comparison files without reporting the collision.** Path: The author runs the contrast preview in gap 1. Evidence: `traced`. The claimed PNG passes the collision check at `tools/render.py:303`. The cold render regenerates it at `tools/render.py:320`, then publication replaces the staged PNG and fingerprint list at `tools/render.py:413` and `tools/render.py:414` and exchanges the directory at `tools/render.py:427`. The new regression copies only the list at `tests/test_render.py:621`. The original obligation covers both files at `docs/reviews/02-engine/D02-T01-s1.md:122`, and the writer records the narrower repair at `docs/reviews/02-engine/D02-T01-s1.md:500`.
6. **closed.** A source edit across the publication rename triggers revalidation and rollback, including restoration of an initially absent destination. `tests/test_render.py:420`, `tests/test_render.py:453`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed.** Rollback preserves a concurrent save and reports its recovery directory. The regression checks the bytes and reported path. `tests/test_render.py:449`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed.** A truncated PNG in an owned preview triggers nine conversions and byte-for-byte restoration. `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed.** A losing first publication preserves the winner’s file and removes its own stage. `tests/test_render.py:466`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed.** The checkout lock spans publication and rollback. The overlap regression checks refusal of the second render and the first render’s resulting pixel. `tools/render.py:283`, `tests/test_render.py:486`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed.** The staged copy is checked for links before pruning or writing. The regression verifies that the external target retains its bytes. `tools/render.py:407`, `tests/test_render.py:509`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed.** Publication pins the parent directory and verifies its identity. The regression substitutes the parent during conversion and publication. `tools/render.py:419`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **closed.** Rebuilding an outer preview preserves the verified child mark. The test checks child bytes, incremental regeneration and warm runs of both destinations. `tools/render.py:408`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **closed.** An intact legacy preview upgrades without conversion. The same regression checks that a mismatching hand export survives refusal. `tests/test_render.py:575`, `docs/reviews/02-engine/D02-T01-s1.md:378`.
15. **closed.** A partial legacy preview regenerates exactly the two affected families, restores the original bytes and then runs warm. `tests/test_render.py:592`, `docs/reviews/02-engine/D02-T01-s1.md:417`.
16. **closed.** A legacy preview with surviving exports cold-rebuilds after cache disposal. The regression also removes one PNG and checks complete restoration. `tests/test_render.py:607`, `docs/reviews/02-engine/D02-T01-s1.md:457`.

The section resolves, and its TODO file is byte-identical across the repair range. The obligation to retain unrelated files remains in `todo/02-engine/TODO-01-icon-engine.md:78`. I used the supplied full-suite result and independently ran the read-only ownership probe.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P1  
RECONCILIATION: gaps

## Writer note: renderer verification

Redesigned the ownership boundary. A matching file never confers ownership, regardless of how many files match. The renderer can verify a cacheless legacy inventory by reproducing it from source. That mode only restores absent files and leaves all existing PNGs and the inventory untouched. It writes neither a mark nor an ownership receipt. Its separate comparison cache cannot promote it on later calls. Full upgrades require a matching destination receipt. The class regression failed with one copied PNG, nine copies and a complete copy. Eleven targeted tests now pass, including contrast refusal before and after a matching cold rebuild.

- Implemented: separate cacheless reproduction from ownership for any number of copied PNGs in 309a58e
- Implemented: refuse differing comparison outputs before and after a warm rerun in 309a58e

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:02:55Z
- Candidate: 9f9c7889e545fe57e8369e23c47dd82adee65b74
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 25
- Digest: c75d9706709b418d

1. **open, P1. A stale cache can authorize overwriting an unrelated preview.** **Path:** An author renders a light preview, removes that directory, and later reuses the same path for a comparison containing a copied light manifest and one matching PNG. The previous render’s cache survives outside the directory. **Evidence:** `traced` the cache lookup by pathname at `tools/render.py:303`. The receipt check compares family names and hashes but has no identity for the directory that produced them at `tools/render.py:276`. A read-only `PYTHONPATH=tools python3 -B` probe using the committed manifest, one matching PNG and a matching receipt returned `1152 True None`: all 1,152 paths claimed, upgrade authorized, comparison protection disabled. A contrast render can then replace the author’s PNG and manifest at `tools/render.py:433` and `tools/render.py:435`. The repair recorded at `docs/reviews/02-engine/D02-T01-s1.md:542` covers a fresh comparison pathname.
2. **closed.** An SVG edit during conversion invalidates the source inventory before publication. The regression checks that the prior output survives. `tools/render.py:319`, `tools/render.py:439`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **closed.** Each of the four refusal cases now requires its specific diagnostic and unchanged output. `tests/test_render.py:256`, `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **closed.** The corrected record covers all 23 tests on the failed completion candidate. The separately supplied gate reports 44 passes on the repaired candidate. I did not rerun the write-producing suite. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`.
5. **open, P1. The collision can pass without a diagnostic.** **Path:** The author selects the reused comparison directory from gap 1 for a contrast render. **Evidence:** `traced` the returned ownership set through `tools/render.py:316`. Membership suppresses the collision diagnostic, and upgrade enables publication at `tools/render.py:353`. The new regression creates a fresh comparison directory at `tests/test_render.py:649`, so it never exercises the surviving destination receipt. The original obligation explicitly requires reporting the collision before publication at `docs/reviews/02-engine/D02-T01-s1.md:122`. The latest implementation claim is at `docs/reviews/02-engine/D02-T01-s1.md:543`.
6. **closed.** A second input check after the rename triggers rollback if the drawing changed across publication. The test covers an initially absent destination as well as an existing one. `tools/render.py:453`, `tests/test_render.py:420`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **closed.** Rollback retains a concurrent save and reports its recovery path. `tools/render.py:462`, `tests/test_render.py:449`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **closed.** A damaged PNG in a marked preview triggers nine conversions and restores the family’s original bytes. `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **closed.** A losing first publication preserves the winner’s file and removes its own verified stage. `tools/render.py:448`, `tests/test_render.py:466`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **closed.** The checkout lock spans publication, verification and rollback. The overlap test checks the second caller’s refusal and the first caller’s resulting pixel. `tools/render.py:294`, `tests/test_render.py:486`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **closed.** The staged copy is checked for symlinks before any export is written. The regression checks the external target’s bytes. `tools/render.py:427`, `tests/test_render.py:509`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **closed.** Publication pins the destination parent and checks its identity before and after the rename. `tools/render.py:387`, `tools/render.py:440`, `tools/render.py:454`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **closed.** Rebuilding an outer preview rebinds a verified child mark. The regression checks subsequent incremental and warm runs. `tools/render.py:414`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **closed.** An intact legacy preview with its original cache upgrades without conversion. The regression also checks preservation of a mismatching hand export. `tests/test_render.py:575`, `docs/reviews/02-engine/D02-T01-s1.md:378`.
15. **closed.** A partial legacy preview with its receipt regenerates exactly the two affected families and restores their bytes. `tests/test_render.py:592`, `docs/reviews/02-engine/D02-T01-s1.md:417`.
16. **open, P2. Cacheless legacy regeneration is limited to unchanged artwork.** **Path:** An author retains an earlier renderer’s preview, clears the disposable cache, edits a source SVG and reruns the same preview command. **Evidence:** `traced` the missing-cache branch at `tools/render.py:307`. The legacy manifest becomes an immutable comparison at `tools/render.py:272`. After cold conversion, the changed source fingerprint causes refusal at `tools/render.py:349`. The regression deletes one PNG but makes no source edit at `tests/test_render.py:615`. The implementation recorded at `docs/reviews/02-engine/D02-T01-s1.md:457` therefore no longer delivers the cold regeneration required at `todo/02-engine/TODO-01-icon-engine.md:76`. The new fresh-directory instruction at `README.md:63` documents that restriction.

The section resolved successfully, and its TODO text is byte-identical across the repair range. The remaining gaps concern implementation behavior. The commit checkbox and Implementation Order row are open by the stated stamp rule.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P1  
RECONCILIATION: gaps

## Writer note: renderer verification

Unmarked previews and comparison files can have identical bytes, directory paths and caches. Remove any cache authority to replace content. Automatic verification retains the old bytes and still permits exact missing-file restoration. For changed sources the CLI names the explicit --adopt-preview option. Adoption checks every surviving PNG against the old inventory and installs the mark only after successful publication. The old automatic zero-conversion assertion remains and the test now checks for no implicit ownership before explicit adoption. Reused-path and cacheless changed-source regressions failed first. All 13 targeted cases passed.

- Implemented: remove cache authority for overwrites at reused destinations in 0c5db35
- Implemented: diagnose collisions despite a stale matching path cache in 0c5db35
- Implemented: support verified explicit cold upgrades after source changes in 0c5db35

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: codex
- Run: 2026-12-13T11:07:55Z
- Candidate: c6e22d120e175a56133ba675702dae9fa992087b
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 27
- Digest: 713a417b2d3ab621

Gaps 5, 14 and 16 remain open. The repair protects existing comparison bytes, but the ordinary preview command still accepts a same-theme collision and refuses legitimate legacy updates after an artwork change.

1. **Closed.** A stale cache at a reused destination cannot authorize replacing an existing PNG or manifest. Without explicit adoption, the renderer requires an identical manifest and limits writes to missing exports. The reused-path regression checks that both copied files survive a contrast request. `tools/render.py:272`, `tools/render.py:348`, `tests/test_render.py:671`, `docs/reviews/02-engine/D02-T01-s1.md:585`.
2. **Closed.** The renderer checks the source inventory again before publication. The regression edits a drawing during conversion and verifies that the previous output survives. `tools/render.py:319`, `tools/render.py:439`, `tests/test_render.py:385`, `docs/reviews/02-engine/D02-T01-s1.md:144`.
3. **Closed.** All four refusal cases require their specific diagnostic and unchanged output. `tests/test_render.py:256`, `tests/test_render.py:269`, `docs/reviews/02-engine/D02-T01-s1.md:145`.
4. **Closed.** The corrected record covers all 23 tests at the failed completion candidate. The supplied gate separately reports 46 passing tests at the repaired candidate. `docs/reviews/02-engine/D02-T01-s1.md:141`, `docs/reviews/02-engine/D02-T01-s1.md:146`.
5. **Open, P2.** **Path:** An author copies the light manifest and one matching PNG into a comparison folder, then selects it for a default light render. **Evidence:** `traced`. The renderer prints that the unowned preview was verified, publishes the missing exports and returns success. The test exercises exactly this path and expects success. The existing bytes survive, but the comparison folder gains files despite the original collision-refusal requirement. The writer’s repair covers the contrast case. `docs/reviews/02-engine/D02-T01-s1.md:122`, `docs/reviews/02-engine/D02-T01-s1.md:586`, `todo/02-engine/TODO-01-icon-engine.md:78`, `tools/render.py:348`, `tools/render.py:355`, `tests/test_render.py:663`.
6. **Closed.** A second source check after the atomic rename triggers rollback when an input changes across publication. The regression covers existing and initially absent destinations. `tools/render.py:453`, `tests/test_render.py:420`, `docs/reviews/02-engine/D02-T01-s1.md:190`.
7. **Closed.** Rollback preserves a concurrent save and reports its recovery location. `tools/render.py:462`, `tests/test_render.py:449`, `docs/reviews/02-engine/D02-T01-s1.md:191`.
8. **Closed.** A damaged managed PNG triggers regeneration of its nine-size family and restoration of the expected bytes. `tests/test_render.py:456`, `docs/reviews/02-engine/D02-T01-s1.md:227`.
9. **Closed.** A losing first publication preserves the winner’s file and removes its own verified staging directory. `tools/render.py:448`, `tests/test_render.py:466`, `docs/reviews/02-engine/D02-T01-s1.md:228`.
10. **Closed.** The checkout lock spans publication, verification and rollback. The overlap test verifies the second caller’s refusal and the winning render’s pixel. `tools/render.py:294`, `tests/test_render.py:486`, `docs/reviews/02-engine/D02-T01-s1.md:265`.
11. **Closed.** The renderer checks the staged tree for links before writing exports. The regression verifies that the external target retains its bytes. `tools/render.py:427`, `tests/test_render.py:509`, `docs/reviews/02-engine/D02-T01-s1.md:266`.
12. **Closed.** Publication pins the destination parent and verifies its identity on both sides of the rename. `tools/render.py:387`, `tools/render.py:440`, `tools/render.py:454`, `tests/test_render.py:536`, `docs/reviews/02-engine/D02-T01-s1.md:303`.
13. **Closed.** An outer preview rebuild rebinds a verified nested preview’s ownership mark. The regression checks the child’s incremental rebuild and warm repeat. `tools/render.py:414`, `tests/test_render.py:561`, `docs/reviews/02-engine/D02-T01-s1.md:340`.
14. **Open, P2.** **Path:** An author upgrades an intact legacy preview with its original cache, runs the usual command, edits one drawing and runs it again. **Evidence:** `traced`. The first run still makes zero conversions, but the revised test now requires the preview to remain unmarked and inserts `--adopt-preview` before checking ownership. Without that extra invocation, the next edit reaches the manifest mismatch and fails. This reopens the previously verified warm upgrade and weakens its regression. `docs/reviews/02-engine/D02-T01-s1.md:378`, `docs/reviews/02-engine/D02-T01-s1.md:442`, `tests/test_render.py:584`, `tools/render.py:272`, `tools/render.py:349`.
15. **Closed.** With unchanged artwork and the original receipt, a partial legacy preview regenerates exactly the two affected families, restores the expected bytes and then runs warm. `tests/test_render.py:595`, `docs/reviews/02-engine/D02-T01-s1.md:417`.
16. **Open, P2.** **Path:** An author clears the disposable cache, edits a drawing and reruns the existing preview command. **Evidence:** `traced`. The new regression explicitly requires that command to fail and verifies regeneration only on a second invocation with `--adopt-preview`. That provides a recovery command but leaves the same-command cold regeneration required by the prior review undelivered. `tests/test_render.py:690`, `tests/test_render.py:693`, `tests/test_render.py:695`, `todo/02-engine/TODO-01-icon-engine.md:76`, `docs/reviews/02-engine/D02-T01-s1.md:570`, `docs/reviews/02-engine/D02-T01-s1.md:587`.

The section resolves successfully, and its TODO text is byte-identical across the full repair range. The open Commit item and Implementation Order row are expected under the stamp rule. I used the supplied gate results without rerunning the write-producing suite. `todo/02-engine/TODO-01-icon-engine.md:80`.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: clean  
HIGHEST: P2  
RECONCILIATION: gaps
