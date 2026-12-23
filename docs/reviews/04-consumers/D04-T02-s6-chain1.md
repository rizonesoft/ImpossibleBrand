# D04 T02 §6: a desktop one can touch

## Plan self-check:

1. Each check fails on a broken build: a wallpaper of the wrong pair, a cursor with the click point of another, a folder without one icon, a size drawn from another file, and a window that keyboard or touch cannot reach.
2. A missing source, a source that differs from the manifest and an existing folder stop the run with the name of the file. Each page is written to a temporary file and replaced whole. A stopped run is found by `--check` and mended by the next.
3. `tools/showcase.py` does not exist yet. `site/index.html` is a redirect to the gallery today and becomes the desktop in section 6; the gallery keeps its address.
4. `tools/gallery.py`, `tools/xcursor.py`, `tools/check.py`, `pack/manifest.json`, `cursors/*/src/hotspots.json` and `.github/workflows/pages.yml` were read at 0bab3ae. The manifest has 128 icons, 177 cursors, 80 identity files and 10 wallpapers there; no count is typed into the site.
5. The paths under `tools/site/` are new. `tools/gallery.py` owns `site/icons.html` and now writes the two pages of this tool with it, so that one command makes the site.
6. `site/icons.html` stays at its address. No file of the pack changes.
7. An unknown kind or theme, two assets with one address, a wallpaper without its pair and a cursor without a drawing of 32 px are refused. A wrong value in the address or in the storage of the browser is ignored.
8. One writer in the main checkout, checked with git status before staging. GitHub publishes one run at a time.
9. The tool runs on Linux and WSL, and with Python 3.12 on GitHub with the packages that the workflow pins. It needs no browser and no renderer.
10. Only tracked regular files of this repository are read. The page asks for nothing from another host, which a test holds.
11. Every item other than Commit has one action, a path, a Done when and a Cheaper substitute.
12. Each choice has its way back: the look, the wallpaper and the theme can be chosen again, a window closes by button and by Escape, and the storage of the browser may be missing.
13. The threat model names platforms, browsers and visitors, the writer, file objects, stopped runs and the origin of the input.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T00:49:57Z
- Candidate: c2310351bb3bd17fa1bc13f05b00d1533753fcca
- Effort: medium
- Lenses: plan
- Lines: 26
- Digest: 37754bbc3452beaf

1. **P1.** Two generators claim the home page (lines 237, 247). **Path:** A maintainer regenerates the icon gallery after the desktop ships. **Evidence:** Traced `tools/gallery.py:329`, `:345` and `:354`: the gallery emits its redirect as `site/index.html`, checks the entire `site/` directory against its own outputs, and publishes the redirect. `tools/check.py:173` invokes that verifier. Give `tools/showcase.py` sole ownership of the root page and scope the gallery verifier to its own outputs. Test that regenerating the gallery preserves the desktop and that each verifier still rejects drift in the files it owns.

2. **P1.** The coverage check accepts a desktop missing an entire asset kind (lines 29, 235, 239–240). **Path:** A visitor tries to see an identity asset in use on the desktop. **Evidence:** Ran a count by `kind` over `pack/manifest.json` at the candidate and found 80 identity assets. Line 29 requires every asset on both surfaces. Line 235 checks only that displayed assets belong to the manifest, and the desktop tasks assign no presentation to identity assets. Specify where they appear and compare expected and reachable assets in both directions, including themes. Removing one identity asset from the desktop while leaving its list card intact must fail.

3. **P1.** The threat model names hostile browser input, but the checkpoint never tests how the desktop renders it (lines 227, 238, 241, 243). **Path:** A visitor opens a shared address, types in Start search, or loads saved settings containing markup or an unexpected asset address. **Evidence:** Traced the browser inputs at line 227 to the saved-choice and search consumers at lines 238 and 241. The external-request test at line 211 belongs to the list. Exercise the root page with those values, verify text stays text, asset selection resolves only to known local files, and capture requests through interaction as well as initial load.

4. **P1.** Interrupted or refused desktop publication has no recovery criterion (lines 227, 237, 247). **Path:** A build stops or runs out of disk while replacing the root page or staging its script and pictures. **Evidence:** Traced line 204’s old-page guarantee to `site/assets.html` and line 196’s separate `--out` folder. Line 237 adds another generated page, but line 247 requires only successful checks on a normal build. Include failed writes and refused replacements in the threat model and proof. Preserve the previous complete root file, refuse publication of an incomplete folder, identify stale output on checking, and demonstrate recovery by rerunning.

5. **P2.** The live handoff compares against the wrong directory (line 244). **Path:** The writer verifies deployment before notifying the watcher. **Evidence:** Traced lines 196 and 209: Pages publishes `showcase.py --out FOLDER`, including a pack deliberately absent from tracked `site/`. Comparing only tracked bytes can accept a home page whose script or artwork is unavailable. Compare the deployed root and its desktop dependencies with the exact generated artifact. A stale script or missing referenced asset must prevent the notification.

6. **P2.** The home-page test can pass without the searchable list below the desktop (lines 218, 229, 233, 243). **Path:** A visitor scrolls from the desktop to find or download an asset. **Evidence:** Traced the section 5 checks at lines 204–211 to `site/assets.html`. Section 6’s first build check looks only for wallpaper, icons and taskbar. Test the shared list on `/` itself, including search, filters, reset, asset-address focus, licence and download. Verify that Start search and list search act on their respective controls.

7. **P2.** Preference recovery covers bad values but misses storage failure and reversal (lines 226, 238–239). **Path:** A visitor changes appearance, returns to system appearance, or uses a browser that refuses storage access or writes. **Evidence:** Traced line 238’s read-back only to wallpaper and appearance. Line 239 consumes a “chosen theme” without defining its default, how to select it, or whether it persists. Specify the cursor-theme lifecycle and a way back to system defaults. Test the rendered result after reload, invalid saved values, system appearance changes in default mode, and continued operation when storage fails.

8. **P2.** Cursor proof can pass with the wrong presentation (lines 229, 234, 239). **Path:** A visitor switches cursor themes, tries an animated role on its pad, or uses a phone without hover. **Evidence:** Traced line 229’s moving-picture requirement to line 239, whose only animation assertion is that the role stands still under reduced motion. A permanently static pad passes that assertion. Verify the role file and hotspot for each theme, actual frame progression in normal motion, a stable frame under reduced motion, and a discoverable, labelled touch equivalent.

9. **P2.** Window operations and Start search lack outcome tests (line 241). **Path:** A visitor moves or resizes a folder, fills and restores it, opens another window, or searches for an icon. **Evidence:** Traced the line’s acceptance check to containment, Escape, focus return and phone sizing. A fixed window and an unfiltered results list can satisfy all four. Assert geometry changes and restoration, keyboard and touch operation, active-window close and reopen, and containment after viewport resize. Test a matching query, no matches, clearing the query, activating the correct result and dismissing Start with focus restored.

10. **P2.** The supported visitor modes lack usable fallback criteria (lines 227, 237, 243). **Path:** A visitor arrives with JavaScript off, uses a screen reader, or interacts before a slow or failed asset finishes loading. **Evidence:** Traced line 243: it names no-JavaScript and slow-line runs but specifies no task that must succeed in either. It checks focus without checking accessible names, roles or selected states. Require usable static navigation to the list, working asset links, a meaningful state for unavailable controls or previews, and accessible window, search and selection feedback. Verify the desktop’s cursor, focus and sizing behavior in Firefox and Safari as well as Chromium.

11. **P2.** Fidelity and responsive image selection have no decisive comparison (lines 223, 233, 237, 242). **Path:** A visitor sees the first view on a phone or high-density display, then opens the icon comparison. **Evidence:** Traced line 223’s reference picture to line 237’s “both read” criterion. A differently arranged desktop can pass. Line 237 also requires a screen-sized wallpaper without specifying how the chosen resource is verified. Compare the rendered desktop with the reference at desktop size, check usable placement at 320 px, and assert the requested wallpaper resource and count at defined viewport sizes. In the comparison window, verify the selected icon’s actual file and rendered physical dimensions at each promised scale.

LENS plan: findings  
HIGHEST: P1  
PLAN: gaps  
OVERALL: needs-attention

- Planned: gap 1, one owner for each page and one check for all three in 2c1536423003
- Planned: gap 2, identity files get a folder, and all assets are compared in both directions in 2c1536423003
- Planned: gap 3, saved and typed markup is tested on the desktop in 2c1536423003
- Planned: gap 4, a failed run leaves the old page in 2c1536423003
- Planned: gap 5, the live pages and one file of each kind are compared in 2c1536423003
- Planned: gap 6, the list below the desktop has the tests of the list in 2c1536423003
- Planned: gap 7, storage that is missing and the way back to the system in 2c1536423003
- Planned: gap 8, the moving role has more than one frame, and a still one on request in 2c1536423003
- Planned: gap 9, moving, sizing, filling, coming back and the search have outcomes in 2c1536423003
- Planned: gap 10, no JavaScript, names and states, Firefox and WebKit in 2c1536423003
- Planned: gap 11, the reference is compared, and the wallpaper has a named size in 2c1536423003

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T04:56:49Z
- Candidate: 3ff48e8fe626ae3047aeae7662a20f4b074509b3
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 38
- Digest: 6ebb2bc1f37e8634

### adversarial: needs-attention

1. **P2.** A malformed saved cursor choice can blank the desktop. Path: reload with `{"cursors":{"toString":null}}` stored under `impossible-brand`. Evidence: ran `node -e 'Object.hasOwn({mac:1}, JSON.parse("{\"toString\":null}"))'` and observed `TypeError: Cannot convert object to primitive value`. `tools/site/desktop.js:6` performs that conversion outside the recovery block, before the desktop is built at line 194.
2. **P2.** Invalid JSON prevents subsequent valid choices from being saved. Path: set `impossible-brand` to `{`, reload, choose another wallpaper, then reload again. Evidence: traced `tools/site/desktop.js:4` and `:9`. Startup recovers, but every save reparses the same invalid value and catches the exception before calling `setItem`. The look switch has the same failure at `tools/site/look.js:10`.

### integration: needs-attention

1. **P2.** The two cursor-theme selectors interfere with each other. Path: open Cursors and Personalise together, then inspect the selected theme in both windows. Evidence: traced `tools/site/desktop.js:156-166`. Both sets of native radios have the same name, document tree and null form owner. The browser treats them as one group, so checking the current theme in one window clears its indicator in the other.
2. **P2.** Escape returns focus to the wrong control after a Start search. Path: open Start with the keyboard, search for Sudoku, activate the result, then press Escape in Icon sizes. Evidence: traced `tools/site/desktop.js:84-86`. `menu(false)` removes the focused result before `show` records the opener. Line 80 consequently focuses the Icon sizes taskbar button instead of returning to Start.
3. **P2.** Keyboard focus can move behind the foreground window. Path: open two overlapping windows and Tab into the earlier window. Evidence: traced `tools/site/desktop.js:69-71` and `:87`. Pointer presses raise a window, but keyboard focus entering the same controls does not. The focused control can remain covered while receiving input.

### source-defect: needs-attention

1. **P2.** Keyboard users cannot move or resize a window by an increment. Path: focus File Explorer on a desktop-width viewport and try to reproduce a title-bar drag or corner resize using the keyboard. Evidence: traced `tools/site/desktop.js:87-100` and `:122-131`. The dialog handles Escape, the corner is hidden from accessibility APIs, and both geometry operations require `pointerdown`. Section 6 requires those controls to work by keyboard.
2. **P2.** Changing reduced-motion preferences leaves open cursor pads animating. Path: open Cursors with motion enabled, then enable reduced motion while the window remains open. Evidence: traced `tools/site/desktop.js:159-161`. The image URL is selected when the pads are constructed. No change listener updates those images, so the animated WebP remains visible.
3. **P3.** The initial desktop omits the foreground Start panel in the fidelity image. At 1600 x 960, compare `identity/desktop-preview.png` with the initial state selected at `tools/site/desktop.js:209`. The reference shows Start over Explorer, while the page opens Explorer alone.

### consistency: needs-attention

1. **P3.** The desktop drops the clock at the narrowest supported width. Set the viewport to 320 px and inspect the taskbar. `tools/site/desktop.css:91` explicitly hides its `time` element, although the section specifies a clock at the right and the wider phone layout already positions it there.

### quality: needs-attention

1. **P2.** The keyboard regression accepts incorrect focus restoration. Path: follow the Start-to-Sudoku sequence in `tests/test_showcase.py:373-388`. Evidence: traced line 384. It accepts any focused descendant of `#desk`, including the wrong taskbar button, then line 385 explicitly focuses Start and masks the error before the next check.
2. **P2.** The page-navigation test can pass after the return links to the desktop are removed. Path: remove `href="./"` from the asset page and gallery. Evidence: traced `tests/test_showcase.py:466-469`. The expected set contains only `assets.html` and `icons.html`, so neither return link participates in the assertion.

### optimization: needs-attention

1. **P3.** Every card deep link requests 30 scroll corrections, even when the card is already centered. Open an asset hash and leave the viewport untouched. `tools/site/list.js:34-37` calls `scrollIntoView` on every animation frame until its counter expires, without checking whether the card moved. The observable target is keeping the card in view after layout shifts. No frame-time miss was measured.

LENS adversarial: findings  
LENS integration: findings  
LENS source-defect: findings  
LENS consistency: findings  
LENS quality: findings  
LENS optimization: findings  
HIGHEST: P2  
OVERALL: needs-attention

## Completion review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T05:27:06Z
- Candidate: 4e9546cbf4f73dd5c1a6ecd5eb32b50475324c88
- Effort: low
- Lenses: plan-delivery, record
- Lines: 44
- Digest: 199c2c4bb3a409af

## Part 1. Completeness

The candidate has gaps. The largest delivery gap is that the required browser and input tests can miss failures on the desktop page. The review record also stops at an earlier candidate.

1. `present` Desktop composition, first wallpaper request and failed-write protection have implementation or test evidence in `site/index.html`, `tests/test_showcase.py:123`, `:135` and `:314`. The earlier review records a 1600 × 960 comparison at `docs/reviews/04-consumers/D04-T02-s6.md:95`.
2. `missing-in-scope` The searchable asset list below the desktop lacks the required root-page search and filter regression. `tests/test_showcase.py:254` opens only `assets.html`.
3. `present` Wallpaper, appearance, persistence and recovery from malformed or unavailable storage have tests at `tests/test_showcase.py:214`, `:232`, `:239` and `:327`.
4. `present` Cursor themes, role-specific hotspots, animated assets, reduced motion and agreement between the two theme selectors have tests at `tests/test_showcase.py:342`, `:362`, `:485` and `:494`.
5. `present` Manifest coverage, identity links and icon folders have tests at `tests/test_showcase.py:372`, `:381` and `:390`.
6. `present` Start search, focus, window movement, resizing and restoration have keyboard and pointer tests at `tests/test_showcase.py:412`, `:429`, `:464` and `:478`.
7. `present` The icon comparison has a file and physical-size test at `tests/test_showcase.py:403`.
8. `missing-in-scope` The phone test exercises Programs, one icon and Close. It does not exercise touch selection of wallpaper or cursor theme, cursor-pad presentation, or Start search. See `tests/test_showcase.py:526`.
9. `missing-in-scope` The required Firefox and WebKit runs are recorded only as planned at `docs/reviews/04-consumers/D04-T02-s6.md:66`.
10. `missing-in-scope` The candidate record lacks results for the three-command checkpoint and a disposition for verified ordinary checklist items. The recorded implementation review identifies `3ff48e8`, while the requested candidate is `4e9546c`. See `docs/reviews/04-consumers/D04-T02-s6.md:74` and `todo/04-consumers/TODO-02-repository-pages.md:251`. This is an evidence gap. I did not rerun the checkpoint.
11. `missing-in-scope` The live-page comparison, digest for one asset of each kind and sent watcher message required at `todo/04-consumers/TODO-02-repository-pages.md:258` have no receipt in the section record.

## Part 2. Excellence

The closest alternative is Brand’s own `site/assets.html`. It offers the same catalogue directly, and its search and filter outcomes are exercised at `tests/test_showcase.py:254`.

1. `in-scope` The desktop route has weaker evidence for finding an asset than the standalone catalogue. Target the same query results, filter combinations and reset outcome on both URLs. This is the same gap as Part 1 item 2. The two scheduled lenses establish no broader competitive verdict.

## Gap list

1. **P2.** Root-page catalogue search can regress undetected. `missing-in-scope`, `in-scope`  
   Class: root-list-coverage  
   Path: A visitor scrolls below the desktop and searches or filters assets. Evidence: traced `tests/test_showcase.py:254` to its fixed `assets.html` URL. The desktop has a second search surface that this test never exercises.
2. **P2.** The touch regression covers only one folder journey. `missing-in-scope`  
   Class: touch-control-coverage  
   Path: A phone visitor changes wallpaper or theme, tries a cursor pad, or searches Start. Evidence: traced `tests/test_showcase.py:526` through `:540`. Its three taps open Programs, open Clock and close Icon sizes. A broken touch path for the other controls leaves those assertions green.
3. **P2.** Firefox and WebKit execution is unverified. `missing-in-scope`  
   Class: browser-run-record  
   Path: A Firefox or Safari visitor uses the desktop controls. Evidence: traced the required browser runs at `todo/04-consumers/TODO-02-repository-pages.md:257` to a planning note at `docs/reviews/04-consumers/D04-T02-s6.md:66`. Record one run and its outcome per engine.
4. **P2.** The checkpoint has no candidate-bound result. `missing-in-scope`  
   Class: candidate-checkpoint-record  
   Path: A reviewer decides which ordinary checklist items the repaired build has earned. Evidence: traced `docs/reviews/04-consumers/D04-T02-s6.md:74` to the previous candidate. The record ends at line 117 without the three checkpoint outcomes for `4e9546c`. Record those outcomes and mark only the ordinary items they verify.
5. **P2.** The release handoff remains unverified. `missing-in-scope`  
   Class: live-handoff-receipt  
   Path: The watcher needs the live address after deployment. Evidence: traced `todo/04-consumers/TODO-02-repository-pages.md:258` to the planned comparison at `docs/reviews/04-consumers/D04-T02-s6.md:61`. Completion requires matching live pages, one matching digest per asset kind and a sent Heliograph receipt.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
COMPLETION: gaps

- Implemented: gap 1, search and filters are tried on the desktop page as well, in 7858b5102564 at tests/test_showcase.py:276; pytest tests/test_showcase.py -k search_and_filters -> passed
- Implemented: gap 2, wallpaper, theme, cursor pads and start search by touch, in 7858b5102564 at tests/test_showcase.py:616; pytest tests/test_showcase.py -k other_controls_by_touch -> passed
- Implemented: gap 3, the runs of Firefox and WebKit are recorded above for this commit, in c4aa2572a880 at tests/test_showcase.py:1; pytest tests/test_showcase.py with Firefox and with WebKit -> passed
- Implemented: gap 4, the checkpoint and the ticks are recorded, in c4aa2572a880 at site/index.html:1; python3 tools/showcase.py --check -> passed
- Implemented: gap 5, the live receipt and the message to the watcher are recorded, in c4aa2572a880 at site/index.html:1; python3 tools/repository.py --live -> passed

## Checkpoint on c4aa2572a88058ec419f4776a65de78f560cf10b

- python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_gallery.py tests/test_validate.py tests/test_repository.py on c4aa2572a88058ec419f4776a65de78f560cf10b -> exit 0: 204 passed, 148 warnings in 264.17s (0:04:24)
- python3 tools/showcase.py --check on c4aa2572a88058ec419f4776a65de78f560cf10b -> exit 0: no output, the pages equal their sources
- python3 tools/check.py on c4aa2572a88058ec419f4776a65de78f560cf10b -> exit 0: Brand pack verified against 67eaf06b1b26b04e6faf1709c635d92136beafea: 384 icon drawings

The commits after it change no file of the website, of `tools/site/`, `tools/showcase.py`, `tools/gallery.py` or their tests.

## Browser runs on c4aa2572a88058ec419f4776a65de78f560cf10b

All of `tests/test_showcase.py`, with the same tests and another engine of Playwright in place of Chromium:

- Firefox -> exit 0: 85 passed in 215.13s (0:03:35)
- WebKit -> exit 0: 85 passed in 174.81s (0:02:54)

## Live receipt

- Main is c4aa2572a880, proved by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51263583650 and https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51263583643, and published by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51266627538.
- `python3 tools/repository.py --live` on 2026-12-23 after 09:20 SAST: "https://brand.impossibleos.co/ equals site/". It compares the three pages byte for byte, follows the root to the two others, and compares one icon, cursor, wallpaper and identity file with the digest of the manifest.
- Heliograph 1798004946121621-a27e80 to impossible/watcher, sent on 2026-12-23 at 05:49 UTC, gives the address. The watcher answered with 1798004995299976-84d15a: the page looks good, and icons should carry readable names. The watcher proposed that, the writer accepted, and c4aa2572a880 does it.

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T07:23:38Z
- Candidate: 599d997a16c339c9a6a3d8faee1efcd36a203448
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 31
- Digest: 450ee092bbdb082f

1. **closed.** Both catalogue routes now exercise the same search, filtering, reload and reset assertions at `tests/test_showcase.py:275` through `tests/test_showcase.py:298`. The resolving commit and passing check are recorded at `docs/reviews/04-consumers/D04-T02-s6.md:175`.  
   Class: root-list-coverage

2. **closed.** The phone test taps the wallpaper and appearance controls, selects a cursor theme, checks the decoded cursor-pad image, and opens the icon found through Start at `tests/test_showcase.py:616` through `tests/test_showcase.py:638`. The passing check is recorded at `docs/reviews/04-consumers/D04-T02-s6.md:176`.  
   Class: touch-control-coverage

3. **closed.** The writer identifies the tested revision at `docs/reviews/04-consumers/D04-T02-s6.md:177` and records separate Firefox and WebKit outcomes, 85 tests passed in each engine, at `docs/reviews/04-consumers/D04-T02-s6.md:193` and `docs/reviews/04-consumers/D04-T02-s6.md:194`.  
   Class: browser-run-record

4. **open, P2.** The three checkpoint results belong to `c4aa2572a880`, while the candidate submitted for approval is `599d997a16c3` (recurring: completion, reconciliation 1).  
   Class: candidate-checkpoint-record  
   Path: The reviewer uses the checkpoint to approve the ordinary items ticked at `todo/04-consumers/TODO-02-repository-pages.md:253` through `todo/04-consumers/TODO-02-repository-pages.md:260`.  
   Evidence: ran `git diff --stat c4aa257..599d997`. Eighteen files changed, including the repository tests named in the recorded pytest command and the quality checker. All three results at `docs/reviews/04-consumers/D04-T02-s6.md:183` through `docs/reviews/04-consumers/D04-T02-s6.md:185` explicitly name the earlier SHA.

5. **open, P2.** The watcher message predates the live verification it was required to follow (recurring: completion, reconciliation 1).  
   Class: live-handoff-receipt  
   Path: The watcher receives the address as the handoff for the verified deployment.  
   Evidence: traced `todo/04-consumers/TODO-02-repository-pages.md:260`. The recorded comparison happened after 09:20 SAST, or 07:20 UTC, at `docs/reviews/04-consumers/D04-T02-s6.md:199`. The message at `docs/reviews/04-consumers/D04-T02-s6.md:200` was sent at 05:49 UTC and prompted a subsequent change to the published page. The record needs a sent receipt after the verified deployment.

6. **P1.** Interrupted page generation can leave mixed revisions or truncate the page during rollback (recurring: reconciliation 1).  
   Class: page-publication-rollback  
   Path: A writer regenerates the tracked pages and the process stops after the first replacement, or the disk fills while restoring that page.  
   Evidence: traced `tools/showcase.py:255` through `tools/showcase.py:261`. Each replacement becomes visible separately. Process termination can bypass the exception handler, and the handler restores saved bytes by opening the published file for writing, which truncates it before the write succeeds. The regression at `tests/test_showcase.py:145` injects a catchable failure in the second replacement and lets restoration succeed. It does not establish the failed-run guarantee at `todo/04-consumers/TODO-02-repository-pages.md:253`.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
RECURRING: 2  
RECONCILIATION: gaps

- Implemented: gap 4, the checkpoint and both other browsers are of this candidate, in e1a8a2d6ac13 at site/index.html:1; python3 tools/showcase.py --check -> passed
- Implemented: gap 5, the watcher got the address after the live check of this candidate, in e1a8a2d6ac13 at site/index.html:1; python3 tools/repo_drift.py --live -> passed
- Implemented: gap 6, the pages stand in a whole new folder that changes names with site/ in one system call, and nothing is put back, in 68d1fef44a94 at tools/showcase.py:225; pytest tests/test_showcase.py -k "killed_run or run_that_stops" -> passed

## Checkpoint on e1a8a2d6ac13c886abac78ed148933b2d8ccf327

- `python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_gallery.py tests/test_validate.py tests/test_repository.py tests/test_repo_drift.py tests/test_consumers.py` on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: 314 passed, 148 warnings in 424.30s (0:07:04)
- `python3 tools/showcase.py --check` on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: no output, the pages equal their sources
- `python3 tools/repo_drift.py --check` on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: everything equals its source
- `python3 tools/check.py` on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: Brand pack verified against 67eaf06b1b26b04e6faf1709c635d92136beafea: 387 icon drawings
- `tests/test_showcase.py` with Firefox in place of Chromium on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: 88 passed in 170.69s (0:02:50)
- `tests/test_showcase.py` with WebKit in place of Chromium on e1a8a2d6ac13c886abac78ed148933b2d8ccf327 -> exit 0: 88 passed in 166.30s (0:02:46)

## Live receipt on e1a8a2d6ac13c886abac78ed148933b2d8ccf327

- Main was e1a8a2d6ac13c886abac78ed148933b2d8ccf327, proved by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51341573740 and https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51341573538, and published by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51349521906.
- `python3 tools/repository.py --live` on 2026-12-23 at 16:19 SAST: "https://brand.impossibleos.co/ equals site/". `python3 tools/repo_drift.py --live` at the same time compared every published file: "everything equals its source".
- Heliograph 1798035855514061-530ae8 to impossible/watcher, sent at 16:24 SAST after both, hands over the three addresses and names this commit. The watcher marked it done.

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T14:42:57Z
- Candidate: e1a8a2d6ac13c886abac78ed148933b2d8ccf327
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 28
- Digest: 6eec0b3bb4e4ee23

1. **closed.** Both catalogue routes exercise search, filters, reload and reset through the same test at `tests/test_showcase.py:287`. The resolving commit and passing check are recorded at `docs/reviews/04-consumers/D04-T02-s6.md:175`.  
   Class: root-list-coverage

2. **closed.** The phone test exercises wallpaper selection, cursor-theme selection, cursor-pad presentation and Start search at `tests/test_showcase.py:646`. The passing touch check is recorded at `docs/reviews/04-consumers/D04-T02-s6.md:176`.  
   Class: touch-control-coverage

3. **closed.** The implementation receipt at `docs/reviews/04-consumers/D04-T02-s6.md:177` is supplemented by separate runs on `e1a8a2d`. Firefox and WebKit each passed 88 tests, recorded at `docs/reviews/04-consumers/D04-T02-s6.md:255` and `docs/reviews/04-consumers/D04-T02-s6.md:256`.  
   Class: browser-run-record

4. **closed.** The resolution at `docs/reviews/04-consumers/D04-T02-s6.md:245` names the reviewed candidate. Its checkpoint records 314 passing tests, a clean showcase comparison and a verified pack at `docs/reviews/04-consumers/D04-T02-s6.md:251`, `docs/reviews/04-consumers/D04-T02-s6.md:252` and `docs/reviews/04-consumers/D04-T02-s6.md:254`. The section retains its original promises. The open stamp-owned commit item at `todo/04-consumers/TODO-02-repository-pages.md:261` is correct.  
   Class: candidate-checkpoint-record

5. **closed.** The resolution at `docs/reviews/04-consumers/D04-T02-s6.md:246` names `e1a8a2d`. The live page and asset checks passed at 16:19 SAST. Heliograph recorded the handoff five minutes later, naming that commit and all three addresses, and the watcher marked it done. See `docs/reviews/04-consumers/D04-T02-s6.md:261` and `docs/reviews/04-consumers/D04-T02-s6.md:262`.  
   Class: live-handoff-receipt

6. **closed.** The publisher writes both pages into a separate directory and exchanges the directories in one system call at `tools/showcase.py:240`. The process-death regression at `tests/test_showcase.py:150` checks both sides of that exchange. The resolving commit and passing check are recorded at `docs/reviews/04-consumers/D04-T02-s6.md:247`.  
   Class: page-publication-rollback

7. **P3.** A killed regeneration leaves its staging directory behind indefinitely. `tools/showcase.py:233` creates a uniquely named directory on every changed run. The hard exit at `tests/test_showcase.py:161` bypasses cleanup, leaving the staged copy before exchange or the old site after exchange. A successful retry cannot reclaim that directory, and a retry with current pages returns at `tools/showcase.py:229`. Repeated interruptions therefore consume disk space even though the visible pages remain coherent.  
   Class: abandoned-publication-draft

LENS adversarial: findings  
LENS integration: clean  
LENS plan-delivery: clean  
LENS record: clean  
HIGHEST: P3  
RECURRING: none  
RECONCILIATION: gaps

- Implemented: gap 7, a run takes away the draft that a killed run left, in 8e879738a506 at tools/showcase.py:229; pytest tests/test_showcase.py -k killed_run -> passed

## Checkpoint on 2cef9395555dbd3ab9c2d8de67c583c7a5c87561

- `python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_gallery.py tests/test_validate.py tests/test_repository.py tests/test_repo_drift.py tests/test_consumers.py` on 2cef9395555dbd3ab9c2d8de67c583c7a5c87561, each file in a shard of https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51388085176 -> exit 0: 88, 7, 12, 46, 77, 58 and 31 passed
- `python3 tools/check.py` on 27d8acdabf4fe34ffa976bcfb56d2d1d320d8ee6, which differs from 2cef9395555d only in docs/reviews -> exit 0: Brand pack verified against 67eaf06b1b26b04e6faf1709c635d92136beafea: 387 icon drawings
- `python3 tools/showcase.py --check` on the same -> exit 0: no output, the pages equal their sources
- `python3 tools/repo_drift.py --check` on 2cef9395555dbd3ab9c2d8de67c583c7a5c87561 in https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51393069569 -> exit 0

## Live receipt on 2cef9395555dbd3ab9c2d8de67c583c7a5c87561

- Main is 2cef9395555dbd3ab9c2d8de67c583c7a5c87561, proved by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51388085108 and https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51388085176, and published by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51392494388.
- `python3 tools/repository.py --live` on 2026-12-23 at 19:23 SAST: "https://brand.impossibleos.co/ equals site/". `python3 tools/repo_drift.py --live` at the same time compared every published file: "everything equals its source".
- The workflow Live site ran on that commit and is green: https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51393069569. Its two steps are `tools/repo_drift.py --repair --report` and `--check --report`, and it closed the issues 1 and 2 that earlier faults had opened.
- Heliograph 1798046808498168-ce9122 to impossible/watcher, sent after all of this, hands over the three addresses and names this commit.
