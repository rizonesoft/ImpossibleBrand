---
schema_version: 1
id: contract-and-pack
domain: 01-pack
status: done
title: "TODO-01 -- Contract, Palette and Pack"
---

# TODO-01 -- Contract, Palette and Pack

> **Goal:** This repository validates its art against a pinned copy of the Impossible OS contract, every seeded source names its colours from `palette.json`, and `pack/manifest.json` describes the pack a consumer pins.

> **Current state:** Measured 2026-11-25. The seed (commits `0a43272` and `6f96b9a`) holds 26 icon sources in `icons/src/` with literal hex colours, their renders in `icons/color/<size>/`, the fingerprints in `icons/color/SOURCES.sha256` (260 lines: sources from `icons/`, renders from `icons/color/`), 59 Adwaita cursors in `cursors/`, the identity in `identity/` and wallpapers in `wallpapers/`. There is no `tools/`, no `tests/`, no `contract/`, no `pack/` and no `palette.json`. Impossible OS does not yet publish a contract; its roadmap is gaining the section that generates one.

## Inputs

- `docs/specs/2026-11-25-brand-split-design.md`, sections "What is the contract this repository validates against?" and "What is the brand pack?": the governing design for every section here.
- `docs/icons.md`: the palette values (manila, logo blues, grey ramp, recycle bin glass, terminal slate) that `palette.json` records.
- Impossible OS (`rizonesoft/impossible-os`): the contract it generates as `docs/design/brand-contract.json` on its `main` (OS TODO-01 §11), holding `profile`, `tokens`, `sizes`, `icons` and `cursors` with a provider per icon. Built by the OS roadmap, never here; this file reads it only through `tools/os_probe.py` and `tools/contract.py`.
- Sibling checkouts in `~/impossible/` (the program repositories and Impossible SDK): read only, through their `origin/main` refs.

## Outcome

- `python3 tools/contract.py pull <OS commit>` writes `contract/os.json` and `contract/source.json` from that exact OS commit, and refuses anything else.
- `python3 tools/check.py` exits 0 on the tree and names the file and rule for an off-profile element, a literal colour, an unprefixed gradient id, a stale render, a stale manifest or a contract name the pack lacks.

**Adjacency:** list=not-applicable (assets are found by name in the manifest, which `tools/pack.py` writes); document=not-applicable (nothing here is carried or printed); settings=applicable @ D01 T01 §1; reporting=applicable @ D01 T01 §6; notifications=applicable @ D01 T01 §10; permissions=not-applicable (public repository, no roles); audit=applicable @ D01 T01 §2; exchange=applicable @ D01 T01 §5; reverse=applicable @ D01 T01 §4

**Adjacency rationale:** The one setting is where the OS checkout is (`.conclave/local.toml`, owned by §1). The check report is the reporting surface (§6). Release notices go to Impossible OS via Heliograph (§10). The pulled contract records the OS commit it came from, which is the audit trail (§2). The manifest is the export every consumer imports (§5). The colour migration must be reversible: resolving the named sources gives back the original bytes (§4).

## Implementation Order

| Order | Section | Deliverable | Depends On | Status |
| ----- | ------- | ----------- | ---------- | ------ |
| 1 | §1 | OS locator and Need probes | -- | [x] |
| 2 | §2 | Contract pull at a pinned OS commit | §1 | [x] |
| 3 | §3 | Art palette file | -- | [x] |
| 4 | §4 | Named colours in every seeded source | §3 | [x] |
| 5 | §5 | Pack manifest generator | §4, §8 | [x] |
| 6 | §6 | Brand check | §4, §5, §8 | [x] |
| 7 | §7 | Check wired into commits and runs | §6 | [x] |
| 8 | §8 | First contract pull | §2 | [x] |
| 9 | §9 | Replacement-ref regression independent of the caller | §2 | [x] |
| 10 | §10 | OS pack defaults, cursor themes and release notices | -- | [x] |
| 11 | §11 | Checkout-relative policy through symlinks | §1 | [x] |

## 1. OS locator and Need probes

> **Started:** 2026-11-25T19:06:39Z

The Needs `os-contract`, `app-pulls-brand`, `sdk-pulls-brand` and the five `designs-<set>` Needs in `todo/plan.json` are proven by `tools/os_probe.py`. It finds the Impossible OS checkout and the consumer checkouts and reads only committed refs, without network access, so a probe answers inside the graph's 10-second probe limit. A Need on another repository becomes met once that repository's change reaches the local `origin/main` ref: `tools/os_probe.py fetch` refreshes those refs with a bounded fetch, and D01 T01 §7 runs it before every unattended run, so readiness follows the next run start or a manual fetch, never a remote change alone.

**Corrected 2026-11-25:** the locate item said a sibling search only. The OS checkout on this machine is `~/projects/impossible-os`, not a sibling of `~/ImpossibleOS/ImpossibleBrand`, so the search also covers the parent's siblings.

**Corrected 2026-11-25:** the documentation item said to add the key to `.conclave/local.example.toml`, which the base kit owns (`.conclave/kits.json`); a project edit there comes back as a `.kit-new` hand merge on every kit update.

**Corrected 2026-11-25 (plan review, `docs/reviews/01-pack/D01-T01-s1.md`):** `app-pulls` read a glob of sibling `app.json` files and any mention of `impossible-brand/`; it now reads only `kind: program` entries of `consumers.json` and the operative acceptance line. `designs` checked keys only; it now proves the requested set, a real date, a board and committed files. The 3-second limit per git call became a whole-command deadline as well. The locator verifies the `origin` it reads and handles linked worktrees. The checkpoint runs `detect` on fixtures whose refs disagree.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/os_probe.py` with `locate`, `contract`, `app-pulls`, `sdk-pulls`, `designs` and `fetch`. Done when: each probe prints one line and exits 0 when met, 1 when not.
2. Write `tests/test_os_probe.py` against throwaway git repositories whose `HEAD`, working tree and `origin/main` disagree. Done when: every subcommand is shown both met and not met through the CLI and through `todo-graph.py detect`.

- [x] Resolve the OS checkout in `tools/os_probe.py locate`: `paths.impossible_os` in `.conclave/local.toml` wins; without it, search `../*` and `../../*/*` (sorted) for a checkout whose `origin` URL names `rizonesoft/impossible-os`, reading `.git/config`, or a linked worktree's common config through its `.git` file. Done when: it prints the path. Cheaper substitute: a hardcoded home path.
- [x] Refuse in `locate` with one line and exit 1: an unreadable or invalid `.conclave/local.toml` (naming the TOML error), a configured path that is not a checkout or whose `origin` is not `rizonesoft/impossible-os`, no match ("set paths.impossible_os in .conclave/local.toml"), and two or more matches (naming them). Done when: each case is tested and a configured path wins over a discoverable clone. Cheaper substitute: the first match.
- [x] Document `paths.impossible_os` in `tools/os_probe.py --help`, in the refusal message, and in the spec's contract section. Done when: `--help` names the key and `.conclave/local.toml` stays ignored. Cheaper substitute: an environment variable nobody documents.
- [x] Implement `contract`: met when `docs/design/brand-contract.json` is a blob at the located OS's `origin/main`. Done when: a fixture whose working tree and a local branch hold the file but `origin/main` does not exits 1, and exits 0 once `origin/main` has it. Cheaper substitute: checking the working tree, which another run may be editing.
- [x] Implement `app-pulls`: read `consumers.json` (D04 T01 §1) and check every `kind: program` entry; exit 1 naming the reason when the file is missing, invalid or lists no program, or a program's checkout `../<name>` is missing or has another `origin`. Done when: a mixed list whose OS and SDK lack the rule is met, and a missing checkout fails naming it. Cheaper substitute: a glob of working-tree `app.json` files.
- [x] Count a program as taking brand pulls only when its `origin/main:docs/unattended-prompt.md` has a line containing `Take only branches named` that names `impossible-brand/`. Done when: a prompt that mentions `impossible-brand/` elsewhere while that line names only `impossible-os/...` fails naming the program. Cheaper substitute: any mention of the branch prefix.
- [x] Implement `sdk-pulls` with the same line rule on the `kind: sdk` consumer's `origin/main:docs/unattended-prompt.md`. Done when: both outcomes and the mention-elsewhere case are tested. Cheaper substitute: reading the SDK working tree.
- [x] Implement `designs <set>`: met when `design/<set>.json` at this repository's `HEAD` parses, its `set` equals `<set>`, `approved` is a real `YYYY-MM-DD` date, `board` is a non-empty string, and `files` is a non-empty list of repository-relative paths (no `..`, not absolute) that are all blobs at `HEAD`. Done when: missing, malformed JSON, a copied manifest of another set, no approval, an uncommitted file and a listed folder each exit 1, and a complete set exits 0. Cheaper substitute: checking keys only.
- [x] Bound the whole probe with an 8-second deadline and every git call with the lesser of 3 seconds and the time left, each call in its own process group that is killed on timeout. Done when: a fake `git` that sleeps returns within 10 seconds, and several slow but successful calls still end within the deadline with no descendant left. Cheaper substitute: `subprocess.run(timeout=...)` alone, which leaves children.
- [x] Implement `fetch`: a bounded `git fetch origin main` for the OS and every consumer checkout, 20 seconds each, reporting each failure and exiting 1 if any failed. Done when: a fixture remote change is invisible to `contract` before `fetch` and met after it. Cheaper substitute: fetching inside a probe, past its 10-second limit.
- [x] Write `tests/test_os_probe.py`: every subcommand met and not met, refs that disagree, and `python3 scripts/todo-graph.py detect` run on fixture checkouts with `CONCLAVE_HAVE` cleared, listing each of `os-contract` and the five `designs-<set>` Needs only when met. Done when: `python3 -m pytest tests/test_os_probe.py -q` passes and fails when `contract` reads the working tree.
- [x] Commit: `tools: OS locator and Need probes`

**Test checkpoint:** `python3 -m pytest tests/test_os_probe.py -q` exits 0, and on this machine `python3 scripts/todo-graph.py detect` does not list `os-contract` while the OS `origin/main` lacks `docs/design/brand-contract.json`.

> **Verified:** 2026-12-12 | §1 | 939ac74852a7072c2e7445c15544d5e36bca9592
> **Review:** `docs/reviews/d01-t01-s1.json`

## 2. Contract pull at a pinned OS commit

> **Started:** 2026-11-25T19:51Z

**Corrected 2026-11-25:** re-planned with `todo-graph.py replan`; the build first began at 2026-11-25T19:07:29Z; its review chain is kept as `docs/reviews/01-pack/D01-T01-s2-chain1.md`.

`tools/contract.py pull <commit>` copies the OS contract from that commit, never from a working tree, and records where it came from and what changed.

**Corrected 2026-11-25:** this section waited on `os-contract` as a whole, though only its first real pull needs the OS to publish the contract; that item moved to §8, which carries the Need, so the tool is built and tested on fixtures now.

**Corrected 2026-11-25 (plan review, `docs/reviews/01-pack/D01-T01-s2-chain1.md`):** the pair was written by two renames, which can publish a mixed pair; it is now published as one folder with recovery. The pin checks now prove ancestry of `origin/main`, the shape rules are defined field by field, `show` reads the changes the last successful pull recorded, `pulled` is a UTC time, and the checkpoint runs on fixtures, leaving the real read-back to §8.

**Corrected 2026-11-25 (round 1, `docs/reviews/01-pack/D01-T01-s2-chain1.md`):** the shape item dropped the profile's attributes, which the governing design and OS TODO-01 §11 both require; it now requires them. A lock (`build/contract.lock`) keeps readers from recovering while a pull publishes, and a damaged pin is refused unless `pull --replace-damaged` is given, which records why.

**Corrected 2026-11-25 (re-plan after reconciliation 2, `docs/reviews/01-pack/D01-T01-s2-chain1.md`):** the publish item promised the previous pair after an interruption at each step, while its own recovery procedure removes a leftover `contract.prev/` beside `contract/`, which keeps the new pair after the rename of `contract.tmp/` to `contract/`. The two cannot both hold. The item now names that rename as the commit point and promises the previous pair before it and the new pair after it, each byte for byte in a fresh process.

**Corrected 2026-11-25 (plan review of the re-plan, `docs/reviews/01-pack/D01-T01-s2.md`):** a failure while removing `contract.prev/` after the commit point now reports the new pin with its cleanup pending and exits 0, never a refusal with the pin changed; the commit point is durable from the sync of the repository folder that follows it, and a failed sync is its own outcome; the refusal matrix is generated from the required fields; a provider change under one name, the stored digest and an expired lock wait are each proven.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/contract.py` with `pull`, `show` and `load`. Done when: `pull` publishes `contract/os.json` byte for byte from `git show <commit>:docs/design/brand-contract.json` with `contract/source.json` beside it.
2. Write `tests/test_contract.py` on fixture OS repositories whose requested commit, `origin/main` tip and working tree hold different contracts. Done when: every refusal before the commit point leaves an existing pull byte for byte.

- [x] Find the OS with §1's locator and refuse with the reason and exit 1, changing nothing, when it is not found, has no `origin/main`, or the commit has no `docs/design/brand-contract.json`. Done when: each case is tested through the CLI. Cheaper substitute: a path argument.
- [x] Accept only a full 40-character hex commit that is a commit object and an ancestor of the OS `origin/main` (`git merge-base --is-ancestor`). Done when: a short hash, a branch name, an unknown hash, a tree or blob id and a commit only on another branch are each refused, and an older ancestor of `origin/main` is accepted with its own bytes. Cheaper substitute: accepting `HEAD`.
- [x] Validate the shape before writing: `profile` an object with a non-empty `elements` list of strings and `attributes` (a non-empty list of names, or an object from listed element to such a list); `tokens` a list of unique non-empty strings; `sizes` a non-empty list of unique positive integers; `icons` a list of objects with a unique `name` (`[a-z0-9_]+`), `provider` of `colour` or `glyph` and a non-empty `used_for`; `cursors` a list of unique names, each a string or an object with `name` (`[a-z0-9_-]+`). Done when: a matrix generated from those required fields (each missing, each of the wrong type, nested ones included, a cursor object's `name` among them) is refused through the CLI naming the field, with an existing pin kept byte for byte. Cheaper substitute: a hand-picked list of bad files.
- [x] Publish the pair as one folder: write `contract.tmp/` beside `contract/`, rename `contract/` to `contract.prev/`, rename `contract.tmp/` to `contract/` (the commit point) and sync the repository folder, then remove `contract.prev/`; every `pull`, `show` and `load` first recovers an interrupted pull (`contract.prev/` without `contract/` is renamed back; a leftover `contract.prev/` or `contract.tmp/` beside `contract/` is removed). Done when: in a fresh process, a pull interrupted before the commit point leaves the previous pair byte for byte (or no pair after an interrupted first pull), one interrupted after it leaves the new pair byte for byte as an uninterrupted pull writes it, a failed folder sync exits 1 saying the new pin is in place but not confirmed on disk, and a failed removal of `contract.prev/` exits 0 reporting the new pin with its cleanup pending. Cheaper substitute: two renames in place.
- [x] Write `contract/source.json` as `{"commit", "sha256", "pulled", "previous", "changes"}`: `sha256` the SHA-256 of `os.json`'s bytes, `pulled` the UTC time of the pull as `YYYY-MM-DDTHH:MM:SSZ`, `previous` the commit pulled before or null, `changes` the icons (with provider) and cursors added and removed against the previous pull, so a provider change under one name is a removal and an addition. Done when: a test with a fixed clock reads back the commit, the time and the changes, compares `sha256` with one it computes from the OS blob, and sees a glyph-to-colour handover as both lines. Cheaper substitute: the commit alone.
- [x] Print in `tools/contract.py show`, from `contract/source.json` alone, the commit, the time and each change as `+ icon printer (colour)` or `- cursor wait`. Done when: a first pull shows every name as added, an unchanged pull shows no change, a refused pull leaves the last report, and `show` with no pull exits 1 with "no contract pulled yet". Cheaper substitute: printing the whole file.
- [x] Give `load()` to the other tools: it recovers, then returns the validated contract and its source. Done when: a mixed pair (an `os.json` whose sha256 differs from `source.json`) is refused naming both files. Cheaper substitute: each tool reading the JSON itself.
- [x] Write `tests/test_contract.py` for every refusal, the interrupted pull, ancestry, the clock, `show`, and a lock held past the 30-second wait (refused with "another contract pull holds build/contract.lock", the pin kept, a pull after release succeeding). Done when: `python3 -m pytest tests/test_contract.py -q` passes and fails when shape validation is removed.
- [x] Commit: `contract: pull the OS contract at a pinned commit`

**Test checkpoint:** `python3 -m pytest tests/test_contract.py -q` exits 0, its fixture pull reports the exact fixture commit through `tools/contract.py show --root <fixture checkout>`, and on this tree `python3 tools/contract.py show` exits 1 with "no contract pulled yet" until §8.

> **Verified:** 2026-12-13 | §2 | e80470059396197315ae401301113928875a4304
> **Review:** `docs/reviews/d01-t01-s2.json`

## 3. Art palette file

> **Started:** 2026-12-13T00:10:06Z

`palette.json` names every art colour once, with its light, dark and high-contrast value, so icons can follow the theme and the check can refuse a stray hex value.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Extract every colour used in `icons/src/*.svg`, `identity/logo.svg` and `identity/shortcuts/*.svg` into `palette.json`. Done when: no colour in those files lacks a palette entry.
2. Document the palette in `docs/icons.md`. Done when: the Palette section names entries, not raw hex.

- [x] Write `tools/palette.py extract` listing every distinct colour and opacity in the sources with the files using it. Done when: its output for the seed is committed as the starting point of `palette.json`. Cheaper substitute: a hand count.
- [x] Name the entries in `palette.json` by family and role (`manila.front.top`, `logo.blue.mid`, `neutral.200`, `glass.rim.light`, `terminal.slate.top`). Done when: every extracted colour maps to exactly one entry. Cheaper substitute: names like `color1`.
- [x] Give every entry `light`, `dark` and `contrast` values, taking `dark` from the seed where icons are theme-neutral and `contrast` from OS `color.themes.high-contrast` or the owner-approved interim Brand theme while that key is absent. Done when: `tools/palette.py lint` passes (every value a 6-digit hex, every role in each theme). Cheaper substitute: copying `light` into all three.
- [x] Rewrite the Palette section of `docs/icons.md` to cite entries. Done when: no 6-digit hex remains in that section. Cheaper substitute: leaving both.
- [x] Write `tests/test_palette.py`. Done when: `python3 -m pytest tests/test_palette.py -q` passes and fails when one source colour is removed from `palette.json`.
- [x] Commit: `palette: name every art colour`

**Corrected 2026-12-13:** The original seed has grown. Inventory all 264 current system drawings and four identity SVGs at 15ee410, including size overrides and generated art. Preserve the extraction as light values and colour and explicit opacity usage by file in palette.json. Use semantic role names, preserve theme-neutral dark values and check exact coverage and documentation. The original plan required published OS rules before completion. The owner and OS answer 1797121214158615-bb870c authorize an interim Brand palette until OS D08 T03 §9 publishes `color.themes.high-contrast`. Read the OS checkout's committed origin/main after refresh. Keep the explicit role map and require matching colours and at least 7:1 for the three foreground/background pairs. A present, invalid theme fails. At publication update the contrast values and mappings against that revision, remove the interim swatches and rerun lint and tests. No source renaming or light/dark changes are needed.

**Corrected after plan review:** Check the complete three-theme palette before §4. Test absent and published keys, incorrect assignments, missing and surplus entries and changed dark values. Pin baseline extraction to 15ee410e2ee86a61d4290686080bc6fca7078399 for §4 reversal. Verify every paint and explicit opacity association, including overrides, and test the documented family roles and order against their baseline values.

**Test checkpoint:** `python3 -m pytest tests/test_palette.py -q` exits 0 and `python3 tools/palette.py lint` exits 0.

> **Verified:** 2026-12-13 | §3 | c6c39f5aaa038531ffe9c072a386659cf5f6c84d
> **Review:** `docs/reviews/d01-t01-s3.json`

## 4. Named colours in every seeded source

> **Started:** 2026-12-13T00:56Z

**Corrected 2026-12-13:** re-planned with `todo-graph.py replan`; the build first began at 2026-12-13T00:35:14Z; its review chain is kept as `docs/reviews/01-pack/D01-T01-s4-chain1.md`.

Every colour attribute in a source becomes `palette:<entry>`, and `tools/palette.py resolve` turns a source back into plain SVG for a theme, so the OS renderer only ever sees colours it can draw.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/palette.py migrate` and `resolve`. Done when: `resolve --theme light` of a migrated source equals the seeded file byte for byte.
2. Migrate 263 hand-authored system drawings, the logo and three shortcut SVGs. Done when: XML comparison proves the exact named attributes on all 267 drawings, including the 126 Registry Editor paint fallbacks.

- [x] Implement `migrate` to replace `fill`, `stroke`, `stop-color` and `flood-color` hex values with `palette:<entry>`. Done when: a fixture with every attribute kind migrates and a colour with no entry is refused. Cheaper substitute: a regex over the whole file, which would also hit ids and comments.
- [x] Implement `resolve --theme <light|dark|contrast>` writing plain SVG to stdout or `--out`. Done when: resolving every migrated source for `light` reproduces the seeded bytes (the reversal proof). Cheaper substitute: resolving only the files that look simple.
- [x] Leave generated sources alone: `recycle_bin_full.svg` is migrated by its generator in D02 T01 §2. The Silk SVGs no longer ship. Done when: `migrate` refuses a file whose second line says `Generated by`. Cheaper substitute: migrating generated output, which the next generator run would undo.
- [x] Migrate `icons/src/*.svg`, `identity/logo.svg` and `identity/shortcuts/*.svg`. Done when: the reversal test passes for all of them. Cheaper substitute: migrating only the icons.
- [x] Write `tests/test_migrate.py` including the exact historical reversal at 39fc5f3 and a separate current-tree round trip. Done when: `python3 -m pytest tests/test_migrate.py -q` passes and fails when `resolve` drops opacity, dispatches any role to the wrong theme or bypasses atomic output.
- [x] Commit: `icons: name every colour from the palette`

**Corrected 2026-12-13:** The old count of 26 predates the size overrides. Use the §3 baseline 15ee410 for 268 SVGs. Leave only the generator-owned main recycle_bin_full.svg unchanged for D02 T01 §2. Reject direct migration of generated files. Preserve XML spelling, comments, ids, references and opacity. Refuse unmapped paints and names before replacing output. Keep the paths, resolve named sources at existing render and consumer boundaries, and keep the wordmark HTML viewable. Regenerate source fingerprints with render verification, check the three system quality families and identity checks, and prove every light drawing byte-identical to the baseline. Reversal costs one light resolution per migrated source and fingerprint regeneration. Existing PNG and ICO bytes must remain unchanged.

**Corrected after plan review:** Independently match every named paint to the baseline element by its light value. Check distinct themes, stdout and file output, unsupported themes, comments, IDs, none and paint references. Stage both commands beside their target and replace atomically. Test validation failures emit no SVG and replacement failures preserve files. A closed stdout pipe must exit nonzero. Resolve from the Git index in the staged checker, including palette-only changes. After resolution and migration, use the existing family renderer to verify pixels before regenerating the source hashes. Keep the visual inspection evidence for unchanged pixels. Verify raw source hashes and compare PNG and ICO bytes to the pin. Exercise both real HTML files, rebuild shortcuts and replay the pinned badges. Document and exercise the updated authoring commands in docs/icons.md.

**Corrected 2026-12-13:** The first start commit 14acf38 preceded the count correction d2fa798 reviewed as the plan. The stamp rejected that order. The new plan and start share one commit. Verify the full build from bd00b35, including separate historical and live proofs so future approved edits remain possible. Preserve the previous review record. Reversal and release requirements stand. For subsequent rows combine the initial plan corrections and start marker before plan review.

**Corrected after renewed plan review:** Check mixed-case hex and surrounding whitespace in direct and fallback paints. Compare exact CLI output for every role with distinct fixture colours in each theme. Refresh both embedded logos from one drawing with a documented authoring command. At the migration release run `BRAND_MIGRATION_CANDIDATE=$(git rev-parse HEAD) python3 -m pytest tests/test_migrate.py -q` against the commit under review to check paths, exact light bytes, the generated exception and binary exports. Subsequent edits keep the historical test pinned.

**Test checkpoint:** `python3 -m pytest tests/test_migrate.py -q` exits 0 and resolving every migrated source for `light` is byte-identical to the seed.

> **Verified:** 2026-12-13 | §4 | 73ac5696c7855eee16b0c9d64c87d3a6bd46b032
> **Review:** `docs/reviews/d01-t01-s4.json`

## 5. Pack manifest generator

> **Started:** 2026-12-13T01:21:01Z

`tools/pack.py` writes `pack/manifest.json` from the tree, as the design's "What is the brand pack?" section defines it; the manifest is what every consumer reads at its pinned commit.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Record status per asset in `icons/status.json`. Done when: every seeded icon is `hand-authored` except `recycle_bin_full`, which is `generated`.
2. Extend the existing schema 1 `tools/pack.py build` and `check`. Done when: `build` twice gives identical bytes and `check` fails on a stale manifest.

- [x] Create `icons/status.json` mapping each icon to `draft`, `generated` or `hand-authored` and its `requested_by` list. Done when: each family in `icons/src/` and `icons/apps/` has one entry covering its main, 16 and 24 px sources and no entry lacks a family. Cheaper substitute: deriving status from file names.
- [x] List every asset in `pack/manifest.json`: icons, cursors, identity files and wallpapers, each with `name`, `kind`, `status`, `source`, `sizes`, `sha256` and `requested_by`, sorted by kind and name. Done when: the current manifest lists 128 icons with hashed variants, 59 aliases per theme across three themes, all 33 identity files and ten JPEGs across five pairs. Preserve schema 1 wallpaper and theme lists, names and paths. Verify the extended archive in `tools/release.py` and `tests/test_os_pack.py`. Cheaper substitute: icons only.
- [x] Write the manifest's `defaults` map from `defaults.json` at the repository root: `{"wallpaper": "silk", "cursor_theme": "windows-11"}` as shipped by §10, each value checked against an existing wallpaper pair and cursor theme. Done when: a default naming no pair or theme fails `check` naming it. Cheaper substitute: defaults hardcoded in consumers.
- [x] Record the pulled contract commit from `contract/source.json` in the manifest's `contract` field. Done when: a different pinned commit makes `check` fail. Use `contract.load(root)` for build, check and archived releases. Preserve the manifest on missing or mismatched pins, verify exact commit read-back and ignore changes to pull time alone. Cheaper substitute: leaving it null.
- [x] Write the manifest with sorted keys and a trailing newline. Done when: two builds are byte-identical. Cheaper substitute: insertion order.
- [x] Write `tests/test_pack.py`. Done when: `python3 -m pytest tests/test_pack.py -q` passes and fails when one source byte changes without a rebuild.
- [x] Document and test exact lookup by public app name (`app_notepad` for `icons/apps/notepad.svg`), cursor alias and theme, and identity path relative to `identity/` including format. Verify archived paths and hashes independently for every family, variant and other asset. Open every advertised PNG at its contract size. Use nominal sizes for cursors, width and height for raster images, ICO widths for containers and empty sizes for scalable and HTML sources.
- [x] Exercise draft status and requester changes through stale check, rebuild and read-back. Refuse invalid status, bad requesters, missing or orphan entries and missing drawings by name. Document non-icon defaults. Verify both defaults can change independently in a rebuilt archive.
- [x] Verify a real subset release through its own format and the full inventory through a new tag. Bind compatibility to Git history so deleting fields or assets cannot downgrade a full release. Assert canonical JSON bytes and order by kind, name and source.
- [x] Commit: `pack: generate the manifest`

**Corrected after plan review:** Validate the complete pin and archive, specify lookup and size semantics and test lifecycle edits, alternative defaults, deterministic ordering and historical release retries.

**Test checkpoint:** `python3 -m pytest tests/test_pack.py tests/test_os_pack.py -q` exits 0 and `python3 tools/pack.py check` exits 0 on the committed tree.

**Build record:** The staged archive contains 128 icon families, 177 cursor files, 33 identity files and ten wallpapers. All 187 prior entries retain every earlier value. App keys add `app_` only in metadata. Identity names include the format, and cursor names retain the theme discriminator. Status describes the individual file for identity derivatives and the drawing for icon families and cursor themes. The desktop preview is the pinned original. Reverting the inventory and verifier together restores the earlier subset without renaming any source. Consumers of the added fields would have to pin this version until reintroduced.

**Verification:** Two builds produced SHA-256 `6714e166e21dda67bf3290c28108bc468590d5affbd0bb11a69537cc075b2468`. Cached build took 1.11 s and source check took 6.61 s. The pack, OS and wallpaper suites passed 62 tests. Contract and Adwaita passed 135, including 59 paths and 1520 views. The earliest subset release passed archive verification. A full release missing its pin or a small drawing failed before announcement. Keep the contract loader lock and recovery for every command. Only build writes pack outputs. **Corrected 2026-12-13:** The 62-test count was the initial build. At `9af51e9` the suites passed 70 tests. After the missing-family fixes, `python3 -m pytest -q tests/test_pack.py tests/test_os_pack.py tests/test_wallpaper_quality.py` passed 72 tests at `dc3aa2e` and `python3 tools/pack.py check` exited 0. Removing Calculator from an archive and regenerating the surviving 1524 fingerprints failed with the public key `app_calculator` and the missing path.

> **Verified:** 2026-12-13 | §5 | 12439c230d897f125441e672658b8debb5a3a9bd
> **Review:** `docs/reviews/d01-t01-s5.json`

## 6. Brand check

> **Started:** 2026-12-13T01:47:15Z

`tools/check.py` is the one command that says whether the tree is a valid pack against the pinned contract.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Write `tools/check.py` running every rule and printing one line per failure. Done when: the pinned OS validator and the new check both reject the three original Registry Editor drawings.
2. Write a fixture per rule in `tests/fixtures/check/`. Done when: each fixture fails with its rule named.

- [x] Enforce the system SVG profile from `contract/os.json` on every main and small icon source in `icons/src` and `icons/apps` after resolving Brand palette references. Adapt the published GPL OS validation semantics locally, including namespace, grammar, budgets, references and tokens, without requiring a live checkout. Done when: a fixture with a `<filter>` fails with `profile: filter in icons/src/x.svg`. Cheaper substitute: a hardcoded element list.
- [x] Refuse a literal colour in a migrated source and an unknown `palette:` entry. Done when: both fixtures fail naming the attribute. Cheaper substitute: checking only `fill`.
- [x] Refuse a gradient or clip id that does not start with the icon's name. Done when: the fixture fails naming the id. Cheaper substitute: a warning.
- [x] Verify `icons/color/SOURCES.sha256` against both bases (sources from `icons/`, renders from `icons/color/`). Done when: one changed render byte fails naming it. Cheaper substitute: checking sources only.
- [x] Run `tools/pack.py check`. Done when: a stale manifest fails the check. Cheaper substitute: rebuilding silently.
- [x] List every `colour` icon and every cursor in the contract that the manifest lacks, as `missing: icon printer (needed for <used_for>)`. Done when: a fixture contract naming `printer` lists it and exits 1. Cheaper substitute: ignoring the contract.
- [x] Write `tests/test_check.py` over the fixtures and the real tree. Done when: `python3 -m pytest tests/test_check.py -q` passes and fails when any rule is disabled.
- [x] Fix the three Registry Editor drawings at source. The pinned OS validator refuses all 126 gradient fallbacks. Keep each gradient and its ID, regenerate affected fingerprints and manifest, and compare all nine renders to approved PNG pixels. Preserve the historical §4 reversal test.
- [x] Test an isolated tree, changed contract, malformed input, a stale pack and simultaneous failures through the CLI. Keep artwork, renders, fingerprints and manifest unchanged on failure. Allow the contract lock and interrupted-pull recovery. Require named diagnostics, exit 1 and no traceback. Document the command and fixture scope.
- [x] Exercise namespace, prolog, attributes, geometry, paint, tokens, target kinds, cycles and budget boundaries with positive and negative fixtures. Change a valid pin and prove the same drawing changes verdict. Test a published theme token through shared Brand resolution and staged checks. Name the file and attribute for unknown tokens and roles.
- [x] Collect independently detectable failures in pack check mode, including two stale fingerprints alongside a stale manifest after pin recovery. Exercise a dual-provider name with missing colour, nullable purpose and a single missing cursor theme entry. Assert exact diagnostics.
- [x] Exercise literal restrictions on migrated logo, shortcut and system paints outside fill, the two documented exceptions, and size-specific gradient and clip IDs with valid references. Run the Registry Editor cube junction regression with the corrected gradient selector and the same 26 faces. Verify all three system inspection families after refreshing evidence.
- [x] Commit: `check: the brand check`

**Scope:** The OS system profile governs icon drawings. Standalone identity and shortcut artwork is outside that renderer. Check migrated paints in the logo and shortcuts too. §4 migrated the system set except the generated main Recycle Bin drawing. Only that file and the unmigrated app set may still contain literal icon paints. Enforce the actual size suffix in IDs. Match every colour provider independently of glyphs, and match every contract cursor file in every published theme. The §5 pack verifier already compares both fingerprint bases. Reuse it and report fingerprint errors distinctly.

**Corrected after plan review:** Repair the Brand-only named paint syntax in the Brand copies and the recipe in `docs/icons.md`. Keep all geometry, gradient IDs and delivered pixels, and leave the OS checkout untouched. Require green after this compatibility repair. Revert the three drawings, their generated records and the recipe together to reverse it.

**Test checkpoint:** `python3 tools/check.py` exits 0 on the committed tree, and `python3 -m pytest tests/test_check.py tests/test_icon_quality.py -q` exits 0. Run `python3 tools/icon_quality.py FAMILY --check` for system-16, system-24 and system-main.

**Build record:** Adapted the OS validator at the exact contract pin for offline use. The original validator and Brand independently refused the same three Registry Editor drawings. Removed 126 invalid trailing fallbacks at source and preserved every gradient and ID. The original OS validator then accepted all 384 icons. Standalone boot shortcuts use title elements outside the icon profile and retain their own identity checks. Brand validates their named paints. The shared resolver keeps published OS tokens through palette conversion and substitutes their pinned colours for librsvg, including staged stroke-only art. Reverting this row restores the unsupported syntax and earlier measurements together and leaves all shipped PNGs intact.

**Verification:** All 606 Brand tests passed in 196.33 s via Bosun. The unified check took 5.93 s, and the drawing check passed 128 families. Verified system-16, system-24 and system-main across 88, 176 and 616 views on each ground. Compared all ten Registry Editor sizes against the earlier renders, including 20 px and the nine committed PNGs. Only the resolved source hashes differed in the three measurement files. Verified previous observations first, checked the changed family on both grounds, then bound unchanged observations to the new measurements and reran all three inspection checks. **Corrected 2026-12-13:** The 606-test run covered the initial build. On `62e88b7`, `python3 tools/check.py` verified 384 drawings in 3.94 s. The 409 passing tests included both checkpoint files, and all three inspection checks passed. The further repair passed 48 checker tests, including three simultaneous geometry and paint cases. The reconciliation gate and stamp record the exact repaired commit, the paired pytest checkpoint, the unified check and all three quality commands.

> **Verified:** 2026-12-13 | §6 | b2eefa4be9e224c2787146bf223f05e8518b89e3
> **Review:** `docs/reviews/d01-t01-s6.json`

## 7. Check wired into commits and runs

> **Started:** 2026-12-13T02:21:36Z

The check runs where mistakes are made: before every commit and before every unattended run.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Call `tools/check.py` from the project-owned `.githooks/pre-commit` after `scripts/hooks/pre-commit` and the staged icon checks. Done when: staging an off-profile icon refuses the commit.
2. Add a `brand-check` preflight to `.conclave/unattended.json`. Done when: `python3 scripts/unattended-preflight.py` runs it.

- [x] Add the brand check to `.githooks/pre-commit` only when staged paths touch `icons/`, `cursors/`, `identity/`, `wallpapers/`, `palette.json`, `contract/`, `pack/`, `defaults.json`, `LICENSE` or any path under `design/`. Done when: a docs-only commit does not run it and an icon commit does. Cheaper substitute: running it on every commit, or editing a kit-owned hook line the next kit update overwrites.
- [x] Add `{"name": "brand-check", "command": ["python3", "tools/check.py"], "timeout_seconds": 300}` to the `preflight` list in `.conclave/unattended.json`. Done when: a broken icon stops a run start with the check's message. Cheaper substitute: a reminder in the prompt.
- [x] Add `{"name": "fetch", "command": ["python3", "tools/os_probe.py", "fetch"], "timeout_seconds": 600}` before the others, so cross-repository Needs follow the remotes at every run start (D01 T01 §1). Done when: a remote-only OS change is seen by `detect` after a run start. Cheaper substitute: none.
- [x] Add `{"name": "tests", "command": ["bash", "scripts/test.sh", "--queued"], "timeout_seconds": 3600}` to the same list. Done when: a later batch failure stops a run start. Run all four batches through Bosun where installed, directly otherwise. Cheaper substitute: none.
- [x] Validate an isolated snapshot of the Git index including additions, deletions, renames and partial staging. Exercise both directions of partial staging, a staged link and a rename across the watched boundary. Compare index and working bytes before and after forced snapshot failure and normal checks. Fail closed if the index cannot be read. Keep real files and index unchanged and remove scratch on success or failure.
- [x] Exercise the installed project hook, command order, staged-only failures, docs-only bypass and full preflight command statuses in `tests/test_brand_hooks.py`. Prove remote-only OS changes through the existing local OS fixture and a failed fetch with checkout and reason on the last line and a failing tests command in an isolated checkout without recursively running the full suite. Keep all existing checks. **Corrected 2026-12-13:** The owner limits preflight diagnosis to authentication, network, missing remote or missing ref. For every other transport failure report only `git fetch failed (exit N)`. Keep the failing status and omit all private details. Group other formats in one follow-up.
- [x] Commit: `check: run before commits and runs`

**Scope:** The configured hooks path is `.githooks`. Its wrapper owns all project checks and calls the kit hook first. Keep the kit file unchanged. Test broken input in an isolated Git repository, never damage the live tree or start an unattended session.

**Corrected after plan review:** This row covers unattended runs through the profile. The operator's interactive Codex launcher is separately protected by the runner brief. Preserve all checks on resume. Test that an unfinished edit survives both fresh refusal and resume refusal so its owner can repair in place and retry. Document that recovery in README.md.

**Test checkpoint:** `python3 scripts/unattended-preflight.py` exits 0 on the clean tree. In a fixture, prove the installed hook rejects a stale staged manifest by name and a clean commit with the same defect passes git-clean and icons but fails brand-check with the stale manifest diagnostic.

**Decision:** Use Git's raw index blobs so local checkout settings and unstaged edits cannot change a staged drawing. The project wrapper and profile own the integration. Removing those calls reverses the wiring without any art or kit migration. The installed hook accepted the stale staged manifest before this change. The fixture now verifies both partial staging directions and missing, moved and linked paths. A failed OS fetch originally ended with a count alone. Preflight now reports the checkout and cause.

**Timing correction:** The clean preflight on `89a258c` finished the Brand and review batches but timed out in the runner batch at 900 seconds before reaching the fourth batch. Queue admission alone took over three minutes on retry. Share four 900-second allowances across one bounded suite invocation, including queue time. Reversing this costs one profile edit and would restore the observed timeout.

> **Verified:** 2026-12-13 | §7 | a907e27bca36a3f86a98e7a9d8e762ecdf8d2615
> **Review:** `docs/reviews/d01-t01-s7.json`

## 8. First contract pull

> **Started:** 2026-12-13T01:09:05Z

The first real pull of the OS contract, once Impossible OS publishes `docs/design/brand-contract.json` on its `main` (OS TODO-01 §11): the one step of the contract work that waits on the OS.

**Phase:** 2
**Needs:** os-contract
**Surface:** no

**Corrected 2026-12-13:** The published OS schema 1 at 67eaf06b1b26b04e6faf1709c635d92136beafea differs from the unversioned shape assumed by §2. The real pull exits 1 with `contract: profile.elements must be a list`. Repair Brand validation against the OS generator before pulling. Keep legacy checks for unversioned inputs and the exact OS blob on disk. Reversal of the initial pin removes the two new tracked files and the schema branch in a normal revert before dependants adopt it.

**Build order:**

1. Validate the published contract in Brand. Done when: the schema 1 fixtures and old tests pass.
2. Pull the contract at the OS `origin/main` commit. Done when: `contract/os.json` and `contract/source.json` are committed.
3. Read the result back. Done when: `tools/contract.py show` prints the commit and the names.

- [x] Support the published schema in `tools/contract.py` and exercise it in `tests/test_contract.py`. Done when: the real nested profile, token values, icon providers and cursor files and shapes validate, unsupported versions and malformed data fail without replacing the previous pin, and existing unversioned tests pass. Cheaper substitute: accepting any object with a schema number.
- [x] Run `python3 tools/contract.py pull $(git -C <os> rev-parse refs/remotes/origin/main)` with the OS from `tools/os_probe.py locate`. Done when: `contract/source.json` names a commit on the OS `origin/main`. Cheaper substitute: a hand-written contract.
- [x] Commit `contract/os.json` and `contract/source.json`. Done when: `git show HEAD:contract/source.json` names the OS commit. Cheaper substitute: leaving the pull uncommitted.
- [x] Commit: `contract: first pull of the OS contract`

**Corrected after plan review:** Capture OS refs/remotes/origin/main once before the pull (67eaf06b1b26b04e6faf1709c635d92136beafea, equal to the advertised main). Check that exact SHA in both the committed receipt and show output, and compare the committed OS blob byte for byte. Require all 86 icon provider pairs including both settings records and all 11 cursor files. Test removal of just one provider, a fresh-process load and unchanged repeat pull with previous recorded. CLI refusal fixtures cover missing limits, unordered or excessive sizes and dangling cursor shapes, each naming its field and preserving the previous pair.

**Schema 1 consumers:** §6 and D05 T01 use `cursors.files` for installed names. Several shapes can point to one file. The 11 OS files are a subset of the 59 Brand cursors. Glyph records omit `used_for` and colour records outside the spec may carry null. Tokens share a theme set that includes the fallback.

**Test checkpoint:** `python3 -m pytest tests/test_contract.py -q` passes. Compare the pinned blob, SHA-256 and the complete first-pull name lists with the selected OS revision. `python3 tools/contract.py show` exits 0 and prints the pulled OS commit, and `git -C <os> merge-base --is-ancestor <that commit> refs/remotes/origin/main` exits 0.

> **Verified:** 2026-12-13 | §8 | c4b4987677e49f127473e4621ee0318372c10d01
> **Review:** `docs/reviews/d01-t01-s8.json`

## 9. Replacement-ref regression independent of the caller

> **Started:** 2026-12-13T00:04:27Z

`tests/test_contract.py::test_a_replacement_ref_never_changes_what_a_pinned_hash_means` first shows that ordinary git follows a replacement, through the fixture git helper, which inherits the caller's environment. Run where `GIT_NO_REPLACE_OBJECTS=1` is already exported, that control assertion fails before `pull` is exercised. Filed from D01 T01 §2's reconciliation (`docs/reviews/01-pack/D01-T01-s2.md`, finding 4, P3).

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Clear the variable for the test's own git calls. Done when: the test passes with `GIT_NO_REPLACE_OBJECTS=1` exported.

- [x] Clear `GIT_NO_REPLACE_OBJECTS` with `monkeypatch.delenv("GIT_NO_REPLACE_OBJECTS", raising=False)` before the test installs the replacement. Done when: `GIT_NO_REPLACE_OBJECTS=1 python3 -m pytest tests/test_contract.py -q -k replacement` passes. Cheaper substitute: a skip when the variable is set.
- [x] Commit: `tests: the replacement regression holds whatever the caller exports`

**Corrected 2026-12-13:** Also clear `GIT_REPLACE_REF_BASE` in this test so the control and pull use the same namespace. Require one actual pass in each environment. In a scratch copy with the production replacement protection removed, the custom-namespace case must fail on the pinned bytes.

**Test checkpoint:** `GIT_NO_REPLACE_OBJECTS=1 python3 -m pytest -q tests/test_contract.py::test_a_replacement_ref_never_changes_what_a_pinned_hash_means && env -u GIT_NO_REPLACE_OBJECTS python3 -m pytest -q tests/test_contract.py::test_a_replacement_ref_never_changes_what_a_pinned_hash_means` reports one passed each time. Also run with GIT_REPLACE_REF_BASE=refs/custom/ and prove the scratch mutation fails.

> **Verified:** 2026-12-13 | §9 | 0c0bff14ebd98266371e0a5565e21891224f164a
> **Review:** `docs/reviews/d01-t01-s9.json`

## 10. OS pack defaults, cursor themes and release notices

> **Started:** 2026-12-12T18:50:04Z

Operator priority, 2026-12-12, impossible/main request 1797095099288692-59c99c. Ship the OS import first from the approved drawings. This advances the defaults and Xcursor parts of §5 and the cursor roadmap. The full asset inventory and pulled contract metadata remain in §5. No drawings change.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Render the two approved sets with `tools/xcursor.py`. Done when: each name has a multi-size Xcursor including all animation frames.
2. Publish `pack/manifest.json` with `tools/pack.py`. Done when: the OS can resolve both defaults and enumerate every theme and wallpaper pair.
3. Document and test `tools/release.py`. Done when: a pushed tag can be announced once and retried after a failed delivery.

- [x] Encode `cursors/names.json` aliases as full files under each drawn theme's `xcursor/` using the approved SVGs, scaled hotspots and frame delays. Done when: independent decoding verifies all names at 24, 32, 48, 64 and 96 with premultiplied ARGB. Cheaper substitute: static busy cursors.
- [x] Set `defaults.json` to Silk and windows-11 and generate schema 1 in `tools/pack.py` from the wallpaper catalogue and discovered themes, retaining Adwaita. Done when: build rejects missing pair members and incomplete sources, check also rejects stale renders and unknown defaults by name. Cheaper substitute: hardcode defaults in the OS.
- [x] Write validated outputs atomically per file with readback in `tools/pack.py`. Done when: two builds agree and rerunning repairs interrupted output. Cheaper substitute: partial writes to live files.
- [x] Document the release command in `README.md` and implement `tools/release.py` using a pushed tag on main and a stable Heliograph key. Done when: every release tells impossible/main its tag, commit and changes only after remote verification, with safe retry and rollback by pinning the previous release. Cheaper substitute: manual notice.
- [x] Test the pack and release path in `tests/test_os_pack.py` with a local remote and recording messenger. Done when: an unpushed tag never announces and missing assets fail the check.
- [x] Commit: `pack: ship Silk, Windows 11 and Mac for OS import`

**Corrected 2026-12-12:** The first checkpoint omitted archive, loader, recovery and delivery evidence. The following requirements apply to the steps above.

1. Test a Git archive independently. Schema 1 carries `defaults`, `wallpapers` (name, light, dark), `themes` (name, folder, licence, status) and `assets` (name, kind, source, status, sha256). Paths are repository relative. §5 extends assets and adds contract metadata. Verify the exact defaults, all five pairs, all themes and discovery of a fourth fixture theme.
2. Require windows-11, mac and linux. Linux reads the original loose names in `cursors/` with `cursors/COPYING`. Test loss of a theme and licence.
3. Compare decoded frames with mapped SVG pixels, half-up scaled hotspots, frame order, unequal fixture delays and byte-identical aliases.
4. Test the OS selection nearest 24 px within 524288 bytes, including an animated file with selected pixels beyond the limit.
5. Verify the peeled local and remote tag match, remote main ancestry and archived pack at that commit. Test annotated tags, valid ancestors, mismatches, invalid packs and off-main tags.
6. Release owners tag each approved pack update after its push and run the notice command. After stamping, verify the first remote tag, notice and landed reply with tag and defaults commit in Heliograph.
7. Test exact notice content, failures before and after acceptance, fresh retries and a second release. Document previous pin recovery and first installation.
8. Only `build` regenerates drawn files and the manifest. Test a changed source, read-only stale detection, interrupted replacement, fresh process recovery and valid and invalid default changes.

**Test checkpoint:** `python3 -m pytest -q tests/test_os_pack.py && python3 tools/pack.py check` exits 0 and a second build leaves the pack unchanged.

> **Verified:** 2026-12-12 | §10 | 5ef7760953ff4903ab7ae70bca354af71a6fff7a
> **Review:** `docs/reviews/d01-t01-s10.json`

## 11. Checkout-relative policy through symlinks

> **Started:** 2026-12-12T20:21:20Z

> **Spawned-by:** D01 T01 §1 (completion review)

Keep the system configuration relative to the same checkout Git enters, including when the configured absolute path contains a symlink followed by `..`.

**Phase:** 2
**Needs:** none
**Surface:** no

**Build order:**

1. Reproduce gap 19 from the §1 reconciliation at 939ac74 with a real local transport refusal. Done when: the previous code allows the prohibited fetch.
2. Preserve the filesystem interpretation of the configured checkout. Done when: Git and the probe both honor the same policy.

- [x] Add a failing symlink traversal regression to `tests/test_os_probe.py`. Done when: it verifies a policy denial and a permitted refresh against a changed remote commit. Cheaper substitute: test a path string alone.
- [x] Correct the include path in `tools/os_probe.py`. Done when: the same policy governs the direct checkout, its symlink traversal and the configured absolute path, without mutating the checkout settings. Cheaper substitute: ignore relative policy paths.
- [x] Commit: `probes: preserve checkout traversal for system policy`

**Corrected 2026-12-12 after plan review:** Store an absolute link/../checkout spelling literally in local.toml. Prove lexical normalization differs from filesystem traversal. Require an OS-specific failure, unchanged origin/main on denial and the new remote commit on allowance. Compare the checkout Git config and locator settings byte for byte after both outcomes.

**Test checkpoint:** `python3 -m pytest tests/test_os_probe.py -q` passes including the fetch through a symlink.

> **Verified:** 2026-12-12 | §11 | 0e821c89797884e4ca1b589a84e7973d634fb922
> **Review:** `docs/reviews/d01-t01-s11.json`

## Verification

- `python3 tools/check.py` exits 0 and `python3 -m pytest -q` passes on the committed tree, with `contract/source.json` naming a real OS commit.
- `python3 scripts/todo-graph.py validate` and `python3 scripts/todo-graph.py plan --check` pass.
