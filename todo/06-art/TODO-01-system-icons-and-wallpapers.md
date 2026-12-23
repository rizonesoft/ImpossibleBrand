---
schema_version: 1
id: system-icons-and-wallpapers
domain: 06-art
status: done
title: "TODO-01 -- System Icons and Wallpapers"
depends_on: ["icon-engine", "contract-and-pack"]
---

# TODO-01 -- System Icons and Wallpapers

> **Goal:** The OS shell's colour system icons, designed ahead in session, and the five wallpaper pairs (the silk pair and four new ones), designed in session, are wired into the pack: validated, rendered, listed in the manifest, and the wallpaper default named in its `defaults` map.

> **Current state:** Measured 2026-11-25. `icons/src/` holds the 26 seeded system icons; the OS code asks for 10 colour icons today (`include/icon_store.h`), all present. The wallpaper selection was updated on 2026-12-12. The five JPEG pairs are listed in `design/wallpapers.json`, with Silk Dark as the default.

## Inputs

- `docs/specs/2026-11-25-brand-split-design.md`: "Scope, 2026-11-25" (design sets, layout, `defaults`) and the phase 7 row.
- `design/system-icons.json` and `design/wallpapers.json`: the session's approved sets (Needs `designs-system-icons` and `designs-wallpapers`, probed by D01 T01 §1).
- D01 T01 §5 and §6: the manifest (its `defaults` map) and the check.
- D02 T01: the renderer, validation, score and the wallpaper generator (§3).
- Impossible OS: its roadmap section for adopting pack defaults and its wallpaper picker, cross-repo inputs; nothing here edits the OS.

## Outcome

- Every icon in `design/system-icons.json` has a row in The set of `docs/icons.md`, its renders in `icons/color/`, and a manifest entry matching its recorded ownership.
- The manifest lists five wallpaper pairs by name, and `defaults.wallpaper` names the default pair.

**Adjacency:** all=not-applicable (an asset set with no records, settings or users; the manifest, check and renders are owned by D01 T01 and D02 T01)

**Adjacency rationale:** These are files a consumer pins; which wallpaper and icons a person sees is the OS's setting, filed in its roadmap. The reverse of a default change is moving a pin back.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Designed-ahead system icons wired | -- | [x] |
| 2 | §2 | Selected wallpaper pairs wired | -- | [x] |
| 3 | §3 | Wallpaper default in the manifest | §2 | [x] |
| 4 | §4 | Fonts folder icon | -- | [x] |

## 1. Designed-ahead system icons wired

> **Started:** 2026-12-15T22:34:16Z

**Implementation 2026-12-16:** Check the guide against the complete system family inventory in both directions using the existing catalogue parser. Exercise omitted, duplicate, unused and empty rows in a disposable guide. Compare approval, requester lists and every SVG to the pinned baseline, recompute the scores, inspect the size sheets and check every failed point against its guide row. Rebuild through the existing renderer and pack generator. Preserve unchanged output bytes.

**Corrected 2026-12-16:** Run the bidirectional catalogue check in tools/check.py, including legitimate score continuations. Test omitted, duplicate, extra and empty cells. Recompute every measurement and comparison sheet in memory. Refuse incomplete evidence and failed reruns even when earlier reports exist. Save all seven visual decisions with reasons, three source hashes, sheet pixel hash and closest peers for each approved family. Verify both ownership modes through the generated gallery and compare exact failed points to guide rows. Reversal removes the system reviews and rebuilds the gallery without changing the drawings.

The session's system icons (`design/system-icons.json`) for the shell surfaces the OS roadmap plans (Settings, file types, devices, tray) are validated, scored, rendered and listed; the run never redraws them.

**Phase:** 7
**Needs:** designs-system-icons
**Surface:** no

**Build order:**

1. Check the set against The set of `docs/icons.md`. Done when: every icon has a row naming what it is used for.
2. Validate, render and list each. Done when: every approved icon is in the manifest with its original requester list and correct ownership.

- [x] Check that every file in `design/system-icons.json` has a row in The set of `docs/icons.md` and every new row a file. Done when: a fixture with a missing row fails naming it. Cheaper substitute: rows added later.
- [x] Validate and score each icon against the contract profile and `docs/icons.md`; record a failing rubric point on its row instead of redrawing. Done when: every icon is validated and none was changed by the run. Cheaper substitute: redrawing to pass.
- [x] Render each at the nine sizes into `icons/color/` and update `icons/color/SOURCES.sha256` with `tools/render.py`. Done when: `tools/check.py` reports no stale render. Cheaper substitute: rendering only 48.
- [x] Verify the approved families in `icons/status.json` and rebuild the manifest. Done when: `python3 tools/pack.py check` passes, the 19 migrated families with definitions remain generated, the other 69 remain hand-authored and all approved families retain their recorded requester lists. Check later additions separately. Cheaper substitute: assigning one status and requester to the entire set.
- [x] Commit: `icons: wire the designed-ahead system icons`

**Test checkpoint:** `python3 tools/check.py && python3 -m pytest -q tests/test_seed_identity.py tests/test_pack.py tests/test_approved.py` exits 0. Compare every source listed in `design/system-icons.json` to its bytes at `a3d4b88832128ceeed49244a602f9a8b6a078079`. All approved drawings remain unchanged and resolve from the manifest.

> **Verified:** 2026-12-16 | §1 | 56874ad85dd0cabd0f2b48126deb3f18ba2506c8
> **Review:** `docs/reviews/d06-t01-s1.json`

## 2. Selected wallpaper pairs wired

> **Started:** 2026-12-16T00:08:49Z

**Corrected 2026-12-16:** All five pairs are already published at their source paths. Packaging uses Git archive directly. Preserve the master bytes and validate the named light and dark files, their pair order and recorded ownership against design/wallpapers.json and the ten approved JPEGs at 18dadaa23e65152ad03c0df06aace869b6fe8152. Exercise missing paths, swapped files and inconsistent approval lists in disposable inputs. Verify the current archive, the existing desktop inspection and the pack check. Keep wallpaper default selection in §3.

**Plan review 2026-12-16:** Pin the ordered pairs, new_pairs, files and status from 642c2137ae0017c2c720efa62729865f2b309e94 and the ten original digests independently of mutable inputs in pack_inputs.py. Require build and check to reject swapped masters, dropped approvals and synchronized status changes even with a matching rebuilt manifest, naming the path or field. After committing, extract the candidate Git archive, resolve its own manifest against the approved order and ownership and compare all ten members byte for byte with the pinned originals. Exercise missing and swapped archive members separately. Changing the selection later costs updating the pins and replaying the desktop and archive checks.

The approved raster masters and their filenames are listed in `design/wallpapers.json`.

**Phase:** 7
**Needs:** designs-wallpapers
**Surface:** no

**Build order:**

1. Validate the catalogue. Done when: every pair resolves to its two master files.
2. Package the catalogue. Done when: every packaged file matches its master.

- [x] Validate both files of each approved pair. Done when: a missing file fails naming its path. Cheaper substitute: one file per pair.
- [x] Verify each pair in the archived manifest at its existing Git paths. Done when: their hashes match the masters. Cheaper substitute: re-encode the files.
- [x] Commit: `wallpapers: wire the selected pairs`

**Test checkpoint:** After committing, run `python3 tools/pack.py check` and `python3 -m pytest -q tests/test_os_pack.py -k wallpaper`. Both exit 0, including the rebuilt-manifest regressions and the candidate archive comparisons with the approved masters.

> **Verified:** 2026-12-16 | §2 | e34ce29ec43908ec9c549c5f465e380dbdb69cb3
> **Review:** `docs/reviews/d06-t01-s2.json`

## 3. Wallpaper default in the manifest

> **Started:** 2026-12-16T00:30:48Z

**Corrected 2026-12-16:** Silk and Windows 11 already ship in defaults.json at 7e96f29. D02 T01 verifies the committed Silk Dark master. Preserve D01 T01's supported alternate defaults from defaults.json for generic pack builds. Verify separately that the shipped archive follows the approved catalogue default (Silk only when the field is absent), resolves a unique dark member with the approved bytes and contains no duplicate background. Exercise absent and invalid catalogue selections and an explicitly selected alternate pair in disposable fixtures. Share validation of the catalogue selection between pack and desktop inspection. Exercise both unknown defaults through build and check, including matching invalid manifest fixtures to distinguish unknown-name rejection from staleness. Run the checkpoint on the committed candidate, preserve the existing shipped defaults, and leave OS adoption to the consumer.

**Plan review 2026-12-16:** Require tools/release.py to refuse an archived default that disagrees with the archived catalogue before announcement. A generic build with Vesper and a Silk catalogue must pass locally and fail release verification. Preserve the historical Silk regression at 46276f5, independently verify the current selection against its approved dark JPEG and exercise the missing-field fallback and matching Vesper release. Reversing the release restriction costs removing this comparison and its regression, with no schema or asset migration.

`defaults.json` names the default pair, which the manifest's `defaults.wallpaper` carries; Impossible OS adopts it when it moves its pin. The silk pair stays the default unless the session's `design/wallpapers.json` names another as `default`.

**Phase:** 7
**Needs:** none
**Surface:** no

**Build order:**

1. Set `defaults.wallpaper`. Done when: it names one of the selected pairs.
2. Prove the check. Done when: a default naming no pair fails.

- [x] Set `wallpaper` in `defaults.json` to the pair `design/wallpapers.json` marks `default`, or `silk` when none is marked. Done when: `pack/manifest.json` `defaults.wallpaper` names it. Cheaper substitute: a default chosen by file order.
- [x] Resolve the default background directly to the selected pair's dark JPEG. Done when: the resolved file is listed in the manifest. Cheaper substitute: duplicating the image under a separate filename.
- [x] Write `tests/test_defaults.py` for an unknown pair and an unknown cursor theme in `defaults.json`. Done when: `python3 -m pytest tests/test_defaults.py -q` passes and fails when the check is removed.
- [x] Commit: `wallpapers: the default pair in the manifest`

**Test checkpoint:** `python3 -m pytest tests/test_defaults.py tests/test_wallpaper_quality.py -q` exits 0 and `python3 -c "import json;print(json.load(open('pack/manifest.json'))['defaults']['wallpaper'])"` prints the default pair's name.

> **Verified:** 2026-12-16 | §3 | 7f52c844b0c679d7e349fd58ebddfb0d9f488a2c
> **Review:** `docs/reviews/d06-t01-s3.json`

## 4. Fonts folder icon

> **Started:** 2026-12-23T10:53:43Z

Owner request of 2026-12-15. Give the OS Fonts folder a dedicated manila folder with a type specimen. Keep `app_fonts` for the OS viewer, Settings and folder fallback. Keep `file_font` for .ttf, .otf, .ttc and .fon files. The approved set in §1 covers neither a new drawing nor this folder. OS owns the folder mapping and can keep its previous pack pin during adoption or rollback.

**Timing, 2026-12-16.** The owner asked to plan the missing folder icon and defer drawing it. Keep this ordinary phase 7 section open. When the owner schedules the drawing, record the timing here and return Needs to `none`. No artwork or pack changes are needed to resume.

**Timing, 2026-12-22, 19:25.** The hold is lifted. The watcher relayed this as the decision of the operator, given to it directly. Draw the folder in normal plan order, after the icon work already under way (D06 T02 §16, §17 and D06 T03).

**Phase:** 7
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, ImageMagick and rsvg-convert, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; the drawing is made here from the parts of this repository, with no outside art and no traced letter.

**Corrected 2026-12-23, before the build:** the hold is lifted, so nothing waits for the owner any more. `design/system-icons.json` stays the record of the 88 drawings that the owner approved, so the new family does not go into it. `tools/icon_quality.py` gets one more group, `later`, for every finished family of `icons/src/` that the approved record does not name; it is measured at all ten sizes and has its own `docs/quality/later.csv` and `docs/quality/later.md`. `tests/test_seed_identity.py` already compares the 128 families of the baseline by name; the item stays, for the parts that still assume that no other family exists. The specimen is a capital A and a small a, drawn as shapes, in the blue of the other folder glyphs. The small sizes use the shared small folder of the known folders, and the 16 px drawing shows the capital alone. The consistency rules of D06 T02 §16 hold for the new family without an exception, and every card whose neighbour changes is recorded again. A stop half way leaves a draft, which no pack or gallery calls finished; the way back is git. The checkpoint also runs `tools/consistency.py` and all quality groups.

**Corrected 2026-12-23, after the plan review:** a stop between the promotion and the last rebuild leaves the family `generated` with an older manifest or gallery. `tools/check.py` and `tools/pack.py check` refuse that tree, and running the three builds again repairs it without touching the accepted history in `icons/polish/folder_fonts.json`; a test runs that case. The archive check runs on the full SHA of the artwork commit, after it exists. The gallery tests open the page in Chromium through Playwright, so the test part of the checkpoint runs through `bosun run --`. **Corrected 2026-12-23, after round 1:** `tools/pack.py check` finds an old manifest and `tools/check.py` finds an old manifest, old renders and an old gallery; only `tools/check.py` sees the gallery.

**Build order:**

1. Register the folder and draw the family. Done when: all three sources use the known-folder proportions and the type specimen reads at 16 px.
2. Validate, render and publish. Done when: the gallery and archived pack contain all nine sizes and the existing Fonts families are unchanged.

- [x] Add `folder_fonts.svg` to The set in `docs/icons.md` before drawing. Done when: the row distinguishes the Fonts folder from a font file and the viewer. Cheaper substitute: an unlisted drawing.
- [x] Extend `tools/icon_quality.py` for later system families, starting with failing cases in `tests/test_icon_quality.py`. Done when: the original 88 triples and reports still verify against the unchanged approval, the new family has its own measured evidence, and missing, stale or unregistered drawings and exports fail. Cheaper substitute: ignoring extra files.
- [x] Separate the migration baseline from the live inventory in `tests/test_seed_identity.py`. Done when: all 128 original families retain their approved bytes, status, manifest entries and migration checks, and later generated families have independent checks for definitions, fingerprints, cold and warm renders and shared-part edits. Cheaper substitute: increasing the expected count or ignoring extra families.
- [x] Register `folder_fonts` as a folder with draft status in `icons/status.json` and add its dated draft row in `docs/icons.md` for this owner request. Done when: the requester and public key agree across the records. Cheaper substitute: declaring finished art before review.
- [x] Compose the main folder and specimen in `icons/defs/folder_fonts.json` using the folder part and a registered overlay. Add a specimen part first if needed. Draw `icons/src/folder_fonts.24.svg` and `icons/src/folder_fonts.16.svg` on their native grids. Done when: the engine and pack builds produce a complete draft with a legible specimen. Cheaper substitute: scaling a page icon.
- [x] Run the score and sheet commands in `docs/icons.md` and inspect both grounds at native sizes. Submit the seven judgements and fresh evidence hashes through `python3 tools/icon_engine.py polish folder_fonts`. Done when: `icons/polish/folder_fonts.json` records a passing round. Revise failures within the five-round limit and leave capped attempts in draft. Cheaper substitute: a mechanical score alone.
- [x] Run `python3 tools/icon_engine.py promote folder_fonts` after a pass. Done when: fresh evidence matches, the draft row is removed and the catalogue records promotion with generated ownership. Cheaper substitute: editing the status by hand.
- [x] Run `python3 tools/icon_engine.py build`, `python3 tools/pack.py build` and `python3 tools/gallery.py`. Done when: the nine renders, fingerprints, gallery and manifest agree, a repeat build is unchanged and both older families retain their pixels. Cheaper substitute: publishing only the SVG.
- [x] Update the live inventory in `README.md` with the artwork commit. Done when: the documented counts match the definitions in `icons/defs/` and complete families in `icons/src/`, and dated migration counts still describe the original set. Cheaper substitute: keeping the old totals.
- [x] Refresh the card of every icon whose nearest neighbour changes, and require **Finished** for `folder_fonts` in `site/`. Done when: `test_no_card_of_the_gallery_is_pending` in `tests/test_gallery.py` passes on the new tree, and it failed on the tree before the refresh. Cheaper substitute: a card that falls back to Pending.
- [x] Update the paragraph on `app_fonts` in `docs/icons.md`. Done when: it names `folder_fonts` as the key of the Fonts folder and `app_fonts` as the fallback of an older pin. Cheaper substitute: two pages that disagree.
- [x] Add a test to `tests/test_promote.py` for a stop between the promotion and the rebuild. Done when: the checks refuse the half-built tree, and the repeated builds bring status, manifest, renders and gallery into agreement with the accepted history unchanged. Cheaper substitute: a note that git can undo it.
- [x] After the artwork commit, run `python3 tools/release.py --verify-asset icon folder_fonts <full SHA of that commit>`. Done when: the family resolves from the archive of that commit, before a tag is announced; the tag that ships it resolves to a commit that contains it, and the OS gets an adoption request through Heliograph. Cheaper substitute: inspecting the checkout alone.
- [x] Commit: `icons: add the Fonts folder family`

**Test checkpoint:** `python3 tools/icon_engine.py validate folder_fonts && python3 tools/icon_engine.py score folder_fonts && python3 tools/icon_engine.py sheet folder_fonts && bosun run -- python3 -m pytest -q tests/test_icon_quality.py tests/test_seed_identity.py tests/test_pack.py tests/test_promote.py tests/test_gallery.py::test_published_artifact tests/test_gallery.py::test_no_card_of_the_gallery_is_pending && python3 tools/check_icons.py && python3 tools/consistency.py && for g in apps system-16 system-24 system-main later; do python3 tools/icon_quality.py $g --check --release || exit 1; done && python3 tools/check.py && python3 tools/pack.py check` exits 0.

> **Verified:** 2026-12-23 | §4 | 27d8acdabf4fe34ffa976bcfb56d2d1d320d8ee6
> **Review:** `docs/reviews/d06-t01-s4.json`

## Verification

- `python3 tools/check.py` exits 0, the manifest lists the designed-ahead system icons and five wallpaper pairs, and `defaults.wallpaper` names one of them.
- `python3 scripts/todo-graph.py validate` and `python3 scripts/todo-graph.py plan --check` pass.
