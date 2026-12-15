---
schema_version: 1
id: cursor-set
domain: 05-cursors
status: done
title: "TODO-01 -- Cursor Themes"
depends_on: ["icon-engine"]
---

# TODO-01 -- Cursor Themes

> **Goal:** Three cursor themes cover every cursor name in the OS contract: our own Windows 11 style set as the default, our own Mac style set, and GNOME Adwaita kept as the Linux style. Each ships as XCursor files for Impossible OS and as `.cur` and `.ani` files for Windows, and the pack lists all three with Windows 11 style as its default cursor theme in the manifest's `defaults` map.

> **Current state:** Measured 2026-11-25. `cursors/` holds the 59 Adwaita XCursor files (LGPL-3.0 or CC BY-SA 3.0 US, `cursors/COPYING`), 69,120 bytes each, alias names stored as full copies: alias, all-scroll, arrow, bd_double_arrow, bottom_left_corner, bottom_right_corner, bottom_side, cell, col-resize, context-menu, copy, cross, cross_reverse, crosshair, default, diamond_cross, e-resize, ew-resize, fd_double_arrow, fleur, grab, grabbing, hand1, hand2, help, left_ptr, left_side, move, n-resize, ne-resize, nesw-resize, no-drop, not-allowed, ns-resize, nw-resize, nwse-resize, pointer, progress, question_arrow, right_side, row-resize, s-resize, sb_h_double_arrow, sb_v_double_arrow, se-resize, sw-resize, tcross, text, top_left_arrow, top_left_corner, top_right_corner, top_side, vertical-text, w-resize, wait, watch, xterm, zoom-in and zoom-out. No cursor source exists. `xcursorgen` is not installed, so the XCursor writer is our own. The Windows 11 style and Mac style drawings are made in session with the operator (spec "Scope, 2026-11-25") and arrive as `design/cursors-windows-11.json` and `design/cursors-mac.json`; this file wires them and never redraws them.

**Corrected 2026-11-25:** this file planned one cursor set drawn by the run, replacing Adwaita. The operator chose three themes, drawn in session (Windows 11 style as the default, Mac style) plus Adwaita kept as the Linux style; the drawing sections became wiring sections that wait on the session's design sets.

## Inputs

- `docs/specs/2026-11-25-brand-split-design.md`: "Scope, 2026-11-25" (the three themes, the design sets and their layout) and the phase 6 row.
- `docs/icons.md`: light, palette and small-size rules the cursors follow.
- `contract/os.json` `cursors` (D01 T01 §2): the names the OS code references; the 59 seeded names until the contract says otherwise.
- `design/cursors-windows-11.json` and `design/cursors-mac.json`: the session's approved drawings (Needs `designs-cursors-windows-11` and `designs-cursors-mac`, probed by D01 T01 §1).
- D02 T01: the renderer, validation and score, reused for cursors.
- The XCursor file format (libXcursor, `Xcursor.h` header comments) and the Windows ICO/CUR and RIFF ANI formats (Microsoft documentation): the writers' sources.

## Outcome

- `python3 tools/cursors.py build` writes every contract cursor name for each theme as an XCursor file and as a `.cur` or `.ani`, and a second run changes nothing.
- `pack/manifest.json` lists the three themes (`windows-11`, `mac`, `linux`) and its `defaults` map names `cursor_theme: windows-11`; the Windows and Mac themes are `hand-authored`, and the Linux theme keeps its Adwaita credit.

**Adjacency:** all=not-applicable (an asset set with no records, settings or users; its build, check and pack entries are owned by its own sections)

**Adjacency rationale:** Cursor themes are files a consumer pins; choosing among them is the OS's setting, filed in its roadmap. The reverse of the default switch is moving a pin back to a pack whose default is Adwaita.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Cursor rules, themes and name map | -- | [x] |
| 2 | §2 | Cursor sources and rendering per theme | §1 | [x] |
| 3 | §3 | XCursor writer | §2 | [x] |
| 4 | §4 | Windows cur and ani writer | §2, §3 | [x] |
| 5 | §5 | Linux style theme from Adwaita | §3, §4 | [x] |
| 6 | §6 | Windows 11 style theme wired | §2, §3, §4 | [x] |
| 7 | §7 | Mac style theme wired | §2, §3, §4 | [x] |
| 8 | §8 | Windows 11 style as the default cursor theme | §5, §6, §7 | [x] |
| 9 | §9 | Cursor stage ownership expiry | §2 | [x] |
| 10 | §10 | Mac cursor replay from the release tag | §7 | [x] |
| 11 | §11 | Read-only cursor refusal in a fresh checkout | §8 | [x] |

## 1. Cursor rules, themes and name map

> **Started:** 2026-12-14T20:14:46Z

`docs/cursors.md` states how each theme's cursors look and where the hotspot is; `cursors/themes.json` names the three themes; `cursors/names.json` maps every contract name to the one drawing that serves it, so aliases are never drawn twice.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-14:** The shipped pack supersedes the estimates and proposed move. README.md and pack/manifest.json keep Adwaita directly in cursors/ with its notice. Both approved hotspot maps and the alias digest in tools/cursor_quality.py require 25 drawings for the 59 names. Linux keeps its 59 individual files, including the two documented hotspot corrections. Preserve every path, alias, default and asset byte. Verify all 11 pinned names plus the full shipped set. Use cursors/themes.json for pack generation and check missing folders, licences, theme coverage, wrong aliases and missing contract names. Keep this metadata Brand-only in reconciliation and Adwaita inspection. Verify the staged pack, unchanged manifest, alias digest and affected suites.

**Corrected 2026-12-14 after plan review:** Reject unregistered, missing, duplicate or misdirected themes before publication. Require canonical, distinct Xcursor destinations and licences. Prove a collision leaves every original byte intact, reject a diagonal swap against the reviewed digest, and build a fourth registered theme selected through defaults.json. Read its folder, licence, assets and default from the manifest. Check both hotspot scaling modes against approved source coordinates and a one-pixel displacement. Inspect native frames on pure black and white and record visual verdicts and any approved exceptions with their source revision. Keep the Linux layout in §5 and the design consistent with the shipped pack.

**Build order:**

1. Write `docs/cursors.md` and `cursors/themes.json`. Done when: each theme's rules have a pass test and the default is named.
2. Write `cursors/names.json`. Done when: every contract cursor name maps to one drawing.

- [x] Write the shared rules in `docs/cursors.md`: sizes 24, 32, 48, 64 and 96; readable on white and black; hotspot on a whole pixel at every size; named palette roles for new paints with approved literal exceptions; original drawn themes, never traced from Microsoft or Apple files. Done when: each rule names its check. Cheaper substitute: "like Windows 11".
- [x] Add each theme's conventions to `docs/cursors.md`: Windows 11 style (white pointer, dark edge, shadow only where approved), Mac style (black pointer, white edge, rounded white hand and coloured busy disc) and Linux style (Adwaita as shipped). Done when: each convention names its check. Cheaper substitute: one rule set for all three.
- [x] Write `cursors/themes.json`: `windows-11` (hand-authored), `mac` (hand-authored) and `linux` (Adwaita, its licence file named), using each shipped folder and licence. Done when: `tools/check.py` refuses a theme without a folder. Cheaper substitute: theme names hardcoded in the build.
- [x] Map the 59 names to the 25 approved drawings in `cursors/names.json` (for example `default`, `left_ptr`, `arrow` and `top_left_arrow` to `arrow`; `pointer`, `hand1` and `hand2` to `hand`). Done when: every name maps and every drawing is used. Cheaper substitute: one drawing per name.
- [x] Refuse in `tools/check.py` a contract cursor name missing from `cursors/names.json`. Done when: a fixture contract with a new name fails naming it. Cheaper substitute: none.
- [x] Write `tests/test_cursor_names.py`. Done when: `python3 -m pytest tests/test_cursor_names.py -q` passes and fails when one name is removed.
- [x] Commit: `cursors: rules, themes and name map`

**Test checkpoint:** `python3 -m pytest tests/test_cursor_names.py -q` exits 0.

> **Verified:** 2026-12-14 | §1 | 436640ccb9fb6b32da90fe97726b684ffbdff245
> **Review:** `docs/reviews/d05-t01-s1.json`

## 2. Cursor sources and rendering per theme

> **Started:** 2026-12-14T20:51:36Z

A drawn theme's sources live in `cursors/<theme>/src/<drawing>.svg` on a 32 grid with hotspots in `cursors/<theme>/src/hotspots.json`; the D02 T01 renderer draws them at every cursor size into `build/cursors/<theme>/<size>/`.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-14:** The pack already renders the approved original themes through tools/xcursor.py. Share the inputs, frame order, delay and scaling rules between pack and previews. Preserve literal paint in the approved standalone SVGs including white gradient stops, resolve named palette roles, and reject unknown paint or a profile violation. Keep Linux on its decoded Xcursor path. Publish only derived PNGs and per-size metadata under build/cursors for registered drawn themes. Refuse unrelated or linked output and preserve the previous preview on failure. Check real native pixels, click positions, frame order and delays against both shipped themes at all five sizes. Verify the icon CLI, unchanged pack and historical archive support. No artwork edit.

**Corrected after review 2026-12-14:** Require an explicit registered drawn theme with the cursor kind. Reject Linux, omitted and unknown themes, --out and --adopt-preview. Keep default icon behaviour. Put frames.json under each size, keyed by drawing with [x, y] and an ordered list of relative PNG names and delay_ms. Check every PNG as premultiplied pixels against the committed Xcursor, plus each header and the unequal delays and distinct colours of a fixture. Exercise both scaling modes, a fourth theme, malformed metadata, late off-profile and unknown paints with valid hotspots, approved gradient stops, and palette-only changes through warm pack and preview caches against a cold conversion. Refuse unrelated or linked destinations and verify an interrupted rebuild preserves the old tree, sibling themes and link targets. Run the icon CLI, compare a clean pack build with the committed files, verify a pre-catalogue archive and document the invocation and metadata in README.md.

**Build order:**

1. Teach `tools/render.py` the cursor kind, sizes and theme folders. Done when: a fixture cursor renders at 24 to 96.
2. Support hotspots and animation frames. Done when: a two-frame fixture renders both frames with scaled hotspots.

- [x] Render cursors at 24, 32, 48, 64 and 96 into `build/cursors/<theme>/<size>/` with `python3 tools/render.py --kind cursor --theme <theme>`. Done when: a fixture renders at all five. Cheaper substitute: one size scaled by the system.
- [x] Read each drawing's hotspot in 32-grid units from `hotspots.json` and scale it per size. Done when: every size's hotspot is a whole pixel inside the image. Cheaper substitute: the top-left corner for all.
- [x] Support animation frames as `<drawing>/<frame>.svg` with `frames.json` (delay per frame). Done when: a two-frame fixture renders both. Cheaper substitute: a static busy cursor.
- [x] Validate cursor sources with the `cursor` category: profile, palette names, hotspot present. Done when: a fixture without a hotspot fails naming it. Cheaper substitute: validating only icons.
- [x] Write `tests/test_cursor_render.py`. Done when: `python3 -m pytest tests/test_cursor_render.py -q` passes and fails when hotspot scaling is removed.
- [x] Commit: `cursors: sources and rendering per theme`

**Test checkpoint:** `python3 -m pytest tests/test_cursor_render.py -q` exits 0.

> **Verified:** 2026-12-15 | §2 | 7f40101d5607db8afc4eccdab4ab8380952d3c30
> **Review:** `docs/reviews/d05-t01-s2.json`

## 3. XCursor writer

> **Started:** 2026-12-15T17:44:02Z

`tools/xcursor.py` writes an XCursor file holding every size (and every frame) of a drawing, per the libXcursor format, and writes each alias name as its own file.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-15:** The encoder and alias publication already ship in `xcursor.encode` and `pack.outputs`. Keep that path, the 512 KiB OS selection check and the published bytes. Add ordered image readback for the pack format, including premultiplied pixel bytes, dimensions, nominal size, hotspot and delay. Reject malformed tables, chunk bounds and invalid hotspots. Linux keeps the 59 loose files. Exercise publication in a disposable pack fixture under the existing render lock.

**Corrected after review 2026-12-15:** Use `python3 tools/pack.py build` here. Section 4 owns the combined `tools/cursors.py build [--theme NAME]` command. Compare two cold builds of both real drawn themes to the approved files at e4991239 and check an unchanged warm build preserves identities and modification times. Require exactly the 59 keys in `cursors/names.json` as independent regular files in each destination, matched to their mapped drawings. Preserve loose Linux bytes, paths and COPYING. Compare every decoded Adwaita frame to `tools/adwaita_quality.py`, including the corrected copy and no-drop hotspots and all 300 images of each animation. Test table mismatch, truncation and invalid hotspots with input-specific diagnostics, plus the OS prefix boundary independently of full decoding.

**Build order:**

1. Verify the encoder against independent expectations. Done when: a file it writes is read back by a decoder in the same module to the same images, sizes, hotspots and delays.
2. Read the seeded Adwaita files with the decoder. Done when: all 59 decode, proving the decoder against real files.

- [x] Encode the header, table of contents and image chunks (type `0xfffd0002`, nominal size, hotspot, delay, ARGB premultiplied) in `tools/xcursor.py`. Done when: every frame at all five sizes matches independently expected pixels, order, hotspots and delays. Cheaper substitute: shelling out to `xcursorgen`, which is not installed.
- [x] Decode the same format. Done when: every seeded Adwaita file decodes with its sizes listed and malformed input raises a useful error. Cheaper substitute: decoding only our own files.
- [x] Write one file per contract name from `cursors/names.json` into `cursors/<theme>/xcursor/`, as full copies. Done when: a fresh build writes every alias with matching bytes and distinct file identities. Cheaper substitute: symlinks, which Windows clones mishandle.
- [x] Write deterministically. Done when: two fresh builds are byte-identical, including animated output. Cheaper substitute: none.
- [x] Write `tests/test_xcursor.py`. Done when: `python3 -m pytest tests/test_xcursor.py -q` passes and fails when premultiplication is removed.
- [x] Commit: `cursors: XCursor writer`

**Test checkpoint:** `python3 -m pytest tests/test_xcursor.py tests/test_os_pack.py::test_recovery -q` exits 0.

> **Verified:** 2026-12-15 | §3 | e53e8c819b549c7271b32d58e41ffd63e9eb2697
> **Review:** `docs/reviews/d05-t01-s3.json`

## 4. Windows cur and ani writer

> **Started:** 2026-12-15T18:01:07Z

`tools/wincursor.py` writes `.cur` files (ICO layout with hotspots, PNG frames for 48 and up) and `.ani` files (RIFF `ACON` with `anih`, `rate` and `seq`) into `cursors/<theme>/windows/` for Windows programs.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-15:** Section 3 supplies the Xcursor decoder and this section owns the combined build. Keep the pack manifest and OS paths unchanged. Sections 5 to 7 own committing the generated theme assets. Test real sources in disposable roots. Preserve all five sizes, scaled click points, straight-alpha pixels and frame order. Encode positive rates in 60 Hz ticks by rounding cumulative elapsed time with a one-tick minimum per frame. Use bottom-up BGRA DIBs with a padded transparent AND mask below 48 px and RGBA PNGs at 48 px and above. Test malformed directory, bitmap and RIFF structures.

Use the shared render lock and registered sources, verify destinations and contents before publication, and publish changed files atomically with readback. Preserve unknown files and refuse links. Verify selected and all-theme builds including a warm retry, a failed write and a previous complete file. Map the 17 Windows roles including Pin and Person in scheme order, documenting fallbacks where there is no dedicated drawing. Do not install the scheme. Exercise the native loader through Windows PowerShell from WSL or directly on Windows. Microsoft Learn, [About Cursors](https://learn.microsoft.com/windows/win32/menurc/about-cursors), describes the loader and multi-image selection.

**Corrected after review 2026-12-15:** Export the 59 mapped names as well as the 17 ordered role files. Resolve INF registration, copy list, distinct theme destinations and fallback artwork in tests. Independently check alpha, clicks, row order, mask padding and PNG pixels across all sizes, every Linux animation step and 43 ticks for the 24-frame Mac busy loop. Include unequal delays. Record a non-skipped native load with hotspot and noninitial frame evidence before acceptance.

Reject path-like and unknown themes before writing. Keep sibling themes unchanged on selection. Protect existing files with a theme inventory of hashes, using the existing pack manifest for prior Xcursors. Record pending replacements before writing and publish the completed inventory last. Preserve unrelated data. After a partial write, rerun the same command to finish the whole scheme before use. Test same-name collisions and interruption after a successful replacement, then verify the full set, untouched unrelated files and stable warm identities and times.

**Build order:**

1. Write the `.cur` encoder and decoder. Done when: a round trip keeps every size and hotspot.
2. Write the `.ani` encoder and decoder. Done when: a round trip keeps frames and rates.

- [x] Encode `.cur` with type 2, per-image hotspots, BMP frames below 48 and PNG frames at 48 and up, in `tools/wincursor.py`. Done when: the round trip matches. Cheaper substitute: one 32 frame.
- [x] Encode `.ani` as RIFF `ACON` with `anih`, `rate`, `seq` and a `fram` list of `.cur` frames. Done when: the round trip matches. Cheaper substitute: the first frame as a static `.cur`.
- [x] Implement `tools/cursors.py build [--theme NAME]` for the registered themes. Done when: the command builds the selected theme or all themes through the shared encoders. Cheaper substitute: a Windows-only command.
- [x] Name Windows files by role (`arrow.cur`, `hand.cur`, `busy.ani`, `working.ani`, `text.cur`) and write `install.inf` per theme mapping them to the Windows cursor roles. Done when: every Windows role has a file. Cheaper substitute: X11 names on Windows.
- [x] Load one `.cur` and one `.ani` with `LoadCursorFromFileW` on Windows from a test. Done when: both return a handle (the test is skipped without `windows-host`). Cheaper substitute: decoding only with our own reader.
- [x] Write `tests/test_wincursor.py`. Done when: `python3 -m pytest tests/test_wincursor.py -q` passes and fails when hotspots are dropped.
- [x] Commit: `cursors: Windows cur and ani writer`

**Test checkpoint:** `python3 -m pytest tests/test_wincursor.py -q` exits 0.

> **Verified:** 2026-12-15 | §4 | 9da88d3432a86763d774f19bbcb993db86bf5cc8
> **Review:** `docs/reviews/d05-t01-s4.json`

## 5. Linux style theme from Adwaita

> **Started:** 2026-12-15T18:27:32Z

Keep the shipped Adwaita Xcursors and COPYING directly in `cursors/`. Decode the files, including the two approved click corrections, to produce the Windows exports.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-15:** Section 4 supplies the combined build and the Windows codecs. Under its render lock and pending inventory protocol, run `python3 tools/cursors.py build --theme linux` and commit the complete Windows export with the exact upstream COPYING and GNOME attribution. Ensure installation copies the notice too. Keep the 59 loose originals, their notice, the drawn themes and the OS manifest unchanged. Verify all aliases and 17 Windows roles, both corrected hotspots and animated frame order against the Linux sources, clean recovery, and unchanged warm output. Refuse missing or altered notices and stale managed output in the pack checker while retaining support for archives before the export shipped.

Compare the shipped directory and completed inventory with a clean conversion. Reject a missing directory or alias, stale bytes even with matching hashes and pending inventories. Test a real earlier archive and a damaged later archive using Git ancestry. Verify both installed notices and their contents separately from the 17 ordered registry paths. Refuse substituted attribution inputs before changing the export. Interrupt between installer and notice publication, require pack rejection, retry to byte parity and check a zero-write Linux rebuild preserves identities and timestamps.

**Native readback 2026-12-15:** Keep the required large PNG entries and also include identical large DIBs. Require exact Windows click positions on arrow, copy and no-drop at all five sizes. Verify both representations agree and refuse a damaged fallback.

**Build order:**

1. Verify the 59 files and `COPYING` in place. Done when: the bytes match the approved pack and credit.
2. Produce Windows files from the decoded images. Done when: `cursors/linux/windows/` holds every role.

- [x] Verify the 59 loose files, notice and credit with `python3 tools/adwaita_quality.py --check`. Done when: every file matches the approved pack and attribution. Cheaper substitute: re-encoding the files.
- [x] Write the Linux theme's `.cur` and `.ani` files from the decoded Adwaita images with `python3 tools/cursors.py build --theme linux`. Done when: every Windows role has a file. Cheaper substitute: leaving Windows programs on their default cursors.
- [x] Keep `cursors/COPYING` with every copy of the theme in the pack. Done when: `python3 tools/pack.py check` fails if it is missing. Cheaper substitute: the root credits only.
- [x] Commit: `cursors: Adwaita becomes the Linux style theme`

**Test checkpoint:** `python3 -m pytest tests/test_xcursor.py -q` and `python3 -m pytest tests/test_wincursor.py -q` pass, `python3 tools/adwaita_quality.py --check` verifies the shipped Linux theme and `python3 tools/pack.py check` verifies the pack.

> **Verified:** 2026-12-15 | §5 | 83c02b21027ea15aef2f52f84a10e3c4c4026212
> **Review:** `docs/reviews/d05-t01-s5.json`

## 6. Windows 11 style theme wired

> **Started:** 2026-12-15T19:30:15Z

The session's Windows 11 style drawings (`design/cursors-windows-11.json`) are validated, rendered and written as both file formats; the run never redraws them.

**Phase:** 6
**Needs:** designs-cursors-windows-11
**Surface:** no

**Corrected 2026-12-15:** Use the approved drawing inventory, the cursor SVG and frame validators, and the cursor rubric in docs/cursors.md. Check 25 drawings against 59 aliases, inspect the 710 native views and record a verdict for every drawing, including loop stability. Preserve the approved sources, Xcursors, manifest, sibling themes and OS default. Compare the committed Windows directory and completed inventory with a fresh conversion, test the 17 ordered roles, click positions, alpha, animation order and timing, and extend the disposable Windows installation check to this scheme. Run the checkpoint twice, proving no second writes or tracked changes.

**After plan review:** Require the exact approval list for every SVG, numbered frame, delay file, hotspot map and alias map. Test omissions by path. Compare the shipped bytes and completed inventory against an independent clean build and make pack check and archive verification reject missing, pending or stale exports even with matching hashes. Exempt only historical releases by ancestry. Test the theme and all 59 hand-authored statuses independently, including wrong status cases.

Inspect white and black at native scale as well as the recorded grey views. Verify exactly one passing or owner-approved verdict per drawing including the two loop seams. Return unresolved failures to the design session without publishing. Require a non-skipped native loader test against this theme's own hotspots, copied files and animated frames, plus successful hosted installation at the reviewed SHA.

**Build order:**

1. Validate and score every source in `design/cursors-windows-11.json`. Done when: each passes or its failing points are recorded for the operator.
2. Build the theme. Done when: `cursors/windows-11/xcursor/` and `cursors/windows-11/windows/` hold every name and role.

- [x] Check that `design/cursors-windows-11.json` covers every drawing in `cursors/names.json`. Done when: a missing drawing is reported naming it and the section waits on the session for it. Cheaper substitute: falling back to Adwaita for missing drawings.
- [x] Validate and score each drawing; record a failing rubric point in `docs/cursors.md` for the operator instead of redrawing. Done when: every drawing is validated and none was changed by the run. Cheaper substitute: redrawing to pass.
- [x] Run `python3 tools/cursors.py build --theme windows-11`. Done when: every contract name has an XCursor file and every Windows role a `.cur` or `.ani`. Cheaper substitute: XCursor only.
- [x] Verify the theme and its aliases are `hand-authored` in the generated `pack/manifest.json`. Done when: `python3 tools/pack.py check` passes. Cheaper substitute: none.
- [x] Commit: `cursors: Windows 11 style theme wired`

**Test checkpoint:** `python3 tools/cursors.py build --theme windows-11 && python3 tools/pack.py build && python3 tools/check.py` exits 0, and a second build changes nothing.

> **Verified:** 2026-12-15 | §6 | 8f8845eb8e92f0217863a1309ac07c720e6b8fc7
> **Review:** `docs/reviews/d05-t01-s6.json`

## 7. Mac style theme wired

> **Started:** 2026-12-15T20:54:28Z

The session's Mac style drawings (`design/cursors-mac.json`) are validated, rendered and written as both file formats; the run never redraws them.

**Phase:** 6
**Needs:** designs-cursors-mac
**Surface:** no

**Corrected 2026-12-15:** Require the exact 75 approved paths including frames, delays, hotspots and aliases. Check every SVG and frame against the cursor rubric and inspect all 710 native views on both the recorded greys and pure white and black. Record a passing or owner-approved verdict per drawing including both loop seams. Report unresolved failures to the design session before publishing. Keep sources, Xcursors, sibling themes, OS default and manifest unchanged.

Compare all Windows files and the completed inventory to a clean conversion. Test missing approvals by path, wrong theme or alias status across all 59 names, missing, pending and stale exports even with matching hashes. Require pack and archive checks with historical exemptions by ancestry. Verify the 17 ordered roles, alpha, click positions, frame order and timing with a non-skipped Windows loader test using Mac assets and hosted installation at the reviewed commit. Repeat the checkpoint and check for writes and tracked changes.

**After plan review:** Reject missing frame 23 to 00 observations for either loop in tests. Run the native loader on committed files. Trigger hosted installation for Mac exports and the section review, read back all 17 registry slots and copied bytes, then test removal with other schemes intact. Document distribution, selection, switching away and removal in docs/cursors.md.

**Build order:**

1. Validate and score every source in `design/cursors-mac.json`. Done when: all 25 pass or have an explicit owner exception verified against unchanged inputs at the proposed pin.
2. Build the theme. Done when: `cursors/mac/xcursor/` and `cursors/mac/windows/` hold every name and role.

- [x] Check that `design/cursors-mac.json` covers every drawing in `cursors/names.json`. Done when: a missing drawing is reported naming it. Cheaper substitute: falling back to Adwaita.
- [x] Validate and score each drawing in `docs/quality/mac.md` using the rubric in `docs/cursors.md` and preserve the approved sources. Done when: release verification remeasures the archived Mac cursors and accepts all 25 verdicts with unchanged art. Cheaper substitute: redrawing to pass.
- [x] Run `python3 tools/cursors.py build --theme mac`. Done when: every contract name and Windows role has a file. Cheaper substitute: XCursor only.
- [x] Verify the theme and its aliases are `hand-authored` in the generated `pack/manifest.json`. Done when: `python3 tools/pack.py check` passes. Cheaper substitute: none.
- [x] Commit: `cursors: Mac style theme wired`

**Test checkpoint:** Before rebuilding, run `python3 tools/pack.py check` on the untouched commit, compare all tracked exports and inventory with a separate clean conversion and verify the Git archive with `python3 tools/release.py --verify-asset cursor arrow HEAD`. Then `python3 tools/cursors.py build --theme mac && python3 tools/pack.py build && python3 tools/check.py` exits 0, and a second build changes nothing.

> **Verified:** 2026-12-15 | §7 | 0fdb099bc6fb66e42be25a7a6a8609d57e4b6971
> **Review:** `docs/reviews/d05-t01-s7.json`

## 8. Windows 11 style as the default cursor theme

> **Started:** 2026-12-15T21:32:26Z

The pack lists the three themes and its `defaults` map (D01 T01 §5) names `cursor_theme: windows-11`; the check holds every theme to the contract's cursor names. Changing the default is a commit here like any other, and Impossible OS adopts it when it moves its pin (the OS roadmap's section for adopting pack defaults, a cross-repo input).

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-15:** The generated manifest already selects windows-11 from defaults.json. Verify registry metadata, current default, alternate registered defaults, refusal of unknown settings and stale manifest defaults without changing assets. The 11 pinned names omit wait. Require the checker to identify missing aliases from the full approved map as well as every pinned name for every theme, including non-default themes. Test a missing wait through the checker, recovery after restoring the fixture and no writes on refusal. Document all three themes, the cursor guide, the manifest build order and adoption at the OS pin.

**After plan review:** Read expected themes from the registry. In separate checker cases omit only the non-default Mac wait asset, only its Xcursor file, and the whole theme including its assets. Require the theme and missing name or missing theme diagnostic, unchanged inputs on refusal and successful recovery. Rebuild after switching to Mac in a disposable pack, verify the archive, restore the original default and require identical manifest and cursor bytes.

**Build order:**

1. Verify themes in the generated manifest. Done when: `pack/manifest.json` has one entry per theme and `defaults.cursor_theme` is `windows-11`.
2. Update the docs. Done when: `docs/icons.md` "What about cursors?" points at `docs/cursors.md`.

- [x] Verify the generated `themes` list (name, folder, licence, status) and `defaults.cursor_theme: windows-11` in `pack/manifest.json` from `tools/pack.py`. Done when: `python3 tools/pack.py check` fails when `defaults.cursor_theme` names no theme. Cheaper substitute: shipping only the default.
- [x] Refuse in `tools/check.py` any theme that lacks a contract cursor name. Done when: a fixture theme missing `wait` fails naming theme and name. Cheaper substitute: checking the default only.
- [x] Rewrite "What about cursors?" in `docs/icons.md` to describe the three themes and point at `docs/cursors.md`. Done when: it names all three, defaults.json, the build and check commands in order and OS pin adoption and reversal. Cheaper substitute: none.
- [x] Commit: `cursors: Windows 11 style is the default cursor theme`

**Test checkpoint:** `python3 -m pytest -q tests/test_pack.py::test_metadata tests/test_os_pack.py::test_defaults tests/test_check.py::test_cursor_coverage` passes. `python3 tools/check.py` exits 0 and `python3 -c "import json;print(json.load(open('pack/manifest.json'))['defaults']['cursor_theme'])"` prints `windows-11`.

> **Verified:** 2026-12-15 | §8 | 4879a0f0a51ff078f5ce3f88c6dd89bc5aa277cb
> **Review:** `docs/reviews/d05-t01-s8.json`

## 9. Cursor stage ownership expiry

> **Started:** 2026-12-14T23:26:11Z

> **Spawned-by:** D05 T01 §2 (completion review)

A completed render leaves the staging name on the parent. A later render can remove an unrelated empty directory that reuses that exact name.

**Phase:** 6
**Needs:** none
**Surface:** no

**Corrected 2026-12-15 (watcher decision):** Under `render_lock`, clear legacy staging and capture attributes without using them for deletion. A name, parent intent or sticky mode cannot distinguish a replacement after mkdir. Create no new parent intent. Only a valid inode marker on the directory itself authorises stage or capture cleanup. Keep recovery of marked stages, captures and verified exchanges. After a stop between mkdir and marking, the next render must succeed and leave the empty unmarked directory in place for manual inspection, including any necessary ancestors. Reversing this decision would require atomic ownership evidence at creation or risk deleting unrelated directories.

**Build order:**

1. Reproduce reuse of the exact retired name in `tests/test_cursor_render.py`. Done when: a warm retry loses the replacement before the repair.
2. Limit ownership in `tools/render.py` to the unfinished operation. Done when: a retry preserves the replacement and still recovers its own marked stage.

- [x] Record the actual stage name during a successful render and recreate it as an empty sibling in a disposable preview. Done when: the test detects its removal on the next render. Cheaper substitute: testing only a different name.
- [x] Require a valid stage marker in `tools/render.py`. Done when: replacements survive warm and changed renders and a forced exit immediately after mkdir leaves the empty unmarked stage for inspection while the next render succeeds. Cheaper substitute: trusting a matching mode or parent record.
- [x] Exercise failed publication and recovery with an unrelated sibling. Done when: retries preserve unrelated entries and the last valid preview, and leave no stale intent authorising deletion. Cheaper substitute: testing only a successful first render.
- [x] Exercise legacy attributes in `tests/test_cursor_render.py` with missing and reused names. Done when: warm retries clear the attributes without deleting replacements. Cheaper substitute: only using current renderer output.
- [x] Test failed mkdir, interrupted mkdir with a replacement and interruption at the inventory write. Done when: a failed creation leaves no intent, a replacement survives and the inode marker alone owns the stage before inventory. Cheaper substitute: checking after success.
- [x] Apply the same marker rule to `capture_cursor_file` and `resume_captures`. Done when: marked captures recover, an unmarked capture survives a successful retry and neither retired nor legacy names permit deletion. Cheaper substitute: testing only outer stages.
- [x] Commit: `cursors: expire completed staging intents`

**Test checkpoint:** `python3 -m pytest tests/test_cursor_render.py -q` passes including same-mode name reuse and successful retries preserving unmarked stages and captures.

> **Verified:** 2026-12-15 | §9 | a3da9d36dbf19c45e403765dec3c52005dae1222
> **Review:** `docs/reviews/d05-t01-s9.json`

## 10. Mac cursor replay from the release tag

> **Started:** 2026-12-15T21:24:26Z

**Corrected 2026-12-15:** Compare the remote and local tag brand-2026.12.15.3 with 7c25d56. Extract two clean copies into scratch, remove write access in both copies, suppress Python bytecode writes, compare source hashes and run the exact Bash block in each. Require ten PNGs, the expected filenames, both pairs of background colours at native size, matching byte hashes and zero differences. Keep the tag, commands and results in the section review. A failed replay holds verification and leaves the release untouched.

> **Spawned-by:** D05 T01 §7 (completion review)

Both findings concern the same replay. Commit 51f2c75 separates the two output folders. Verify that the published instructions reproduce all ten sheets from the tagged release without write access to the original assets.

**After plan review:** Name brand-2026.12.15.3 in the maintained replay and compare its Bash block with the tag. Reopen every saved PNG and compare all 1,420 tiles with tagged Xcursor frames composited at native size in the expected slots. Reject a missing, repeated or misplaced frame even if both runs agree.

**Phase:** 6
**Needs:** none
**Surface:** no

**Build order:**

1. Check the tagged replay. Done when: both runs return 710 views each and retain all ten sheets.
2. Compare the sheets. Done when: each file matches a second clean replay byte for byte.

- [x] Run the Bash example from `docs/quality/mac.md` using the released tree in scratch. Done when: both modes verify 710 views and the source tree stays unchanged. Cheaper substitute: running only the grey comparison.
- [x] Inspect `greys` and `extremes`. Done when: each has one sheet per size at 24, 32, 48, 64 and 96 px and the backgrounds differ. Cheaper substitute: counting files alone.
- [x] Record the tag and comparison in `docs/reviews/05-cursors/D05-T01-s10.md`. Done when: a second fresh replay matches all ten files byte for byte. Cheaper substitute: reusing the first directory.
- [x] Commit: `docs: verify Mac cursor replay from the release tag`

**Test checkpoint:** Run the example twice from the tagged release in separate scratch directories. With the distinct resolved output paths from `$sheets` in `first` and `second`, `test "$(find "$first" -type f -name 'mac-*.png' | wc -l)" -eq 10 && diff -qr "$first" "$second"` exits 0.

> **Verified:** 2026-12-15 | §10 | 8ef4c255b6ea9358e30891d9682975c63551eef9
> **Review:** `docs/reviews/d05-t01-s10.json`

## 11. Read-only cursor refusal in a fresh checkout

> **Started:** 2026-12-15T21:59:42Z

**Corrected 2026-12-16:** Serialize readers, recovery and pulls with a filesystem flock on the existing tools directory. The checkout root flock belongs to rendering and contract/ moves during publication. A detached archive without tools uses its root. Keep this directory layout stable while running. Resolve checkout aliases before waiting and use that same path throughout. An abstract socket failed in the review sandbox and split the lock across network namespaces. Honor an existing build/contract.lock under the same timeout without creating or deleting it. Reversal requires draining readers and pulls and coordinating a common lock across all versions. No pin migration is needed.

> **Spawned-by:** D05 T01 §8 (completion review)

A first check of a settled contract creates build/contract.lock even when a cursor is missing. Preserve exclusive access across readers and pulls while leaving a fresh checkout untouched. Interrupted pull recovery still repairs the contract under lock.

**Phase:** 6
**Needs:** none
**Surface:** no

**After plan review, 2026-12-16:** Check a cold `python3 tools/check.py` invocation with ordinary bytecode settings, a real staged omission with restored working copy and an idle read-only legacy file. Verify complete checkout snapshots, bounded contention on each protocol and a competing current reader during the single-pin test. Use read-only access to an existing regular lock file. Document the two timeout messages and the transition boundary. Finish old callers before changing versions or rolling back, since older code can create its first file without taking the new lock. Prove exclusion after that transition on a lockless root.

**Build order:**

1. Reproduce the new lock entry. Done when: the cursor refusal fixture detects a change under build.
2. Correct the shared contract lock. Done when: readers and pulls exclude each other and a first refusal creates no entries.

- [x] Compare the entire fixture in `tests/test_check.py`. Done when: refusal identifies the missing cursor or theme and leaves all files and directories unchanged. Cheaper substitute: ignoring build.
- [x] Use a stable existing lock target in `tools/contract.py`. Done when: a settled fresh checkout needs no new lock files and existing locks are respected. Cheaper substitute: unlocking during verification.
- [x] Verify contention, timeout, retry and recovery in `tests/test_contract.py`. Done when: a concurrent pull cannot replace the pin under a reader and succeeds after release. Cheaper substitute: sequential checks only.
- [x] Commit: `contract: keep cursor refusals read-only`

**Test checkpoint:** `python3 -m pytest -q tests/test_contract.py tests/test_check.py::test_cursor_coverage tests/test_check.py::test_single_pin && python3 tools/check.py` exits 0.

> **Verified:** 2026-12-16 | §11 | 0eda771e7df046d9d81659483150974231478858
> **Review:** `docs/reviews/d05-t01-s11.json`

## Verification

- `python3 tools/cursors.py build` changes nothing on the committed tree, each drawn theme has all 59 Xcursors, the 59 loose Linux files stay in `cursors/`, each Windows export includes all mapped names and 17 roles, and `python3 -m pytest -q` passes.
- `python3 scripts/todo-graph.py validate` and `python3 scripts/todo-graph.py plan --check` pass.
