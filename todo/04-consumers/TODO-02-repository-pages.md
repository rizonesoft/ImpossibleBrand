---
schema_version: 1
id: repository-pages
domain: 04-consumers
status: active
title: "TODO-02 -- Repository Pages and Program Banners"
---

# TODO-02 -- Repository Pages and Program Banners

> **Goal:** Impossible Brand answers at https://brand.impossibleos.co with every asset on show and correct links, a README like the rest of the family and an About box that agrees with it, each program that asks has a light and a dark README banner, and a check finds and repairs what drifts.

> **Current state:** Measured 2026-12-22. `README.md` has a banner and three family links, and no badges or showcase. It links the gallery at its old GitHub address (`README.md:65`). The About box has a description and no website or topics. GitHub Pages has claimed brand.impossibleos.co and its DNS is set. `tools/identity.py` draws only this repository's own banners. Calculator, Minesweeper, Sudoku and Screensavers have an icon and no banner.

## Inputs

- The operator request of 2026-12-22, 20:53 SAST, which the watcher relayed: "give their repos the premium treatment like SDK, Fonts, Brand, and OS", with "drift detection and automatic repair". The brief is `.claude/overnight/watcher/operator-request-2026-12-22-program-pages.md` in the OS checkout. Everything in it after the quoted request is a proposal of the watcher, which the writer accepted for this file.
- Heliograph requests 1797965924284612-d6438d (Calculator), 1797966073507079-a21dbb (Minesweeper) and 1797966173762541-8dfa0b (Sudoku).
- The operator request of 2026-12-22, 21:00 SAST, which the watcher relayed: the glyphs get a public repository of their own, rizonesoft/Iodine, at iodine.impossibleos.co, with the same treatment.
- `tools/identity.py` and `identity/impossible-brand/`, the style of the family's banners.
- The operator request of 2026-12-22, 21:57 SAST, which the watcher relayed: "its GitHub pages should showcase all the assets in a clever way with drift detection and repair for all assets", for Brand, Fonts, Screensavers and Iodine. The brief is `.claude/overnight/watcher/operator-request-2026-12-22-asset-showcases.md` in the OS checkout. The desktop one can touch and the searchable list are proposals of the watcher, which the writer accepted for sections 5 and 6 and the wider section 3. The pages of the other three belong to their own repositories.
- The operator request of 2026-12-22, 22:03 SAST, which the watcher relayed: "between the repos, like Fonts, Brand, SDK, Iodine, Apps, etc., everything should be kept in sync, and there should be no drift ... We also need to implement mechanisms for doc and GitHub pages drift." The brief is `.claude/overnight/watcher/operator-request-2026-12-22-family-sync.md` in the OS checkout. The map `family.json` and the tool `family_sync.py` belong to Impossible SDK, a proposal of the watcher which the writer accepted. The rows and guides of this repository are section 7.
- The kit for program sites and the family list belong to Impossible SDK. This file never edits another repository.

## Outcome

- Calculator, Minesweeper, Sudoku and Screensavers can each copy a light banner, a dark banner and a social preview from a named commit.
- Every link of this repository to itself uses https://brand.impossibleos.co, and the README, the About box and the gallery link the family.
- https://brand.impossibleos.co shows every asset of `pack/manifest.json` in use on a desktop one can touch and in a searchable list with an address for each.
- Every copy that another repository takes from Brand has a row, a copy that falls behind is reported to its owner, and a guide whose sources changed is named.
- A changed fact, link, About box, asset copy or live page is named by a check, and the generated parts are repaired without a person.

**Adjacency:** all=not-applicable (repository pages and pictures, with no program settings or user data)

**Adjacency rationale:** The banners and pages are delivered by commits and by the existing Pages workflow. The pack and its public names stay as they are.

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Banners for the first four programs | D06 T02 §17 | [x] |
| 2 | §4 | Icon and banners for Iodine | §1 | [x] |
| 3 | §2 | README, address, badges and About box | §1, §4 | [x] |
| 4 | §5 | Searchable list of every asset | §2 | [x] |
| 5 | §6 | A desktop one can touch | §5 | [x] |
| 6 | §3 | Drift check and repair for every asset | §2, §5, §6 | [x] |
| 7 | §7 | Rows of the family map and stale guides | §3 | [x] |
| 8 | §8 | Entrance to the family, and a record of the live website | §7 | [x] |
| 9 | §9 | Pictures of the screensavers from their own website | §8 | [x] |
| 10 | §11 | Owner of the art in each row of the consumers | §9 | [x] |
| 11 | §10 | Brand without the art that moved | §8, §9, §11 | [ ] |

## 1. Banners for the first four programs

> **Started:** 2026-12-22T22:11:38Z

Three programs asked for README banners and the operator named a fourth. Each banner has the style of `identity/impossible-brand/`: the wallpaper, the name with its badge, one line on what the program does, its own approved icon, and a strip of six to nine pieces of the program: keys, tiles, cells or scenes. A new `tools/program_banners.py` holds the facts, the pieces and the record; the page, the browser and the replacement of files stay in `tools/identity.py`. The program's name stands in the badge after "Impossible", as Brand, SDK and Fonts do.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Corrected 2026-12-22:** the plan review found that a blank piece, an interrupted run, markup in a line, a missing program, a consumer that sleeps, a wrong picture and the font host were not covered. The items below now name each.

**Corrected 2026-12-22:** the pictures and their guide `docs/program-banners.md` went to main first, as 5c4bd87, because the operator asked for them at once (relayed by the watcher). The record moved from `identity/programs/` to `docs/quality/program-banners.json`: every file under `identity/` is an asset of the pack, and the record is evidence. The tool draws the same bytes as those pictures.

**Corrected 2026-12-23:** the watcher found small text in a fallback font (Heliograph 1797978123842107-d3f412). The page asked for Segoe UI, which this machine does not have, so the lines and the root sign of Calculator were drawn in DejaVu Sans, in Impossible Brand's own banners too. All text is now in Plus Jakarta Sans, any other font stops the render, and all fifteen pictures are drawn again. The build at 58a297a had left the views of Impossible Brand as they were, as the first item asks; this repair changes them on purpose.

**Build order:**

1. Let `page`, `shoot` and `publish` of `tools/identity.py` take another name, line, icon and folder. Done when: `python3 tools/brand_quality.py --render` reports the same pictures of Impossible Brand as before.
2. Write `tools/program_banners.py` and draw the four sets. Done when: `python3 tools/program_banners.py calculator` writes three pictures and every one reads on both page colours of GitHub at full size and at 800 px.
3. Hand them over. Done when: each request names the commit and the paths.

- [x] Let `page`, `shoot` and `publish` in `tools/identity.py` take the name, the line, the icon, the strip, the number of pieces and the folder, with those of Impossible Brand as defaults, and record `docs/quality/brand.json` again. Done when: its `views` equal those of the commit before and `python3 tools/brand_quality.py --check` exits 0. The render needs the OS objects that `python3 tools/os_probe.py locate` finds and the pinned font. Without either it stops with a message and changes no file. Cheaper substitute: a copy of the renderer.
- [x] Add the facts of the four programs to `design/program-banners.json`: name, line, icon key and strip, with the line that Sudoku sent and the facts that Minesweeper sent. Done when: a missing or empty field, an unknown icon, an unknown piece and an unknown scene each stop `tools/program_banners.py` with the program and the fault named, and a line with `<`, `&` or quotes shows as those characters. Cheaper substitute: text in the code.
- [x] Add six scenes of 192 x 108 px to `identity/programs/screensavers/scenes/`, taken from `design/frames/` of rizonesoft/Screensavers, and name the commit and the files in `docs/program-banners.md`. Done when: each scene is named there with its source and hash, and no two scenes are equal. Cheaper substitute: invented scenes.
- [x] Draw `banner-light.png`, `banner-dark.png` (2560 x 720) and `social-preview.png` (1280 x 640) under `identity/programs/<name>/` with `tools/program_banners.py`. Done when: a second run gives the same bytes, any strip of six to nine pieces draws, a piece that is clipped or that changes no pixel of the ground stops the run, and a failed render leaves every old picture. Cheaper substitute: a hand-made picture.
- [x] Keep the hash of every picture and of all it was drawn from in `docs/quality/program-banners.json`, and compare them with `python3 tools/program_banners.py --check`, which the test suite runs. Done when: a changed line, picture, record entry, missing picture or icon each fail with the program named, and a run that was killed between two files is found by the check and mended by the next run. Drawing one program keeps the records of the others. Cheaper substitute: a check of file dates.
- [x] Test the four expected programs, the facts, literal text, the sizes, the record, the killed run and the failed render in `tests/test_identity.py`. Done when: each test fails without its rule. Cheaper substitute: a test that the files exist.
- [x] Inspect the twelve pictures at full size and at 800 px on both page colours against the request, the approved icon, the strip and the source frames, record a verdict for each in `docs/quality/program-banners.md`, and show them on the canvas and the progress page named in the run file. Done when: both pages are read back with the pictures. Cheaper substitute: a list of paths.
- [x] Once the commit is on `origin/main`, send each of the four programs an adoption request with `helio ask`, naming that commit, its paths in `identity/programs/` and the source of the art, and close the three requests with `helio done`. Done when: `helio` shows the four as sent and the three as done. Cheaper substitute: a note in the run file.
- [x] Commit: `identity: draw README banners for the first four programs`

**Test checkpoint:** `python3 -m pytest -q tests/test_identity.py tests/test_brand_quality.py` exits 0 and `python3 tools/check.py` exits 0.

> **Verified:** 2026-12-23 | §1 | 0c78f1d1f3c3ccdbfbf3e80a7cd392e330f360ae
> **Review:** `docs/reviews/d04-t02-s1.json`

## 2. README, address, badges and About box

> **Started:** 2026-12-23T00:47:15Z

The site moved to its own address. The README has no badges and shows little of the art.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command.

**Corrected 2026-12-23:** before its plan review, against the repository of today. Only `README.md` still links the old address. The family links come from one list, `design/family.json`, in the shape that rizonesoft/Iodine uses, because Impossible SDK has not published its own list yet; section 7 moves to that one. The request of Iodine for its link (Heliograph 1797977977037845-a0efa2) belongs here. The website is changed through `tools/gallery.py`, which writes it, and `site/index.html` only forwards to the gallery, so the links stand in the header of `site/icons.html`. Status and licence were asked for in the build order and had no item.

**Corrected 2026-12-23:** the plan review found nine gaps: a public program that the list leaves out, writes that stop halfway, an old live page, which art the showcase holds, which picture a theme loads, a live badge of another source, replies without a bound, a half-taken About box, and a message to Iodine that wakes it. The items below name each.

**Build order:**

1. Write the lists `design/family.json` and `design/repository.json` and the tool `tools/repository.py` that reads them. Done when: a wrong entry stops the tool with the entry named.
2. Draw the showcase and finish `README.md`. Done when: badges, showcase, family links, status and licence are there and `python3 tools/repository.py --links` reports that every address answers.
3. Set the About box, publish and read both back. Done when: `python3 tools/repository.py --about` reports equality and `python3 tools/repository.py --live` reports that the published root and gallery equal `site/`.

- [x] Link the gallery at https://brand.impossibleos.co in `README.md`. Done when: a test finds the old address in none of `README.md`, `docs/icons.md`, `tools/gallery.html`, `site/index.html` and `site/icons.html`. Cheaper substitute: trusting the redirect.
- [x] List the family in `design/family.json`: OS, SDK, Fonts, Iodine, and each program in `consumers.json` whose repository is public. Write the links between two marks of `README.md` with `python3 tools/repository.py`, and into `site/icons.html` with `tools/gallery.py`. Done when: a name with markup, an address that is not https and a repository outside rizonesoft are each refused, a list changed without a new README fails `--check`, a README without its marks is refused, and README.md is replaced whole, so that a run that stops leaves the old one with every byte outside the marks. A test compares the exact names and addresses in both places. Cheaper substitute: links typed twice.
- [x] Ask every https address of `README.md` and `design/family.json` with `python3 tools/repository.py --links`, twice at most and 30 s each, and ask GitHub which program of `consumers.json` is public. Done when: a dead or slow address, a reply from another host, a refusal for too many requests, a listed private repository and a public program that is not listed each fail by name. The login of GitHub goes to `gh` alone. It needs the network, so the suite tests it with stand-ins. Cheaper substitute: a click on each.
- [x] Add badges for the tests, the site, the pack version and the licence to `README.md`, each from GitHub or from a shields.io address that reads GitHub. Done when: a test holds the exact workflow or repository of each, and `--links` fails when the shown pack version is not the newest tag, or the licence is not the one GitHub names. Cheaper substitute: typed numbers.
- [x] Draw `docs/images/showcase-light.webp` and `showcase-dark.webp` from the pack with `python3 tools/readme_picture.py`: every icon, twenty named cursors of the Windows 11 theme and the wallpapers of its own theme. Identity files stand in the banner and on the website instead. Keep the hashes of the pictures and of all they were drawn from in `docs/quality/readme-picture.json`, written last. Done when: a changed icon, cursor or wallpaper fails `--check`, which the suite runs, a clipped or missing picture stops the run, each file stands in the page once by its bytes, a failed run leaves the old pictures, and a run that stops between the two is found by `--check` and mended by the next. Cheaper substitute: a screenshot.
- [x] Open `README.md` with what the art is, the gallery, the showcase, the status and how to use the art, with the licence named, before the reference for maintainers. Done when: a browser test at 1280 and 390 px finds the banner and the showcase of the right theme, decoded, unclipped and with a description, the page is looked at in both themes, and every statement is true of the repository today. Cheaper substitute: a paragraph on top.
- [x] Set the description, address and topics of the About box from `design/repository.json` with `python3 tools/repository.py --about`. Done when: a test holds the repository and the address, the tool reads the same three back through the API, and a field that GitHub did not take is named, so that a second run sets it. Cheaper substitute: a click that nothing records.
- [x] Test the lists, the marks, the links, the badges, the showcase and the About box in `tests/test_repository.py`. Done when: each test fails without its rule. Cheaper substitute: a test that the files exist.
- [x] Once `--live` passes, close the request of Iodine with `helio done` and tell `impossible/iodine` with `helio ask`, naming the commit and the address. Done when: `helio` shows the request as done and the message as sent. Cheaper substitute: a note in the run file.
- [x] Commit: `docs: move to brand.impossibleos.co and finish the README`

**Test checkpoint:** `python3 -m pytest -q tests/test_repository.py tests/test_gallery.py` exits 0, `python3 tools/repository.py --links` exits 0, and after the push `python3 tools/repository.py --live` exits 0.

> **Verified:** 2026-12-23 | §2 | 48108e230d5662552ac2a6d418c1b3128ed1c460
> **Review:** `docs/reviews/d04-t02-s2.json`

## 3. Drift check and repair for every asset

> **Started:** 2026-12-23T06:23:25Z

The operator asked for drift detection and automatic repair, on 2026-12-22 at 21:57 for all assets. The model is the live check of Impossible SDK (`.github/workflows/site-live.yml`, `tools/site/live.py` there) and `verify_live.py` of the OS.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging, and one run of the workflow at a time; tracked regular files only; a run may stop at any point and the next one starts afresh, as the tool keeps no state of its own; input is this repository, the GitHub API, and pages, pictures and lists of the family over HTTPS, whose text is data and never a command or an address of another host.

**Corrected 2026-12-23:** the website has no copy of an asset in git any more: `tools/showcase.py --out FOLDER` (section 5) makes it at publication, so the live copy is compared with a website that is made now. The family list of Impossible SDK is `site/family.json` on its main. The symbols of the Iodine banners come from Impossible SDK, which also gives them to Iodine, so they are compared there. The scenes and names of Screensavers equal its `origin/main` at 6241f15, byte for byte. A generated part that is tracked in git is not committed by the workflow: every commit on main is proved by the whole suite first (`scripts/prove.py`), and the tests refuse a commit with an old one, so such a part can only fall behind another repository, and the issue then names the one command that makes it again. A full disk and a lost reply of GitHub are in scope too. The only files that the tools write are `design/family.json` and `README.md`, each whole or not at all.

**Build order:**

1. Write the check. Done when: each planted fault is named with its place and its repair.
2. Write the repair and its schedule. Done when: a planted old copy on the live side is published again and read back.
3. Report what a machine cannot repair. Done when: a test run opens one issue and does not open a second.

- [x] Write `tools/repo_drift.py --check`: every asset of `pack/manifest.json` by its digest, every built file through `tools/check.py`, `README.md`, its pictures, the pages of `site/` and the banners through the `--check` of their tools, the links and the About box. Done when: a planted fault in one icon, cursor, wallpaper and identity file, in a generated part, a link and each field of the About box is each named with its place and its repair, the value and the wanted value of the field with it, and nothing is written, to GitHub neither, also when the login may write. Cheaper substitute: the icons alone, or a comparison of counts.
- [x] Write `tools/repo_drift.py --live [--wait MINUTES]`: every file of a website that `tools/showcase.py --out` makes now, against the file at the address of `design/repository.json`, by digest. Done when: an old and a missing file of each kind of asset is named, a server that does not answer or asks for a slower pace is told from a wrong page and exits 3, and `--wait` asks again for the files that differed and passes only after one complete comparison without a fault. Cheaper substitute: a check of status 200.
- [x] Keep sources out of every repair in `tools/repo_drift.py`. Done when: a planted fault in a source changes no file and is reported with the name of the asset. Cheaper substitute: a repair that restores the source from its copy.
- [x] Read `site/family.json` of Impossible SDK in `tools/repository.py --family` into `design/family.json`: each member by its repository, with `site` as its address or else `repository`, and the programs that only this repository lists stay. An address is on GitHub under rizonesoft or on a host of impossibleos.co. Done when: the present list of Impossible SDK gives a file that the README is made from, a second run changes no byte, a program without a website gets its GitHub address, no repository stands twice, a broken, unreachable or incomplete list, an address on another host, a redirect to one and a failed write leave the file as it was and say so, a disallowed address is never asked, and `tools/repo_drift.py` names a member that differs. Cheaper substitute: a list that is typed again.
- [x] Compare the six scenes with `design/frames/` of rizonesoft/Screensavers and the fifteen symbols and code points with `icons/` of rizonesoft/ImpossibleSDK, at their main, from the digests in `docs/program-banners.md`. Done when: a changed scene, symbol or code point is reported with its address, and a missing row stops the check. Cheaper substitute: the digests of our own copies.
- [x] Add `tools/repo_drift.py --repair`: `--live`, and where it differs one start of `pages.yml`, then a wait of 20 minutes at most until the live copy is right. Done when: tests of the command show one start and a complete read-back for a difference, no start for a server that does not answer or a main that moved on, and exit code 1 for a refused start and a difference that stays. Cheaper substitute: a red mark that waits for a person.
- [x] Add `.github/workflows/site-live.yml`: every six hours, after a publication that is under way, `--repair`, and then `--check --report` whatever the first said. Done when: a test holds the schedule, the permissions, the order, the condition of the report and the pinned packages, and one run on GitHub ends green after the push. Cheaper substitute: a red mark that waits for a person.
- [x] Open one GitHub issue from `tools/repo_drift.py --check --report` for each place with a fault that needs a person. A mark in the text of an issue, with the place, says that it is the one of this tool. Done when: a second run updates that issue, also when the reply to the first was lost, a run without the fault closes that one alone, an issue of a person with the same title stays as it is, and a run in which a server did not answer closes none. Cheaper substitute: a new issue each day.
- [x] Test each fault in `tests/test_repo_drift.py`: a changed asset of each kind, a stale part, a dead link, a changed About box, an old and a missing live file, an unreachable and a busy server, a second publication during the wait, a changed scene, symbol and code point, and the life of an issue. Done when: each test fails without its rule. Cheaper substitute: a run against the live site only.
- [x] Commit: `site: find and repair drift of the README, About box and live site`

**Test checkpoint:** `python3 -m pytest -q tests/test_repo_drift.py tests/test_repository.py` exits 0, and after the push `python3 tools/repo_drift.py --check` and `python3 tools/repo_drift.py --live` exit 0.

> **Verified:** 2026-12-24 | §3 | 1fdaebda73cb05cc896e87a3f08290e4af83ebac
> **Review:** `docs/reviews/d04-t02-s3.json`

## 4. Icon and banners for Iodine

> **Started:** 2026-12-23T00:20Z

**Corrected 2026-12-23:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-23T00:19:43Z; its review chain is kept as `docs/reviews/04-consumers/D04-T02-s4-chain1.md`.

Iodine, the icon font of Impossible Fonts, gets a public repository of its own. Until its art exists the OS logo stands in there. The icon and the banners follow the style of the ones of Impossible Fonts.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; input is this repository, the GitHub API and pages of the family, whose text is data and never a command, and one font file of fonts.gstatic.com, held to its digest. A run may stop at any point, and a disk may be full.

**Corrected 2026-12-22:** `identity/iodine/` became `identity/programs/iodine/`, beside the pictures of the other programs, so that one tool and one record cover them. The house of the icon is the Home symbol of Iodine, and the banner shows real symbols copied from its repository.

**Corrected 2026-12-23:** the pictures are on main since 5c4bd87 and 56f9265, because the operator wanted them everywhere first. Home comes from Impossible SDK at b0392d9d, the house with a true point. What is left is the tool that draws them, its facts, its record and its tests. The first plan review (`docs/reviews/04-consumers/D04-T02-s4-chain1.md`) found nine gaps, and the section is planned again with the font host in its threat model.

**Corrected 2026-12-23:** the canvas shows the icon as `icon/icon.svg` and `icon/icon-small.svg`, and the progress page as `png/icon-16.png`, `png/icon-24.png` and `png/icon-48.png`. The item said `png/icon-256.png` for both. The digests of those files are what is compared. The symbols come from Impossible SDK, where Iodine takes them too. **Corrected 2026-12-23:** all fifteen come from Impossible SDK at 1756caaa. They are the same bytes there and at b0392d9d. rizonesoft/Iodine at 2229485 has thirteen of them, because Home and Save were drawn again since, and its older Save must not come back.

**Build order:**

1. Read the identity of Impossible Fonts in its public repository. Done when: the run file names the commit and what its icon and banners share.
2. Draw the icon and render the set. Done when: it reads at 16 px and beside the icon of Fonts on both grounds.
3. Hand it over. Done when: the owner of Iodine has the commit and the paths.

- [x] Draw `identity/programs/iodine/icon/icon.svg` and a bolder `icon-small.svg` for 64 px and below, from the Home symbol in `symbols/Home.svg`. Done when: the outline stays clear at 16, 24 and 48 px on both grounds and differs from the icon of Fonts, and `icon-small.svg` is the source of every size up to 64 px. Cheaper substitute: the Fonts icon in another colour.
- [x] Copy fifteen symbols to `identity/programs/iodine/symbols/`: Home from Impossible SDK at b0392d9d and the others from rizonesoft/Iodine at 2229485, and list the name, style, code point and digest of each in `docs/program-banners.md`. Done when: each copy equals its source at that commit by its bytes, a test holds the facts and the files to that list, a name that is a path, another style, and a drawing with a script, a link or a style are refused before a file is replaced, and the banner shows all three styles. Cheaper substitute: invented symbols. **Corrected 2026-12-23:** all fifteen come from Impossible SDK at 1756caaa. They are the same bytes there and at b0392d9d. rizonesoft/Iodine at 2229485 has thirteen of them, because Home and Save were drawn again since, and its older Save must not come back.
- [x] Render `icon.ico`, `png/icon-<n>.png` at 16, 20, 24, 32, 48, 64, 128 and 256 px, `banner-light.png`, `banner-dark.png` and `social-preview.png` in `identity/programs/iodine/` with `tools/program_banners.py` from facts in `design/program-banners.json`, whose icon may stand beside the banners and whose strip may be fifteen cards. Done when: a render into an empty folder gives the pictures of the repository, the four other programs keep their pictures and rules, `python3 tools/program_banners.py iodine` and the run for all both work, a second run gives the same pictures, a render, a picture or a record that cannot be written or replaced leaves the old pictures and the old record, and `--check` names Iodine after a run that stopped half way or a missing or changed icon file, which the next run mends. A font that does not answer or has another digest stops the run before a file is replaced. Cheaper substitute: a hand-made picture.
- [x] Extend `tests/test_identity.py` to the Iodine set. Done when: a changed icon source, symbol or fact without a new render fails by name, a changed symbol changes the pixels of its own card, each card in all three pictures holds its symbol, name and code point inside its edge, a card without its symbol stops the run, and each PNG and each frame of `icon.ico` (16, 20, 24, 32, 40, 48, 64, 96, 128 and 256 px) equals the drawing for its size. Cheaper substitute: a test that the files exist.
- [x] Show the icon and both banners on the canvas and the progress page named in the run file. Done when: the files of both pages are read back and equal, by digest, the pictures of the repository: the banners scaled to 1440 x 405, and the icon as `png/icon-256.png`. Cheaper substitute: a list of paths.
- [x] Ask `impossible/iodine` with `helio ask` to take the paths in `identity/programs/iodine/`. Done when: `helio show` gives a request that names a commit of `origin/main` with the present pictures. Cheaper substitute: a note in the run file.
- [x] Commit: `identity: draw the icon and banners of Iodine`

**Test checkpoint:** `python3 -m pytest -q tests/test_identity.py` exits 0 and `python3 tools/check.py` exits 0.

> **Verified:** 2026-12-23 | §4 | 40182d5e393ace072d3510a9bc2ea67c3f25b30c
> **Review:** `docs/reviews/d04-t02-s4.json`

## 5. Searchable list of every asset

> **Started:** 2026-12-23T20:14Z

**Corrected 2026-12-23:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-23T04:13:45Z; its review chain is kept as `docs/reviews/04-consumers/D04-T02-s5-chain1.md`.

The gallery shows the icons alone. The site also has to show the cursors, wallpapers and identity files, and every asset has to be found by name and have an address. The list comes from `pack/manifest.json`, so no count is typed.

**Phase:** 2
**Needs:** none
**Surface:** yes
**Fidelity:** the look of `site/icons.html`: the Windows 11 look of the OS docs site, local system fonts, light and dark.
**Job:** find any asset, see it at its true size, and take it with its licence.
**Treatment:** one card for each asset, grouped by kind, with a preview, its sizes, its licence and a download.
**Chrome:** search, filter by kind, filter by cursor theme, light and dark, reset, count of results.
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; visitors with a current Chromium, Firefox or Safari, on a phone, by keyboard, with a screen reader or with JavaScript off; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; a run may stop at any point, and a disk may be full; input is this repository, the Python packages that `.github/workflows/pages.yml` pins, and in the browser the address, the fields and `localStorage`, whose text is data and never markup. The page loads nothing from another host.

**Corrected 2026-12-23:** the copy of the pack is made when the site is published and is not committed, because 77 MB would be stored twice. `tools/showcase.py --out FOLDER` makes the whole site with `pack/` in it, and `.github/workflows/pages.yml` publishes that folder. The script of the page is `tools/site/list.js`, beside its templates. `tools/showcase.py` owns `site/index.html` and `site/assets.html`; `tools/gallery.py` owns `site/icons.html` and asks it for the two others, so that one command makes and one check holds all three.

**Build order:**

1. Generate the list. Done when: each entry of the manifest has one card and one address.
2. Add search, filters and downloads. Done when: each works by keyboard and touch.
3. Prove it. Done when: a missing asset and an extra card each fail the check.

- [x] Write `tools/showcase.py`, which makes `site/assets.html` from `pack/manifest.json`. Done when: the set of cards equals the set of assets in both directions, a planted asset without a card, or a card without an asset, stops it, a run that fails leaves the old page, and a run of the gallery keeps the pages of this tool. Cheaper substitute: a typed list or count.
- [x] Give each card in `site/assets.html` an address of kind, theme and name. Done when: no two assets share an address, the title of each card links to its own, and opening the address of one icon, cursor, wallpaper and identity file shows that card in view and focused, also when a filter hid it. Cheaper substitute: one address for each kind.
- [x] Show previews from files in `pack/` beside the page, made by `tools/showcase.py --out FOLDER`: each file of the manifest with its digest, icons at 16 to 256 px, cursors with their hot spot, wallpapers as small copies that open the original, and the two HTML sources of the wordmark by their PNG. Done when: a source that differs from the manifest stops the run, `tools/check.py` names an old page, every file that a page names is in the folder, a folder that exists is refused and an unfinished one never gets its name, the shown sizes and click points equal the manifest and the drawings, and the first view loads no full wallpaper. Cheaper substitute: every file in the page. **Corrected 2026-12-23:** the picture of an icon opens the window of section 6 with every size at the true pixels of the screen, the preview of an HTML source opens its PNG, for that source asks another host for a font, and the next run takes away what a killed run left beside the folder and nothing else.
- [x] Add search, the two filters, reset and the count in `tools/site/list.js`. Done when: a browser test finds one asset of each kind by name, each filter, the reset and the count are checked by the cards they show, a theme sets the kind to cursors and another kind clears the theme, the choice stays in the address, the focus goes to the search after a reset, text with markup stays text, a wrong value in the address shows the whole list, and an empty result offers to clear the filters. Cheaper substitute: the search of the browser. **Corrected 2026-12-23:** a wrong value clears all three fields, and a card that a choice hides leaves the address, so that a reload shows the same fields, count and cards.
- [x] Link the download and the licence of each asset in `site/assets.html`. Done when: each asset link gives the bytes of the manifest digest, and each licence link gives the bytes of the licence file that the manifest names for its theme. Cheaper substitute: one link to the repository. **Corrected 2026-12-23:** each drawing of an icon for 16 and 24 px has a link of its own, with the bytes of its digest.
- [x] Publish the folder of `tools/showcase.py --out` in `.github/workflows/pages.yml`, with pinned packages. Done when: `tests/test_pages.py` holds that the published folder is the one that was made, and after the push the live page has the bytes of `site/assets.html` and one file of each kind has the digest of the manifest. Cheaper substitute: a second copy in the repository.
- [x] Keep `site/icons.html` at its address, link it from the list, and name the list in `site/index.html`. Done when: both addresses answer and each links the other. Cheaper substitute: a page that replaces the gallery.
- [x] Add one button for light and dark in `tools/site/look.js`, for this page and the desktop. Done when: it follows the system until it is pressed, keeps the choice over a reload, follows the system again when it is pressed back, and works without storage. Cheaper substitute: the setting of the system alone.
- [x] Test the page in `tests/test_showcase.py`: light, dark, 320 px wide, keyboard alone, labels for a screen reader, no JavaScript with every card, download and licence and without the dead form, reduced motion, and no request to another host. Done when: each test fails without its rule, and one run in Firefox and in WebKit is recorded in the review record. Cheaper substitute: a test that the file exists. **Corrected 2026-12-23:** the run in Firefox and in WebKit is the whole file with `SHOWCASE_BROWSER=firefox` and `SHOWCASE_BROWSER=webkit`, each without a failure, after `python3 -m playwright install firefox webkit`.
- [x] Commit: `site: list every asset of the pack`

**Test checkpoint:** `python3 tools/showcase.py --check` exits 0, `python3 -m pytest -q tests/test_showcase.py tests/test_gallery.py tests/test_pages.py` exits 0 and `python3 tools/check.py` exits 0.

> **Verified:** 2026-12-24 | §5 | ac277bb3b31c2f256d12e14655354fd790a916d2
> **Review:** `docs/reviews/d04-t02-s5.json`

## 6. A desktop one can touch

> **Started:** 2026-12-23T20:14Z

**Corrected 2026-12-23:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-23T04:13:45Z; its review chain is kept as `docs/reviews/04-consumers/D04-T02-s6-chain1.md`.

The first page of https://brand.impossibleos.co shows the art at work: an Impossible OS desktop with the real wallpapers, cursors and icons. The list of section 5 follows below it.

**Phase:** 2
**Needs:** none
**Surface:** yes
**Fidelity:** `identity/desktop-preview.png` for the desktop, and `site/assets.html` for everything around it.
**Job:** try the art before taking it: change the ground, move the cursors, open the folders, compare the sizes.
**Treatment:** one desktop with taskbar and windows, light and dark, and the list of assets below it.
**Chrome:** wallpaper choice, light and dark, cursor theme, folder windows, icon size.
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, and Ubuntu on GitHub; visitors with a current Chromium, Firefox or Safari, on a phone, by keyboard, with a screen reader or with JavaScript off; one writer in the main checkout, checked with `git status` before staging; tracked regular files only; a run may stop at any point, and a disk may be full; input is this repository, the Python packages that `.github/workflows/pages.yml` pins, and in the browser the address, the fields and `localStorage`, whose text is data and never markup. The page loads nothing from another host.

**Corrected 2026-12-23:** the script of the desktop is `tools/site/desktop.js`, beside its templates. The list below the desktop is the one of section 5, from the same template. A browser shows only the first picture of a moving cursor, so its pad carries the moving picture instead.

**Build order:**

1. Build the desktop from the files of section 5. Done when: it shows a wallpaper, icons and a taskbar in light and dark.
2. Add the cursors, folders and sizes. Done when: each control works by mouse, touch and keyboard.
3. Prove it. Done when: every asset that the desktop shows is one of the manifest.

- [x] Draw the desktop in `site/index.html` with `tools/showcase.py`: wallpaper, desktop icons at the left, a taskbar with its buttons in the middle and the clock at the right, and window frames, with the list of section 5 below. Done when: it is compared with `identity/desktop-preview.png` at 1600 x 960, light and dark both read, a failed run leaves the old page, the list below passes the tests of section 5, and the first view asks for one wallpaper, 1600 px wide at 1440 x 900. Cheaper substitute: a screenshot. **Corrected 2026-12-23:** the comparison fails on a taskbar that covers a shortcut or a window, on text that cannot be read in one look, and on any other difference that the review record does not name.
- [x] Let the visitor choose each wallpaper of the manifest and light or dark in `tools/site/desktop.js`. Done when: each choice shows the right file of its pair, a reload keeps the choice, a wrong or missing saved choice or a browser without storage gives Silk in the look of the system, and a saved text never becomes markup or an address. Cheaper substitute: the two pictures of Silk.
- [x] Use the real cursors in `tools/site/desktop.js`, each role of the chosen theme on a thing that calls for it. Done when: every role in the manifest has a place where it shows with its own hot spot, the theme can be chosen in two places and is kept, a moving role shows a picture of more than one frame and a still one under reduced motion, and a touch screen shows the same roles as pictures. Cheaper substitute: three common cursors. **Corrected 2026-12-23:** the desktop, its buttons, the title and the corner of a window and the search wear the role that they call for, and every role, also those, has a pad with its name in the window Cursors, for a desktop has no place that calls for all of them.
- [x] Open folders on the desktop that hold every icon of the manifest, by category, and every identity file. Done when: with the cursor pads and the wallpaper choice, the assets of the desktop equal the assets of the manifest in both directions, and each folder entry leads to its address in the list. Cheaper substitute: a few chosen icons. **Corrected 2026-12-23:** each entry is followed to its own address, for an icon through its window of sizes.
- [x] Move, size, fill and close the windows of `tools/site/desktop.js`, and search the icons in its start menu. Done when: a window moves and grows by the distance of the pointer, fills and comes back, stays in reach also after the browser gets smaller, Escape closes it and gives the focus back, on a phone a window fills the desktop, and the search finds an icon, says when there is none, and opens the right one. Cheaper substitute: windows that stand still. **Corrected 2026-12-23:** the button of a filled window says that it restores, the arrow keys are named only while they move the window, a filled window ends above the taskbar and comes back to the same place and size, and Escape gives the focus to what asked for the window last.
- [x] Compare one icon from 16 to 256 px in a window of the desktop. Done when: each size shows its own file at true device pixels, also at a screen scale of 1.5 and 2. Cheaper substitute: one file stretched. **Corrected 2026-12-23:** both grounds and the file of each size are tried too.
- [x] Test the desktop in `tests/test_showcase.py`: each control by mouse, touch and keyboard, focus in opened windows, 320 px wide, no JavaScript with a wallpaper and the list, names and states for a screen reader, and markup in the search. Done when: each test fails without its rule, and one run in Firefox and in WebKit is recorded in the review record. Cheaper substitute: a test in one wide window. **Corrected 2026-12-23:** the run in Firefox and in WebKit is the whole file with `SHOWCASE_BROWSER=firefox` and `SHOWCASE_BROWSER=webkit`, each without a failure.
- [x] Tell `impossible/watcher` through Heliograph when the page is live, with its address. Done when: `helio` shows the message as sent, after the live pages equal `site/` and one file of each kind has the digest of the manifest. Cheaper substitute: a note in the run file. **Corrected 2026-12-23:** the order is: the commit, its proof and push by `scripts/prove.py`, the run of `.github/workflows/pages.yml` on that commit, the live comparison, the message. The stamp is a commit of its own after that.
- [x] Commit: `site: show the art on a desktop one can touch`

**Test checkpoint:** `python3 tools/showcase.py --check` exits 0, `python3 -m pytest -q tests/test_showcase.py` exits 0 and `python3 tools/check.py` exits 0.

> **Verified:** 2026-12-24 | §6 | 0e13dfed590f517d2ba65a0f7826ce939a465aab
> **Review:** `docs/reviews/d04-t02-s6.json`

## 7. Rows of the family map and stale guides

> **Started:** 2026-12-23T06:23:25Z

38 programs hold a copy of their icon in `identity/`. Measured on 2026-12-22 at 22:10 SAST: all 38 equal `origin/main` of this repository. The next release of the icons changes many of them, and nothing would tell the programs. The guides of this repository name commands, paths and numbers that nothing compares with their sources.

**Phase:** 2
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer, Pillow, rsvg-convert and Playwright Chromium, with the sibling repositories beside this one, and Ubuntu on GitHub; one writer in the main checkout, checked with `git status` before staging, and one run of the workflow at a time; tracked regular files only; a run may stop at any point and the next one starts afresh, as the tool keeps no state of its own; input is this repository, the GitHub API, and the committed `origin/main` of the sibling repositories, whose text is data and never a command or an address of another host. No other repository is written.

**Corrected 2026-12-23:** Impossible SDK now owns the map (`site/family.json`) and the tool (`tools/family_sync.py`), and says of each public row whether it is in step; its daily workflow takes the copies again in each repository. A second list here would be drift itself, so this repository keeps none: rows that are missing are asked for there, and `tools/consumers.py` looks only at the copies in the programs of `consumers.json`, most of which that public map may not name. A guide names its sources in its first line in the form that the tool of Impossible SDK reads. A sibling that is out of date, shallow or missing, a request that is not delivered and a missing Heliograph are in scope too.

**Build order:**

1. Ask for the rows. Done when: the request names each missing row in the form of the map.
2. Report what is behind. Done when: a copy that is one art commit behind is named with its owner.
3. Watch the guides. Done when: a changed source names each guide that depends on it.

- [x] Ask `impossible/main` with `helio ask` for the rows that `site/family.json` lacks: the three pictures of Sudoku, the website of this repository and its guides. Done when: `helio show` gives a request with each row as JSON, `check_rows` of `tools/family_sync.py` accepts them with the rows that stand there, and `family_sync.py` itself finds the three files, the guides and the website through them. Impossible SDK owns the adoption (its request) and this section does not claim that the rows stand there. Cheaper substitute: a list of repositories without paths.
- [x] Add `behind` to `tools/consumers.py`: for each program of `consumers.json`, its `identity/icon-64.png`, `icon-256.png`, the two banners and the social preview against the file that this repository has for it, at `origin/main` of both. Done when: it separates in step, behind, changed there, missing (the program had it once), not taken yet, and unreachable; it names the Brand commit that an old copy comes from; an `origin/main` that is not the newest commit of its remote and a shallow history count as unreachable and are never written; and it exits 0 when all is in step, 1 when a copy is not, and 3 when some could not be looked at and the rest is in step. Cheaper substitute: a comparison with the working tree of this repository, which names art that is not on main yet.
- [x] Add `behind --ask` to `tools/consumers.py`, named in the release step of `README.md`: one Heliograph request to each program whose copy is behind, with the paths and the commit to take. Done when: of two programs behind, a run that stops after the first is ended by the next run with the second request only, by `--key`; a later drawing gives a new request; a program without a lane and a request that failed are named with exit code 1; and the recipient, the paths and the commit of a request are the right ones. Cheaper substitute: a line in the release notes.
- [x] Name the sources and the review day of `README.md`, `docs/icons.md`, `docs/cursors.md` and `docs/program-banners.md` in their first line, `<!-- page: sources=... reviewed=... seen=... -->`, where `seen` is a digest of those sources, written by `tools/repo_drift.py --reviewed GUIDE` after a review. Done when: `--check` names a guide whose source changed since then, also on the same day and after another change of the guide, a missing line, a wrong day, a source, a relative link, a tool of this repository or an option of it that is not there, and it does not name a path of another repository or a folder that a tool makes. Cheaper substitute: the date of the guide.
- [x] Generate the numbers of the folder table in `README.md` in `tools/repository.py`: the definitions, the system icons, the app icons, the sizes, the wallpaper pairs and the programs with banners. Done when: each is changed alone in its source and makes `--check` fail, a run changes that number only, a small drawing changes none, and a second `--check` passes. Cheaper substitute: numbers without a check.
- [x] Test each case in `tests/test_repo_drift.py`, `tests/test_repository.py` and `tests/test_consumers.py`: behind, changed there, missing, unreachable, a second request, a stale guide, a missing path and a wrong count. Done when: each test fails without its rule. Cheaper substitute: a run against today's repositories only.
- [x] Commit: `sync: report copies of the art and guides that fall behind`

**Test checkpoint:** `python3 -m pytest -q tests/test_repo_drift.py tests/test_repository.py tests/test_consumers.py` exits 0 and `python3 tools/repo_drift.py --check` exits 0.

> **Verified:** 2026-12-24 | §7 | bd04a743a499268b0e7f58eb0d28d677b0c007cf
> **Review:** `docs/reviews/d04-t02-s7.json`

## 8. Entrance to the family, and a record of the live website

> **Started:** 2026-12-23T21:16:38Z

The operator decided on 2026-12-23, relayed by Oliver Grant (Heliograph 1798054449827270-e6e9f4), that icons, cursors, wallpapers and sounds each become a repository and a product of their own. Brand keeps the logo, the banners, the colours and the drawing rules, and is the entrance to the family. Its pages still say that all art is drawn here. Impossible SDK holds every website of the family against its repository through `/site.json` and the commit on the first page (Heliograph 1798057111927086-27fcf4), and brand.impossibleos.co has neither: `/site.json` answers 404.

**Phase:** 2
**Needs:** none
**Surface:** yes
**Fidelity:** `site/assets.html` (section 5) for the page; the row of products takes the look of its cards, and its pictures are `identity/programs/<product>/png/`.
**Job:** a visitor who wants new icons, cursors, wallpapers or sounds finds the product that makes them, and a tool can tell which commit is live.
**Treatment:** one row of cards under the counts of the first page, each a single link with the icon, the name and the line of the product; one column on a phone; the commit as a quiet link in the footer.
**Chrome:** the header, footer, colours and look switch of `tools/site/site.css`; no second navigation.
**Threat model:** Linux with Python 3.12 or newer and Pillow, on this PC and on Ubuntu at GitHub; one writer in the main checkout; tracked regular files only; the list of the family comes from Impossible SDK as data, and `tools/repository.py` accepts only addresses and names of the known form and the page escapes them. The website is made in a new folder that gets its name when it is whole (section 5), so a stopped run leaves no half record. No other repository is written.

**Build order:**

1. Take the family list. Done when: README.md and both pages link the four products.
2. Say where new art is drawn. Done when: the README, the guides and AGENTS.md send a request to the right repository.
3. Show the products on the first page. Done when: each card leads to its website.
4. Write the record of what is live. Done when: the live `/site.json` names the live commit and the digest of each published file.

- [x] Take the four products into `design/family.json` with `python3 tools/repository.py --family` and `python3 tools/repository.py`. Done when: `tools/repo_drift.py --check` names no difference from the list of Impossible SDK, the README and the footer of both pages link the four websites, and a list of Impossible SDK that lacks one of the four stops the command by its name and leaves the stored list as it is. Cheaper substitute: links typed into the README.
- [x] Add "Where is new art drawn?" to `README.md`: for icons, cursors, wallpapers and sounds the website, the repository and the Heliograph lane, that a request for new art of these kinds goes there, and that the copies here stand still until each importer has switched. `docs/icons.md`, `docs/cursors.md`, the section about collected requests and `AGENTS.md` say the same in one line each. Done when: no guide sends a request for a new colour icon, cursor, wallpaper or sound to this repository, and each address answers. Cheaper substitute: a list of links without where a request goes.
- [x] Name the new owner of each kind in `design/owners.json` (repository, website, lane) and read it in `tools/requests.py`: a new request for a kind that moved is answered with that owner and never becomes work here. Done when: a new request for an icon, a cursor and a wallpaper each names its lane and its repository in the result and creates no section, also with `--pending`; one that was collected before keeps its section; and an unknown field of the file is refused. Cheaper substitute: a sentence in the guide.
- [x] Say in the footers of `tools/site/index.html` and `tools/site/assets.html` what is made here, the logo, the banners and the colours, and that the rest are copies of what the four products make. Done when: neither page says that all art is drawn here. Cheaper substitute: the sentence on one page.
- [x] Add the row of products to `tools/site/index.html`, made by `tools/showcase.py` from `design/family.json`, `design/program-banners.json` and `identity/programs/<product>/png/`: every project that has an icon there. Done when: `tests/test_showcase.py` finds one card for each such project with its name, its line, its address and an icon that loads, sharp at a screen scale of 1 and 2; each card is one link whose address is that of the same project in `design/family.json`, and Enter on it goes there; the cards stand under the counts, in one column on a phone and beside each other on a desktop; nothing overflows at 320 px; and the text keeps a contrast of 4.5 to 1 in light and dark. Cheaper substitute: five cards typed into the page.
- [x] Add `--commit SHA` to `tools/showcase.py --out`: `site.json` with the repository, the commit and the SHA-256 of every published file but itself, and in the footer of the first page a link to that commit. Done when: the digests equal the files of the folder, no file is left out, a word that is not a full commit is refused before anything is written, `--commit` without `--out` is refused, the tracked `site/` holds no commit, and the finished folder passes the reading that Impossible SDK does (`live` in `tools/family_sync.py`): the footer link to this repository with the commit of the record, and `files` as an object from path to digest. A wrong repository, another commit, a missing file and a wrong digest each fail that reading. Cheaper substitute: a commit without digests.
- [x] Pass the commit in `.github/workflows/pages.yml` and in `website()` of `tools/repo_drift.py`. Done when: `tests/test_pages.py` fails when the workflow passes anything but `$GITHUB_SHA`, a server with an old first page beside the new record and one with an old record beside the new page each make `--live` fail by name, `--live` compares `site.json` and the first page too, and passes on the published commit. Cheaper substitute: a live check that skips the two files.
- [x] Commit: `site: an entrance to the family, and a record of what is live`

**Test checkpoint:** with Pillow, NumPy, markdown-it-py, and Playwright with its Chromium (Firefox and WebKit for `SHOWCASE_BROWSER`), `python3 -m pytest -q tests/test_showcase.py tests/test_pages.py tests/test_repository.py tests/test_requests.py tests/test_repo_drift.py` exits 0, and after the publication `python3 tools/repo_drift.py --live` exits 0 and `https://brand.impossibleos.co/site.json` names the commit of main.

> **Verified:** 2026-12-24 | §8 | d20dbc83ef336a09fca59a8ff9ad4da363097112
> **Review:** `docs/reviews/d04-t02-s8.json`

## 9. Pictures of the screensavers from their own website

The operator said on 2026-12-23, relayed by Oliver Grant (Heliograph 1798058076795603-d71894), that the pictures of the savers may stay for now, and that each new look must follow in every repository that shows it. The banners of Screensavers hold six scenes, taken by hand from `design/frames/` of rizonesoft/Screensavers at one commit.

**Corrected 2026-12-24:** the pictures are there, so the section waits for nobody. https://screensavers.impossibleos.co/ publishes `stills/<saver>.jpg`, one JPEG of 960 x 540 for each saver, and names its SHA-256 in `site.json` beside the repository and the commit (Heliograph 1798083476526315-a14f13; read on 2026-12-24, all six fit their digest). They show the same moment as the frames that were taken by hand. Two scenes are a part of the picture, as before: Glyphfall its left upper quarter and Clock 640 x 360 from 240, 20.

**Corrected 2026-12-24 after plan review:** Nine findings. Eight are taken: a changed part makes a scene old too, a lost scene is made again, every picture is checked before the first file changes, the tests follow a new look into the pixels of all three pictures, the limits of the network and the recovery at each boundary have tests, the request to the taker comes after the publication, and two items say less. The first is answered and not built: no workflow publishes a new look. `family.yml` says that a change reaches main only through `scripts/prove.py`, and a picture of the front of a product is looked at before it is published. So the check of every six hours opens one issue with the saver and the one command, as for every part that is made here, and a run of this repository gives that command, looks, proves and publishes.

**Phase:** 5
**Needs:** none
**Surface:** no
**Threat model:** Linux with Python 3.12 or newer, Pillow and Playwright Chromium; one writer in the main checkout. The list and the pictures come from the website of Screensavers and are data: only its own host is asked, an answer has a limit in size and time, and a picture must have the digest that `site.json` names and be a JPEG of 960 x 540 before a file here changes. Every file is replaced in one step, so that a run that fails or is killed leaves each file old or new, and the next run finishes the rest. The website may publish between two answers: then a digest does not fit, nothing changes here and the next run takes the new one. Out of scope: a website of Screensavers that lies about its own pictures.

**Build order:**

1. Name the addresses. Done when: each scene of Screensavers has one address, and its part of the picture, in the facts of the banner.
2. See a new picture. Done when: the drift check names the saver whose picture changed.
3. Take it and draw the banners again. Done when: one command brings scenes, banners, social picture, record and pack to the new look.

- [x] Give each scene of Screensavers its address and its part of the picture under `scenes` in `design/program-banners.json`, checked by `programs()` of `tools/program_banners.py`. Done when: a scene without an address, an address of another host or outside `stills/`, an entry that no piece of the strip shows, and a part that is not inside 960 x 540 with the shape of a scene are each refused by name. Cheaper substitute: the commit in the guide.
- [x] Create `scene()` in `tools/program_banners.py`, which cuts and scales a picture to a PNG of 192 x 108 and writes in it, as a text, the address, the SHA-256 of the picture and the part. Done when: picture and origin are one file, so that no stopped run leaves the one new and the other old; and `--check` names a scene whose text is absent or names another address or part than the facts. Cheaper substitute: a list of digests beside the pictures.
- [x] Add `--scenes` to `tools/program_banners.py`: read `site.json`, fetch each picture whose digest, address or part is not the one in its scene, check and cut all of them, and only then replace the scenes, draw the banners and the social picture and build the pack. Done when: after a new look the pixels of the new picture stand in its scene and at its place in both banners and the social picture, the record and the pack name the new digests, and a second run writes nothing; a changed part alone gives the pixels of that part; a missing and an unreadable scene are made again. Cheaper substitute: scenes that are replaced without new banners.
- [x] Refuse in `--scenes` whatever is not the published picture. Done when: a list that is no JSON, of another repository or without a saver, a wrong digest of the second of two changed pictures, a wrong size, a file that is no JPEG, an address that leads to another host, an answer that is too large, one that is too slow as a whole and a website that does not answer each end with the saver or the address, exit 1 and leave every scene, banner, record and pack file as it was. Cheaper substitute: a refusal after the first scene.
- [x] Prove the recovery of `--scenes` in `tests/test_scenes.py`. Done when: a run killed after the first scene, after the last scene and before the pack is built leaves each file whole, and the next run with the same website makes `python3 tools/program_banners.py --check` and `python3 tools/pack.py check` pass. Cheaper substitute: the sentence in the threat model.
- [x] Compare the scenes with the published digests in `savers()` of `tools/repo_drift.py`, a check beside `borrowed()`, in place of the comparison with `design/frames/`. Done when: a changed picture is named with its saver and with `python3 tools/program_banners.py --scenes`, a silent website is a fault that waits and never counts as equal, and the comparison of the fifteen symbols of Iodine stays as it is. Cheaper substitute: a comparison of dates.
- [x] Take the six pictures with the new command, look at both banners and the social picture, and put in `docs/program-banners.md` the way a new look comes here in place of the table of frames. Done when: `python3 tools/program_banners.py --check` and `python3 tools/pack.py check` exit 0, what was looked at is in `docs/quality/program-banners.md`, and the guide and the checks of today name `stills/` and no longer `design/frames/`. Cheaper substitute: the table with new digests.
- [x] Tell the takers of the changed banners with `python3 tools/consumers.py behind --ask`, once the commit of this section is on main and published. Done when: `origin/main` holds the new banners, and Screensavers got one request that names the files and that commit. Cheaper substitute: a release note.
- [x] Commit: `banners: the scenes of Screensavers follow its website`

**Test checkpoint:** `python3 -m pytest -q tests/test_scenes.py tests/test_identity.py tests/test_repo_drift.py` exits 0, `python3 tools/program_banners.py --scenes` run twice changes nothing the second time, and `python3 tools/repo_drift.py --check` names no scene.

> **Verified:** 2026-12-24 | §9 | 7c7668df3ec834c7dca4ce2e1d58c0fc186e5ecd
> **Review:** `docs/reviews/d04-t02-s9.json`

## 10. Brand without the art that moved

The operator said on 2026-12-23, relayed by Oliver Grant: "Remember to cleanup [Brand] when the move is done, verified, and tested." Nothing is removed before Oliver Grant writes that Impossible OS, Impossible SDK, Impossible Fonts, Iodine, every program and the websites take the art from the new repositories, and that the files were compared one last time. The requests are Heliograph 1798054449827270-e6e9f4 (point 4) and 1798050011032856-2128cb: from 5d06961 on, `icons/`, `parts/`, `cursors/` and `wallpapers/` stand still here.

**Phase:** 5
**Needs:** art-owners-switched
**Surface:** yes
**Fidelity:** `tools/site/index.html` as section 8 leaves it, without the desktop and the list of what moved.
**Job:** a visitor finds the logo, the banners, the colours and the rules here, and everything else one click away.
**Treatment:** the entrance of section 8 becomes the first thing on the page; an old address of a card or of the gallery leads to the website that has that art now.
**Chrome:** the header, footer, colours and look switch of `tools/site/site.css`.
**Threat model:** Linux with Python 3.12 or newer; one writer in the main checkout; the removal is one commit that `git revert` brings back, and tags of old packs stay, so a consumer with an old pin still builds; the comparison with the new repositories reads their `origin/main` and writes nothing there.

**Build order:**

1. Prove that nobody needs the copies. Done when: every row of `consumers.json` names another owner and the last comparison is recorded.
2. Remove the art with all that serves only it. Done when: no tool, test, limit, page or guide names a file that is gone.
3. Lead the old addresses on. Done when: each old page answers with the way to the new one.

- [ ] Compare `icons/`, `parts/`, `cursors/` and `wallpapers/` byte for byte with the new repositories at their `origin/main`, and search each repository of `consumers.json` and of `design/family.json` for a path or an address that points here. Done when: each difference and each such line is either repaired by its owner or named in the record with the reason, and none is left open. Cheaper substitute: the word of the message alone.
- [ ] Remove `icons/`, `parts/`, `cursors/`, `wallpapers/` and the tools, tests, limits, workflows and pages that serve only them; keep the logo, `identity/`, the banners, the colours, the drawing rules and `defaults.json`, and keep the sources that `tools/identity.py` and `tools/program_banners.py` draw from. Done when: the whole suite, `tools/check.py`, `tools/pack.py check` and `tools/program_banners.py --check` pass, and a search for each removed path finds only history. Cheaper substitute: empty folders.
- [ ] Leave one line in `README.md` for each kind with the repository that has it, and lead the old addresses of the website on. Done when: `icons.html`, `assets.html` and the address of one card of each kind end at the right website, also without JavaScript. Cheaper substitute: a page that answers 404.
- [ ] Release the smaller pack with a new schema or an empty list for each kind that is gone, as `tools/release.py` needs. Done when: a consumer with the new pin gets the logo and the banners, and one with the old pin builds as before. Cheaper substitute: a release without a test of both pins.
- [ ] Commit: `brand: the art that moved is gone from here`

**Test checkpoint:** `python3 -m pytest -q` exits 0, `python3 tools/check.py` exits 0 and `python3 tools/repo_drift.py --live` exits 0 after the publication.

## 11. Owner of the art in each row of the consumers

> **Started:** 2026-12-24T11:29:09Z

Oliver Grant asks (Heliograph 1798109338110943-9ce682, 2026-12-24) for the first step of section 10 without a removal: each row of `consumers.json` names the repository that its icons, cursors and wallpapers come from today, and each lane that still takes them from here is asked to switch. Read at each `origin/main` on 2026-12-24: 34 programs name Impossible Brand in `identity/README.md` as the source of their icon, and Calculator, Minesweeper, Screensavers and Sudoku name Impossible Icons; Browser, Heliograph and Impossible SDK take no such art; Impossible OS has copies of its own and no pin, and its `todo/08-graphics-ui/TODO-01-graphics-asset-foundation.md` §12 and §13 plan the pins of the new repositories. The 34 lanes were asked on that day (keys `icon-owner-<name>`).

**Corrected 2026-12-24 after plan review:** Six findings, all taken; the items below say how. Two things changed since the section was filed. Oliver Grant switched the 34 programs on their own `origin/main` on the same day (Heliograph 1798111894863122-3f70a4), and all 38 programs with an icon now name Impossible Icons and hold its bytes, so Impossible OS alone is left. `refresh` also refused Calculator and Minesweeper, because the rules of `tools/sdk_manifest.py` are a copy of an older SDK that does not know the keys `limits` and `page`. A key that is newer than the copy is no fault now, since the SDK judges its own keys, and a test holds that.

**Phase:** 5
**Needs:** none
**Surface:** no
**Threat model:** Linux with Python 3.12 or newer; one writer in the main checkout. The files of the consumers are data that other sessions write: they are read from `origin/main` through the bounded Git calls of `tools/os_probe.py`, never from a working tree, and nothing is written there. A row says what the text names, so a wrong text gives a wrong row, and the comparison of bytes in section 10 stays the proof.

**Build order:**

1. Read the owner. Done when: `refresh` writes for each consumer the repository of each kind of art that it takes.
2. Say who has not switched. Done when: `refresh` names them, so that the list needs no second look.
3. Leave the icons to their owner. Done when: Impossible Brand asks no program for an icon any more.

- [x] Write `art` in each row of `consumers.json` with `discover()` of `tools/consumers.py`: an object from `icons`, `cursors` and `wallpapers` to a repository, with only the kinds that the consumer has. For a program it is the repository that the sentence on the icon in `identity/README.md` names after "copied from", and `null` where `identity/icon-256.png` or `identity/icon-64.png` stands and no sentence names one. For Impossible OS it is the repository of the source with a commit in `todo/imports.json`, and `rizonesoft/ImpossibleBrand` while no such source has the kind. Done when: the rows of today are the ones that the first paragraph counts. Cheaper substitute: a list typed by hand. **Corrected 2026-12-24 after plan review:** the count was old within the hour, when all 34 programs had switched, so each row is compared with the text at the commit that was read. The files are regular files of at most 1 MiB, read from one commit of each consumer; one that cannot be read or is invalid ends `refresh` with the consumer and the path and leaves the registry as it was, and only a file that is truly absent counts as absent. In Impossible OS the sources are `impossible-icons`, `impossible-cursors` and `impossible-wallpapers`, each for its own kind, and the row says `rizonesoft/` and the name of its repository.
- [x] Let a row change its `art` in `refresh()` without the refusal "missing or changed consumer", and keep that refusal for every other change. Done when: a program that switches gets its new owner with the next `refresh`, a second `refresh` changes nothing, and a changed remote, kind or place of requests is refused as before. Cheaper substitute: deleting the registry first.
- [x] Name in the output of `refresh` each consumer and kind that still comes from `rizonesoft/ImpossibleBrand` or from no named repository. Done when: the line of a consumer that switched is gone, and with none left it says so. Cheaper substitute: a count. **Corrected 2026-12-24 after plan review:** the tests compare the whole output, also of a second run that changes nothing.
- [x] Take the icons out of `art()` in `tools/consumers.py`, so that `behind` compares and asks for the banners and the social picture alone. Done when: an older icon in a program is no line of `behind` here, and `python3 tools/consumers.py behind` of Impossible Icons names it there. Cheaper substitute: two repositories that ask for one file. **Corrected 2026-12-24 after plan review:** the request says banners, no longer icon, `icon.ico` or shortcut, and the tests of an older, changed, missing or unreachable copy go over to banners and keep their exit codes.
- [x] Cover the four in `tests/test_consumers.py`. Done when: a program with each wording in use today, one with no sentence, one without an icon, a switch, Impossible OS before and after a pin, and a banner that is behind each have a case that fails without its line of code. Cheaper substitute: a test of the count.
- [x] Refresh `consumers.json`, say in `README.md` who asks for an icon now, and answer Oliver Grant with the list. Done when: the answer names who has switched and who has not, from the committed rows. Cheaper substitute: the list of this section.
- [x] Commit: `consumers: each row names the owner of its art`

**Test checkpoint:** `python3 -m pytest -q tests/test_consumers.py tests/test_os_probe.py tests/test_requests.py tests/test_app_rules.py` exits 0, and `python3 tools/consumers.py refresh` run twice changes nothing the second time.

> **Verified:** 2026-12-24 | §11 | a38d21d569c16763a16d34930e6f6c7900c1644e
> **Review:** `docs/reviews/d04-t02-s11.json`

## Verification

Read https://brand.impossibleos.co, the README on GitHub and the About box, and compare each with its source. Run the drift check once with a planted fault.
