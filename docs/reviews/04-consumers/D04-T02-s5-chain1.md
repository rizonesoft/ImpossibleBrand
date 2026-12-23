# D04 T02 §5: searchable list of every asset

## Plan self-check:

1. Each check fails on a broken build: a missing or an extra card, an old page, a wrong download, a missing licence, a search that finds nothing, a request to another host, a page wider than 320 px and a list that needs JavaScript.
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
12. Search, filters and reset are read back in a browser. A failed publication leaves the last site in place, and the next push publishes again.
13. The threat model names platforms, browsers and visitors, the writer, file objects, stopped runs and the origin of the input.

## Plan review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T00:48:43Z
- Candidate: c2310351bb3bd17fa1bc13f05b00d1533753fcca
- Effort: medium
- Lenses: plan
- Lines: 26
- Digest: 40013a859f022190

1. **P1.** The existing gallery verifier rejects the new page. Path: A normal `tools/check.py` run calls `gallery.verify`, and regenerating the gallery restores the immediate redirect at the site root. Evidence: traced `tools/check.py:173`, `tools/gallery.py:32`, `tools/gallery.py:329`, `tools/gallery.py:345` and `tools/gallery.py:354`. §5 lines 204, 206 and 210 must assign ownership of the generated pages, links and expected file inventory. Test regeneration followed by verification, then navigate from the root to the list and between the list and gallery in both directions.

2. **P1.** The licence acceptance test asks for the wrong bytes. Path: A visitor downloading the Linux `alias` cursor needs its upstream notice. Evidence: traced `pack/manifest.json:7`, `pack/manifest.json:7590` and `CREDITS.md:12`. The asset digest identifies the cursor, while the licence field names a separate file. §5 line 208 must check the downloaded asset against its manifest digest and the served notice against the applicable repository licence file. Swapping the Linux notice for the root `LICENSE` must fail even though both URLs answer.

3. **P1.** An interrupted build can leave a plausible page pointing at a partial pack. Path: `--out FOLDER` is rerun against an existing output tree and stops while copying an asset, or the disk fills after the page is written. Evidence: traced §5 lines 194, 196, 204, 206 and 209. The failure guarantee covers the old HTML alone. Require a fresh staging directory or an explicit fresh-output-only contract, verify the complete tree before upload, and test interrupted copying, a full disk and retry. A failed run must neither damage a previous complete output nor qualify a partial one for publication.

4. **P1.** The browser proof never supplies hostile text. Path: A visitor opens a shared search URL, types markup-like text or loads a previously stored value. Evidence: traced §5 lines 194, 207 and 211. An implementation that inserts those values as HTML can pass the ordinary search and bad-filter tests. Require a browser test for each input route that checks literal display or defined fallback, verifies that no supplied element is created, and confirms the controls still work.

5. **P2.** Identity previews have no workable rule for two real HTML assets. Path: A visitor opens either wordmark source card. Evidence: traced `pack/manifest.json:7424`, `pack/manifest.json:7433` and `identity/src/wordmark-dark-bg.html:1`. The source loads a Google stylesheet, and `tools/pack.py:42` supplies no pixel sizes for HTML or SVG identity files. §5 lines 192 and 206 must specify a local preview or source representation, meaningful size text for each format, and a download of the original bytes. Exercise these cards with network requests observed through preview and download.

6. **P2.** Preview checks can pass when the displayed artwork or size is wrong. Path: A visitor compares a 16 px icon, inspects a cursor hot spot or tries to see a wallpaper at its original size. Evidence: traced `tools/pack.py:112`, `tools/pack.py:117`, `docs/icons.md:202` and §5 lines 191 and 206. Digest-checking the source and finding the referenced files does not establish which variant was drawn, its displayed dimensions, the hot spot position or a route from thumbnail to full-size view. Add assertions against the actual variant, dimensions and cursor metadata, and exercise opening and returning from the original-size view.

7. **P2.** Card membership and four sample links do not establish unique usable addresses. Path: The three cursor themes each supply an asset named `alias`, and identity names include directory separators. Evidence: traced `pack/manifest.json:5`, `pack/manifest.json:21`, `pack/manifest.json:37`, `pack/manifest.json:7424` and §5 lines 200, 204 and 205. Set equality permits duplicate cards. Require exactly one card and one distinct target per manifest identity, expose a usable permalink on each card, and test fresh navigation and a fragment change when the current filter hides the target.

8. **P2.** The filter test can pass with either filter, the count or reset broken. Path: A visitor combines a query, kind and cursor theme, clears an empty result, reloads a shared URL or uses Back. Evidence: traced §5 lines 193, 201 and 207. Finding one name per kind never requires selecting either filter, and offering a clear action never requires activating it. Assert the exact visible cards, count, control values and URL after each change, reload and navigation. Define what happens to a cursor-theme selection when switching to a non-cursor kind and where focus goes after clearing.

9. **P2.** Light and dark have no implemented control or preference reader. Path: A visitor changes appearance, reloads, returns to the system setting or visits with browser storage unavailable. Evidence: traced §5 lines 190, 193, 194, 207 and 211. Testing two system colour schemes can pass with the promised control absent. Specify the control, default, storage read-back and invalid or unavailable storage fallback. Exercise the switch and reversal and assert the rendered appearance after reload.

10. **P2.** The accessibility and browser checks lack observable outcomes. Path: A visitor browses with JavaScript off, filters with a screen reader, or follows a card address in Firefox or Safari. Evidence: traced §5 lines 194, 205, 207 and 211. Define the no-script path to every card, licence and download, suppress or explain controls that require scripting, and verify that result changes are announced and keyboard focus remains usable. Test at 320 px for reachable controls and unclipped content. Record functional evidence for the supported Firefox and Safari paths as well as Chromium.

11. **P2.** The checkpoint omits the publication test and does not establish a working artifact. Path: A maintainer runs the exact checkpoint before pushing a workflow change. Evidence: traced §5 lines 209 and 214, `tests/test_pages.py:31` and `.github/workflows/pages.yml:29`. The existing test fixes the upload path to `site`, and the checkpoint never runs it. Update and include that test, run the planned build into a fresh folder, serve that folder, and verify its navigation, script, previews and downloads. Assert that a failed build prevents upload.

LENS plan: findings
HIGHEST: P1
PLAN: gaps
OVERALL: needs-attention

- Planned: gap 1, one owner for each page and one check for all three in 2c1536423003
- Planned: gap 2, asset links and licence links have their own proof in 2c1536423003
- Planned: gap 3, the folder is new, and gets its name when it is whole in 2c1536423003
- Planned: gap 4, markup in the address and the search stays text in 2c1536423003
- Planned: gap 5, the wordmark sources show their PNG, and sizes read by format in 2c1536423003
- Planned: gap 6, shown sizes, click points and the way to the original are checked in 2c1536423003
- Planned: gap 7, one address each, and a permalink on each card in 2c1536423003
- Planned: gap 8, each filter, count, reset and focus is defined and checked in 2c1536423003
- Planned: gap 9, one button for the look, with its way back and without storage in 2c1536423003
- Planned: gap 10, the list without JavaScript, and a run in Firefox and WebKit in 2c1536423003
- Planned: gap 11, the checkpoint has the test of the publication in 2c1536423003

## Round 1: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T04:57:04Z
- Candidate: 3ff48e8fe626ae3047aeae7662a20f4b074509b3
- Effort: medium
- Lenses: adversarial, integration, source-defect, consistency, quality, optimization
- Lines: 36
- Digest: bc2b70371007b45d

### adversarial: needs-attention

1. **P2.** Malformed saved preferences can disable the desktop on every reload. Path: a visitor opens the desktop with `{"cursors":{"toString":null}}` in the `impossible-brand` storage entry. Evidence: ran `node -e 'Object.hasOwn({mac:1}, JSON.parse("{\"toString\":null}"))'` and observed `TypeError: Cannot convert object to primitive value`. [desktop.js:6](tools/site/desktop.js:6) performs that conversion outside the storage-read handler, before creating any desktop controls.
2. **P2.** A failed local generation can leave the two pages from different builds. Path: the disk fills while writing the second page, or the process stops between replacements. Evidence: traced [showcase.py:244](tools/showcase.py:244). With changes pending to both pages, let the first `replace` succeed and fail the second write. `assets.html` has already changed, `index.html` still contains the old catalogue, and the command has failed. The failure test supplies only one output at [test_showcase.py:127](tests/test_showcase.py:127).

### integration: needs-attention

1. **P2.** The two cursor-theme selectors interfere with each other. Path: a visitor opens both Cursors and Personalise on the desktop. Evidence: traced [desktop.js:156](tools/site/desktop.js:156). Both windows call `themes()` and create radios named `cursors` in the same document with no form owner. Opening the second window unchecks the selected radio in the first. With both windows open, inspect each window’s `input[name=cursors]:checked`; only one window can report the active theme.
2. **P2.** A corrupt storage entry prevents subsequent choices from being saved even when storage is writable. Path: set `impossible-brand` to `{`, reload, select dark on a light system, and reload again. Evidence: traced [look.js:10](tools/site/look.js:10) and [desktop.js:9](tools/site/desktop.js:9). Both setters reparse the corrupt value before calling `setItem`. The exception discards every attempted repair, so look, wallpaper and cursor choices revert.

### source-defect: needs-attention

1. **P2.** Wallpaper previews cannot open the original. Path: find a wallpaper on `assets.html` and click its picture, or Tab through its card to open it at full resolution. Evidence: traced [showcase.py:105](tools/showcase.py:105). The picture is inside a plain `div`, the title links back to the card, and the only original-file link requests a download. The [section contract:217](todo/04-consumers/TODO-02-repository-pages.md:217) explicitly requires small copies that open the original.
2. **P2.** An invalid filter in a shared address can still produce a partial list. Path: open `assets.html?kind=wallpaper&theme=unknown`. Evidence: traced [list.js:39](tools/site/list.js:39). Initialization clears only the invalid theme and retains the wallpaper filter. The result omits the other three kinds despite the [whole-list fallback:218](todo/04-consumers/TODO-02-repository-pages.md:218).

### consistency: needs-attention

1. **P3.** The desktop duplicates the supported icon sizes. Compare [showcase.py:146](tools/showcase.py:146) with [gallery.py:29](tools/gallery.py:29). Changing `render.SIZES` and regenerating the pack updates gallery validation and card downloads, while the desktop continues to advertise the old sizes.

### quality: needs-attention

1. **P2.** The per-kind search test can pass while ordinary searches show every asset. Path: regress text matching so multiword queries match every card while unmatched single-word queries still return zero. Evidence: traced [test_showcase.py:219](tests/test_showcase.py:219). All four positive cases use multiword queries and assert only that *some* visible card has the expected kind. All four pass against the full catalogue without establishing that the named asset was found and unrelated assets were excluded.
2. **P2.** The accessible-name test accepts an unlabeled filter select. Path: remove the wrapping label from the Kind select while keeping its options. Evidence: traced [test_showcase.py:261](tests/test_showcase.py:261). The test treats the concatenated option text as the select’s name, so it passes even though a screen reader loses the control label.

### optimization: needs-attention

1. **P3.** Publishing 395 cards performs 395 licence copies for at most four destination paths. Evidence: counted 218 unthemed assets and 59 assets in each of three cursor themes in the pinned manifest. [showcase.py:193](tools/showcase.py:193) rereads the source and rewrites the same destination for each member. That is at least 391 redundant copies per `--out` build. No elapsed-time budget overrun was established.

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
- Lines: 41
- Digest: f951fb554bd03539

## Part 1. Completeness

1. **present**. Manifest-to-card generation, missing and extra card detection, stale-page detection, digest refusal and interrupted publication have checks in `tests/test_showcase.py:76-122`. Publication stages the complete directory before renaming it at `tools/showcase.py:240-247`.
2. **missing-in-scope**. Local regeneration can still leave the catalogue and desktop from different builds. Preparing both temporary files protects against a failed write, but a stop between the two replacements changes only the first page. `tools/showcase.py:249-257`.
3. **present**. Card permalinks, opening a filtered-out card, and keeping the target in view have browser tests in `tests/test_showcase.py:168-195`. Navigation between pages is covered at `tests/test_showcase.py:543`.
4. **present**. Wallpaper links and asset and licence bytes are checked at `tests/test_showcase.py:149-165`. **missing-in-scope**. The first-view request test opens the desktop and expects its wallpaper. It never opens `assets.html` to assert the catalogue’s separate requirement of zero full-wallpaper requests. `tests/test_showcase.py:314-320`.
5. **present**. Search, kind and cursor-theme filters, counts, URL read-back, empty results, reset and restored focus have observable assertions in `tests/test_showcase.py:254-276`. Invalid addresses and storage, and reversal to system appearance, are covered at `tests/test_showcase.py:196-253`.
6. **missing-in-scope**. The catalogue interaction test fills, selects and clicks controls directly. It cannot detect a control removed from the Tab order. The keyboard and touch journeys at `tests/test_showcase.py:412` and `:526` exercise the desktop. The catalogue needs its own keyboard-only and touch journey.
7. **missing-in-scope**. The JavaScript-off test counts DOM nodes and checks that the form is hidden. It would pass if CSS hid every card or its download and licence links. The byte checks establish the link destinations separately. `tests/test_showcase.py:155-165,307-311`.
8. **missing-in-scope**. The required Firefox and WebKit runs are recorded only as planned. The §5 record ends with the earlier review of `3ff48e8`, without either browser outcome. `docs/reviews/04-consumers/D04-T02-s5.md:66,74,108-115`.
9. **missing-in-scope**. The pinned record does not establish the checkpoint exit results, post-push page and four asset digest checks, or which ordinary checklist items earned completion. All nine ordinary items remain open. The Commit item and Implementation Order row are correctly excluded from this finding. `todo/04-consumers/TODO-02-repository-pages.md:215-226`.

## Part 2. Alternative

The closest alternative is the repository’s existing `site/icons.html` gallery for icons and direct pack browsing for other assets. The scheduled lenses cover delivery and evidence only. Superiority over that alternative is unverified. The concrete delivery targets are below.

## Gap list

1. **P2.** Interrupted regeneration can split the two page versions. `missing-in-scope`.  
   Class: page-pair-replacement  
   Path: The writer stops during local regeneration. Evidence: traced `tools/showcase.py:249-257`. Target: interrupt after the first replacement and verify the documented old-page guarantee.
2. **P2.** The wallpaper-load check exercises the wrong page. `missing-in-scope`.  
   Class: catalogue-first-load  
   Path: A phone visitor opens the catalogue. Evidence: traced `tests/test_showcase.py:314-320`. Target: opening `assets.html` requests zero full wallpapers before interaction.
3. **P2.** Catalogue keyboard and touch operation lack end-to-end proof. `missing-in-scope`.  
   Class: catalogue-input-paths  
   Path: A keyboard or phone visitor filters, resets and follows a download. Evidence: traced `tests/test_showcase.py:254-276,412,526`. Target: complete that journey using only each specified input method.
4. **P2.** Hidden cards and links pass the JavaScript-off check. `missing-in-scope`.  
   Class: noscript-card-reachability  
   Path: A visitor browses with scripting disabled. Evidence: traced `tests/test_showcase.py:307-311`. Target: hiding any card, download or licence link fails the test.
5. **P2.** Firefox and WebKit results are absent. `missing-in-scope`.  
   Class: browser-run-record  
   Path: The reviewer accepts the catalogue for supported browsers. Evidence: traced `docs/reviews/04-consumers/D04-T02-s5.md:66,69-78,108-115`. Target: record one actual catalogue run per engine, identifying the candidate and outcome.
6. **P2.** The completion record does not account for the checkpoint or deployed bytes. `missing-in-scope`.  
   Class: section-delivery-record  
   Path: The maintainer decides whether §5 is ready to stamp. Evidence: traced `todo/04-consumers/TODO-02-repository-pages.md:215-226` and `docs/reviews/04-consumers/D04-T02-s5.md:108-115`. Target: record the three checkpoint results, verify the live page and one digest per kind after push, and tick each ordinary item only against its evidence.

LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
COMPLETION: gaps

- Implemented: gap 1, a stop between the pages puts the first one back, in 7858b5102564 at tools/showcase.py:255; pytest tests/test_showcase.py -k stops_between -> passed
- Implemented: gap 2, the first view of the list asks for no wallpaper, in 7858b5102564 at tests/test_showcase.py:340; pytest tests/test_showcase.py -k first_view_of_the_list -> passed
- Implemented: gap 3, the tap on each filter reaches the browser whole and opens its menu in Chromium and the asset that is left is downloaded by touch, in 5d06961c1f88 at tests/test_showcase.py:406; pytest tests/test_showcase.py -k list_by_touch -> passed
- Implemented: gap 4, every card, download and licence is visible without JavaScript, in 7858b5102564 at tests/test_showcase.py:329; pytest tests/test_showcase.py -k without_javascript -> passed
- Implemented: gap 5, the runs of Firefox and WebKit are recorded above for this commit, in c4aa2572a880 at tests/test_showcase.py:1; pytest tests/test_showcase.py with Firefox and with WebKit -> passed
- Implemented: gap 6, the checkpoint, the live receipt and the ticks are recorded, in c4aa2572a880 at site/assets.html:1; python3 tools/repository.py --live -> passed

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

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T07:23:42Z
- Candidate: 599d997a16c339c9a6a3d8faee1efcd36a203448
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 40
- Digest: 8f3af3a72d9ef7b6

1. **open, P2.** A stop can still leave the two pages from different builds. (recurring: completion, reconciliation 1)  
   Class: page-pair-replacement  
   Path: The writer stops local regeneration after the first rename.  
   Evidence: traced `tools/showcase.py:255`. A process kill leaves the first replacement on disk. Even a catchable interrupt between the rename and `tools/showcase.py:256` leaves the rollback dictionary empty. The passing check recorded at `docs/reviews/04-consumers/D04-T02-s5.md:170` injects its exception at the *second* rename, after bookkeeping succeeds, at `tests/test_showcase.py:145`.

2. **closed.** The first-load test opens the catalogue at desktop and phone widths and checks the recorded requests after network idle.  
   Class: catalogue-first-load  
   Evidence: `tests/test_showcase.py:65`, `tests/test_showcase.py:340`, and the passing receipt at `docs/reviews/04-consumers/D04-T02-s5.md:171`.

3. **open, P2.** The touch journey still depends on keyboard input. (recurring: completion, reconciliation 1)  
   Class: catalogue-input-paths  
   Path: A phone visitor uses the catalogue’s filters, downloads the result and resets using touch alone.  
   Evidence: traced `tests/test_showcase.py:375`. The test taps the search field, types through `page.keyboard` at `tests/test_showcase.py:377`, then taps download and reset. Neither filter is operated by touch. Both filters could become untappable and the passing check at `docs/reviews/04-consumers/D04-T02-s5.md:172` would stay green. The keyboard journey does verify navigation, downloaded bytes and restored focus at `tests/test_showcase.py:345`.

4. **open, P2.** A download or licence link can lose its clickable area and still pass. (recurring: completion, reconciliation 1)  
   Class: noscript-card-reachability  
   Path: A visitor with JavaScript disabled tries to follow a card link after a stylesheet change collapses its box.  
   Evidence: traced `tests/test_showcase.py:332`. For each link the test measures the enclosing card. A zero-sized link with clipped overflow can retain a CSS box and pass `checkVisibility()` while presenting no clickable text. The check recorded at `docs/reviews/04-consumers/D04-T02-s5.md:173` therefore misses a failure the completion review explicitly required it to catch.

5. **closed.** The record identifies the tested commit and gives separate Firefox and WebKit outcomes, each with 85 passing tests.  
   Class: browser-run-record  
   Evidence: `docs/reviews/04-consumers/D04-T02-s5.md:174`, `docs/reviews/04-consumers/D04-T02-s5.md:185`, `docs/reviews/04-consumers/D04-T02-s5.md:189` and `docs/reviews/04-consumers/D04-T02-s5.md:190`. These are recorded runs. I did not rerun the browsers.

6. **open, P2.** The live receipt is present, but the checkpoint and checklist overstate what the candidate has proved. (recurring: completion, reconciliation 1)  
   Class: section-delivery-record  
   Path: The maintainer uses the checked items and checkpoint to decide whether to stamp `599d997`.  
   Evidence: ran `git diff --name-only c4aa257..599d997`. Both the live checker and its checkpoint test changed after the recorded run. The three exits at `docs/reviews/04-consumers/D04-T02-s5.md:179` belong to `c4aa257`. The post-push page and digest receipt at `docs/reviews/04-consumers/D04-T02-s5.md:195` identifies that commit correctly. Independently, the ordinary items at `todo/04-consumers/TODO-02-repository-pages.md:217` and `todo/04-consumers/TODO-02-repository-pages.md:225` are ticked despite gaps 1 and 4. The section retains those promises.

7. **P1.** Rollback can truncate a previously complete page. (recurring: reconciliation 1)  
   Class: rollback-truncates-page  
   Path: The second replacement fails, then the writer loses the process during rollback or the disk fills while the old bytes are being restored.  
   Evidence: traced `tools/showcase.py:259`. `write_bytes` opens the visible page with truncation before writing the saved bytes. An interruption at that point leaves an empty or partial page. This is a separate regression from the mixed pair in gap 1. The previous rename left a whole file at the visible path.

LENS adversarial: findings  
LENS integration: findings  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P1  
RECURRING: 2  
RECONCILIATION: gaps

- Implemented: gap 1, the pages stand in a whole new folder that changes names with site/ in one system call, in 68d1fef44a94 at tools/showcase.py:225; pytest tests/test_showcase.py -k killed_run -> passed
- Implemented: gap 3, both filters are tapped and chosen by touch before the search, in 68d1fef44a94 at tests/test_showcase.py:394; pytest tests/test_showcase.py -k list_by_touch -> passed
- Implemented: gap 4, each download and licence link has a measured size inside its card without JavaScript, in 68d1fef44a94 at tests/test_showcase.py:340; pytest tests/test_showcase.py -k without_javascript -> passed
- Implemented: gap 6, the checkpoint, both other browsers and the live receipt are of this candidate, in e1a8a2d6ac13 at site/assets.html:1; python3 tools/repo_drift.py --live -> passed
- Implemented: gap 7, no visible page is opened for writing any more and nothing is put back, in 68d1fef44a94 at tests/test_showcase.py:143; pytest tests/test_showcase.py -k run_that_stops -> passed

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
- Run: 2026-12-23T14:43:36Z
- Candidate: e1a8a2d6ac13c886abac78ed148933b2d8ccf327
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 42
- Digest: 41d11b1c356fb43d

1. **closed.** The two pages now become visible in one directory exchange.  
   Class: page-pair-replacement  
   `tools/showcase.py:235` copies the existing site before writing either draft. `tools/showcase.py:240` exchanges the directories in one system call. `tests/test_showcase.py:150` kills a subprocess immediately before and after that call and checks both visible pages. The passing check is recorded at `docs/reviews/04-consumers/D04-T02-s5.md:249`.

2. **closed.** The first-load check opens the catalogue at both viewport sizes and rejects wallpaper requests.  
   Class: catalogue-first-load  
   The assertion is at `tests/test_showcase.py:362`, with the implementation receipt at `docs/reviews/04-consumers/D04-T02-s5.md:171`.

3. **open, P2.** The touch test reaches both filters but bypasses the visitor’s choice. (recurring: completion, reconciliation 1, reconciliation 2)  
   Class: catalogue-input-paths  
   Path: A phone visitor taps a filter, chooses an option, and downloads a matching asset.  
   Evidence: traced `tests/test_showcase.py:399` through `tests/test_showcase.py:405`. The test taps the field, checks focus, presses Escape, sets the value with `select_option`, then resets both filters before downloading anything. A field that receives focus while suppressing its native picker can pass. The receipt at `docs/reviews/04-consumers/D04-T02-s5.md:250` therefore proves less than its claim that both options were chosen by touch.

4. **closed.** The geometry check now measures each download and licence link.  
   Class: noscript-card-reachability  
   `tests/test_showcase.py:348` reads each link’s own rectangle and checks its size and containment. A collapsed link now fails the check recorded at `docs/reviews/04-consumers/D04-T02-s5.md:251`. Finding 8 concerns a separate change to the page before measurement.

5. **closed.** Firefox and WebKit results are recorded for the repaired candidate.  
   Class: browser-run-record  
   The implementation receipt is at `docs/reviews/04-consumers/D04-T02-s5.md:174`. The checkpoint at `docs/reviews/04-consumers/D04-T02-s5.md:255` records 88 passes in each browser on `e1a8a2d6`. These are the supplied run results.

6. **open, P2.** The checkpoint identifies the correct candidate, but the browser-test checkbox still overstates coverage. (recurring: completion, reconciliation 1, reconciliation 2)  
   Class: section-delivery-record  
   Path: The maintainer uses the completed checklist to decide whether to stamp the section.  
   Evidence: traced the implementation receipt at `docs/reviews/04-consumers/D04-T02-s5.md:252`, the candidate checkpoint at `docs/reviews/04-consumers/D04-T02-s5.md:255`, and the live receipt at `docs/reviews/04-consumers/D04-T02-s5.md:264`. Those repair the candidate mismatch. The checked browser obligation at `todo/04-consumers/TODO-02-repository-pages.md:225` still requires each test to fail without its rule. Finding 8 shows a case where the test itself restores the missing behaviour. The section retains its original promises. The open Commit item and Implementation Order row are correct under the stamp rule.

7. **closed.** Publication no longer rewrites a visible page during rollback.  
   Class: rollback-truncates-page  
   `tools/showcase.py:237` writes only inside the draft. A failed exchange at `tools/showcase.py:240` leaves the original directory in place. The interruption test at `tests/test_showcase.py:143` and its passing receipt at `docs/reviews/04-consumers/D04-T02-s5.md:253` cover the repair.

8. **P2.** The no-JavaScript test changes the stylesheet behaviour it needs to verify. (recurring: reconciliation 2)  
   Class: noscript-test-overrides-visibility  
   Path: A visitor with JavaScript disabled scrolls to a card whose contents a stylesheet regression keeps hidden.  
   Evidence: traced `tools/site/list.css:9` and `tests/test_showcase.py:344`. The shipped card uses `content-visibility: auto`. If that declaration changes to `hidden`, the test forces every card and section to `visible` before measuring the links at `tests/test_showcase.py:348`. The visitor gets no such override. Scrolling cards into view under the shipped CSS would exercise the visitor’s path and preserve the new link-size assertions.

LENS adversarial: clean  
LENS integration: clean  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
RECURRING: 3  
RECONCILIATION: gaps

## Redesign: catalogue-input-paths

Mechanism: the test set the value of a filter from the outside, because the menu of a select belongs to the browser and not to the page. So a field that never opened its menu passed, whatever the tap did. The test now taps the filter and reads that the page let the whole press through, in every browser. In Chromium it also reads that the menu is open (the state :open); Firefox and WebKit do not tell that here. The choice then has to filter the list, and what is left is downloaded by a tap and compared with the manifest.
Regression: tests/test_showcase.py::test_the_list_by_touch fails when a filter takes the focus and opens no menu, tried with a page whose selects refuse the press.

## Redesign: section-delivery-record

Mechanism: the ticks followed tests that arranged for themselves what a visitor needs: a value set from the outside, a card made visible by the test. A tick is now kept only for a journey that uses the page as it ships, and a planted fault in the page has to fail it. The checkpoint, both other browsers and the live receipt are taken on the candidate and carry its id.
Regression: tests/test_showcase.py::test_the_list_by_touch and tests/test_showcase.py::test_the_list_works_without_javascript, each tried with a fault in tools/site/ in place of one in the test.

- Implemented: gap 3, the tap opens the menu of each filter and the asset that is left is downloaded by touch, in 8e879738a506 at tests/test_showcase.py:406; pytest tests/test_showcase.py -k list_by_touch -> passed
- Implemented: gap 6, both ticked journeys use the page as it ships and a planted fault fails each, in 8e879738a506 at tests/test_showcase.py:354; pytest tests/test_showcase.py -k "list_by_touch or without_javascript" -> passed
- Implemented: gap 8, the test scrolls to each card with the style that ships, in 8e879738a506 at tests/test_showcase.py:354; pytest tests/test_showcase.py -k without_javascript -> passed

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

## Checkpoint on 5d06961c1f882575b7e402614f87227865ca02f7

- `python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_gallery.py tests/test_validate.py tests/test_repository.py tests/test_repo_drift.py tests/test_consumers.py` on 5d06961c1f882575b7e402614f87227865ca02f7, each file in a shard of https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51405724604 -> exit 0: 88, 7, 12, 46, 77, 61 and 31 passed
- `python3 tools/check.py` on the same, on the server -> exit 0: the pack equals its sources
- `python3 tools/showcase.py --check` on the same, on the server and here -> exit 0: no output, the pages equal their sources
- `python3 tools/repo_drift.py --check --report` on the same in https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51412180510 -> exit 0
- `tests/test_showcase.py` with Firefox in place of Chromium, in six parts, on the page of 2cef9395555d and the tests of 5d06961c1f88 -> exit 0: 14, 15, 15, 15, 15 and 14 passed, 88 in all. One part first ran on this computer under a load of about 30 and missed the 30 s for loading a page; the same part passed on the server.
- The same with WebKit -> exit 0: 14, 15, 15, 15, 15 and 14 passed, 88 in all. tools/site/, site/ and every tool that makes them are equal in the two commits.

## Live receipt on 5d06961c1f882575b7e402614f87227865ca02f7

- Main is 5d06961c1f882575b7e402614f87227865ca02f7, proved by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51405724571 and https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51405724604, and published by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51409571656. The suite on main itself is green too: https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51409571902.
- `python3 tools/repository.py --live` on 2026-12-23 at 20:51 SAST -> exit 0: "https://brand.impossibleos.co/ equals site/". `python3 tools/repo_drift.py --live` directly after it -> exit 0.
- The workflow Live site ran on that commit and is green: https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51412180510.

## Reconciliation review: astra (`gpt-6.2-astra` via `codex`)

- Writer: claude
- Writer model: claude-opus-5-6
- Run: 2026-12-23T19:06:23Z
- Candidate: 1fdaebda73cb05cc896e87a3f08290e4af83ebac
- Effort: low
- Lenses: adversarial, integration, plan-delivery, record
- Lines: 41
- Digest: ed6f754f5fea6440

1. **closed.** The two pages are published together.  
   Class: page-pair-replacement  
   The generator prepares the replacement directory before the single exchange at `tools/showcase.py:242`. A stop on either side leaves a complete pair. The passing interruption check is recorded at `docs/reviews/04-consumers/D04-T02-s5.md:249`.

2. **closed.** The first-load test checks the catalogue at desktop and phone widths.  
   Class: catalogue-first-load  
   Both cases open the catalogue and reject any wallpaper request at `tests/test_showcase.py:372`. The passing check is recorded at `docs/reviews/04-consumers/D04-T02-s5.md:171`.

3. **open, P2.** The touch test still bypasses the visitor’s choice. (recurring: completion, reconciliation 1, reconciliation 2, reconciliation 3)  
   Class: catalogue-input-paths  
   Path: A phone visitor opens either filter, chooses an option in the picker, and downloads a matching asset.  
   Evidence: traced `tests/test_showcase.py:414` and `tests/test_showcase.py:417`. The tap is real, and Chromium now confirms its picker opened. The test then presses Escape, blurs the control and applies the value through `select_option` at `tests/test_showcase.py:419`. All three browsers therefore bypass choosing an option in the open picker. The download at `tests/test_showcase.py:424` verifies the filtered result. A picker that opens but cannot accept the visitor’s choice can still pass, which is the outstanding obligation at `docs/reviews/04-consumers/D04-T02-s5.md:289`.

4. **closed.** The no-JavaScript test checks each card and both links as the visitor scrolls.  
   Class: noscript-card-reachability  
   The test checks link dimensions, containment and visibility at `tests/test_showcase.py:345`, then requires every manifest address to have been seen at `tests/test_showcase.py:366`. The implementation receipt is at `docs/reviews/04-consumers/D04-T02-s5.md:173`.

5. **closed.** The record identifies the Firefox and WebKit results.  
   Class: browser-run-record  
   `docs/reviews/04-consumers/D04-T02-s5.md:358` and `docs/reviews/04-consumers/D04-T02-s5.md:359` identify the page and test revisions, with 88 passing cases in each browser. Comparing `5d06961c` with `1fdaebda` showed changes only to review and phase-run records.

6. **open, P2.** The checked browser obligation still overstates touch coverage. (recurring: completion, reconciliation 1, reconciliation 2, reconciliation 3)  
   Class: section-delivery-record  
   Path: The maintainer relies on the checked browser obligation at `todo/04-consumers/TODO-02-repository-pages.md:225` when deciding whether to stamp.  
   Evidence: traced `docs/reviews/04-consumers/D04-T02-s5.md:331` and `docs/reviews/04-consumers/D04-T02-s5.md:335`. The record says both journeys exercise the page as shipped. The no-JavaScript journey now does. The touch journey still supplies both choices programmatically at `tests/test_showcase.py:421`. The passing checkpoint and live comparison establish separate obligations and do not exercise that missing action. The Commit checkbox at `todo/04-consumers/TODO-02-repository-pages.md:226` is correctly open pending stamp.

7. **closed.** Rollback no longer truncates a published page.  
   Class: rollback-truncates-page  
   A failed exchange at `tools/showcase.py:242` leaves the original directory in place. The passing interruption check is recorded at `docs/reviews/04-consumers/D04-T02-s5.md:253`.

8. **closed.** The no-JavaScript regression test preserves the shipped visibility rules.  
   Class: noscript-test-overrides-visibility  
   `tests/test_showcase.py:361` scrolls the page and draws the viewport before measuring the links. It no longer overrides card visibility. The passing repair is recorded at `docs/reviews/04-consumers/D04-T02-s5.md:336`.

LENS adversarial: clean  
LENS integration: clean  
LENS plan-delivery: findings  
LENS record: findings  
HIGHEST: P2  
RECURRING: 4  
RECONCILIATION: gaps

- Implemented: gap 3, the visitor taps each filter and types the choice and presses Enter in the open menu, in ad17fdc08aad at tests/test_showcase.py:406; pytest tests/test_showcase.py -k list_by_touch in Chromium, Firefox and WebKit -> passed
- Implemented: gap 6, the ticked journey by touch sets no value itself, in ad17fdc08aad at tests/test_showcase.py:406; pytest tests/test_showcase.py -k list_by_touch -> passed

Two faults were planted in tools/site/list.js, one at a time: a filter whose menu does not open, and choices that are switched off. Each failed the test in Chromium and in WebKit. In Firefox each failed on the server, and the repeat on this computer passed its time limit of 200 s, so that repeat says nothing.

## Checkpoint on ad17fdc08aaddca69179e34681118656aa40543f

- `python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_gallery.py tests/test_validate.py tests/test_repository.py tests/test_repo_drift.py tests/test_consumers.py` on ad17fdc08aaddca69179e34681118656aa40543f, each file in a shard of https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51419360841 -> exit 0: 88, 7, 12, 46, 77, 61 and 31 passed
- `python3 tools/check.py` on the same, on the server -> exit 0: Brand pack verified against 67eaf06b1b26b04e6faf1709c635d92136beafea: 387 icon drawings
- `python3 tools/showcase.py --check` on the same, on the server -> exit 0: no output, the pages equal their sources
- `python3 tools/repo_drift.py --check --report` on the same in https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51424982625 -> exit 0
- `tests/test_showcase.py -k list_by_touch`, the only test of that file that changed since both whole runs of 88 with Firefox and WebKit, on the server with Chromium, Firefox and WebKit -> exit 0: 1 passed in each. site/, tools/site/ and tools/showcase.py are equal to those of the whole runs.

## Live receipt on ad17fdc08aaddca69179e34681118656aa40543f

- Main is ad17fdc08aaddca69179e34681118656aa40543f, proved by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51419360866 and https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51419360841, and published by https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51424691522.
- `python3 tools/repository.py --live` on 2026-12-23 at 21:58 SAST -> exit 0: "https://brand.impossibleos.co/ equals site/". `python3 tools/repo_drift.py --live` at 22:08 -> exit 0: "everything equals its source".
- The workflow Live site ran on that commit and is green: https://github.com/rizonesoft/ImpossibleBrand/actions/runs/51424982625.
