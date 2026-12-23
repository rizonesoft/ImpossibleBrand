---
schema_version: 1
id: one-drawing-per-object
domain: 06-art
status: done
title: "TODO-03 -- One Drawing per Object"
---

# TODO-03 -- One Drawing per Object

> **Goal:** Each of eleven objects has exactly one drawing in the set. Every icon that shows the object composes its part from `parts/` or matches it shape for shape, so icons side by side in Settings and File Explorer agree.

> **Current state:** Measured 2026-12-22. Eleven objects are drawn two ways: once in the part library (`parts/folder.py`, `monitor.py`, `document.py`, `drive.py`, `window.py`, `bin.py`, `mark.py`) and again in hand-authored icons. 19 definitions in `icons/defs/` compose the parts. The obbrowse and windows_tools mains already sit on the shared folder.

## Inputs

- The operator brief of 2026-12-22, "give the Impossible Brand art one drawing per object". Section numbers match its numbers, so section 4 is S4. Each section names the drawing that becomes the standard as PICK.
- Every PICK is a suggestion the operator can still change. If the operator gives the other side for a number, swap its reference and change lists and do the same work in the other direction.
- `docs/icons.md` and `docs/cursors.md` govern the art and win over the brief where they differ.
- The 24 approved drawings of D06 T02 §15, which this work builds on, and the consistency checks of D06 T02 §16, which each redraw must pass.

## Outcome

- Each number shows its picked drawing at 16, 24, 32, 48 and 256 px on light and dark in every icon it lists.
- No icon outside the lists changes, and no meaning, glyph, badge or name changes. The Adwaita cursors, the wallpapers and the logo stay as they are.
- The run file lists, for each number, the files changed, a before and an after sheet, and anything that could not match and why.

**Adjacency:** all=not-applicable (static artwork, with delivery owned by the pack release command)

**Adjacency rationale:** These sections change drawings and their evidence only. Public names and paths stay, so consumers adopt a new pin or keep the old one.

## Implementation Order

One number at a time, in the operator's order: 1, 2, 3, 6, 5, 7, 8, 9, 10, 11, then 4. The Depends On column enforces it. Within a number the part comes first, then the generated icons, then the hand-authored ones.

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Folder drawing | D06 T02 §17 | [x] |
| 2 | §2 | Monitor drawing | §1 | [x] |
| 3 | §3 | Drive drawing | §2 | [x] |
| 4 | §4 | Page drawing | §11 | [x] |
| 5 | §5 | Window drawing | §6 | [x] |
| 6 | §6 | USB stick drawing | §3 | [x] |
| 7 | §7 | Recycle bin drawing | §5 | [x] |
| 8 | §8 | Gear drawing | §7 | [x] |
| 9 | §9 | Picture drawing | §8 | [x] |
| 10 | §10 | Diagonal resize cursors | §9 | [x] |
| 11 | §11 | Shield drawing | §10 | [x] |

## 1. Folder drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S1. PICK: the shared folder that `parts/folder.py` draws. Reference: folder_closed, folder_documents, file_explorer. Change: `app_zip`, `obbrowse`, `windows_tools`. Put each glyph on the shared folder body and drop the grey outline and the shadow under it. `icons/apps/zip.24.svg` has a folder of its own: move it to the shared small folder. D06 T02 §15 already moved obbrowse and windows_tools, so confirm those two and redraw zip.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. `obbrowse` and `windows_tools` already have the shared folder since D06 T02 §15, so only `app_zip` changes. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets and Playwright with Chromium for `tools/approved.py`. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. `obbrowse` and `windows_tools` are looked at only: their sources and exports stay byte for byte. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Bring `app_zip` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
2. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `app_zip` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] Redraw the main of `app_zip` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `app_zip` on whole pixels, and compare `obbrowse` and `windows_tools` with the parent. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §1. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `app_zip` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `app_zip`. Cheaper substitute: rendering by hand.
- [x] Run `python3 tools/approved.py <art commit> zip`, and list with `git diff <parent> <art commit>` each path that changed in `icons/apps/zip*.svg`. Done when: the first exits 0, so the exports, the catalogue and the gallery agree with the sources, and the second shows no change outside the object. Cheaper substitute: skipping the app checkpoint.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one folder drawing (S1)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §1 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s1.json`

## 2. Monitor drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S2. PICK: the dark monitor with the chrome stand. Reference: settings_system, system_information, computer_management, device_manager, resource_monitor, settings_personalization, app_screensavers, app_remotedesktop, app_onscreenkeyboard. Change: `computer`, `network`, `network_computer`. Keep the blue wallpaper with its light streak, so This PC stays distinct from Settings System. Redraw the 16 and 24 px drawings of all three with the dark bezel.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The consistency rules of D06 T02 §16 found faults of the same object outside the list, so this section also repairs the 24 px drawings of `resource_monitor`, `settings_personalization` and `system_information` and the 16 px drawings of the last two, where the monitor sat 2 px too high or the badge touched the edge of the canvas. The 24 and 16 px drawings of `computer` already have the dark bezel of the PICK, so they stay byte for byte. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. This PC keeps its blue wallpaper with the light streak, Network its cable to three devices and Network computer its cable to one. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Change `parts/monitor.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `computer`, `network`, `network_computer` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `computer`, `network`, `network_computer`, `resource_monitor`, `settings_personalization` and `system_information` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/monitor.py`, redraw it as the dark monitor with the chrome stand. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `computer`, `network` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the mains of `network_computer` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `network` and `network_computer` on whole pixels, keep those of `computer`, and repair the 24 px drawings of `resource_monitor`, `settings_personalization` and `system_information` and the 16 px drawings of the last two. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §2. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `computer`, `network`, `network_computer`, `resource_monitor`, `settings_personalization` and `system_information` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `computer`, `network`, `network_computer`, `resource_monitor`, `settings_personalization` and `system_information`. Cheaper substitute: rendering by hand.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one monitor drawing (S2)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §2 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s2.json`

## 3. Drive drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S3. PICK: the light silver drive with the top highlight and the shadow under it. Reference: disk_management, optimize_drives, snapshot_manager, app_diskmap. Change: `drive_system`, `drive_fixed`, `drive_network`, `drive_optical`. Each keeps its own detail: the logo, the network tree, the disc.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The consistency rules of D06 T02 §16 found faults of the same object outside the list, so this section also repairs the 24 and 16 px drawings of `app_diskmap`, whose outline lay partly outside the edge of the drive. The kinds `system` and `removable` share `parts/drive.py`. This section keeps the removable branch, so `drive_removable` stays byte for byte until §6. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets and Playwright with Chromium for `tools/approved.py`. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. Each drive keeps its own detail: the logo, the three nodes, the disc, the slot and the light. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Change `parts/drive.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `drive_system`, `drive_fixed`, `drive_network`, `drive_optical` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `drive_system`, `drive_fixed`, `drive_network`, `drive_optical` and `app_diskmap` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/drive.py`, redraw the box of kind `system`. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `drive_system` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the mains of `drive_fixed`, `drive_network`, `drive_optical` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `drive_system`, `drive_fixed`, `drive_network`, `drive_optical` on whole pixels, and repair the 24 and 16 px drawings of `app_diskmap`. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §3. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `drive_system`, `drive_fixed`, `drive_network`, `drive_optical` and `app_diskmap` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `drive_system`, `drive_fixed`, `drive_network`, `drive_optical` and `app_diskmap`. Cheaper substitute: rendering by hand.
- [x] Run `python3 tools/approved.py <art commit> diskmap`, and list with `git diff <parent> <art commit>` each path that changed in `icons/apps/diskmap*.svg`. Done when: the first exits 0, so the exports, the catalogue and the gallery agree with the sources, and the second shows no change outside the object. Cheaper substitute: skipping the app checkpoint.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one drive drawing (S3)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §3 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s3.json`

## 4. Page drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S4. PICK: the page with the small fold, the fine edge and the shadow under it. Reference: event_viewer, app_colophon, app_wordpad. Change: `file_default`, `file_archive`, `file_image`, `text_file`, `dll_default`, `file_audio`, `file_calendar`, `file_code`, `file_disk_image`, `file_document`, `file_email`, `file_font`, `file_package`, `file_pdf`, `file_video`. file_archive keeps its manila paints. This is the largest number, 15 icons, so it is built last.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The consistency rules of D06 T02 §16 found faults of the same object outside the list, so this section also repairs the 24 and 16 px drawings of `event_viewer`, whose badge touched the edge of the canvas. `file_pdf` keeps one exception, the colour of its 16 px drawing, because the red band fills most of so small a page. `file_default` is a white page on a light ground: at 32 and 48 px too few of its pixels stand out for the contrast rule, its card says "Needs review", and a greyer page would leave the PICK. That is the one thing in this section that cannot match both rules. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. One outline holds for the fifteen file icons, the one of `event_viewer` that `parts/document.py` draws: 28 by 40 units with a fold of 7. The app icons Colophon and WordPad keep their page of 30 by 38, with the same fold, edge and shadow, because a program needs room for its mark. The only card that may read "Needs review" is `file_default`, for its light contrast at 32 and 48 px.

**Build order:**

1. Change `parts/document.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `file_default`, `file_archive`, `file_image`, `text_file`, `dll_default`, `file_audio`, `file_calendar`, `file_code`, `file_disk_image`, `file_document`, `file_email`, `file_font`, `file_package`, `file_pdf`, `file_video` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished, except the one of `file_default`.

- [x] Record the pre-build commit and a before sheet of the fifteen page icons and `event_viewer` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/document.py`, redraw the page, its fold, edge and shadow. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `file_default`, `file_archive`, `file_image`, `text_file`, `dll_default` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the mains of `file_audio`, `file_calendar`, `file_code`, `file_disk_image`, `file_document`, `file_email`, `file_font`, `file_package`, `file_pdf`, `file_video` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape. **Corrected 2026-12-23:** two glyph details differ, because file_email needs 231 contrasting pixels on the light ground at 48 px and had 219 with the old text strokes and 229 with the old light line: the text lines are wider, and the envelope has no light line along its top. Its place, size and colours are unchanged.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `file_default`, `file_archive`, `file_image`, `text_file`, `dll_default`, `file_audio`, `file_calendar`, `file_code`, `file_disk_image`, `file_document`, `file_email`, `file_font`, `file_package`, `file_pdf`, `file_video` on whole pixels, and repair the 24 and 16 px drawings of `event_viewer`. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §4, except the colour of `file_pdf` at 16 px, whose reason says why it stays. Done when: the only record left is `file_pdf`, colour, 16 px, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of the fifteen page icons and `event_viewer` reads Finished, except the one of `file_default`, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside the fifteen page icons and `event_viewer`. Cheaper substitute: rendering by hand.
- [x] Move the shared art baseline in `tests/gitfixtures.py`, in a commit of its own after the art, to the commit that holds the drawings of all eleven numbers. Done when: `tests/test_seed_identity.py` and `tests/test_approved.py` pass and still fail on a changed byte. Cheaper substitute: dropping the byte comparison.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one page drawing (S4)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py tests/test_approved.py tests/test_seed_identity.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §4 | 56171b22ed95f82337e99d7d3f8f89da37f15995
> **Review:** `docs/reviews/d06-t03-s4.json`

## 5. Window drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S5. PICK: the window with the fine edge and the shadow under it. Reference: services, task_scheduler, settings_apps, task_manager, app_stillframe. Change: `exe_default`, `terminal`, `control_panel`, `app_ssh`. exe_default keeps its three title bar dots. Terminal keeps its title band, and app_ssh takes the window of Terminal, so both show the same terminal. The brief also names app_ssh as a reference for the edge and shadow.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. `exe_default` keeps its three dots, and `app_ssh` takes the window of `terminal`. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets and Playwright with Chromium for `tools/approved.py`. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. At 16 and 24 px `exe_default` shows its title band without the three dots, which would close up. `terminal` and `app_ssh` show the same window, band and prompt, and `app_ssh` keeps its padlock. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Change `parts/window.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `exe_default`, `terminal`, `control_panel`, `app_ssh` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `exe_default`, `terminal`, `control_panel` and `app_ssh` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/window.py`, redraw the frame with the fine edge and shadow. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `exe_default` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the mains of `terminal`, `control_panel`, `app_ssh` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `exe_default`, `terminal`, `control_panel`, `app_ssh` on whole pixels. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §5. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `exe_default`, `terminal`, `control_panel` and `app_ssh` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `exe_default`, `terminal`, `control_panel` and `app_ssh`. Cheaper substitute: rendering by hand.
- [x] Run `python3 tools/approved.py <art commit> ssh`, and list with `git diff <parent> <art commit>` each path that changed in `icons/apps/ssh*.svg`. Done when: the first exits 0, so the exports, the catalogue and the gallery agree with the sources, and the second shows no change outside the object. Cheaper substitute: skipping the app checkpoint.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one window drawing (S5)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §5 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s5.json`

## 6. USB stick drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S6. PICK: the stick with the metal plug, the highlight and the shadow. Reference: device_generic, app_imprint. Change: `drive_removable`. Keep the stick lying on its side.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The stick keeps lying on its side with the plug at the right. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. The plug points right with its two contacts. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Change `parts/drive.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `drive_removable` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `drive_removable` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/drive.py`, redraw kind `removable`. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `drive_removable` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `drive_removable` on whole pixels. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §6. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `drive_removable` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `drive_removable`. Cheaper substitute: rendering by hand.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one usb stick drawing (S6)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §6 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s6.json`

## 7. Recycle bin drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S7. PICK: the glass bin. Reference: recycle_bin_empty, recycle_bin_full (`parts/bin.py`). Change: `file_recovery`. file_recovery has a flat bin of its own. Give it the glass bin and keep the green restore badge.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The badge, its arrow and its place stay. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. The green badge, its arrow and its place are the same paths as before. The art baseline and the two test files that read it belong to §4 alone. **Corrected 2026-12-23:** at 16 px two rules of this repository exclude the old path itself. It leaves an alpha of 12 and 13 in the last row and column, which `tools/consistency.py` refuses, and `tools/check_icons.py` allows no `clip-path` in a small drawing. So the badge and its ring at 16 px are the old circles, with the same centre and radius, cut straight where that row and column begin. The 26 green pixels stay where they were and no channel differs by more than 5 of 255. The arrow is the same path, and at 24 px and in the main drawing all paths are the same.

**Build order:**

1. Bring `file_recovery` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
2. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `file_recovery` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] Redraw the mains of `file_recovery` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `file_recovery` on whole pixels. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §7. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `file_recovery` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `file_recovery`. Cheaper substitute: rendering by hand.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one recycle bin drawing (S7)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §7 | a5f491ad28fe96732556a6295d2028156b2bf9d2
> **Review:** `docs/reviews/d06-t03-s7.json`

## 8. Gear drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S8. PICK: the upright gear with flared teeth. Reference: settings, dll_default (`parts/mark.py`, kind `gear`). Change: `services`, `computer_management`, `windows_tools`. The badge gear in these three has block teeth and is tilted. Use the flared tooth shape in the dark slate paint of the badge. dll_default shows that the shape holds at badge size.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. Only the badge gear changes. The window, the monitor and the folder behind it stay. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. At 16 px `windows_tools` shows the wrench without a gear, as its approval of D06 T02 §15 says, because two tools do not fit there with an open jaw. That is the one drawing of this section that does not show the object. The gear is the only path that changes in the others. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Bring `services`, `computer_management`, `windows_tools` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
2. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `services`, `computer_management` and `windows_tools` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] Redraw the mains of `services`, `computer_management`, `windows_tools` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `services`, `computer_management`, `windows_tools` on whole pixels. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §8. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `services`, `computer_management` and `windows_tools` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `services`, `computer_management` and `windows_tools`. Cheaper substitute: rendering by hand.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one gear drawing (S8)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §8 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s8.json`

## 9. Picture drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S9. PICK: the picture with rolling hills and a sun. Reference: app_photos, gallery, app_stillframe. Change: `file_image`, `app_wordpad`. Both have pointed peaks now; in app_wordpad it is the small picture inside the page. The white glyph on folder_pictures and app_iconeditor is folder glyph language and stays. The brief says app gallery; the family is the system icon `icons/src/gallery.svg`.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The consistency rules of D06 T02 §16 found faults of the same object outside the list, so this section also repairs the 24 px drawing of `app_stillframe`, whose outline covered too little of the one of its main. The page and the frame around the picture stay as they are. §4 changes the page later. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets and Playwright with Chromium for `tools/approved.py`. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. The repair of `app_stillframe` is the outline of its 24 px drawing, which covered 0.728 of the one of its main where 0.75 is the limit. Its picture and the page of `app_wordpad` stay. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Change `parts/mark.py`. Done when: a composition of the part shows the PICK beside its reference icons.
2. Bring `file_image`, `app_wordpad` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
3. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `file_image`, `app_wordpad` and `app_stillframe` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] In `parts/mark.py`, redraw kind `image` with rolling hills. Done when: the composed drawing matches the reference shape for shape, except the detail this section keeps, and every other user of the part is listed and unchanged or in this section. Cheaper substitute: copying the shape into each icon.
- [x] Rebuild `file_image` from `icons/defs/` with `tools/icon_engine.py build`. Done when: each generated main is composed from the part. Cheaper substitute: editing a generated SVG.
- [x] Redraw the mains of `app_wordpad` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `file_image`, `app_wordpad` on whole pixels, and repair the 24 px drawing of `app_stillframe`. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §9. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `file_image`, `app_wordpad` and `app_stillframe` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `file_image`, `app_wordpad` and `app_stillframe`. Cheaper substitute: rendering by hand.
- [x] Run `python3 tools/approved.py <art commit> wordpad stillframe`, and list with `git diff <parent> <art commit>` each path that changed in `icons/apps/wordpad*.svg` and `icons/apps/stillframe*.svg`. Done when: the first exits 0, so the exports, the catalogue and the gallery agree with the sources, and the second shows no change outside the object. Cheaper substitute: skipping the app checkpoint.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one picture drawing (S9)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §9 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s9.json`

## 10. Diagonal resize cursors

> **Started:** 2026-12-23T08:02:49Z

Operator number S10. PICK: the slim shaft of `ew-resize`, `ns-resize` and `move`. Change: `nesw-resize` and `nwse-resize` in `cursors/windows-11/src/` and `cursors/mac/src/`, whose shaft is thicker. Redraw them as the ew-resize arrow turned 45 degrees. Keep the colours, edge and shadow of each theme, and keep the click point. The Adwaita cursors stay as they are.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The Windows 11 arrows have no shadow; the shadow of the Mac arrows falls down. The click points are compared with the parent of the art commit, and `tools/pack.py check` runs on that parent before a cursor is redrawn.

**Build order:**

1. Redraw the two diagonals in both themes. Done when: their shaft width equals that of `ew-resize.svg` in the same theme.
2. Build and verify. Done when: both themes and the pack build and `tools/cursor_quality.py` passes.

- [x] Record the pre-build commit and a before sheet of the four cursors at 24, 32, 48, 64 and 96 px. Done when: the sheet is saved outside the repository with the commit SHA. Cheaper substitute: describing the old drawings.
- [x] Redraw `cursors/windows-11/src/nesw-resize.svg` and `nwse-resize.svg` as the turned `ew-resize.svg` arrow. Done when: shaft and head measure the same as the source arrow, there is no shadow as in the source, and a test names the direction of each decoded cursor in both themes, so that two equal or two swapped diagonals fail. Cheaper substitute: thinning the stroke only.
- [x] Redraw `cursors/mac/src/nesw-resize.svg` and `nwse-resize.svg` the same way. Done when: the same measurements hold in the Mac theme and the shadow falls down, not turned with the arrow. Cheaper substitute: copying the Windows 11 drawing.
- [x] Keep the click points in both `hotspots.json` files. Done when: `git diff <parent> <art commit>` shows no change in either file and the centre of the decoded arrow sits on the point at all five sizes. Cheaper substitute: moving the hotspot to fit.
- [x] Run `python3 tools/cursors.py build --theme windows-11`, the same for `mac`, then `python3 tools/pack.py build` and `python3 tools/check.py`. Done when: all exit 0 and only the four cursors, their aliases and generated evidence changed. Cheaper substitute: building one theme.
- [x] Refresh the cursor records in `docs/quality/` with `tools/cursor_quality.py`. Done when: `windows-11 --check` and `mac --check` exit 0 with observations for the redrawn cursors on both greys and on pure white and black (`--extremes`). Cheaper substitute: deleting the evidence.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one resize cursor shaft (S10)`

**Test checkpoint:** `python3 tools/check.py && python3 tools/pack.py check && python3 tools/cursor_quality.py windows-11 --check && python3 tools/cursor_quality.py mac --check && python3 -m pytest -q tests/test_cursor_render.py tests/test_cursor_names.py tests/test_pack.py` exits 0, the before sheet shows the thick shaft, and the after sheet the slim one beside `ew-resize` on four grounds.

> **Verified:** 2026-12-23 | §10 | e1a8a2d6ac13c886abac78ed148933b2d8ccf327
> **Review:** `docs/reviews/d06-t03-s10.json`

## 11. Shield drawing

> **Started:** 2026-12-23T08:02:49Z

Operator number S11. PICK: the shield with the centre fold. Reference: security. Change: `settings_privacy_security`. It has a light streak instead of the fold. Draw the same body, then its white check on top.

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow and rsvg-convert; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; drawings are made here from the operator brief, with no outside art.

**Corrected 2026-12-23:** the drawings of all eleven numbers were made as one draft first, so that they could be compared side by side. The consistency rules of D06 T02 §16 found faults of the same object outside the list, so this section also repairs the 16 px drawing of `security`, whose badge touched the edge of the canvas, and its 24 px drawing, whose shield was wider than the one of its main. The white check stays. Each record of `icons/exceptions.json` that names this section goes with the fault it stood for. The art baseline moves once, after the last number (S4), to the commit that holds all eleven, because a baseline that moves with each number never sees the whole set. The sheets are kept in the folder that the run file names, and the pre-build commit is the parent of the art commit.

**Corrected 2026-12-23, after the plan review:** the tools also need ImageMagick for the sheets. A run can stop half way and a disk can be full: a build or a sheet that fails is made again and read back before anything is staged, and `tools/pack.py check` and `tools/check.py` then hold the whole set. The change is the difference of two commits, the parent and the art commit of this number, never the working tree. The before sheet shows the parent and the after sheet the art commit. At 16, 20 and 24 px the PICK is its silhouette, its colours and its detail without shadow and highlight, as `docs/icons.md` asks. At 16 and 24 px both icons show one shield without the fold, which would turn to blur. So the 16 and 24 px drawings of `security` change too: they take the same body, and the badge of the small one keeps clear of the edge. The art baseline and the two test files that read it belong to §4 alone.

**Build order:**

1. Bring `settings_privacy_security` to the PICK at every size. Done when: each main, 24 px and 16 px drawing passes `tools/check_icons.py` and scores with no failed mechanical point.
2. Rebuild, review and record. Done when: `tools/check.py` passes and each changed card reads Finished.

- [x] Record the pre-build commit and a before sheet of `settings_privacy_security` and `security` from `tools/icon_engine.py sheet`. Done when: the sheets show the old drawings, open again, and lie outside the repository under the SHA of the parent. Cheaper substitute: describing the old drawings.
- [x] Redraw the mains of `settings_privacy_security` in `icons/src/` or `icons/apps/` to match the PICK. Done when: the shared object matches shape for shape and the glyph, badge, meaning and name are unchanged; a drawing becomes generated only where composing gives the same picture. Cheaper substitute: recolouring the old shape.
- [x] Redraw the `.24.svg` and `.16.svg` drawings of `settings_privacy_security` on whole pixels, and give the 24 and 16 px drawings of `security` the same body. Done when: each shows the PICK at 16, 20 and 24 px on both grounds and passes `tools/check_icons.py`. Cheaper substitute: shrinking the main drawing.
- [x] Use `palette:<role>` paints in system drawings, adding a role to `palette.json` only where the PICK uses a colour the palette lacks. Done when: `python3 tools/palette.py lint` exits 0. Cheaper substitute: a literal colour.
- [x] Drop every record of `icons/exceptions.json` that names D06 T03 §11. Done when: no record names this section or one of its families, `python3 tools/consistency.py` exits 0, and the tables of `docs/quality/consistency.md` equal `python3 tools/consistency.py --table`. Cheaper substitute: a new reason for the old fault.
- [x] Score and sheet each changed family, inspect it at true size on #F3F3F3 and #202020, and record it in `icons/approved/<key>.json`, with every neighbour whose sheet changed. Done when: every card of `settings_privacy_security` and `security` reads Finished, no other card reads Pending or lost its verdict, and no key and mechanical point that passed at the pre-build commit fails now. Cheaper substitute: editing hashes alone.
- [x] Refresh `docs/quality/` with `tools/icon_quality.py` for all four groups. Done when: each `--check --release` exits 0. Cheaper substitute: deleting the evidence.
- [x] Run `tools/icon_engine.py build`, `tools/pack.py build` and `tools/check.py`. Done when: all exit 0 and `git diff --name-only <parent> <art commit> -- icons parts` names no source and no export of a family outside `settings_privacy_security` and `security`. Cheaper substitute: rendering by hand.
- [x] Save an after sheet beside the before sheet and list the changed files in the run file under `docs/phase-runs/`. Done when: the entry names both sheets and anything that could not match, with the reason. Cheaper substitute: a prose claim.
- [x] Commit: `art: one shield drawing (S11)`

**Test checkpoint:** `python3 tools/palette.py lint && python3 tools/check_icons.py && python3 tools/consistency.py && python3 tools/check.py && python3 tools/icon_quality.py apps --check --release && python3 tools/icon_quality.py system-16 --check --release && python3 tools/icon_quality.py system-24 --check --release && python3 tools/icon_quality.py system-main --check --release && python3 -m pytest -q tests/test_icon_quality.py tests/test_consistency.py` exits 0, the before sheet shows the old drawing, and the after sheet shows the PICK beside its reference at 16, 24, 32, 48 and 256 px on both grounds.

> **Verified:** 2026-12-23 | §11 | 463c6327cbe069ac248bced3257c7d953224cbd3
> **Review:** `docs/reviews/d06-t03-s11.json`

## Verification

Run `python3 tools/check.py`, confirm no gallery card reads Pending, and compare every listed family against its pick at 16, 24, 32, 48 and 256 px on both grounds. Then release the pack once by the README procedure and give the operator the report by number.
