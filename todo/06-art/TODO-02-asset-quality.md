---
schema_version: 1
id: asset-quality
domain: 06-art
status: active
title: "TODO-02 -- Asset Quality"
---

# TODO-02 -- Asset Quality

> **Goal:** Every shipped drawing has a measured, reviewed record at its real sizes. Corrections preserve OS import paths.

> **Current state:** Measured 2026-12-12. The first OS pack has three 59-name cursor themes and five wallpaper pairs. The icon checker covers 40 app and 88 system icons. Structural checks alone do not judge real pixels across themes.

## Inputs

- Impossible OS request 1797101451243670-c9ad1d, 2026-12-12. Inspect one family at a time, preserving every consumer name and path.
- `docs/icons.md`, `design/`, `CREDITS.md` and the brand split design govern the artwork. Inspect imported and exported pixels on both light and dark backgrounds.
- The verified tag and announcement procedure in `README.md` applies to every asset release. Keep the previous verified pin for recovery.

## Outcome

- Each family has a reproducible inventory, measured defects and verified corrections or evidence that no correction was needed.
- A consumer can update or revert its pin without changing asset paths.

**Adjacency:** all=not-applicable (asset inspection records, with delivery owned by the pack release command)

**Adjacency rationale:** These checks inspect static resources. The OS owns user settings and theme selection. Keep the release command and existing pin rollback procedure.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Windows 11 cursors | -- | [x] |
| 2 | §2 | Mac cursors | -- | [x] |
| 3 | §3 | Application icons | -- | [x] |
| 4 | §4 | System icons at 16 px | -- | [x] |
| 5 | §5 | System icons at 24 px | -- | [x] |
| 6 | §6 | System icons from 32 to 256 px | -- | [x] |
| 7 | §7 | Wallpaper pairs | -- | [x] |
| 8 | §8 | Adwaita cursors | -- | [x] |
| 9 | §9 | OS logo and wordmarks | -- | [x] |
| 10 | §10 | Boot shortcuts | -- | [x] |
| 11 | §11 | Brand mark and promotional artwork | -- | [x] |
| 12 | §12 | Windows cursor correction evidence | §1 | [x] |
| 13 | §13 | OS identity browser and reversal evidence | §9 | [x] |
| 14 | §14 | Icon and cursor redraw release verification | §2, §6, §8, §12 | [x] |
| 15 | §15 | Approved improved drawings of 17 families | §14 | [x] |
| 16 | §16 | Consistency checks for icon families | §15 | [x] |
| 17 | §17 | Repairs the consistency checks find | §16 | [x] |
| 18 | §18 | Front view for Registry Editor and Installer | §17 | [-] |
| 19 | §19 | Speed and size limits of the pack and its checks | §17, D06 T03 §4 | [ ] |

## 1. Windows 11 cursors

> **Started:** 2026-12-12T19:11:53Z

Inspect 25 drawings, 59 names, both animation sequences and every delay at 24, 32, 48, 64 and 96 px. For this family, check pointer tips, centre hotspots, busy ring clearance and stationary click targets against the 32 grid. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `cursors/windows-11/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/windows-11.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `cursors/windows-11/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `cursors/windows-11/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/windows-11.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify windows 11 cursors`

**Corrected 2026-12-12:** The original checkpoint checked only for a nonempty report and generator agreement. Decode the shipped files on both grounds and verify the independent archive. Compare all 59 mappings with 7fb01f6 and preserve other themes. Require both animations in order, 12 distinct frames of 60 ms per size including the wrap. Reproduce all 470 views from the recorded revision, checking every result including passes against the report. Include before and after references for every correction.

**Test checkpoint:** `python3 tools/pack.py check && python3 -m pytest -q tests/test_os_pack.py::test_import && python3 tools/cursor_quality.py windows-11 --check` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-12 | §1 | 8499f1dbf0c403ebd3f3992be3f55fe422ffd33a
> **Review:** `docs/reviews/d06-t02-s1.json`

## 2. Mac cursors

> **Started:** 2026-12-12T19:27:42Z

Inspect 25 drawings, 59 names and both animation sequences at 24, 32, 48, 64 and 96 px. For this family, check the pointer outline and shadow, animated disc clearance, hotspot positions, delays and stationary click targets. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `cursors/mac/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/mac.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `cursors/mac/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `cursors/mac/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/mac.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify mac cursors`

**Corrected 2026-12-12:** Replace the nonempty report check with the independent archive and decoded measurements. Compare all 59 mappings, names, licences and other themes to 11a4576. Reopen all 470 views, including both 12-frame sequences at 60 ms per frame in source order and the wrap. Check pixel-centred hotspots against rendered geometry at all sizes. Record initial test failures, revision-specific timings, and native and enlarged before and after evidence for any repair.

**Corrected 2026-12-12 after plan review:** Compare Mac centre targets with independent geometry expectations at all five sizes. Verify shadow direction and disc clearance. Generate `docs/quality/mac.csv` and require explicit visual results linked to the inspected views in `docs/quality/mac.md`. Run the checkpoint with a clean tree matching the index and identify the exact candidate in the review record.

**Test checkpoint:** `python3 tools/pack.py check && python3 -m pytest -q tests/test_os_pack.py && python3 tools/cursor_quality.py mac --check` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-12 | §2 | 986b13f20a00f2948cd29eda67fb862d6f6120a6
> **Review:** `docs/reviews/d06-t02-s2.json`

## 3. Application icons

> **Started:** 2026-12-12T20:28:04Z

Inspect every main, 16 and 24 px drawing and all nine shipped sizes. For this family, check silhouette, overlay placement, letter counters and baseline alignment across sizes. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `icons/apps/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/apps.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `icons/apps/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `icons/apps/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/apps.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify application icons`

**Corrected 2026-12-12:** Anchor the family to 9579a11 and design/apps.json. Reconcile 40 names, 120 SVGs and 360 PNGs at 16, 24, 32, 48, 64, 72, 96, 128 and 256 px, including every source and export SHA-256. Compare fresh rsvg-convert output with the checked-in pixels. Record each bounding box, alpha weight, edge clearance and contrast against light and dark in docs/quality/apps.csv. Reopen both native contact sheets per group in scratch and record per-icon observations in docs/quality/apps.md across all sizes, including silhouette, alignment, spacing, baseline, overlays, clipping and letter counters where present. Verify the checker rejects a stale export with a regression. Record timings and byte-stable replay. Keep other families unchanged.

**Corrected 2026-12-12 after plan review:** Step 1 builds `tools/icon_quality.py` and `tests/test_icon_quality.py`. Include 40 display-only 20 px views from the 24 px sources, making 400 sizes on each of #202020 and #F3F3F3. Recompute and compare the complete CSV, inventory and decoded exports and require a per-name visual observation for every size. Test altered measurements, missing observations and stale exports. Run the checkpoint in an exact candidate archive and record its SHA. Before the engine transfer, identify any OS-owned defect at its authoritative OS revision and request regeneration there via Heliograph for phase 4 reconciliation. No edit in a sibling tree. Record the owner and delivery status for each repair.

**Test checkpoint:** `python3 tools/check_icons.py && python3 tools/icon_quality.py apps --check && python3 -m pytest -q tests/test_icon_quality.py` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-12 | §3 | eb6f819c04a65e87bde6698acae319e825cd5a62
> **Review:** `docs/reviews/d06-t02-s3.json`

## 4. System icons at 16 px

> **Started:** 2026-12-12T20:42:15Z

Inspect every .16.svg and its 16 px PNG. For this family, check one-pixel strokes, small counters, badge spacing and live area. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `icons/src/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/system-16.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `icons/src/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `icons/src/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/system-16.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify system icons at 16 px`

**Corrected 2026-12-12:** Use Brand a6886dc1279a88fce63095d95f13eb90d914f079 and the approved 88 names in `design/system-icons.json`. Step 1 extends `tools/icon_quality.py` and `tests/test_icon_quality.py` to system-16 at 16 px. Verify each selected SVG and each shipped PNG fingerprint and compare fresh RGBA pixels. Section 5 owns both 20 and 24 px, including all repairs to their shared source. Step 2 records every icon and size on both #202020 and #F3F3F3, including one explicit observation per view in `docs/quality/system-16.md`, bound to the recomputed size, pixel and measurement CSV. Reject stale pixels, absent assets, observations or altered measurements in tests. Preserve every other family. Identify repair ownership against the OS origin/main tree. For a shared OS-owned drawing request authoritative regeneration through Heliograph and record the phase 4 transfer. Keep before and after evidence and a failing regression for Brand repairs. Record timings, inspected sizes and byte-stable replay from a named candidate archive.

**Corrected 2026-12-12 after plan review:** Compare each native 16 px icon against its named meaning and main drawing, and reject identical Recycle Bin states with a regression. Pin OS source-to-consumer mapping and revision and record repair owner and delivery status. Verify any OS-owned repair at the consumer path or explicitly defer its integration to D03 T01 §2. Test both CLI routes with altered family reports.

**Test checkpoint:** `python3 tools/icon_quality.py apps --check && python3 tools/check_icons.py && python3 tools/icon_quality.py system-16 --check && python3 -m pytest -q tests/test_icon_quality.py` exits 0 from a Git archive of the candidate. Reopen the native inspection sheets and compare any corrections at actual size.

> **Verified:** 2026-12-12 | §4 | 69c3eb182a51105d11623984ddca26a4e109979b
> **Review:** `docs/reviews/d06-t02-s4.json`


## 5. System icons at 24 px

> **Started:** 2026-12-12T21:26Z

**Corrected 2026-12-12:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-12T20:56:36Z; its review chain is kept as `docs/reviews/06-art/D06-T02-s5-chain1.md`.

Inspect every .24.svg and its 24 px PNG, including its 20 px use. For this family, check inner gaps, hard edges, legibility and agreement with the 16 px drawing. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `icons/src/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/system-24.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `icons/src/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `icons/src/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/system-24.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Record a structured observation for every ground in `docs/quality/system-24-inspections.csv` and reconcile it with the report. Done when: the checker rejects omissions, unknown values, incomplete work, contradictions, stale measurements, report changes and missing handoffs, and independent review checks all 352 descriptions for meaningful observations. Cheaper substitute: treat matching checksums as proof of inspection.
- [x] Commit: `art: verify system icons at 24 px`

**Corrected 2026-12-12:** Use Brand fdd3139ae95cff44e67758f363966ea7d0def8b8 and the approved 88 names in `design/system-icons.json`. Step 1 extends `tools/icon_quality.py` and `tests/test_icon_quality.py` to system-24 at 20 and 24 px. Verify each selected SVG and each shipped PNG fingerprint and compare fresh RGBA pixels. At 20 px use the 24 px drawing for display only. Step 2 records every icon and size on both #202020 and #F3F3F3, including one explicit observation per view in `docs/quality/system-24.md`, bound to the recomputed size, pixel and measurement CSV. Reject stale pixels, absent assets, observations or altered measurements in tests. Preserve every other family. Compare the icon at native sizes with its named meaning and both 16 and 48 px references, including separate Recycle Bin states. Exercise each CLI against an altered report and verify both fresh renders after any repair. Record OS revision and source-to-consumer paths, ownership and delivery status. Identify repair ownership against the OS origin/main tree. For a shared OS-owned drawing request authoritative regeneration through Heliograph and record the phase 4 transfer. Keep before and after native pixels and hashes for both 20 and 24 px and a failing regression for Brand repairs. State Git delivery separately from the schema 1 pack and note any intentional colour deviations with measured contrast. Record timings, inspected sizes and byte-stable replay from a named candidate archive.

**Corrected after plan review:** Separately compare both actual OS bitmap selections (16 for a 20 px request, 24 for 24) for ten registered names and both stored PNGs for the sixteen unregistered shared names at OS 7eb26f01. Use Brand D03 T01 §2 for reconciliation and OS D08 T01 §12 and §13 for mappings, import and read-back. Check native Start on both balanced taskbar materials and verify grid padding. Bind the 16 and 48 px Brand reference pixel hashes to every measured view. Check edge contacts on a larger canvas at constant scale. Compare all changed asset paths and fingerprint entries with the input. Test rejection of placeholder observations, require per-ground detail and preserve an explicit unresolved verdict with owner and disposition when outside Brand authority.

**Corrected 2026-12-12 after chain 1:** Preserve all prior pixel, asset, ownership, timing and regression obligations. The field record is authoritative for a structured observation on each name, size and ground. Explicitly judge edge clarity, spacing, contrast, identity, weight, alignment and clipping. A pass requires all seven positive outcomes. An actual defect requires a pending result, the failed aspect, an owner and a named integration disposition. Missing, unknown, unfinished or placeholder field values fail even with matching CSV, report and checksums. Preserve the tests for explicit unfinished notes from chain 1, add its final two examples, and keep valid visual prose open to new terms. Free text cannot supply any of the seven outcomes. The local checker detects stale data, structural gaps and known placeholders. Independent review of the exact candidate must reject any remaining reminder, contradiction or uninspected narrative, including new wording with matching records. Do not infer semantic truth from a list of allowed words. State per-ground results in the report and bind the structured outcomes and notes together. Recheck both earlier families and the icon profile and preserve every existing regression.

**Corrected after the fresh plan review:** Inspect all seven aspects anew from the native sheets on the candidate artwork. Do not copy a pass into new fields. Require independent comparison of every row with its pixels and 16 and 48 px references on the exact candidate. Exercise the actual CLI with a synchronized failed aspect and false pass, checking its name, size and ground diagnostic. Then prove the assigned pending case is reported.

**Test checkpoint:** `python3 tools/icon_quality.py apps --check && python3 tools/icon_quality.py system-16 --check && python3 tools/check_icons.py && python3 tools/icon_quality.py system-24 --check && python3 -m pytest -q tests/test_icon_quality.py` exits 0 from a Git archive of the candidate. Reopen the native inspection sheets and compare any corrections at actual size.

> **Verified:** 2026-12-12 | §5 | f85abd723eb3c0e2b8f0e80cf22faff594d5a081
> **Review:** `docs/reviews/d06-t02-s5.json`


## 6. System icons from 32 to 256 px

> **Started:** 2026-12-12T21:40:15Z

Inspect every main drawing at 32, 48, 64, 72, 96, 128 and 256 px. For this family, check gradients, overshoot, seams and silhouette continuity across the large sizes. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `icons/src/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/system-main.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `icons/src/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `icons/src/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/system-main.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify system icons from 32 to 256 px`

**Corrected 2026-12-12:** Use Brand 2dfb7931be1dc04b09457b44deb1a276ace7f01d and the approved 88 names in `design/system-icons.json`. Step 1 extends `tools/icon_quality.py` and `tests/test_icon_quality.py` to all 616 system-main views (32, 48, 64, 72, 96, 128 and 256 px). Reconcile approved paths, SHA-256 entries and fresh RGBA against all exports. Prove all size and name pairs, distinct bin states, expanded-canvas checks for edge contacts and the existing profile live-area check. Retain all earlier CLI checks. Step 2 records native inspection against #F3F3F3 and #202020 with a structured seven-size verdict per ground for each name, an explicit visual comparison per name on each ground and separate evidence for any size-specific anomaly. Anchor each record to the measurement CSV. Compare gradients, seams, silhouettes, overshoot, alignment, weight, gaps, clipping and contrast across each strip. Independently review the full family, with native sheets and candidate measurements. Reject missing views and stale pixels, stale or incomplete inspection records and identical state pixels in tests. Keep natural-language assessment with the inspector and reviewer. Record timings and byte-stable replay. Test and correct Brand defects from source, compare before and after, regenerate only affected PNGs and all fingerprints, verify the exact changed path set. Reinspect §5 and renew its evidence if a 48 px reference changes. Trace ownership to the pinned OS and distinguish Brand Git delivery from the schema 1 manifest. Assign live integration to OS D08 T01 §12 and §13, reconciliation to Brand D03 T01 §2. Request any OS-owned repair through Heliograph with a pending entry until verified.

**Corrected after plan review:** At OS 7eb26f01 inspect the actual bitmap for each of the ten registered names and seven requests on both grounds, separating the sixteen stored-only names. Compare both bin and both folder states with their named meanings and reject swapped states. Test the full sheet layout with labelled, non-overlapping native rectangles. Exercise a failed aspect with a false pass and a valid assigned pending repair through the CLI, identifying the exact view. Bind §4 to the 48 px reference pixels too and recheck both earlier comparisons whenever main artwork changes.

**Test checkpoint:** `python3 tools/icon_quality.py apps --check && python3 tools/icon_quality.py system-16 --check && python3 tools/icon_quality.py system-24 --check && python3 tools/check_icons.py && python3 tools/icon_quality.py system-main --check && python3 -m pytest -q tests/test_icon_quality.py` exits 0 from a Git archive of the candidate. Reopen the native inspection sheets and compare any corrections at actual size.

> **Verified:** 2026-12-13 | §6 | 9ae5eededa73908d0a4ea685a5c9a05268ce7247
> **Review:** `docs/reviews/d06-t02-s6.json`


## 7. Wallpaper pairs

> **Started:** 2026-12-12T22:39:31Z

Inspect both modes of all five pairs at native size and desktop scale. For this family, check crops, banding, compression, seams, mode assignment and desktop foreground contrast. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `wallpapers/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/wallpapers.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `wallpapers/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `wallpapers/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/wallpapers.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify wallpaper pairs`

**Corrected 2026-12-12:** A nonempty report alone could pass for the wrong images. Anchor the ten original JPEG masters to Brand 28501bcabc56def06e733fe313d5d483b0a5308a, reconcile design/wallpapers.json with the manifest, defaults, hashes and OS import, and retain GPL-3.0-only. In step 1 add `tools/wallpaper_quality.py` and `tests/test_wallpaper_quality.py` to replay the measurements and reject missing, swapped or stale evidence. Inspect each decoded 2560 x 1440 master, 1920 x 1080 stretch and 1024 x 768 fill crop, including edge detail, gradients, JPEG blocks and foreground contrast at the right-hand icon labels against OS 35688c5f (desktop.c and image_scale.c). Separate OS rendering issues from source defects. Record per-view visual decisions keyed to pixel hashes, timings, repeatability and any before/after evidence in step 2. Use local previews for inspection.

**Corrected after plan review:** Verify the ten README cells and reject exchanged links. Compare each source with the selected baseline. Record the installed OS alias, bytes, paths and missing mappings separately (OS D08 T01 §12, §13 and §14), claiming delivery only for verified installed matches. Classify findings by master, pack or renderer. No artistic replacement without operator selection and a recorded new baseline. Keep unapproved changes pending per view. Use the pinned OS decoder and scaler with a host harness and Selawik 14 px glyph footprints, including the one-pixel shadow. Add 1024 x 768 stretch, fit and center plus 2880 x 1620 tile. Assert reference pixels, crop and foreground positions. Check observations against verdict and disposition for every aspect and view, including a public CLI test with genuine hashes and a contradictory decision. Repeat the checkpoint on the clean committed candidate with matching index and record the SHA under the review.

**Corrected after advice:** Keep the archive check portable. Explicitly replay the OS scaling and label evidence with `--verify-os` at the section checkpoint. Verify the selected JPEG profile and keep Silk banner refresh in §11 if the master changes. OS §12 defines the mappings.

**Test checkpoint:** `python3 tools/pack.py check && test -s docs/quality/wallpapers.md && python3 tools/wallpaper_quality.py --check --verify-os && python3 -m pytest -q tests/test_wallpaper_quality.py tests/test_os_pack.py::test_import` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §7 | 3d80d62b4f1c85793f91e4914bfec10a2b642856
> **Review:** `docs/reviews/d06-t02-s7.json`

## 8. Adwaita cursors

> **Started:** 2026-12-12T22:57:06Z

Inspect every loose licensed cursor, alias and embedded frame. For this family, check selection, premultiplied edges, hotspot placement and preservation of the upstream licence. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `cursors/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/linux.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `cursors/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `cursors/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/linux.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify adwaita cursors`

**Corrected 2026-12-12:** A nonempty report alone cannot verify the loose theme. In step 1 add `tools/adwaita_quality.py` and `tests/test_adwaita_quality.py`. Pin Brand e4b1b9c5207a21578b62323ce4f6e990115799b5, the 59 loose paths, COPYING, credits and pack entries. Verify each alias by selected bytes, not by the drawn themes' map. Inspect 34 distinct binaries, 760 unique-file frames at 24, 32, 48, 64 and 96 including all 60 frames per size of progress and wait, on both grounds. Check frame order, delays, bounds, premultiplication, expected click geometry and actual OS selection. In step 2 bind per-frame measurements, native contact sheets, visual decisions, timing and repeatability to the inspection. Compare the 11 installed paths, 512 KiB read, first closest nominal 24 px selection and blending to OS 35688c5f Makefile and src/kernel/drivers/cursor.c. Classify expected exceptions and consumer issues separately. Keep licensed artwork and notice byte-exact. Record upstream defects pending approval. Exercise missing, swapped, malformed and stale evidence failures by path and rerun on the clean candidate.

**Corrected after plan review:** Replay `make sysroot-cursors` in a scratch export of OS 35688c5f and verify the installed binaries and COPYING against the Brand inputs. Record and report the missing guest notice to OS. Compare each selected edge on both grounds with independent premultiplied reference math. Test a truncated installed progress cursor, identifying the built-in 11 x 16 wait fallback at (5,8) with the other ten shapes intact. Keep guest replay in the explicit section checkpoint and portable archive checks independent of OS discovery.

**Test checkpoint:** `python3 tools/pack.py check && python3 tools/adwaita_quality.py --check --verify-os && python3 -m pytest -q tests/test_adwaita_quality.py tests/test_os_pack.py::test_import` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §8 | d30e600ea73cd6910de98533009963722f75335b
> **Review:** `docs/reviews/d06-t02-s8.json`

## 9. OS logo and wordmarks

> **Started:** 2026-12-12T23:15:20Z

Inspect the logo, all OS PNG sizes, both wordmark sources and their exports. For this family, check aspect ratio, text bounds, clear space, light and dark treatments and export parity. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `identity/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/os-identity.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `identity/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `identity/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/os-identity.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify os logo and wordmarks`

**Corrected 2026-12-12:** A nonempty report cannot prove export parity. Anchor to Brand 2264d57d6b6b235340fea1db1c7a95027f3f712a. In step 1 add `tools/os_identity_quality.py` and `tests/test_os_identity_quality.py`. Compare decoded RGBA from rsvg-convert at 16, 24, 32, 48, 64, 128 and 256 with identity/png. Reproduce both wordmarks using the 2x Chromium and alpha trim contract of OS 35688c5f scripts/site/render-brand.sh. Require real Plus Jakarta Sans 800 and 700 and reject fallback, missing sources, swapped treatments and stale pixels. Verify the logo, text, gradient and margins separately before and after trim. In step 2 bind named light and dark measurements, native inspection decisions, timing and repeatability to the report. Check portable evidence offline, with full source replay via --render. Compare OS resources at the pin separately from pack delivery. Preserve selected designs and original paths. Record visual changes needing approval.

**Corrected after plan review:** Verify pinned OS README dark, light and fallback mappings and inspect both at width 420. Replay the converter in scratch, compare all compiled arrays, both splash selections and closed/open Start backgrounds. Record Chromium version, recoverable hash-verified font URL and the loaded faces for both runs. Refuse exchanged sources, a stale compiled array and an unavailable weight. Run standalone checks in a tool-free archive, rejecting missing, altered or misassigned view records, and guard against rewriting evidence. Record each defect at its owning revision. Verify any OS change at the resulting pin or keep it pending for phase 4. Visual replacements require selection.

**Test checkpoint:** `python3 scripts/todo-graph.py validate && python3 tools/os_identity_quality.py --check && python3 tools/os_identity_quality.py --check --render && python3 -m pytest -q tests/test_os_identity_quality.py` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §9 | 75a3967389f3b154742bf9847fe22414596ceeb9
> **Review:** `docs/reviews/d06-t02-s9.json`

## 10. Boot shortcuts

> **Started:** 2026-12-12T23:38:06Z

Inspect each SVG and every embedded ICO size. For this family, check boot badges, alpha edges, clipping and source to frame alignment. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `identity/shortcuts/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/shortcuts.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `identity/shortcuts/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `identity/shortcuts/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/shortcuts.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify boot shortcuts`

**Corrected 2026-12-13:** Replace the nonempty-file check with tools/shortcut_quality.py and tests/test_shortcut_quality.py. At Brand 9007839 compare all six files with OS 35688c5f resources/brand/shortcuts. Verify the ICO directory and each 16, 24, 32, 48, 64 and 256 PNG against its native rsvg-convert render. Inspect every badge on two grounds. Test the shared ribbon seam first, keep the logo in sync with identity/logo.svg and leave badge geometry intact. Bind measurements and verdicts to docs/quality/shortcuts.json, inspect before and after views, test stale frames and idempotent regeneration. Record any OS handoff separately.

**Corrected after plan review:** Compare each badge with its named pinned original and reject swapped badges even after regeneration. Bind all 36 named observations to their rendered pixels and test missing, stale and false verdicts. Rebuild absent ICOs in scratch twice and check that a damaged frame fails without mutation. Stage and restore the six OS files by consumer path in scratch. Record the reconciliation owner.

**Test checkpoint:** `python3 scripts/todo-graph.py validate && python3 tools/shortcut_quality.py --check --render && python3 -m pytest -q tests/test_shortcut_quality.py && python3 scripts/todo-graph.py plan --check` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §10 | 61b7f8393b0eabfe8b97f5a71c1315075b0a0eb9
> **Review:** `docs/reviews/d06-t02-s10.json`

## 11. Brand mark and promotional artwork

> **Started:** 2026-12-12T23:48:08Z

Inspect both SVG drawings, all PNG and ICO sizes, both banners, the social and desktop previews. For this family, check small-size alignment, typography, contrast, crops and composition including identity/desktop-preview.png. Work on source artwork or the owning generator. Keep the consumer paths and existing licences intact.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Inventory `identity/impossible-brand/` and render the family at actual sizes. Done when: missing states or sizes are identified by path and all expected drawings are accounted for.
2. Record the inspection and fixes in `docs/quality/brand.md`. Done when: the record identifies the input commit, scope, commands, measurements and reproducible evidence for each finding.

- [x] Inspect `identity/impossible-brand/` against the Inputs on light and dark. Done when: sharpness, alignment, weight, spacing, clipping, contrast and family-specific checks have evidence for every drawing and state. Cheaper substitute: inspect only a magnified sample.
- [x] Repair measured defects at the source of `identity/impossible-brand/`, including recurring generator defects with a failing regression first. Done when: each correction has before and after renders and the original names still resolve. Cheaper substitute: patch exported pixels.
- [x] Time the family render and check in `docs/quality/brand.md` and regenerate only affected outputs and fingerprints. Done when: an unchanged rerun preserves bytes and the record names any unchanged defects requiring operator authority. Cheaper substitute: replace an entire family without comparing it.
- [x] Commit: `art: verify brand mark and promotional artwork`

**Corrected 2026-12-13:** Replace the file presence check with tools/brand_quality.py and tests/test_brand_quality.py. At Brand 74e04f1 replay tools/identity.py in scratch. Verify eight direct PNGs and ten campaign-icon.py ICO frames independently at the 64 px cutoff, including 40 and 96. Inspect both drawings and every size against light and dark. Check README mappings, six current pack icons, Silk walls, banner and social crops, loaded typography, margins, composition and observed contrasts. Compare the desktop preview at native and README width 860 to OS 35688c5f, leaving the OS mockup generator there. Bind the observations and measurements to docs/quality/brand.json, check offline, test stale exports, renderer failure and repeatability. Regenerate only affected Brand outputs. Preserve approved art and record pending decisions.

**Corrected after plan review:** Build all exports from absent outputs in scratch. Refuse missing, invalid and late failed screenshots before publishing, preserve unchanged mtimes and verify both loaded faces, README selections and fallback. Test swapped sources, missing views, exchanged grounds, stale evidence and false approval of pending differences. Bind each observed state to its digest and applicable decisions. Compare desktop views to the seed and Brand 793a7a6 and name the reconciliation owner. Measure the separate protected launcher installer at 40, 48 and 64 and report any defect to the owner. The writer admission assignment does not authorize changing installation.

**Test checkpoint:** `python3 scripts/todo-graph.py validate && python3 tools/brand_quality.py --check && python3 tools/brand_quality.py --check --render && python3 -m pytest -q tests/test_brand_quality.py && python3 scripts/todo-graph.py plan --check` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §11 | a30e4e16e718b02bad33ce30a627b666d96dcbc0
> **Review:** `docs/reviews/d06-t02-s11.json`

## 12. Windows cursor correction evidence

> **Started:** 2026-12-12T19:23:00Z

> **Spawned-by:** D06 T02 §1 (completion review)

**Corrected 2026-12-12:** The first assertion stops on zoom-in. Record the actual mismatch and decode both revisions independently for all six names.

Keep the three evidence findings for the six Windows cursor targets together in the family report. The corrected production assets are unchanged.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Reproduce the regression against the old and new exports in scratch. Done when: `test_windows_pixel_centres` fails at 4e49381 with the later test and passes at 8499f1d.
2. Complete `docs/quality/windows-11.md` with measured times and a detailed comparison. Done when: the six changes can be seen as well as read.

- [x] Record the failing and passing invocations and results in `docs/quality/windows-11.md`. Done when: the report distinguishes the initial run from a replay against archived exports. Cheaper substitute: assert the old result without reproducing it.
- [x] Label original timings with their revision and include the clean archive timings for `8499f1d` in the report. Done when: all four times per revision identify their operation and cache state. Cheaper substitute: carry forward older measurements.
- [x] Keep the native pairs and link a nearest-neighbour detail in `docs/quality/windows-11.md`. Done when: the click pixel and source centre can be distinguished for all six pairs. Cheaper substitute: rely on coordinate labels alone.
- [x] Commit: `docs: show and reproduce the six Windows hotspot corrections`

**Test checkpoint:** `python3 -m pytest -q tests/test_os_pack.py::test_windows_pixel_centres && python3 tools/cursor_quality.py windows-11 --check` passes. Read the committed report, match the initial failure and replay to the observed assertion, verify all eight measurements by revision and operation, and compare the linked details with both sets of six exported coordinates.

> **Verified:** 2026-12-12 | §12 | a766765acf6af4a1c88e3ca979c45f0cc04d75a6
> **Review:** `docs/reviews/d06-t02-s12.json`

## 13. OS identity browser and reversal evidence

> **Started:** 2026-12-12T23:31:29Z

> **Spawned-by:** D06 T02 §9 (completion review)

Verify both low-severity findings on the follow-up in 556c435. The §9 review covered 75a3967. The nine artwork exports did not change between the two.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Replay the README presentation and original converter in scratch. Done when: both selected images and the original compiled pair match.
2. Update `docs/quality/os-identity.md` with the reversal and browser replay evidence. Done when: each result names the revision and can be reproduced.

- [x] Check `tools/os_identity_quality.py` against the pinned README in Chromium. Done when: the light and dark resources selected at 420 CSS pixels match the recorded captures, including the dots, counters and cyan suffix. Cheaper substitute: inspect a resized PNG.
- [x] Rehearse restoring the original `src/kernel/os_logo.c` and `include/kernel/os_logo.h` in scratch. Done when: regeneration restores both pinned files and their compiled arrays after a staged change. Cheaper substitute: check only restored PNGs.
- [x] Record the commands, measurements and recovery results in `docs/quality/os-identity.md`. Done when: a reader can reproduce both findings and distinguish the reviewed commit from the follow-up. Cheaper substitute: cite only the latest commit.
- [x] Commit: `docs: verify OS identity browser and rollback evidence`

**Corrected 2026-12-13:** Run original, staged and restored conversion in one scratch tree. Compare both generated files and compiled arrays after restoration, test a stale file and exercise the actual Chromium selection via the pinned picture. Keep both browser captures verifiable offline.

**Corrected after plan review:** Stage and restore all ten changed assets under their OS paths. Compare every file and the staged arrays. Remove both generated outputs in scratch before regeneration and reject either stale output independently. Bind each capture path, selected resource, size and digest to its scheme offline. Test missing, altered and swapped files. Regenerate and inspect `docs/quality/os-identity.json` after the report and captures, then commit the evidence together.

**Test checkpoint:** `python3 tools/os_identity_quality.py --check && python3 tools/os_identity_quality.py --check --render && python3 -m pytest -q tests/test_os_identity_quality.py` exits 0. Reopen the recorded renders at actual size and verify the measured results, including the failure case for every repair.

> **Verified:** 2026-12-13 | §13 | 76eb8569f2286aa17348431cd388de080cac2c8a
> **Review:** `docs/reviews/d06-t02-s13.json`

## 14. Icon and cursor redraw release verification

> **Started:** 2026-12-13T18:14:41Z

Verify the operator's unfinished batch in `3219659..31f4683` (five commits, baseline excluded). Preserve the public inventory. Use the reviewed release procedure in README.md after the stamp reaches main.

**Phase:** 2
**Needs:** none
**Surface:** no

**Corrected 2026-12-13 after plan review:** OS main 7d1f1aa still plans the importer in D08 T01 §12. No installed Brand pin exists there. Compare the previous published pack, candidate and restored pack in isolated storage by path and hash, separately from the pinned guest replay. Require make, cc and the OS checkout found by `tools/os_probe.py locate` (paths.impossible_os in local config) containing 35688c5f. After stamping, record the remote tag, reviewed SHA, previous tag and verified notice ID in the shipping message. Retry a failed notice with the same tag before shipping.

**Build order:**

1. Inspect the changed families in `docs/quality`. Done when: the exported images and records agree at native sizes.
2. Validate `pack/manifest.json`. Done when: the complete pack and import checks pass with the original public paths.

- [x] Verify changed app and system drawings with `tools/icon_quality.py`. Done when: apps, system-16, system-24 and system-main pass and release mode rejects valid pending repairs, and paired exports show each documented correction on both grounds including 20 px samples. Cheaper substitute: count source files.
- [x] Decode the two animated themes with `tools/cursor_quality.py`. Done when: both loops have 24 distinct frames at 30 ms, stationary targets and no clipping at all five sizes. Compare changed stills against the baseline on both grounds, reconcile alias counts and credit the two Adwaita changes. Exercise displaced targets, expanded bounds and wrong frame order including wraparound. Cheaper substitute: inspect the first frame.
- [x] Check `tools/adwaita_quality.py` against the pinned guest. Done when: copy and no-drop target their tips and the report distinguishes the guest subset from Brand files. Cheaper substitute: compare only hashes.
- [x] Record the evidence in `docs/quality`. Done when: the manifest path comparison, import results and rollback pin procedure are reproducible, including recovery after a failed notice. Cheaper substitute: trust an earlier release.
- [x] Commit: `docs: verify the icon and cursor redraw batch for release`

**Test checkpoint:** On a clean identified commit with matching index, `python3 tools/check.py && python3 tools/pack.py check && python3 tools/check_icons.py && python3 tools/cursor_quality.py windows-11 --check && python3 tools/cursor_quality.py mac --check && python3 tools/adwaita_quality.py --check --verify-os && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_adwaita_quality.py tests/test_icon_quality.py tests/test_os_pack.py tests/test_pack.py` exits 0. Compare native exports on both grounds and verify the manifest inventory against 3219659.

> **Verified:** 2026-12-13 | §14 | 78b39b59f8df3c3238a8eae2ea304436989da6ce
> **Review:** `docs/reviews/d06-t02-s14.json`

## 15. Approved improved drawings of 17 families

> **Started:** 2026-12-22T04:12Z

**Corrected 2026-12-22:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-21T21:02:34Z; its review chain is kept as `docs/reviews/06-art/D06-T02-s15-chain1.md`.

The operator approved 24 improved drawings on 2026-12-21: 22 native 16 and 24 px drawings and the hand-authored mains of `obbrowse` and `windows_tools`, across 17 families (two app families, `app_clock` and `app_weather`, and 15 system families). They were drawn and judged with resvg outside this repository, so each is a candidate that this repository's own checks must still pass. The input folder is the unpacked `impossible-brand-improved-drawings.zip` (outside the repository): `improved-svg/` holds the files and `items.json` (id, repo path, problem, change), and `before-after/` the comparison pictures.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer and rsvg-convert; one writer in the main checkout (the Codex runner and other sessions are not running on this tree, checked with `git status` before staging). The drawings come from outside the repository (a downloaded zip unpacked into scratch, never into `icons/`): strip download metadata (`<metadata>`, `xmlns:c2pa`), let only the profile and palette checks admit them, change no other drawing, and keep every public name and path so consumers' pins still resolve.

**Corrected 2026-12-21 after plan review:** The original plan ran `tools/approved.py` over all 17 families before committing; it checks app families only, against exports read from HEAD, so it now runs over `clock weather` after the commit with that commit as baseline, and the 15 system families are verified by their gallery cards and `tools/check.py`. The batch is now bound to its archive digest and an exact inventory before any write; reviews are recorded before the gallery is built; the quality checks run with `--release`; and the public inventory and unrelated exports are compared with the pre-build revision. Prerequisites: Python 3 with Pillow and Playwright Chromium, `rsvg-convert`, and the OS checkout found by `tools/os_probe.py locate` with a fetched `origin/main` for `palette.py lint`. Provenance: the operator drew these as revisions of Brand's own drawings and approved them; they carry no third-party art, credit or licence text, so `CREDITS.md` is unchanged.

**Corrected 2026-12-22 while building:** The release was a checklist item that had to be ticked before the stamp it follows. It is now a step after the stamp, as in section 14: release by the README procedure and record the new tag, reviewed SHA, previous verified pin and verified OS notice in the run file, retrying a failed notice with the same tag. Two test files freeze every icon byte at an older commit, so moving that baseline to the approved art is now an item.

**Corrected 2026-12-22 after the operator looked at the art:** The 16 px controller read as a table and the 24 px clock hand was a pixel staircase. Both break `docs/icons.md`, which wins over the approved pictures: small drawings keep the silhouette of the main and never step a diagonal or curve. Those two, and the same stepping in narrator 16, settings_network 16 and folder_downloads 16 and 24, are redrawn smooth while keeping each approved correction, so these six differ from their before and after pictures on purpose. `tools/check_icons.py` now refuses pixel stairs.

**Corrected 2026-12-22 after the first review chain:** The old gallery item asked every touched card to read Finished, while the operator told this batch to change no other drawing. Some touched neighbours carry a visual fail that was recorded, and accepted by the operator, before the batch. The item now asks for exactly what the batch may promise: no card Pending, and no verdict worse than before it. Section 17 repairs the older fails. The import is now `tools/import_drawings.py`, because the first chain showed that a one-off script could copy bytes other than the approved ones. The six smooth redraws and the stairs check are items of their own.

**Corrected 2026-12-22 after the second plan review:** The import step names `--copy` and its replay. An archive that carries download metadata is refused, so cleaning it is part of preparing the approved archive, not of the import. The drawings enter the checkout before the profile and palette checks run: the copy is reversible with `git restore`, and the commit hook and `tools/check.py` refuse a bad drawing before anything is committed. The comparisons with febaada now cover every drawing and every review point, inside the 17 families too. The importer keeps an edit saved while it runs. The staged pack tests join the checkpoint.

**Build order:**

1. Import the batch through `tools/import_drawings.py`. Done when: `python3 tools/import_drawings.py impossible-brand-improved-drawings.zip --sha256 aa9de84612bb649aaa8aee5b9005a7229b9415f406087dd6c71ee68b7acc07fe --copy` replaces 24 drawings on a scratch checkout of febaada, byte for byte.
2. Hold the drawings to `docs/icons.md`, which wins over the approved pictures. Done when: `tools/palette.py lint`, `tools/check_icons.py` and `tests/test_icon_quality.py` pass and every departure from a picture is named.
3. Rebuild, review and record. Done when: `python3 tools/check.py` exits 0 and no gallery card reads Pending.
4. Refresh the evidence and pin the art. Done when: the test checkpoint passes on the committed candidate.

- [x] Import the 24 drawings with `tools/import_drawings.py`, which writes only bytes of the archive with the approved digest and binds each id to one tracked drawing. Done when: a replay on febaada gives the 24 drawings of 1235ec3 except the two registry_editor seams, and `tests/test_import_drawings.py` refuses an escaping path, a size swap, a duplicate, an unknown drawing, other bytes, an oversized file and an independent edit with no drawing written, resumes an interrupted copy, keeps the old drawing whole when a write fails, and keeps an edit saved while it runs. Cheaper substitute: unzipping into the repository.
- [x] Run `python3 tools/palette.py lint` and `python3 tools/check_icons.py`. Done when: both exit 0. Cheaper substitute: relaxing the check.
- [x] Widen the `registry_editor` seams to one pixel in `icons/src/registry_editor.16.svg` and `registry_editor.24.svg`, as `tests/test_icon_quality.py` requires of native strokes. Done when: that test passes and the renders stay within 6 and 14 levels of the approved ones. Cheaper substitute: loosening the test.
- [x] Redraw smooth the stepped diagonals and curves the operator pointed out, and their like: `clock.24`, `settings_gaming.16`, `narrator.16`, `settings_network.16`, `folder_downloads.16` and `folder_downloads.24`. Done when: each keeps the silhouette of its larger drawings and the correction its picture shows. Cheaper substitute: keeping the pixel stairs.
- [x] Refuse a diagonal drawn as pixel stairs in `tools/check_icons.py`. Done when: `tests/test_check_icons.py` refuses the clock hand and arrow head of the batch however the path is spelled, and passes a plus sign. Cheaper substitute: a line in the guide.
- [x] Compare the new `obbrowse` and `windows_tools` mains with a composition of `parts/folder.py`. Done when: the record says that the body has the same path data and that the glyphs have no part, so the hand-authored mains are kept. Cheaper substitute: keeping them unexamined.
- [x] Run `python3 tools/icon_engine.py build` and `python3 tools/pack.py build`. Done when: compared with febaada exactly the 24 source drawings differ, no export outside the 17 families differs, and every public name, path and size is the same. Cheaper substitute: rendering only the changed sizes by hand.
- [x] Score and sheet each of the 17 families with `tools/icon_engine.py` and inspect the sheet at true size on #F3F3F3 and #202020. Done when: no score has a failed mechanical point. Cheaper substitute: trusting the resvg judgement.
- [x] Record each review in `icons/approved/<key>.json`, with every neighbour whose sheet changed, then run `python3 tools/gallery.py`. Done when: no card in `site/icons.html` reads Pending, and no review point that passed at febaada fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for apps, system-16, system-24 and system-main. Done when: each `--check --release` exits 0 with observations for the changed views. Cheaper substitute: deleting the evidence.
- [x] Pin the frozen art baseline of `tests/test_seed_identity.py` and `tests/test_approved.py` to the commit that holds these drawings, through `APPROVED_ART` in `tests/gitfixtures.py`. Done when: both files pass, and a changed byte in any drawing still fails them. Cheaper substitute: dropping the byte comparison.
- [x] Run `python3 tools/approved.py <candidate> clock weather` on the committed candidate. Done when: it exits 0. Cheaper substitute: skipping the app checkpoint.
- [x] Commit: `art: bring in 24 approved improved drawings of 17 families`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 tools/approved.py <candidate> clock weather && python3 -m pytest -q tests/test_check_icons.py tests/test_import_drawings.py tests/test_icon_quality.py tests/test_approved.py tests/test_seed_identity.py tests/test_pack.py tests/test_os_pack.py` exits 0 on the committed candidate, and no gallery card reads Pending.

> **Verified:** 2026-12-22 | §15 | 468c4316c8e6c5a8b0c3774532c53991da0f5ba1
> **Review:** `docs/reviews/d06-t02-s15.json`

## 16. Consistency checks for icon families

> **Started:** 2026-12-22T14:55Z

The operator asked on 2026-12-22 for more checks and rules, after seeing small inconsistencies and faults that every check had passed. A measurement of all 128 families that day found four kinds. Faint or clipped pixels on the canvas edge: 11 families at 16 px and 5 at 24 px. Small drawings whose silhouette departs from the main: the median overlap is 0.94 at 16 px, against 0.40 to 0.75 for the worst ten. Colour that shifts between sizes: the median is 12 levels at 16 px, against 38 to 47 for the worst five. Drawings more than one pixel off centre: 2 at 16 px and 7 at 24 px. Each becomes a rule in `docs/icons.md` and a check that names the icon, the size and the value.

**Corrected 2026-12-22 before the build, from measurements of the whole set:**

- The rules compare drawings of one family, so they live in a new `tools/consistency.py` with a command of its own. `tools/check_icons.py`, named before, judges one drawing at a time and stays as it is. `tools/check.py`, which the commit hook and GitHub run, calls the new rules for every family.
- The square-legged controller of 1235ec3, named before as the drawing the outline rule refuses, scores 0.857 against 0.866 for the redrawn one, so no limit on overlap can tell them apart. The stairs rule of section 15 refuses it. The outline rule is proved on a ring against a disc, and it finds settings_network, whose 16 px drawing lost an arc and scores 0.395.
- The size rule compares the main with the live area of 40 units. The median of every category fills it, so a median per category, named before, says the same thing with more parts.
- The report is a picture of its own, `build/icons/<key>.shapes.png`. The review sheet and the score, named before, are bound by hash to the 128 recorded reviews, and a change to them would void every one.
- The limits put 71 values of 36 families outside. Each gets an exception that names the section repairing it and is held to its measured value, part by part (each edge, colour channel, direction and side of the shape range), so nothing gets worse while it waits.
- Measured on the light palette, at 16, 24 and 256 px. A pixel with alpha of 64 or more counts for the bounds. Outlines are compared by alpha on a grid of 32 by 32, and the mean colour weighs each pixel by its alpha. Values are compared unrounded, and a value on its limit passes. The live area is 40 units for every icon, so the 44 of Start passes too.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; every input is a drawing or a render of this repository.

**Build order:**

1. Write the rules and the measurements in `tools/consistency.py`. Done when: each rule refuses its own faulty drawing and passes a sound one.
2. Run them over the set and record what is outside. Done when: the whole set passes with every fault held by an exception that names its owner.
3. Run them from `tools/check.py`. Done when: a staged faulty drawing stops the commit.

- [x] Add a clear-margin rule to `docs/icons.md` and `tools/consistency.py`: at 16 and 24 px no pixel with alpha above 0 lies on the canvas edge. Done when: a 14.7 px disc at 16 px is refused naming the icon, size, side and alpha, and a 14 px disc passes. Cheaper substitute: testing only the SVG geometry.
- [x] Add an outline rule: the outline of each small drawing, laid on the same grid as that of the main, shares at least 0.75 of what the two cover, and its width to height stays within 0.8 to 1.25 of that of the main. Done when: a ring against a disc is refused, a plate just beyond each end of the range is refused, and a drawing on each limit passes. Cheaper substitute: comparing file names.
- [x] Add a colour rule: the mean painted colour of each small drawing stays within 30 levels of the main in every channel. Done when: the deep gold `file_archive.16.svg` from febaada3 is refused against its pale main, the approved one passes, and one channel beyond the limit in either direction is refused. Cheaper substitute: comparing palette names.
- [x] Add a centring rule: the painted bounds sit within one pixel of the canvas centre at 16 and 24 px. Done when: a drawing shifted two pixels is refused in each of the four directions, and one shifted one pixel passes. Cheaper substitute: checking one axis.
- [x] Add a size rule: the longer side of the main fills at least 0.88 of the live area. Done when: a drawing scaled to 70 percent is refused, and one at 0.88 passes. Cheaper substitute: the reviewer's eye alone.
- [x] Record in `docs/quality/consistency.md`, for each rule and size, the limit, the nearest family that passes and the nearest that fails, as `--table` prints them, with `none` where a side is empty. Done when: a test finds every row that the command prints now in the record. Cheaper substitute: a round number.
- [x] Hold exceptions in one reviewed file, `icons/exceptions.json`, with icon, rule, size, the measured value of each part beyond the limit, the owner section and a reason. Done when: an unknown icon, a repaired family that still has a record, a part worse than recorded, a new part while the worst stays the same, an owner that is no section of the plan, a duplicate and a malformed record are each refused by name, and a partial repair passes. Cheaper substitute: a list in the code.
- [x] Write one picture for each family on request with `--sheet <key>`: the 16, 24 px and main drawings at one size over their three outlines, through a temporary file beside the target. Done when: a test reads three different shapes back, each with its own outline in its own column; a failed save or replacement names the target, exits 1, keeps the old picture and leaves no temporary file, and a retry works; and an unknown key writes nothing. Cheaper substitute: numbers only.
- [x] Run the rules from `tools/check.py` in the author's checkout and on the staged tree, for families that break no other rule. Done when: with a sound working copy, a staged clock shifted two pixels and a staged change of the exceptions file each stop the commit with the rule, size and value; a sound index passes with a shifted working copy; a checkout without the exceptions file is refused; and a consumer archive is not judged. Cheaper substitute: a manual command.
- [x] Compare what is measured with what exists: every family of `icons/status.json` and every SVG in `icons/src/` and `icons/apps/`, three drawings each. Done when: a drawing without a family, or a family without one of its drawings, is refused by name, and the 16 px `settings_network` drawing of 66bfdc7 fails the outline rule before any exception. Cheaper substitute: a count.
- [x] Commit: `icons: check margin, outline, colour, centring and size across each family`

**Test checkpoint:** `python3 -m pytest -q tests/test_consistency.py tests/test_check_icons.py tests/test_check.py && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py` exits 0, and each rule refuses its faulty drawing.

> **Verified:** 2026-12-22 | §16 | 3374c92930d53b4e2159a4e6c85624fc97e6266b
> **Review:** `docs/reviews/d06-t02-s16.json`

## 17. Repairs the consistency checks find

> **Started:** 2026-12-22T17:38:06Z

Repair every family that section 16 names, at its source. Families that `todo/06-art/TODO-03-one-drawing-per-object.md` redraws anyway (the drives, the monitors and the page icons) are repaired there, so no drawing is made twice.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; every input is a drawing or a render of this repository.

**Corrected 2026-12-22:** the item on recorded visual fails also named registry_editor (cohesion) and the file icons. The file icons fail on light contrast of the page itself, which D06 T03 §4 redraws. The view of Registry Editor is part of a drawing that the operator approved on 2026-11-25 and again on 2026-12-21, so turning it is the operator's decision and has its own section 18, with Installer, which has the same fault. Its small drawings are still repaired here.

**Corrected 2026-12-22:** some mains change too. A main whose thin lines cannot be shown at 16 px (settings_network, settings_update, perihelion, soundrecorder) is drawn bolder, and a main that is too small, or that differs in colour or shape from its small drawings, is brought in line. Names, meanings and file names stay.

**Corrected 2026-12-22:** the plan review asked for falsifiable ends. The pre-build revision is db10449. The 40 records that name this section there are the fixed ledger, and moving one to another owner no longer closes it. The art is committed first and the shared baseline then names that commit.

**Corrected 2026-12-22:** the operator has since decided "Keep both" for Registry Editor and Installer (section 18), so their cards read Finished and are no longer handed on.

**Build order:**

1. Copy the repaired drawings into `icons/src/` and `icons/apps/`. Done when: each of the 40 records of db10449 is gone from `icons/exceptions.json` and `python3 tools/consistency.py` exits 0.
2. Build: `python3 tools/icon_engine.py build`, then `python3 tools/pack.py build`. Done when: both exit 0 and `python3 tools/check.py` passes. A build that stops (full disk, interruption) is run again before anything is looked at, because an old sheet can stay behind.
3. Review from sheets made after that build and record it. Done when: `tools/gallery.py` shows no card Pending and no failed point outside the named deferrals.
4. Refresh `docs/quality/` and commit the art. Done when: `git diff --name-only db10449` shows no drawing or render outside the 24 families.
5. Move `APPROVED_ART` to that commit and run the app check on it. Done when: the test checkpoint exits 0.
6. Update the canvas and read it back. Done when: it shows a labelled pair for each of the 24 families.

- [x] Hold the 40 records of `icons/exceptions.json` at db10449 that name this section in a test in `tests/test_consistency.py`. Done when: the test fails while one of those icon, rule and size triples has a record under any owner, and refreshes of the table in `docs/quality/consistency.md` with `--table` match the drawings. Cheaper substitute: a count, or another owner.
- [x] Repair the edge pixels at 16 and 24 px in `icons/src/` and `icons/apps/`. Done when: every listed drawing keeps one clear pixel on each side. Cheaper substitute: clipping the render.
- [x] Repair the silhouettes that change between sizes in `icons/src/` and `icons/apps/`. Done when: each small drawing passes the outline and shape rules and still reads at its size. Cheaper substitute: shrinking the main drawing.
- [x] Repair the colour shifts, the off-centre drawings and the small mains in `icons/src/` and `icons/apps/`. Done when: the three rules pass. Cheaper substitute: raising a limit in `tools/consistency.py`.
- [x] Repair the recorded visual fails in `icons/apps/` that predate the 2026-12-21 batch: perihelion (legibility), chat, calculator, calendar and ftp (stroke and legibility). Done when: their cards read Finished and their `[failed: ...]` marks are gone from `docs/icons.md`. Cheaper substitute: rewriting the verdict.
- [x] Repair the Sudoku tile at 16 px in `icons/apps/sudoku.16.svg`, reported faint on a light window in Heliograph message 1797899502463563-491be7. Done when: `tests/test_consistency.py` measures its frame on #EEF4FA at a contrast of at least 2 to 1, which the drawing of db10449 fails, and the review names the marks that stay readable. Cheaper substitute: the card, which already read Finished.
- [x] Hand on the other cards that read Needs review, with an owner for each in `docs/quality/consistency.md`. Done when: `dll_default`, `file_audio`, `file_code`, `file_default`, `file_disk_image`, `file_email`, `file_font` and `text_file` (light contrast) name D06 T03 §4, and `registry_editor` and `installer` (cohesion) hold the decision of the operator of section 18. Cheaper substitute: leaving them out of the list.
- [x] Review every changed family at true size and enlarged, on both grounds, and record it in `icons/approved/<key>.json` with every neighbour whose sheet changed. Done when: `tools/gallery.py` leaves no card Pending and no failed point except those handed on above. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` for the changed drawings. Done when: each `tools/icon_quality.py --check --release` exits 0. Cheaper substitute: new hashes over old notes.
- [x] Move `APPROVED_ART` in `tests/gitfixtures.py` to the art commit, and pin the missing arc test in `tests/test_consistency.py` to the old faulty revision. Done when: names, statuses and import paths equal those of db10449, `python3 tools/approved.py` passes for the changed apps in Chromium against the art commit, and the checkpoint exits 0. Cheaper substitute: a baseline that moves with an unrelated change.
- [x] Update the canvas "Impossible Brand" (artifact 87ccc2f8-059c-48e0-afb3-71d11f8c1b12) with the before pictures from db10449. Done when: the saved page is read back and holds a labelled before and after for each of the 24 families, and the run file records its version. Cheaper substitute: a text list.
- [x] Commit: `art: repair the faults the consistency checks find`

**Test checkpoint:** `python3 tools/check_icons.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_consistency.py tests/test_icon_quality.py tests/test_approved.py tests/test_seed_identity.py` exits 0.

> **Verified:** 2026-12-23 | §17 | dbd4fd6c7d6f8821c0e0b1235e5db7bf038f95d9
> **Review:** `docs/reviews/d06-t02-s17.json`

## 18. Front view for Registry Editor and Installer

Both icons show two sides of a box at once, which breaks the front view rule in `docs/icons.md`. The operator approved both drawings, so the operator decides: draw them from the front, or accept the view in writing.

**Decided 2026-12-22:** "Keep both", a decision of the operator that the watcher relayed at 20:30 SAST. Registry Editor and Installer keep their angled view as accepted exceptions. The decision is recorded in `docs/icons.md` and in both records in `icons/approved/` with the art of section 17, and no drawing work is left.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; every input is a drawing or a render of this repository.

**Build order:**

1. Record the decision of the operator for each icon. Done when: `docs/icons.md` quotes it with its date.
2. Carry it out. Done when: the gallery shows both cards as the decision says.

- [ ] Record the decision in `docs/icons.md`, where it now says that both keep a cohesion failure. Done when: the text quotes the operator and gives the date. Cheaper substitute: a decision of the writer.
- [ ] Redraw the mains and the `.16.svg` and `.24.svg` drawings of the icons that the operator wants from the front, in `icons/src/`. Done when: `python3 tools/check_icons.py` and `python3 tools/consistency.py` pass and the recorded cohesion verdict is a pass. Cheaper substitute: tilting the old drawing.
- [ ] Record an accepted view in `icons/approved/registry_editor.json` or `icons/approved/installer.json`, with the words of the operator as the reason. Done when: `tools/gallery.py` shows the card as Finished. Cheaper substitute: a changed verdict without the words.
- [ ] Refresh `docs/quality/` and the showcase canvas for each changed drawing. Done when: each `tools/icon_quality.py --check --release` exits 0. Cheaper substitute: a text list.
- [ ] Commit: `art: settle the view of Registry Editor and Installer`

**Test checkpoint:** `python3 tools/check_icons.py && python3 tools/check.py && python3 -m pytest -q tests/test_approved.py tests/test_consistency.py` exits 0.

> **Withdrawn:** 2026-12-22 | The operator decided "Keep both" (2026-12-22, relayed by the watcher): both keep their angled view, recorded in docs/icons.md and the approved records, so no drawing work is left.

## 19. Speed and size limits of the pack and its checks

> **Started:** 2026-12-23T13:49:01Z

The operator decided on 2026-12-22, 20:44 SAST: "Speed tests and low resource usage tests should be build into all Impossible repos." The watcher relayed it. The scope here is its proposal, which the writer accepted: the size of the pack and of each SVG, its render time, and the time of the checks. Measured that day on fec20d7 at a load average above 20: the largest drawings are recycle_bin_full (48,145 bytes) and registry_editor (14,156), the median is 1,409, and the largest small drawing has 4,020. `check_icons.py` used 21 s of processor time, `consistency.py` 9, `pack.py check` 9 and `check.py` 76, with at most 182 MB of memory. It comes after the one-drawing work, because that changes the sizes.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Corrected 2026-12-23, before the build:** measured again on e1a8a2d, after the one-drawing work: the pack holds 129 icon families in 387 drawings. The largest main drawings are recycle_bin_full (48,145 bytes, 296 elements) and registry_editor (14,156 bytes, 178 elements); the next is onscreenkeyboard (7,261). The largest small drawing is start at 24 px (3,721), so the 4,020 above is out of date. Bytes, elements, paths, gradients and renders are the same on every computer, so their limit is the measurement plus a tenth, and renders have no margin at all. Processor time and memory differ between the computers that GitHub gives out, so their limit is twice the largest of three measurements there, and `tests/test_limits.py` checks them only on GitHub (`GITHUB_ACTIONS`). The two large drawings are named exceptions with a reason and a limit of their own. No limit holds for the threat model's pages of the family: this section reads none.

**Corrected 2026-12-23, after the plan review:** these definitions hold for every item below.

- The shipped files are what `tools/release.py` archives: the folders `icons/`, `cursors/`, `identity/`, `wallpapers/` and `contract/`, and the single files that it adds, such as `pack/manifest.json`, `design/apps.json` and `docs/quality/mac.csv`. `contents()` in `tools/release.py` is the one list of them. Their size is the sum of the file sizes, each path once. The four art folders have a limit each, and all of them together have one. **Corrected 2026-12-23:** the one list is `shipped()` in `tools/pack_inputs.py`, because `tools/release.py` needs Pillow and the hook has to run without it.
- One formula for each measure, in whole numbers, and a value equal to its limit passes. Bytes, elements, paths and gradients: the measurement plus a tenth, rounded up. Calls of `rsvg-convert` by a check: the measurement itself. Processor time and memory: twice the largest of three readings on GitHub, kept in the file with their commit and run.
- Processor time counts the command and every child it waited for (`os.wait4`), and memory is that of the largest single process among them. Each drawing also has a limit for the processor time of one render at 256 px, measured on GitHub like the checks.
- A limits file is compared with the one of the parent commit, in two places: `tools/check.py --staged` compares the index with `HEAD`, and `tests/test_limits.py` compares each commit that ever touched the file with its parent, so the proof refuses what a clone without hooks let through. A line in `raised` explains a change only in the commit that adds it. The commit that adds the file has no parent file and needs no line.
- The threat model also covers a full disk, an unreadable file and a renderer or a check that ends early. Each ends the run with an error that names the file or the command, and a measurement of a command that did not exit 0 is no measurement.

**Build order:**

1. Write the check and wire it. Done when: a value over its limit stops the hook or the proof.
2. Measure with it and write the limits. Done when: each limit follows its formula from a reading that is kept with its date and commit.
3. Prove it with a planted fault for each limit. Done when: each fault is named and the clean tree passes.

- [x] Write the limits to `contract/limits.json`: bytes of the whole pack, of each kind of asset, of a main and of a small drawing, with a named exception for a larger one. Done when: each has its measurement. Cheaper substitute: one round number.
- [x] Count work where a busy computer blurs time: paths, gradients and nodes of each SVG, the renders each check asks for, and processor time in place of clock time. Done when: two runs at different loads give the same numbers, and a planted element, path or gradient over its limit is named while the bytes stay under theirs. Cheaper substitute: a longer time limit.
- [x] Add `tools/limits.py`, which measures and names each value over its limit, and call it from `tools/check.py`. Done when: it adds less than 5 s of processor time, a missing, unreadable or misshapen `contract/limits.json` is an error that names the file, and a file or drawing of a kind that has no limit is an error too. Cheaper substitute: a report that stops nothing.
- [x] Measure render time, check time and peak memory in the tests on GitHub, where the computer is the same each time. Done when: `tests/test_limits.py` runs `tools/check.py`, `tools/check_icons.py`, `tools/consistency.py` and `tools/pack.py check`, counts their calls of `rsvg-convert` on every computer, and on GitHub also refuses more processor time or peak memory than the limit; a check that hangs is stopped with its children after its time. Cheaper substitute: a time measured once.
- [x] Refuse a limit that is raised without a reason in `contract/limits.json`. Done when: `tools/check.py --staged` compares the staged file with the one at `HEAD`, and a higher limit, a new exception or a dropped limit without its own line in `raised` (limit, old value, new value, reason, commit that was measured) fails and names it, also when the reason stands only in the working tree; lowering one needs no line. Cheaper substitute: a comment.
- [x] Plant one fault for each limit in `tests/test_limits.py`, alone: a large file outside `pack/`, a heavy drawing, one with too many elements, paths or gradients, a slow one that is small, a small drawing of an excepted family, a check that renders twice, a child that uses the time or the memory, a check with a child that hangs, and each broken form of the limits file. Done when: each fails by the name of its own limit and no other, passes once removed, and no child of the hanging check is left. Cheaper substitute: a test of the comparison alone.
- [ ] Commit: `checks: hold the pack and its checks to speed and size limits`

**Test checkpoint:** `python3 tools/limits.py && python3 -m pytest -q tests/test_limits.py` exits 0.

## Verification

Run every family checkpoint. Compare all recorded paths with the shipped tree and verify each changed release and its OS notice.
