---
schema_version: 1
id: repository-pages
domain: 04-consumers
status: active
title: "TODO-02 -- Repository Pages and Program Banners"
---

# TODO-02 -- Repository Pages and Program Banners

> **Goal:** Impossible Brand answers at https://brand.impossibleos.co with correct links, a README like the rest of the family and an About box that agrees with it, each program that asks has a light and a dark README banner, and a check finds and repairs what drifts.

> **Current state:** Measured 2026-12-22. `README.md` has a banner and three family links, and no badges or showcase. It links the gallery at its old GitHub address (`README.md:65`). The About box has a description and no website or topics. GitHub Pages has claimed brand.impossibleos.co and its DNS is set. `tools/identity.py` draws only this repository's own banners. Calculator, Minesweeper, Sudoku and Screensavers have an icon and no banner.

## Inputs

- The operator request of 2026-12-22, 20:53 SAST, which the watcher relayed: "give their repos the premium treatment like SDK, Fonts, Brand, and OS", with "drift detection and automatic repair". The brief is `.claude/overnight/watcher/operator-request-2026-12-22-program-pages.md` in the OS checkout. Everything in it after the quoted request is a proposal of the watcher, which the writer accepted for this file.
- Heliograph requests 1797965924284612-d6438d (Calculator), 1797966073507079-a21dbb (Minesweeper) and 1797966173762541-8dfa0b (Sudoku).
- The operator request of 2026-12-22, 21:00 SAST, which the watcher relayed: the glyphs get a public repository of their own, rizonesoft/Iodine, at iodine.impossibleos.co, with the same treatment.
- `tools/identity.py` and `identity/impossible-brand/`, the style of the family's banners.
- The kit for program sites and the family list belong to Impossible SDK. This file never edits another repository.

## Outcome

- Calculator, Minesweeper, Sudoku and Screensavers can each copy a light banner, a dark banner and a social preview from a named commit.
- Every link of this repository to itself uses https://brand.impossibleos.co, and the README, the About box and the gallery link the family.
- A changed fact, link, About box or live page is named by a check, and the generated parts are repaired without a person.

**Adjacency:** all=not-applicable (repository pages and pictures, with no program settings or user data)

**Adjacency rationale:** The banners and pages are delivered by commits and by the existing Pages workflow. The pack and its public names stay as they are.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Banners for the first four programs | D06 T02 §17 | [ ] |
| 2 | §4 | Icon and banners for Iodine | §1 | [ ] |
| 3 | §2 | README, address, badges and About box | §1, §4 | [ ] |
| 4 | §3 | Drift check and automatic repair | §2 | [ ] |

## 1. Banners for the first four programs

Three programs asked for README banners and the operator named a fourth. Each banner has the style of `identity/impossible-brand/`: the wallpaper, the name with its badge, one line on what the program does, its own approved icon, and a strip of six to nine pieces of the program: keys, tiles, cells or scenes. A new `tools/program_banners.py` holds the facts, the pieces and the record; the page, the browser and the replacement of files stay in `tools/identity.py`. The program's name stands in the badge after "Impossible", as Brand, SDK and Fonts do.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; the tool may be killed or the disk may fill between two files; input is this repository, six frames copied once from the public repository Screensavers, the lines the programs sent, whose text is data and never markup or a command, and one font file from fonts.gstatic.com, accepted only with the SHA-256 in `tools/identity.py`.

**Corrected 2026-12-22:** the plan review found that a blank piece, an interrupted run, markup in a line, a missing program, a consumer that sleeps, a wrong picture and the font host were not covered. The items below now name each.

**Build order:**

1. Let `page`, `shoot` and `publish` of `tools/identity.py` take another name, line, icon and folder. Done when: `python3 tools/brand_quality.py --render` reports the same pictures of Impossible Brand as before.
2. Write `tools/program_banners.py` and draw the four sets. Done when: `python3 tools/program_banners.py calculator` writes three pictures and every one reads on both page colours of GitHub at full size and at 800 px.
3. Hand them over. Done when: each request names the commit and the paths.

- [ ] Let `page`, `shoot` and `publish` in `tools/identity.py` take the name, the line, the icon, the strip, the number of pieces and the folder, with those of Impossible Brand as defaults, and record `docs/quality/brand.json` again. Done when: its `views` equal those of the commit before and `python3 tools/brand_quality.py --check` exits 0. The render needs the OS objects that `python3 tools/os_probe.py locate` finds and the pinned font. Without either it stops with a message and changes no file. Cheaper substitute: a copy of the renderer.
- [ ] Add the facts of the four programs to `design/program-banners.json`: name, line, icon key and strip, with the line that Sudoku sent and the facts that Minesweeper sent. Done when: a missing or empty field, an unknown icon, an unknown piece and an unknown scene each stop `tools/program_banners.py` with the program and the fault named, and a line with `<`, `&` or quotes shows as those characters. Cheaper substitute: text in the code.
- [ ] Add six scenes of 192 x 108 px to `identity/programs/screensavers/scenes/`, taken from `design/frames/` of rizonesoft/Screensavers, and name the commit and the files in `identity/programs/README.md`. Done when: each scene is named there with its source and hash, and no two scenes are equal. Cheaper substitute: invented scenes.
- [ ] Draw `banner-light.png`, `banner-dark.png` (2560 x 720) and `social-preview.png` (1280 x 640) under `identity/programs/<name>/` with `tools/program_banners.py`. Done when: a second run gives the same bytes, any strip of six to nine pieces draws, a piece that is clipped or that changes no pixel of the ground stops the run, and a failed render leaves every old picture. Cheaper substitute: a hand-made picture.
- [ ] Keep the hash of every picture and of all it was drawn from in `identity/programs/record.json`, and compare them with `python3 tools/program_banners.py --check`, which the test suite runs. Done when: a changed line, picture, record entry, missing picture or icon each fail with the program named, and a run that was killed between two files is found by the check and mended by the next run. Drawing one program keeps the records of the others. Cheaper substitute: a check of file dates.
- [ ] Test the four expected programs, the facts, literal text, the sizes, the record, the killed run and the failed render in `tests/test_identity.py`. Done when: each test fails without its rule. Cheaper substitute: a test that the files exist.
- [ ] Inspect the twelve pictures at full size and at 800 px on both page colours against the request, the approved icon, the strip and the source frames, record a verdict for each in `docs/quality/program-banners.md`, and show them on the canvas and the progress page named in the run file. Done when: both pages are read back with the pictures. Cheaper substitute: a list of paths.
- [ ] Once the commit is on `origin/main`, send each of the four programs an adoption request with `helio ask`, naming that commit, its paths in `identity/programs/` and the source of the art, and close the three requests with `helio done`. Done when: `helio` shows the four as sent and the three as done. Cheaper substitute: a note in the run file.
- [ ] Commit: `identity: draw README banners for the first four programs`

**Test checkpoint:** `python3 -m pytest -q tests/test_identity.py tests/test_brand_quality.py` exits 0 and `python3 tools/check.py` exits 0.

## 2. README, address, badges and About box

The site moved to its own address. The README has no badges and shows little of the art.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Build order:**

1. Move the links. Done when: no tracked page outside the records links the old address.
2. Finish `README.md`. Done when: badges, showcase, family links, status and licence are there and every link answers.
3. Set the About box. Done when: it is read back through the API.

- [ ] Move the links in `README.md`, `tools/gallery.html` and `docs/icons.md` to https://brand.impossibleos.co. Done when: a search for the old address finds only records in `docs/reviews/` and `docs/phase-runs/`. Cheaper substitute: trusting the redirect.
- [ ] Add badges for the tests, the pack version and the licence to `README.md`, each from a live source. Done when: each badge answers and agrees with GitHub. Cheaper substitute: typed numbers.
- [ ] Add a showcase of icons, cursors and wallpapers to `README.md`, made from the pack by a tool, for light and dark pages. Done when: a changed icon makes the picture stale in a test. Cheaper substitute: a screenshot.
- [ ] Link the family from `README.md` and `site/index.html`: OS, SDK, Fonts, Iodine and each program whose repository is public. Done when: every link answers and no private repository is named. Cheaper substitute: a list of all programs.
- [ ] Set the description, address and topics of the About box with `gh repo edit` from `design/repository.json`. Done when: `gh repo view` reads back the same values. Cheaper substitute: a click that nothing records.
- [ ] Commit: `docs: move to brand.impossibleos.co and finish the README`

**Test checkpoint:** `python3 -m pytest -q tests/test_gallery.py` exits 0 and `curl -fsS https://brand.impossibleos.co/icons.html` returns the bytes of `site/icons.html`.

## 3. Drift check and automatic repair

The operator asked for drift detection and automatic repair. The model is the live check of Impossible SDK and `verify_live.py` of the OS.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Build order:**

1. Write the check. Done when: each planted fault is named.
2. Write the repair and its schedule. Done when: a planted fault in a generated part is gone after one run.
3. Report what a machine cannot repair. Done when: a test run opens one issue and does not open a second.

- [ ] Add `tools/repo_drift.py`, which compares the generated parts of `README.md`, the links, the About box and the live site with their sources. Done when: it names each difference and tells an unreachable server from a wrong page. Cheaper substitute: a check of status 200.
- [ ] Read the family list of Impossible SDK when it is published, and keep the last good copy in `design/family.json`. Done when: a broken or unreachable list leaves the copy as it was and says so. Cheaper substitute: an empty list.
- [ ] Add `.github/workflows/site-live.yml`, which runs the check on a schedule, regenerates generated parts only, publishes again and compares the live copy byte for byte. Done when: a planted fault is repaired by one run. Cheaper substitute: a red mark that waits for a person.
- [ ] Open one GitHub issue from `tools/repo_drift.py` for each fault in prose. Done when: a second run updates that issue. Cheaper substitute: a new issue each day.
- [ ] Test each fault in `tests/test_repo_drift.py`: a stale part, a dead link, a changed About box, an old live page and an unreachable server. Done when: each test fails without its rule. Cheaper substitute: a run against the live site only.
- [ ] Commit: `site: find and repair drift of the README, About box and live site`

**Test checkpoint:** `python3 -m pytest -q tests/test_repo_drift.py` exits 0 and `python3 tools/repo_drift.py --check` exits 0.

## 4. Icon and banners for Iodine

Iodine, the icon font of Impossible Fonts, gets a public repository of its own. Until its art exists the OS logo stands in there. The icon and the banners follow the style of the ones of Impossible Fonts.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Build order:**

1. Read the identity of Impossible Fonts in its public repository. Done when: the run file names the commit and what its icon and banners share.
2. Draw the icon and render the set. Done when: it reads at 16 px and beside the icon of Fonts on both grounds.
3. Hand it over. Done when: the owner of Iodine has the commit and the paths.

- [ ] Draw `identity/iodine/icon/icon.svg` and a bolder `icon-small.svg` for 64 px and below, from an original glyph of Iodine. Done when: the outline stays clear at 16, 24 and 48 px on both grounds and differs from the icon of Fonts. Cheaper substitute: the Fonts icon in another colour.
- [ ] Render `icon.ico`, the PNG sizes, `banner-light.png`, `banner-dark.png` and `social-preview.png` in `identity/iodine/` with `tools/program_banners.py`. Done when: a second run gives the same pictures and a failed render leaves the old ones. Cheaper substitute: a hand-made picture.
- [ ] Extend `tests/test_identity.py` to the Iodine set. Done when: a changed source without a new render fails. Cheaper substitute: a test that the files exist.
- [ ] Show the icon and both banners on the canvas and the progress page named in the run file. Done when: both pages are read back with them. Cheaper substitute: a list of paths.
- [ ] Tell the owner of Iodine through Heliograph, with the commit and the paths in `identity/iodine/`. Done when: `helio` shows the message as sent. Cheaper substitute: a note in the run file.
- [ ] Commit: `identity: draw the icon and banners of Iodine`

**Test checkpoint:** `python3 -m pytest -q tests/test_identity.py` exits 0 and `python3 tools/check.py` exits 0.

## Verification

Read https://brand.impossibleos.co, the README on GitHub and the About box, and compare each with its source. Run the drift check once with a planted fault.
