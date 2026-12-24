---
schema_version: 1
id: programs-and-sdk
domain: 04-consumers
status: done
title: "TODO-01 -- Programs and SDK"
depends_on: ["icon-engine"]
---

# TODO-01 -- Programs and SDK

> **Goal:** The programs and Impossible SDK take their art as copies that `site/family.json` of the SDK lists and its workflow keeps in step, Heliograph keeps Handoff in its own repository, requests from every consumer are collected here automatically, and Impossible SDK's identity images live here. (Until 2026-12-24 the goal was a pin in `brand.json`; app icons belong to Impossible Icons since §10 and §12 were withdrawn.)

> **Current state:** Measured 2026-11-25. 41 program repositories sit beside this one in `~/ImpossibleOS/`, each with an `app.json`; 40 have no app icon, and Heliograph keeps the one it already has (its own `brand/`, with 16, 20, 24 and 32 px drawings), which this repository records and does not redraw: Browser, Calculator, Calendar, CharacterMap, Chat, Chess, Clock, Colophon, ColorPicker, Command, Compare, DiskMap, FTP, Fonts, Heliograph, IconEditor, Imprint, Magnifier, Mail, MediaPlayer, Minesweeper, Music, NewsReader, Nibble, Notepad, OnScreenKeyboard, Paint, Perihelion, Photos, RemoteDesktop, Rename, SSH, Screensavers, Solitaire, SoundRecorder, StickyNotes, Stillframe, Sudoku, Weather, WordPad and Zip. Their unattended runs merge only pull requests from branches named `impossible-os/...` (the `PULLS` rule Impossible SDK's `tools/new_app.py` writes into each `docs/unattended-prompt.md`), so a pull request from this repository is not taken yet. Impossible SDK keeps its own identity in `brand/` (MIT) rendered by its `tools/brand.py`, and its own run is often live: it is never edited from here.

**Corrected 2026-11-25:** this file had the run draw the 41 app icons. The operator moved the drawing into session (spec "Scope, 2026-11-25": three options each, chosen on comparison boards); §5 to §9 now wire the chosen sources from `design/apps.json` and never redraw them.

## Inputs

- `docs/specs/2026-11-25-brand-split-design.md`: "What happens when something needs an icon that does not exist?" step 4 (collect) and the phase 5 row.
- `design/apps.json`: the session's approved app icons (Need `designs-apps`, probed by D01 T01 §1).
- D02 T01: the engine (`draft`, `score`, `sheet`, `polish`, `promote`, `sync`, `tools/pinned.py`, `tools/brand_run.py`).
- Each program's `app.json` (`name`, `label`) and `AGENTS.md` Goal line: what its icon must say.
- Impossible SDK `tools/new_app.py` (`PULLS`, `SHARED`) and `tools/contribute.py`: how its rules reach new programs and how a change is offered to it.

## Outcome

- `python3 tools/requests.py collect` files every new request from every consumer as one section here, and a second run with the same inputs changes nothing.
- The 22 pictures of Impossible SDK's identity stand in `identity/sdk/`, and the SDK was offered to take them from here. The app icons of the programs come from Impossible Icons. Heliograph keeps Handoff in its own `brand/icon/` directory.

**Adjacency:** list=applicable @ D04 T01 §1; document=not-applicable (no document is produced); settings=not-applicable (consumers are listed in data, not tuned); reporting=applicable @ D04 T01 §2; notifications=not-applicable (requests are committed files read on a schedule); permissions=applicable @ D04 T01 §3; audit=applicable @ D04 T01 §2; exchange=applicable @ D04 T01 §11; reverse=applicable @ D04 T01 §11

**Adjacency rationale:** `consumers.json` is the list of who pins the pack (§1). Collect reports what it filed and keeps every requester on the asset, which is the audit trail (§2). Each program decides whether to take this repository's pull requests, which is the permission boundary (§3). The copies that `site/family.json` of the SDK lists are the exchange, and a commit here that is reverted goes out the same way, the reverse (§11).

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | Consumer list | -- | [x] |
| 2 | §2 | Request collection | §1 | [x] |
| 3 | §3 | Programs offered this repository's pull requests | §1 | [x] |
| 4 | §4 | App icon rules | -- | [x] |
| 5 | §5 | App icons: text and documents | §4 | [x] |
| 6 | §6 | App icons: pictures, sound and video | §4 | [x] |
| 7 | §7 | App icons: games | §4 | [x] |
| 8 | §8 | App icons: internet and messages | §4 | [x] |
| 9 | §9 | App icons: desktop utilities and system tools | §4 | [x] |
| 10 | §17 | Probe of the pull rule without a copy of every prompt | §3 | [x] |
| 11 | §10 | brand.json in every program | §3, §17, §5, §6, §7, §8, §9 | [-] |
| 12 | §11 | Impossible SDK identity moved here | §1, §17 | [x] |
| 13 | §12 | App icons embedded by the SDK build | §10, §11 | [-] |
| 14 | §13 | App icon check: referenced parts and the measure command | §4 | [x] |
| 15 | §14 | Pending collection transport diagnostics | §2 | [x] |
| 16 | §15 | Pages deployment retry regression | §14 | [x] |
| 17 | §16 | Pages retry timing across split delays | §15 | [x] |

## 1. Consumer list

> **Started:** 2026-12-14T06:38:12Z

**Corrected 2026-12-14:** 43 is the initial membership (the 41 programs named above, OS and SDK), not a limit. Use each sibling checkout's name and verified origin separately. Inspect committed origin/main only. Refuse an unreadable source, malformed manifest, duplicate identity or missing known consumer without replacing the previous list. The probes already read the committed list. Verify their integration with actual generated output.

`consumers.json` names every repository that pins the pack, with where its requests live, so collect, the probes and the pull requests share one list.

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/consumers.py refresh` generating `consumers.json` from the siblings' `app.json`, plus Impossible OS and Impossible SDK. Done when: it lists 43 consumers.
2. Exercise `tools/os_probe.py app-pulls` with the generated file. Done when: the probe names consumers from the file.

- [x] List each consumer's `name`, `remote` (`rizonesoft/<repo>`), `kind` (`os`, `sdk` or `program`) and `requests` path (`brand.json`, or `docs/design/brand-requests.json` for the OS) in `consumers.json`. Done when: all 43 are present and sorted by checkout name. Cheaper substitute: a hand list that drifts.
- [x] Add a program automatically when a new sibling with `app.json` appears. Done when: a fixture sibling is added by `refresh`. Cheaper substitute: none.
- [x] Commit generated output in a fixture and exercise `app-pulls` and `sdk-pulls`. Done when: both accept opt-in and the probe names a listed program that lacks the rule. Cheaper substitute: keeping the glob.
- [x] Verify SDK maps to rizonesoft/ImpossibleSDK and OS to rizonesoft/impossible-os with their exact request paths. Test a 44th consumer and ignore working copies and linked lanes.
- [x] Publish validated JSON atomically. Exercise a failed replacement, missing or unreadable inputs and duplicate remotes. Preserve prior bytes.
- [x] Write `tests/test_consumers.py`. Done when: `python3 -m pytest tests/test_consumers.py -q` passes and fails when the OS is left out.
- [x] Commit: `consumers: the consumer list`

**Test checkpoint:** `git ls-files --error-unmatch consumers.json` and `python3 -m pytest tests/test_consumers.py -q` pass including changed membership, exact readback and repeatability. `python3 tools/consumers.py refresh && git diff --exit-code consumers.json` exits 0.

> **Verified:** 2026-12-14 | §1 | 7273e49b15889a95171b2b64f14057ca2491373f
> **Review:** `docs/reviews/d04-t01-s1.json`

## 2. Request collection

> **Started:** 2026-12-14T06:56:33Z

**Corrected 2026-12-14:** D06 already owns art and asset quality. Use D07 with permanent addresses and both indexes. Consumer files may not exist until §10. Collect only from successfully fetched commits matching the registry. Keep external text as quoted data. Use the existing receipt-preserving unstamp operation for new rejection history, even after sync. Leave the protected Codex brief unchanged and apply the between-section rule through the project writer instructions.

`tools/requests.py collect` reads the committed requests of every consumer at its `origin/main`, keyed by asset name and state, and keeps one section per asset in `todo/07-requests/`, adding requesters and reopening an asset that went back to `draft` (design step 4).

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Implement `collect`. Done when: a request for a new name produces one validated section.
2. Make it idempotent. Done when: a second run changes nothing and a second requester of the same name only adds to the existing section.

- [x] Read each consumer's request file with `git show origin/main:<path>` after a bounded `git fetch`, never a working tree. Done when: an uncommitted request is ignored. Cheaper substitute: reading working trees, where another run may be editing.
- [x] Write one section per asset into `todo/07-requests/TODO-01-requests.md` in the kit format, with the metaphor, the requester and the consumer's draft path as Inputs. Done when: `python3 scripts/todo-graph.py validate` passes after a collect. Cheaper substitute: a list in a Markdown file the run never reads.
- [x] Add a second requester to the existing section instead of a new one. Done when: two consumers asking for `printer` give one section naming both. Cheaper substitute: one section per request.
- [x] Reopen an existing asset's section when the pack holds it as `draft` again after a rejection. Done when: a rejected icon's section is unstamped and open. Cheaper substitute: filing a duplicate.
- [x] Skip a request whose asset the pack already holds as `generated` or `hand-authored`. Done when: such a request files nothing and is reported as `already in the pack`. Cheaper substitute: none.
- [x] Open a new requests file when the current one reaches the 55-section cap. Done when: the fixture with 55 sections writes `TODO-02-requests.md`. Cheaper substitute: none.
- [x] Add `collect` to the run prompt in `docs/unattended-prompt.md` between sections. Done when: the prompt names the command. Cheaper substitute: a manual step.
- [x] Verify remote identity and commit, bounded reads, missing files and empty lists, dirty copies, malformed records and failed fetches. Report older requests with no draft path explicitly.
- [x] Preserve each consumer, revision, need, description, metaphor, path and hash together as data through retirement and later additions. Match pack kind and name. Keep a finished asset's existing audit without filing new work.
- [x] Require generated icon work to design, add parts as needed, polish for at most five rounds and promote or document the retained draft. Verify the real section and pack checkpoint.
- [x] Unstamp once per rejection event, preserving evidence and reason. Test repeated collection, synced consumers, a later rejection and a completed draft without a new rejection.
- [x] Validate first insertion and rollover against the graph and synchronized plan. Test interrupted writes, retry, unrelated work and updates in older files.
- [x] Exercise between-section reporting and persistence before the next claim. Test a remote-only request, commit the result in the fixture and verify identical bytes and clean Git status including index and untracked files after retry.
- [x] Write `tests/test_requests.py`. Done when: `python3 -m pytest tests/test_requests.py -q` passes and fails when idempotence is broken.
- [x] Commit: `requests: collect every consumer's requests`

**Test checkpoint:** `python3 -m pytest tests/test_requests.py -q` and graph validation pass. `python3 tools/requests.py collect && python3 tools/requests.py collect && git diff --exit-code todo` exits 0 after the first run is committed.

> **Verified:** 2026-12-14 | §2 | 7df5acbce02e734ea4c2bdda9867f5ec1d9e4ae7
> **Review:** `docs/reviews/d04-t01-s2.json`

## 3. Programs offered this repository's pull requests

> **Started:** 2026-12-14T08:37:27Z

**Corrected 2026-12-14:** Extend the existing D01 T01 §1 readiness probes to recognize the operative source and branch rule and require the SDK generator as well as the SDK prompt. Update the fixtures in tests/gitfixtures.py, tests/test_os_probe.py and tests/test_consumers.py accordingly. The initial opt-in is a decision for each repository since its old rule covers only OS offers. Never merge it here.

A program's run must take pull requests from branches named `impossible-brand/...` the way it takes `impossible-os/...` ones. This section opens, in each program and in Impossible SDK, the one pull request that adds that rule; the program decides by merging it.

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/offer_pulls.py` offering one pull request per program and SDK from branch `impossible-brand/take-brand-pulls`. Done when: every eligible repository has a verified offer or recorded decision.
2. Report progress through the `app-pulls-brand` and `sdk-pulls-brand` probes. Done when: `python3 scripts/todo-graph.py detect` lists each once every consumer has merged.

- [x] Change, in a temporary worktree of each program, the `PULLS` line of `docs/unattended-prompt.md` to take branches named `impossible-os/...` or `impossible-brand/...`. Done when: the diff touches that line only. Cheaper substitute: editing the program's checkout in place, where its run may be working.
- [x] Push the branch to the program's remote and open the pull request with `gh pr create`, its body explaining the brand pack and linking the design. Done when: `gh pr list --head impossible-brand/take-brand-pulls` shows it in every program. Cheaper substitute: pushing to `main`.
- [x] Do the same for Impossible SDK's `docs/unattended-prompt.md` and the `PULLS` constant in its `tools/new_app.py`, so new programs start with the rule. Done when: the SDK offer updates both where missing and the generator emits the new rule. Cheaper substitute: changing only existing programs.
- [x] Skip an opted-in consumer or one with a verified open offer. Respect closed decisions and reverted merges. Done when: a second run opens nothing. Cheaper substitute: none.
- [x] Never merge a pull request in another repository. Done when: `tools/offer_pulls.py` has no merge call and its test asserts it. Cheaper substitute: merging with the operator's token.
- [x] Write `tests/test_offer_pulls.py` with a fake `gh`. Done when: `python3 -m pytest tests/test_offer_pulls.py -q` passes and fails when the skip check is removed.
- [x] Use the committed registry, exclude OS, check fetch and push identities and build on fresh main. Refuse ambiguous inputs or conflicting remote content.
- [x] Preserve the non-fork, review, build and test requirements. Name both sources and admit only their same-repository prefixes. Reject negative mentions. Require the SDK prompt and generator for readiness and exercise partial states.
- [x] Read back the PR repository, base, branch, commit and proposed diff. Verify interrupted push/create recovery, loss of a creation response, bounded errors and preservation of independent checkout edits. Record actual writes in the fixture and prove main stays unchanged.
- [x] Exercise independent consumer acceptances with graph detection before and after each. Account for every program and SDK on two live passes, preserving closed refusals and revocations.
- [x] Send one Heliograph request, keyed by the pull request URL, to the receiving lane from its committed `helio.conf` with every offer that `--publish` opens or finds open, and print its id with the offer. Done when: `tests/test_offer_pulls.py::test_publish_and_accept` sees exactly one request per opened pull request and none in preview, and `test_no_lane` refuses before any push. Requested-by: 1797805666890184-a129d1
- [x] Commit: `consumers: offer the brand pull rule`

**Test checkpoint:** `python3 -m pytest tests/test_offer_pulls.py -q` exits 0, and two real passes account for every eligible consumer. Verify the Calculator offer with `gh pr list --repo rizonesoft/Calculator --state all --head impossible-brand/take-brand-pulls`. Record open offers separately from merged rules.

> **Verified:** 2026-12-14 | §3 | 9c89152d6ec35f0970cd748a86f4e1f0c654153b
> **Review:** `docs/reviews/d04-t01-s3.json`

## 4. App icon rules

> **Started:** 2026-12-14T12:16:32Z

App icons are free-standing full-colour drawings with rounded edges, no tile and no third-party glyphs, in the same light and palette as the system set. This section completes the rules and catalogue for the approved drawings.

**Phase:** 5
**Needs:** none
**Surface:** no

**Corrected 2026-12-14:** The old plan proposed new art under `icons/src/app_<name>.svg` and a new category. The later `design/apps.json` records 40 approved families under `icons/apps/`. Heliograph owns its icon. The existing `app` category and public keys stay in place. The ban on letters concerns lettering as a substitute for an object. Approved specimen shapes are part of their subject.

**Build order:**

1. Complete "App icons" in `docs/icons.md`. Done when: it states the rules and lists all 41 programs with what each icon shows.
2. Verify the `app` category and add its checks. Done when: an app icon drawn on a tile fails validation.

- [x] Write the App icons rules in `docs/icons.md`: free-standing object, rounded edges, light from straight above, palette names, legible at 16, no backing tile, no lettering as a substitute or third-party glyph. Done when: each rule names a pass test, including provenance, approved specimen forms and app literals. Cheaper substitute: "like Windows 11".
- [x] Extend the existing App icons table with name, file (`icons/apps/<name>.svg` or Heliograph source), program and metaphor for all 41 programs, from each `app.json` label and `AGENTS.md` Goal. Done when: each registry program occurs once, all 120 approved paths resolve and the external source is verified. Cheaper substitute: rows added as icons are drawn.
- [x] Update `tools/promote.py` and the source layout in `docs/specs/2026-11-25-brand-split-design.md`. Done when: the design matches the manifest and promotion annotates the intended app row. Cheaper substitute: change the header alone.
- [x] Refuse a full-bleed square, a plain inset backing tile including `parts/tile.py`, and SVG text elements in an `app` icon in `tools/validate.py`. Done when: separate fixtures fail naming the rule and file through `tools/check_icons.py` and family validation at all three sizes. A system tile and approved object icons still pass. Cheaper substitute: none.
- [x] Inspect a real family at 16 and 24 on both grounds per `docs/icons.md` and exercise a failed judgement. Done when: reasons are recorded and approved art stays unchanged. Cheaper substitute: only run the parser.
- [x] Write `tests/test_app_rules.py`. Done when: `python3 -m pytest tests/test_app_rules.py -q` passes and fails when the tile rule is removed.
- [x] Commit: `icons: app icon rules`

**Test checkpoint:** `python3 -m pytest tests/test_app_rules.py -q` exits 0.

> **Verified:** 2026-12-14 | §4 | c81efffb6641f7a9266a2dbe3feedeee7391e1bd
> **Review:** `docs/reviews/d04-t01-s4.json`

## 5. App icons: text and documents

> **Started:** 2026-12-14T16:51:45Z

Notepad, WordPad, Colophon (Markdown), Nibble (Hex Editor), Compare and CharacterMap. The drawings are the session's (`design/apps.json`); this section wires them.

**Phase:** 5
**Needs:** designs-apps
**Surface:** no

**Corrected 2026-12-14:** The old path matched zero files and the original briefs preceded the final selections. Use the approved App icons rows and the pre-build revision `2eba27688dd70797e40090dc714d06ff02b5bff0`, which includes native review through `ef05f6f`. The 18 drawings already exist. Preserve them.

**Build order:**

1. Verify unique approval and exact committed bytes for the main, 16 and 24 px drawings under `icons/apps/`. Done when: name any missing approval or changed path and withhold completion.
2. Validate each family, refresh the score and sheet, inspect actual sizes on both grounds and give a reason and verdict for all seven visual points. Done when: a validation error or unavailable measurement must be resolved. Keep measured failures on the approved artwork and list the points on its catalogue row.
3. Store current approved judgements separately from draft polish and verify the generated gallery reports each verdict and reason without demoting the asset. Done when: check the pack and compare all 54 PNGs to fresh native renders at 16 and 24 and main renders above 24.
4. Exercise omitted approval with a file present, changed native bytes, stale judgement, incomplete measurement, measured failure and a wrong-source PNG with a matching fingerprint. Done when: regressions distinguish each case by name.

- [x] Check that `design/apps.json` lists every icon of this section. Done when: a missing one is reported naming it and the section waits for the session. Cheaper substitute: drawing the missing one here.
- [x] Wire `app_notepad` (approved subject, a pad with blue spiral binding): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Wire `app_wordpad` (approved subject, a page with heading, picture and text): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Wire `app_colophon` (approved subject, a page with a heading hash): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Wire `app_nibble` (approved subject, a byte grid with three highlighted cells): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Wire `app_compare` (approved subject, pages with red and green edits): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Wire `app_charactermap` (approved subject, a specimen card over a grid): validate, score, render, status `hand-authored`, App icons row. Done when: it is in the manifest and unchanged by the run. Cheaper substitute: redrawing it here.
- [x] Commit: `icons: wire text and document app icons`

**Test checkpoint:** Run `python3 -m pytest tests/test_approved.py -q`, `python3 tools/approved.py 2eba27688dd70797e40090dc714d06ff02b5bff0 notepad wordpad colophon nibble compare charactermap` and `python3 tools/check.py`. Require six hand-authored entries, 18 unchanged approved sources, 54 matching exports and all 42 visual decisions read back from the gallery.

> **Verified:** 2026-12-14 | §5 | 9a1c5a809aed260faacebf9d1cd4fedb6e81b188
> **Review:** `docs/reviews/d04-t01-s5.json`

## 6. App icons: pictures, sound and video

> **Started:** 2026-12-14T17:24:13Z

Photos, Paint, IconEditor, ColorPicker, Stillframe (Screenshot), Magnifier, MediaPlayer, Music, SoundRecorder and Screensavers. The drawings are the session's (`design/apps.json`); this section wires them.

**Phase:** 5
**Needs:** designs-apps
**Surface:** no

**Corrected 2026-12-14:** Use the approved App icons rows and existing hand-authored drawings under `icons/apps/`. The former briefs predate selection and the old system-icon glob matches no app files. Keep all artwork unchanged from `5810f6c712d2f0b4f7a90dec4cf015b2dd6c40d9`.

**Corrected 2026-12-14 after plan review:** Independently read the seven named verdicts and reasons from each gallery article against the approved JSON. Check every ground and size for contrast and every ground and peer for distance. Exercise deletion of a reason and a measurement. A failure annotation may shorten the subject wording without losing its meaning. Keep the entire row within 120 characters.

**Build order:**

1. Check design approval and source bytes against the pre-build revision above. Done when: all 30 paths are uniquely listed, unchanged in Git and on disk. A missing variant must be named and the section stays open.
2. Run validate, score and sheet for each key. Done when: validation succeeds and all mechanical measurements are available. Inspect every sheet at actual size on both grounds against the listed subject and the measured closest neighbours. Record all seven visual verdicts with reasons in `icons/approved/` and every measured or visual failure on its catalogue row without changing the artwork.
3. Render and regenerate the gallery. Done when: each of the 10 hand-authored entries has nine PNGs matching fresh native renders at 16 and 24 px and main renders above 24. Read all 70 current visual decisions back from the published cards with the §5 verifier. After the Pages run for the pushed SHA succeeds, require byte equality between the served and committed gallery files.

- [x] Check that `design/apps.json` lists every icon of this section. Done when: a missing one is reported naming it and the section waits for the session. Cheaper substitute: drawing the missing one here.
- [x] Wire `app_photos` (approved subject, Landscape print in a white border): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_paint` (approved subject, Brush and wooden palette with three paints): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_iconeditor` (approved subject, Blue canvas with selection handles): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_colorpicker` (approved subject, Hue wheel with a picked centre): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_stillframe` (approved subject, Window inside four capture corners): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_magnifier` (approved subject, Magnifying glass with a plus): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_mediaplayer` (approved subject, Blue disc with a white play triangle): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_music` (approved subject, Record with a blue and violet label): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_soundrecorder` (approved subject, Microphone with red light): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_screensavers` (approved subject, Monitor with a crescent moon): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and seven-decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Commit: `icons: wire picture, sound and video app icons`

**Test checkpoint:** Run `python3 -m pytest tests/test_approved.py -q`, `python3 tools/approved.py 5810f6c712d2f0b4f7a90dec4cf015b2dd6c40d9 photos paint iconeditor colorpicker stillframe magnifier mediaplayer music soundrecorder screensavers` and `python3 tools/check.py`. Require all 90 exports and the exact approved paths. Retain the §5 negative controls for omitted approval, changed native bytes, stale evidence, missing measurement, failure notes and wrong-source exports.

> **Verified:** 2026-12-14 | §6 | adc4ee914c90a9fe78da2bf34b24ecc2736f48fe
> **Review:** `docs/reviews/d04-t01-s6.json`

## 7. App icons: games

> **Started:** 2026-12-14T18:01:13Z

Chess, Minesweeper, Solitaire, Sudoku and Perihelion (our own gravity puzzle: a probe steered around planets). The drawings are the session's (`design/apps.json`); this section wires them.

**Phase:** 5
**Needs:** designs-apps
**Surface:** no

**Corrected 2026-12-14:** Use the approved App icons rows and existing hand-authored drawings under `icons/apps/`. The former briefs predate selection and the old system-icon glob matches no app files. Keep all artwork unchanged from `ae9b5ad23a6f4cfe22425e097d655f0849102909`.

**Build order:**

1. Check design approval and source bytes against the pre-build revision above. Done when: all 15 paths are uniquely listed, unchanged in Git and on disk. A missing variant must be named and the section stays open.
2. Run validate, score and sheet for each key. Done when: validation succeeds and all mechanical measurements are available. Inspect every sheet at actual size on both grounds against the listed subject and the measured closest neighbours. Record all seven visual verdicts with reasons in `icons/approved/` and every measured or visual failure on its catalogue row without changing the artwork.
3. Render and regenerate the gallery. Done when: each of the 5 hand-authored entries has nine PNGs matching fresh native renders at 16 and 24 px and main renders above 24. Read all 35 current visual decisions back from the published cards with the §6 browser verifier. Require one result per requested family, with exact measurement keys, numeric pixel counts, correct thresholds, consistent verdicts and current nearest peers. Use keyed continuation rows for long failure lists. Compare the local gallery images with the correct exports on both grounds.

- [x] Check that `design/apps.json` lists every icon of this section. Done when: a missing one is reported naming it and the section waits for the session. Cheaper substitute: drawing the missing one here.
- [x] Wire `app_chess` (approved subject, Blue rook): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_minesweeper` (approved subject, Mine on a raised game square): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_solitaire` (approved subject, Two cards with the ace of spades in front): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_sudoku` (approved subject, Number grid with marked cells): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_perihelion` (approved subject, Golden planet, orbit and probe): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Commit: `icons: wire game app icons`

**Publication:** After round review and push, verify the Pages run for the exact candidate and compare both public files with its Git blobs before stamping. Record both IDs and the run URL.

**Test checkpoint:** Run `python3 -m pytest tests/test_gallery.py::test_published_artifact -q`, `python3 -m pytest tests/test_approved.py -q`, `python3 tools/approved.py ae9b5ad23a6f4cfe22425e097d655f0849102909 chess minesweeper solitaire sudoku perihelion` and `python3 tools/check.py`. Require all 45 exports and the exact approved paths. Retain the §5 negative controls for omitted approval, changed native bytes, stale evidence, missing measurement, failure notes and wrong-source exports. Also reject a missing value with intact keys, a false verdict and an omitted or repeated family by name.

> **Verified:** 2026-12-14 | §7 | c9bc12d12961ef7e1da459569a06258c5ae5a532
> **Review:** `docs/reviews/d04-t01-s7.json`

## 8. App icons: internet and messages

> **Started:** 2026-12-14T18:33:57Z

Browser, Mail, Chat, NewsReader, Weather, FTP, SSH and RemoteDesktop. Heliograph keeps its own icon (operator, 2026-11-25). The drawings are the session's (`design/apps.json`); this section wires them.

**Phase:** 5
**Needs:** designs-apps
**Surface:** no

**Corrected 2026-12-14:** Use the approved App icons rows and existing hand-authored drawings under `icons/apps/`. The former briefs predate selection and the selected drawings are already in the pack. Keep all artwork unchanged from `961b1db3256247b9274261bc2a0678cb88d995c7`.

**Build order:**

1. Check design approval and source bytes against the pre-build revision above. Done when: all 24 paths are uniquely listed, unchanged in Git and on disk. A missing variant must be named and the section stays open. For every family compare the three SVG constructions with the original family commit, design approval and CREDITS.md. Record the origin and shape evidence. Uncertain origin leaves that family open.
2. Run validate, score and sheet for each key. Done when: validation succeeds and all mechanical measurements are available. Inspect every sheet at actual size on both grounds against the listed subject and the measured closest neighbours. Inspect both measured nearest peers beside each subject at 24 px as well as 16 px on their respective grounds. Record all seven visual verdicts with reasons in `icons/approved/` and every measured or visual failure on its catalogue row without changing the artwork.
3. Render and regenerate the gallery. Done when: each of the 8 hand-authored entries has nine PNGs matching fresh native renders at 16 and 24 px and main renders above 24. Read all 56 current visual decisions back from the published cards with the §7 browser verifier. Require one result per requested family, with exact measurement keys, numeric pixel counts, correct thresholds, consistent verdicts and current nearest peers. Use keyed continuation rows for long failure lists. Compare the local gallery images with the correct exports on both grounds. Before round review compare both tested pages, catalogue and all current approval records to the implementation commit.

- [x] Check that `design/apps.json` lists every icon of this section. Done when: a missing one is reported naming it and the section waits for the session. Cheaper substitute: drawing the missing one here.
- [x] Wire `app_browser` (approved subject, Blue globe with white meridians): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_mail` (approved subject, White envelope with a blue flap): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_chat` (approved subject, Blue and white speech bubbles): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_newsreader` (approved subject, Newspaper with picture and columns): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_weather` (approved subject, Sun behind a cloud): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_ftp` (approved subject, Server stack with up and down arrows): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_ssh` (approved subject, Terminal with a padlock): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_remotedesktop` (approved subject, Monitor showing another monitor): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Verify Heliograph's Handoff source and native drawings in its own `brand/icon/` directory. Done when: its external catalogue row resolves and the Brand manifest omits `app_heliograph`. Cheaper substitute: duplicating the artwork here.
- [x] Commit: `icons: wire internet and message app icons`

**Handoff check:** Resolve the Heliograph catalogue path in rizonesoft/Heliograph at the live main revision. Compare that revision with the local read-only snapshot. Verify the Handoff README and render icon.svg at 48 px and icon-16.svg, icon-20.svg, icon-24.svg and icon-32.svg at native sizes from that commit. Compare each SVG and PNG digest and source name with brand/png/rendered.json, require identical committed PNG bytes and inspect all five against Handoff. A swapped native source must fail by name. Record the commit and five blob IDs. Require no Heliograph icon in the Brand manifest, ownership ledger, approval list or app source directory. Leave the external repository unchanged.

**Publication:** After round review and push, verify the Pages run for the exact candidate and compare both public files with its Git blobs before stamping. Record both IDs and the run URL.

**Test checkpoint:** Run `python3 -m pytest tests/test_gallery.py::test_published_artifact tests/test_app_rules.py::test_catalogue -q`, `python3 -m pytest tests/test_approved.py -q`, `python3 tools/approved.py 961b1db3256247b9274261bc2a0678cb88d995c7 browser mail chat newsreader weather ftp ssh remotedesktop` and `python3 tools/check.py`. Require all 72 exports and the exact approved paths. Retain the §5 negative controls for omitted approval, changed native bytes, stale evidence, missing measurement, failure notes and wrong-source exports. Also reject a missing value with intact keys, a false verdict and an omitted or repeated family by name.

> **Verified:** 2026-12-14 | §8 | d01f38e26d842c8aee95ace2e9fb91fcb1fd9a8a
> **Review:** `docs/reviews/d04-t01-s8.json`

## 9. App icons: desktop utilities and system tools

> **Started:** 2026-12-14T19:26:30Z

Calculator, Calendar, Clock, StickyNotes, OnScreenKeyboard, Fonts, DiskMap, Rename, Zip, Imprint (Image Writer) and Command. The drawings are the session's (`design/apps.json`); this section wires them.

**Phase:** 5
**Needs:** designs-apps
**Surface:** no

**Corrected 2026-12-14:** Use the approved App icons rows and existing hand-authored drawings under `icons/apps/`. The former briefs predate selection and the selected drawings are already in the pack. Keep all artwork unchanged from `16fe1edf0f174da42d74ae30a5d1c782f376e658`.

**Build order:**

1. Check design approval and source bytes against the pre-build revision above. Done when: all 33 paths are uniquely listed, unchanged in Git and on disk. Check each original construction and its revision history against the catalogue, approval and CREDITS.md. Name missing variants and leave the section open for missing drawings or uncertain origin.
2. Run validate, score and sheet for each key. Done when: validation succeeds and all mechanical measurements are available. Check the native PNGs for lost gaps, merged strokes and disappearing marks, using pixel values to settle marginal cases. Inspect every sheet at actual size on both grounds against the listed subject and the measured closest neighbours. Show the subject and each measured peer at 16 and 24 px on its own ground in the approved app sheet. Bind those pixels to the saved decision. Inspect both strips and recheck earlier approvals against the expanded sheets. Unrelated draft and system sheets stay unchanged. Record all seven visual verdicts with reasons in `icons/approved/` and every measured or visual failure on its catalogue row without changing the artwork.
3. Render and regenerate the gallery. Done when: each of the 11 hand-authored entries has nine PNGs matching fresh native renders at 16 and 24 px and main renders above 24. Read all 77 current visual decisions back from the published cards with the §7 browser verifier. Require one result per requested family, with exact measurement keys, numeric pixel counts, correct thresholds, consistent verdicts and current nearest peers. Use inline markers first and keyed continuation rows only if the row would exceed 120 characters. Compare the local gallery images and display labels with the correct exports and App icons rows on both grounds. Compare all app display labels to the catalogue in the browser. Before round review compare both tested pages, catalogue, all approval records, source fingerprints, manifest and 99 tested PNGs with the implementation commit.

- [x] Check that `design/apps.json` lists every icon of this section. Done when: a missing one is reported naming it and the section waits for the session. Cheaper substitute: drawing the missing one here.
- [x] Wire `app_calculator` (approved subject, Calculator with orange equals key): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_calendar` (approved subject, Month page with a highlighted day): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_clock` (approved subject, White clock face in a blue ring): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_stickynotes` (approved subject, Yellow note with a curled corner): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_onscreenkeyboard` (approved subject, On-screen keys): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_fonts` (approved subject, Specimen page with a large A and sample lines): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_diskmap` (approved subject, Drive under a coloured treemap): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_rename` (approved subject, Blue name tag with a text caret): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_zip` (approved subject, Folder with zipper teeth, slider and tab): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_imprint` (approved subject, USB stick with a green arrow): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Wire `app_command` (approved subject, Red toolbox with a command prompt): validate, score, render, status `hand-authored`, App icons row. Done when: this family passes source, manifest, export and visible decision read-back checks. Cheaper substitute: redrawing it here.
- [x] Commit: `icons: wire utility and system app icons`

**Publication:** After round review and push, verify the Pages run for the exact candidate and compare both public files with its Git blobs before stamping. Record both IDs and the run URL.

**Test checkpoint:** Run `python3 -m pytest tests/test_gallery.py::test_published_artifact tests/test_app_rules.py::test_catalogue -q`, `python3 -m pytest tests/test_approved.py -q`, `python3 tools/approved.py 16fe1edf0f174da42d74ae30a5d1c782f376e658 calculator calendar clock stickynotes onscreenkeyboard fonts diskmap rename zip imprint command` and `python3 tools/check.py`. Require all 99 exports and the exact approved paths. Retain the §5 negative controls for omitted approval, changed native bytes, stale evidence, missing measurement, failure notes and wrong-source exports. Require Pending after changing only a measured peer at 24 px, a failing comparison if Image Writer shows Imprint, and failure when the correct export exists only on disk. Also reject a missing value with intact keys, a false verdict and an omitted or repeated family by name.

> **Verified:** 2026-12-14 | §9 | e4cf85fb91957ff3cf2d7adfea4481e6b0450d64
> **Review:** `docs/reviews/d04-t01-s9.json`

## 10. brand.json in every program

Each program gets one pull request from `impossible-brand/brand-json` adding `brand.json` pinned to the pack commit that holds the 40 Brand app icons (Heliograph keeps Handoff locally), and the pinned launcher `brand_run.py`.

**Phase:** 5
**Needs:** app-pulls-brand
**Surface:** no
**Threat model:** Treat the program checkout, GitHub responses and branch tips as mutable. Isolate writes in a temporary worktree, protect concurrent pushes and never merge or expose credentials on failure.

**Build order:**

1. Write `tools/offer_pin.py` opening or updating one pull request per program. Done when: every program has one.
2. Keep pins current. Done when: a later pack commit updates the open pull request instead of opening another.

- [ ] Write `brand.json` (`{"commit": "<pack commit>", "requests": []}`) and `brand_run.py` in a temporary worktree of each program. Done when: the diff adds exactly those two files. Cheaper substitute: editing the program's checkout.
- [ ] Open the pull request with `gh pr create` from `impossible-brand/brand-json`, its body naming the app icon or Heliograph’s local Handoff and linking the gallery. Done when: every program lists it. Cheaper substitute: pushing to `main`.
- [ ] Force-update the branch only when the pack commit moves and the pull request is still open. Done when: a second pack commit leaves one pull request with the new pin. Cheaper substitute: a second pull request.
- [ ] Never merge it here; the program's run merges it under its own review. Done when: the tool has no merge call. Cheaper substitute: none.
- [ ] Write `tests/test_offer_pin.py` with a fake `gh`. Done when: `python3 -m pytest tests/test_offer_pin.py -q` passes and fails when the update path opens a duplicate.
- [ ] Commit: `consumers: brand.json for every program`

**Test checkpoint:** `python3 -m pytest tests/test_offer_pin.py -q` exits 0, and `gh pr list --repo rizonesoft/Calculator --head impossible-brand/brand-json` shows one pull request after a real run.

> **Withdrawn:** 2026-12-24 | moved to rizonesoft/ImpossibleIcons D01 T01 §5 and §12 (aeb819c). The operator decided on 2026-12-23, relayed by Oliver Grant (Heliograph 1798054449827270-e6e9f4 and 1798085934229507-940622), that icons are a product of their own: "Withdraw D04 T01 §10 with a pointer to both."

## 11. Impossible SDK identity moved here

> **Started:** 2026-12-24T06:52Z

**Corrected 2026-12-24:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-24T06:30Z; its review chain is kept as `docs/reviews/04-consumers/D04-T01-s11-chain1.md`.

The identity of Impossible SDK (the 22 pictures in its `brand/`: icon drawings, PNGs, `icon.ico`, wordmarks, banners, badges and social preview, MIT) is kept here as every other identity is, in `identity/sdk/`, and the SDK takes its `brand/` from there as a copy.

**Corrected 2026-12-24 before the work:** The plan was to pin a pack with `brand.json` and to render the small sizes with `icon_engine.py`. The family has a better way since: a `copy` row in `site/family.json` of the SDK, which its own workflow keeps in step, as for Iodine, Icons, Cursors, Wallpapers and Sounds. The pictures are taken byte for byte, the small sizes with their own drawings among them, so nothing is rendered again here.

**Corrected 2026-12-24 after plan review:** Six findings. The SDK keeps its `brand/README.md` and its own licence, so it takes two folders and eight single files, not the whole folder. A row follows the main branch of this repository and pins nothing: to go back to an older look, the commit is reverted here, and the next sync carries it. The design document and the goal above say so now. The notice is no picture of the pack; the website names it at each of the 22. `tools/brand.py` draws all pictures in a folder of its own before it replaces one, and refuses a checkout that is not this repository. The offer names the published commit of this repository, and its checkpoint compares the head of the pull request with the commit that was tested. The record names the import; a later redraw makes a new record.

**Corrected 2026-12-24:** The build began between d20dbc8 (06:28Z) and f074109 (06:37Z) without its `Started:` line. The line was written afterwards, before the re-plan, with an instant between the two.

**Corrected 2026-12-24 after the second plan review:** Ten findings, the threat model as it was. "Leaves every picture as it was" covers the exchange too: the tool exchanges the whole folder in one step, so it is never missing, and exchanges it back when anything after that fails or when somebody saved a file there while it drew. A link anywhere in the folder is refused, and so is a drawing with more than shapes and gradients. The record belongs to the commit that took the pictures in, so a redraw leaves it true and needs only the manifest of the pack. The way out and back was run with the real rows and the real repair between throwaway repositories.

**Phase:** 5
**Needs:** sdk-pulls-brand
**Surface:** no
**Threat model:** Read only the committed tree of the SDK at one commit, never its working folder, where its own run may work. A file that is no ordinary file, or a path outside `brand/` other than the root `LICENSE`, is refused. `tools/brand.py` writes in a checkout of this repository: a wrong folder is refused before the first write, and a failed render leaves every picture as it was. Nothing in the SDK is written but the branch of the pull request, from a worktree outside both folders. Until the SDK merged it, its own `brand/` stays the source of its README and website, so an open pull request breaks nothing.

**Build order:**

1. Copy the identity. Done when: the 22 pictures in `identity/sdk/` equal those in `brand/` of the SDK commit byte for byte, and its `LICENSE` equals the root one, with licence, credit and pack entry.
2. Publish it. Done when: `origin/main` holds it, since the row of the SDK is read from there.
3. Offer the SDK the change. Done when: one pull request from `impossible-brand/sdk-identity` is open or merged.

- [x] Copy the 22 pictures of `brand/` at the SDK's `origin/main` from Git into `identity/sdk/`, in the same folders. Done when: each blob has the same ID as there. Cheaper substitute: a copy of the working folder.
- [x] Record the commit and the SHA-256 of each file in `docs/quality/sdk-identity.json`. Done when: the record names 22 files and one commit. Cheaper substitute: the commit alone.
- [x] Keep the MIT notice of the SDK as `identity/sdk/LICENSE`, name it in `CREDITS.md`, `README.md` and at each of the pictures on the website, and give the pictures their status in `pack/identity.json`. Done when: `python3 tools/pack.py check` exits 0, the pack lists the 22 pictures and not the notice, and no text calls them GPL. Cheaper substitute: the row in `CREDITS.md` alone.
- [x] Say in `docs/program-banners.md` where the identity of the SDK stands and that `tools/brand.py` of the SDK draws it. Done when: the guide names both. Cheaper substitute: a comment in the test.
- [x] Write `tests/test_sdk_identity.py`. Done when: it passes, and fails for a changed byte, a missing file, one too many, another commit in the record, a changed notice and a card without its licence. Cheaper substitute: a count of files.
- [x] Open the pull request of the SDK. In `site/family.json` the folder `brand/icon` is no longer owned there, the SDK takes `icon/`, `png/` and the eight single files of `identity/sdk/` as its `brand/`, and Impossible OS takes `sdk.svg` from here. `tools/brand.py` gets `--brand`, the checkout of this repository whose `identity/sdk/` it reads and writes; the fonts and the comparison with WinUI stay as they are. Done when: the tests of the SDK pass in the worktree, among them a wrong folder, a link, a drawing with a script, a render that fails after the first picture and an exchange that is stopped; one real run with a changed drawing changes the pictures made from it; its check of the family says "in step" for each new row against the published commit of this repository, twice; `brand/` there is untouched but for its `README.md`; `brand/` at its `origin/main` still equals the import when the offer is made; and the text of the pull request names both commits. Cheaper substitute: deleting `brand/` in the SDK. **Corrected 2026-12-24:** offered as https://github.com/rizonesoft/ImpossibleSDK/pull/5, head 3557ee3db3e5f613efc77f0913491f06755b6801, base `main`. On that head: `tests/test_brand.py` and `tests/test_family_sync.py` 63 passed, and `tools/family_sync.py status` "in step" for the eleven rows twice against 7b5e15d. On 3ab331c1, five commits before it, which differs only in the check of `origin`: a redraw and its revert went out and back between throwaway repositories. Only a checkout whose `origin` is `rizonesoft/ImpossibleBrand` on github.com is drawn in, compared with a list of its whole addresses, so a fork or the same name on another host is refused before the first write. The run of the SDK added two commits of its own (f11fc5fc, 3ab331c1): a folder with the only copy of an edit is never deleted.
- [x] Commit: `identity: Impossible SDK's identity`

**Test checkpoint:** `python3 -m pytest tests/test_sdk_identity.py -q` and `python3 tools/pack.py check` exit 0, and `gh pr view --repo rizonesoft/ImpossibleSDK impossible-brand/sdk-identity --json state,headRefOid,baseRefName` names `OPEN` or `MERGED`, `main` and the commit that was tested.

> **Verified:** 2026-12-24 | §11 | e6e0cd0a25e3b040912ad23bfd4e5d77f20617cd
> **Review:** `docs/reviews/d04-t01-s11.json`

## 12. App icons embedded by the SDK build

A program's executable carries its app icon from its pinned pack. The SDK build (`app_build.py`) gains that step through one pull request to Impossible SDK from `impossible-brand/app-icon`.

**Phase:** 5
**Needs:** sdk-pulls-brand
**Surface:** no
**Threat model:** Treat manifests and downloaded renders as untrusted build inputs. Verify the pack pin, reject missing or corrupt frames and keep builds without a manifest unchanged. Limit SDK edits to the proposed worktree.

**Build order:**

1. Write the change in a temporary worktree of the SDK: `app_build.py` reads `brand.json`, resolves the pinned pack and embeds `app_<name>` as the program's icon resource. Done when: a sample program built with it shows the icon in Explorer.
2. Open the pull request. Done when: it is open with the sample's evidence.

- [ ] Add icon resolution to the SDK's `tools/app_build.py` in the worktree, through this repository's `tools/pinned.py` contract. Done when: a sample with `brand.json` builds with its icon. Cheaper substitute: copying the PNGs into each program.
- [ ] Build the Windows `.ico` from the pinned renders (16, 24, 32, 48, 64, 256). Done when: the `.ico` holds six frames. Cheaper substitute: one 256 frame.
- [ ] Keep a program without `brand.json` building unchanged. Done when: the SDK's own tests pass in the worktree. Cheaper substitute: none.
- [ ] Open the pull request with `gh pr create` from `impossible-brand/app-icon`. Done when: `gh pr list --repo rizonesoft/ImpossibleSDK --head impossible-brand/app-icon` shows it. Cheaper substitute: pushing to the SDK's `main`.
- [ ] Commit: `consumers: app icons in the SDK build`

**Test checkpoint:** `gh pr view --repo rizonesoft/ImpossibleSDK impossible-brand/app-icon --json state -q .state` prints `OPEN` or `MERGED`.

> **Withdrawn:** 2026-12-24 | moved to rizonesoft/ImpossibleIcons D01 T01 §12 (9a4bfcb). The operator decided on 2026-12-23, relayed by Oliver Grant (Heliograph 1798054449827270-e6e9f4 and 1798079732437253-b80993), that icons are a product of their own: "Withdraw yours with that pointer."

## 13. App icon check: referenced parts and the measure command

> **Started:** 2026-12-14T19:54:37Z

Historically, `tools/check_icons.py` accepted a main drawing whose only visible element is a `<use>` of a group that paints nothing, and its `--measure` comparison command was dropped in commit 8ad2e94. Both were found by the pinned reviewer in D01 T01 §1's reconciliations 2 and 3 (`docs/reviews/01-pack/D01-T01-s1.md`, findings 8 and 9), outside that section.

**Phase:** 5
**Needs:** none
**Surface:** no

**Corrected 2026-12-14:** D01 T01 §1 already restored traversal and measurement in 6e94867 and checked composited paint in 0e3334a. Keep both behaviours. Add the exact empty group case and a painting group control. Prove traversal matters by disabling it only in a scratch copy and requiring the control to fail. Keep the existing numeric measurement test and compare the live command output with every committed family and both native sizes. No artwork change. Use independently countable rectangular edges with different blur fractions at the two native sizes and vary one drawing at a time. Compare the staged result against a different working copy, excluding untouched families. Require nonzero status and a diagnostic for invalid geometry or a measurement-only render failure. Omit a failed measurement from the numeric rows.

**Build order:**

1. Follow each `<use>` to what it references before deciding a drawing paints something. Done when: an empty referenced group fails `empty`.
2. Settle `--measure`. Done when: the command reports both measured shares for each small drawing and fails on validation or measurement errors.

- [x] Resolve `<use>` references in `tools/check_icons.py`'s painted test: a `<use>` paints only when what it references paints. Done when: a main drawing whose only element is `<use href="#x-part"/>` of an empty `<g id="x-part"/>` fails `empty`. Cheaper substitute: refusing `<use>` in main drawings.
- [x] Settle the `--measure` option of `tools/check_icons.py`, dropped in 8ad2e94 when the check moved from renders to geometry: retain the restored option and document the separate geometry check. Done when: `--measure` exits 0 printing one line per small drawing, and the docstring explains its role beside the geometry check. Cheaper substitute: leaving it silently gone.
- [x] Add both cases to `tests/test_check_icons.py`. Done when: `python3 -m pytest tests/test_check_icons.py -q` passes and fails when the reference resolution is removed.
- [x] Commit: `check_icons: referenced parts must paint; --measure settled`

**Test checkpoint:** `python3 -m pytest tests/test_check_icons.py -q` exits 0, and `python3 tools/check_icons.py` exits 0 on the committed icons. Run `python3 tools/check_icons.py --measure` and require one line per family per native size with both numeric blur shares in range.

> **Verified:** 2026-12-14 | §13 | c9d82d19d99d027fb616ba618c3795fea42db361
> **Review:** `docs/reviews/d04-t01-s13.json`

## 14. Pending collection transport diagnostics

> **Started:** 2026-12-14T07:42:04Z

> **Spawned-by:** D04 T01 §2 (completion review)

When a pending collection cannot look up main, report the same safe transport failure category as an ordinary fetch and defer the claim.

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Reproduce the lost diagnosis through pending collection. Done when: a transport error produces a generic read failure before repair.
2. Reuse the Git transport classifier. Done when: the operator sees the affected consumer and failure category without raw diagnostics.

- [x] Exercise failed SSH authentication, DNS and unknown transport errors through the pending CLI in `tests/test_requests.py`. Done when: each refuses selection without checkout changes and no private diagnostic text escapes. Cheaper substitute: testing the classifier alone.
- [x] Preserve the safe category from `ls-remote` through `tools/os_probe.py` and `tools/requests.py`. Done when: the pending and ordinary transport errors give the same actionable reason. Cheaper substitute: exposing Git stderr.
- [x] Fail the pending lookup specifically and compare with ordinary fetch. Done when: both CLIs identify the consumer and the same safe authentication, network or numeric exit reason, without echoing raw output.
- [x] Test a reachable remote without main and a stalled transport in both modes. Done when: the operator sees remote ref unavailable or a timeout respectively, selection fails and pending collection preserves the checkout.
- [x] Exercise the unchanged, changed and interrupted pending queues. Done when: unchanged reports success, changed defers until persisted and an interrupted write defers until recovery.
- [x] Commit: `requests: retain safe pending transport diagnostics`

**Test checkpoint:** `python3 -m pytest tests/test_requests.py tests/test_os_probe.py -q` passes and `python3 tools/requests.py collect --pending` leaves the queue unchanged. Expect exit 0 with unchanged inputs. Expect exit 1 and a defer claim message for changes or pending recovery.

> **Verified:** 2026-12-14 | §14 | d5da781369b317af7be32a8e80c848559c155432
> **Review:** `docs/reviews/d04-t01-s14.json`

## 15. Pages deployment retry regression

> **Started:** 2026-12-14T08:08:34Z

> **Spawned-by:** D04 T01 §14 (completion review)

Keep the gallery deployment replay available to anyone reviewing the Pages gate repair in d5da781.

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Exercise the old and current workflows locally. Done when: the historical failure and the repaired outcome are reproducible offline.
2. Document the command. Done when: the reviewer can rerun it without publishing a site.

- [x] Retain the replay in `tests/test_pages.py` with an isolated fake GitHub CLI. Done when: upload and deploy agree on distinct names across two attempts and a delayed artifact listing retries before deployment. Cheaper substitute: checking just the workflow text.
- [x] Show the old workflow at 55406e9 fails the same replay and record the invocation and dependencies in `README.md`. Done when: a reviewer can reproduce both outcomes without a network connection. Cheaper substitute: recording only a green CI link.
- [x] Reject persistent zero and duplicate counts with a bounded wait, the affected attempt and no deployment. Check an API refusal stops publication too.
- [x] Assert the workflow grants Actions read access and supplies the job token. Check the exact repository, run ID and name with the first artifact already visible during the second upload.
- [x] Keep the old workflow as a byte-exact Git blob fixture. Require the specific duplicate attempt name failure in a shallow checkout without Git history.
- [x] Commit: `ci: retain the gallery deployment retry replay`

**Test checkpoint:** `python3 -m pytest tests/test_pages.py -q` passes against the fixed workflow and demonstrates the old failure.

> **Verified:** 2026-12-14 | §15 | 59ecfc96f654f69b9cf7af904f460a0d158bf059
> **Review:** `docs/reviews/d04-t01-s15.json`

## 16. Pages retry timing across split delays

> **Started:** 2026-12-14T08:25:41Z

> **Spawned-by:** D04 T01 §15 (completion review)

Measure elapsed backoff between artifact listing calls in the offline Pages replay. One delay can consist of several sleep commands.

**Phase:** 5
**Needs:** none
**Surface:** no

**Build order:**

1. Reproduce the false failure from splitting a bounded delay. Done when: an extra second after poll two triggers the old count assertion despite the 25 second total.
2. Verify timing per polling interval. Done when: split delays work and missing waits or an exhausted deadline still fail.

- [x] Exercise the existing replay with multiple sleeps between polls, including a changed first delay. Done when: a bounded wait passes with the right listing and attempt diagnostic. Cheaper substitute: deleting the sleep checks.
- [x] Check positive elapsed time between successive calls, total requested time below the step deadline, exact upload identity and refusal handling. Done when: extra sleeps cannot hide immediate retries or overlong waits. Cheaper substitute: counting sleep processes.
- [x] Move the wait after poll two to the next interval without changing count or total, and check a final sleep reaching the deadline exactly. Require both failures for missing and duplicate uploads.
- [x] Verify a split before poll two on delayed success, with two correct listings and exit zero. Verify refusal returns failure on one call with zero requested delay.
- [x] Commit: `ci: measure Pages backoff between polls`

**Test checkpoint:** `python3 -m pytest tests/test_pages.py -q` passes. Replay the split, missing and overlong delay variants offline and record their results.

> **Verified:** 2026-12-14 | §16 | 436dbb7497bdc8b5f318de5b6652b67edd068c9e
> **Review:** `docs/reviews/d04-t01-s16.json`

## 17. Probe of the pull rule without a copy of every prompt

> **Started:** 2026-12-24T02:51Z

**Corrected 2026-12-24:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-24T02:45Z; its review chain is kept as `docs/reviews/04-consumers/D04-T01-s17-chain2.md`.

**Corrected 2026-12-24:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-24T02:40:49Z; its review chain is kept as `docs/reviews/04-consumers/D04-T01-s17-chain1.md`.

The probes `app-pulls` and `sdk-pulls` answer "could not verify" for 39 of 40 programs and for Impossible SDK, although each of their `docs/unattended-prompt.md` on `origin/main` holds the rule word for word (measured on 2026-12-24). `pull_rule()` in `tools/os_probe.py` compares a SHA-256 of the whole prompt with three stored ones, `PROMPT_CONTEXTS`, and `sdk_pulls()` a SHA-256 of the whole generator, so every unrelated edit there stops §10 and §11 here. The phrase lists around it (`independent_note()`, `local_step()`) exist only to excuse single lines from that comparison.

**Corrected 2026-12-24 after plan review:** Six gaps, all taken: a withdrawal that refers back to the rule is in scope, the generator is followed to the prompt that it writes, a sentence about pull requests needs no forbidding word to be refused and an artwork credit is none, the OS-only rule is a state of its own, each fault of a file has its own reason, and the live run must be green for the whole fleet.

**Corrected 2026-12-24 after the second plan review:** A new program is a repository of its own, and `app-pulls` judges the prompt that it commits before any pull request is opened there. So nothing here claims what the generator of Impossible SDK will write: its base prompt comes from another repository, and only a run could show it. `sdk-pulls` answers for Impossible SDK itself, and for the one literal that its generator adds. The rule must also stand under the title of the prompt, not under a heading that retires it, and a probe that runs out of time says which repositories it judged.

**Corrected 2026-12-24 after the third plan review:** The threat model below stays as it was reviewed, since `replan` allows two re-plans; the items are wider than it, and they decide. A sentence that stops incoming work from anybody is in scope, a file with a NUL byte is no text, what was judged survives the watchdog too, and the offer command gives the reason that the probe gives. A rule with no heading above it is accepted, in a prompt as in the fragment `PULLS`, since no heading retires it. A `PULLS` that spans several lines of source is read by the probe, and the offer refuses to edit it and says so.

**Phase:** 5
**Needs:** none
**Surface:** no
**Threat model:** Linux and WSL with Python 3.12 or newer and markdown-it-py; one writer in the main checkout. The prompts and the generator are committed text of sibling repositories at `origin/main`: data, never run and never followed. A wrong yes opens §10 and §11 and an unwanted pull request, so a doubt is a no with its reason. In scope: a rule that is missing, doubled, reworded, quoted, inside code or a comment; a sentence elsewhere that speaks of pull requests or of their branches, that stops what comes from Impossible Brand, or that takes back an earlier rule by reference; a `PULLS` literal of the generator that is not the rule; a repository whose git is slow; a file that is absent, too large, not text or unreadable. Out of scope: a taking back that names none of these, and what a new program gets from the generator, since that program is judged by its own committed prompt.

**Build order:**

1. Judge the rule and the sentences beside it. Done when: the prompts of today are accepted and each planted refusal is named.
2. Judge the generator of Impossible SDK by its one literal `PULLS`. Done when: an unrelated change of the generator changes nothing.
3. Take away what served only the old comparison. Done when: no stored digest of another repository's text is left in `tools/os_probe.py`.

- [x] Return from `pull_rule()` of `tools/os_probe.py` the rule and whether it names `impossible-brand/`, for one rule that equals a reviewed wording and stands as a list item of its own at the top level, under no heading or under the title `# Unattended run`. Done when: the OS-only wording gives "eligible for an offer", the wording with both gives "taken", and a missing, a second, a reworded, a quoted and a fenced rule, one in a comment and one under `## Retired instructions` or `# Revoked` are each refused with that word. Cheaper substitute: one accepted wording, so that a new program can never be offered the rule.
- [x] Refuse in `pull_rule()` any other sentence that speaks of pull requests, `gh pr`, `impossible-os/` or `impossible-brand/`, unless it equals one of the few in `REVIEWED_SENTENCES`. Done when: "Pull requests from Impossible Brand belong in the closed queue.", "Leave `impossible-os/` branches alone." and "PRs wait until January." are refused with their words, and the sentence of Impossible SDK about what is done between sections is accepted. Cheaper substitute: a list of forbidding words.
- [x] Refuse in `pull_rule()` a sentence that names Impossible Brand, names incoming work (contributions, submissions, patches, offers, proposals), or refers back to a rule ("the preceding rule", "everything above", "this policy", "those", "item seven"), and stops or limits something. Done when: "Freeze submissions by Impossible Brand.", "All outside contributions are frozen for testing.", "Disable the preceding rule until further notice." and "Everything above is suspended." are refused with their words, and "Only the icons are supplied by Impossible Brand." and an added, a changed and a removed line on another subject change nothing. Cheaper substitute: a refusal of every line that names Impossible Brand.
- [x] Read in `sdk_pulls()` the one literal `PULLS` that `tools/new_app.py` assigns at the top level, and have `pull_rule()` judge it. Done when: a second assignment, a value that is no literal, a literal that no function reads and one that is not the rule are each refused, a literal without a title is accepted, an unrelated function or literal that is added changes nothing, and the docstring says that a new program is judged by its own prompt. Cheaper substitute: a new digest of the generator.
- [x] Give in `takes_brand_pulls()` one true reason for each fault: absent file, over 1 MiB, not UTF-8, a NUL byte, git that fails or ends late, a generator that does not parse, and the refusals above with at most 120 characters of the sentence. Done when: a fleet with one of each names every repository, its path and its own reason, exits 1, and still judges the others. Cheaper substitute: "could not verify".
- [x] Keep what `probe_pulls()` judged when the time of the probe ends, handing each judgment to `supervise()` before the next repository starts. Done when: a fleet with one withdrawal and then several repositories that stall exits 1 within its 8 seconds, names the withdrawal and the first repository that was not judged and counts the rest, both when the clock of the probe ends it and when the watchdog kills it. Cheaper substitute: the word "deadline" alone.
- [x] Print in `tools/offer_pulls.py` the reason of a refusal of the rule in place of the name of its exception, and refuse to edit a `PULLS` that spans lines. Done when: a withdrawn rule and a split OS-only literal each give the repository, the path and the reason, exit 1 and leave no branch. Cheaper substitute: "failed: ValueError".
- [x] Remove `PROMPT_CONTEXTS`, `generator_identity()`, `independent_note()`, `schedule_base()` and `local_step()` from `tools/os_probe.py`, and from `tests/test_offer_pulls.py` the cases that serve them alone. Done when: `grep` finds none of the five names in `tools/` and `tests/`, each case that is kept or taken away is counted in the findings file, and `tools/offer_pulls.py` still reads its rule back through `pull_rule()`. Cheaper substitute: leaving them unused.
- [x] Prove in `tests/test_offer_pulls.py` that both commands agree, with the committed prompt and generator of Impossible SDK and the prompt of a program as fixtures. Done when: for each refused case the probe exits 1, `tools/offer_pulls.py` exits 1 and writes nothing, and both print the repository, the path and the same reason, an OS-only prompt gets one offer that changes only the rule, and a prompt that takes both stays byte for byte as it is. Cheaper substitute: tests of the functions alone.
- [x] Commit: `consumers: the probe reads the pull rule, not the whole prompt`

**Test checkpoint:** `python3 -m pytest -q tests/test_os_probe.py tests/test_offer_pulls.py` exits 0; `python3 tools/os_probe.py app-pulls` and `python3 tools/os_probe.py sdk-pulls` each exit 0 within 8 seconds for every program and Impossible SDK at revisions that the findings file records; and a copy of the fleet with one planted withdrawal exits 1 and names that repository and its sentence.

> **Verified:** 2026-12-24 | §17 | 22290bf25bdb5d3224c48be22635275075439810
> **Review:** `docs/reviews/d04-t01-s17.json`

## Verification

- `python3 tools/requests.py collect` twice changes nothing; every program's `origin/main` has `brand.json` pinned to a pack whose manifest holds its promoted `app_<name>` icon.
- `python3 scripts/todo-graph.py validate` and `python3 scripts/todo-graph.py plan --check` pass.
