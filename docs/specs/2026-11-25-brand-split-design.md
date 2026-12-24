# Impossible Brand: the art moves out of the OS

Status: approved 2026-11-25. The operator chose the four options this design names as decisions; everything else follows the patterns Impossible SDK and the app repositories already use. Reviewed once by Codex (read-only) on 2026-11-25; its 17 findings are folded in below.

## Why a repository of its own?

Icons, cursors, the logo, banners and wallpapers are needed by more than the OS: Impossible SDK has its own identity, and some 40 program repositories each need an app icon and the system icons they show. Today the art lives in `resources/` of the OS repository, so a program can only reach it by depending on the OS, which the SDK's rules forbid. One repository draws everything to one standard and publishes it as a pinned pack, and every consumer imports that pack.

## What was decided?

| Decision | Choice | Reversal cost |
| --- | --- | --- |
| Location | WSL, `~/ImpossibleOS/ImpossibleBrand`, written there only, like every sibling | Move the folder; nothing pins a path |
| Contract split | The interface stays in the OS, the art moves here (see below) | Re-merge two documents |
| Missing icon | The consumer drafts it locally from the pinned pack and files a request; this repository designs it | Drop the local drafts folder |
| Remote | Public, `rizonesoft/ImpossibleBrand`; the art is already public in the OS repository | Make it private; CI fetch then needs a token |
| Name | `ImpossibleBrand`, no space, like `ImpossibleSDK` and `ImpossiblePlans` | Rename the repository |
| Licence | GPL-3.0-only for our art, the OS's licence, so the OS imports it unchanged; third-party art keeps its own licence (CREDITS.md) | Relicense before outside contributions arrive |

## Who owns what?

The rule: whatever the OS's code depends on is interface and stays in the OS. Whatever is drawn, and the tools that draw and judge it, are art and live here.

| Stays in Impossible OS (interface) | Lives in Impossible Brand (art) |
| --- | --- |
| Icon and cursor names the code asks for, and which provider draws each (colour SVG or Fluent glyph) | The art rules: grid, light, edges, corners, small-size rules |
| The system SVG profile the renderer accepts | The art palette values (the manila, the logo blues, the grey ramp) |
| Theme token names and their light, dark and high-contrast values (`tokens.json`) | Icon sources, the parts library and per-size overrides |
| The sizes the shell packs, the icon cache and `icons.ires` packing | The icon engine: generate, validate, draft, score, polish, promote (OS TODO-01 §8 to §10) |
| The missing-icon scanner (OS TODO-01 §9 inventory) | The scoring rubric and the icon gallery page |
| The SVG renderer (OS TODO-01 §7) | Cursors (Adwaita today, our own set later) |
| Fonts: Fluent glyph fonts, Selawik, Cascadia Code | The logo, wordmarks, boot shortcuts, banners, social previews, wallpapers and their generators |
| | App icons for every program repository, and Impossible SDK's identity images |

Neither side waits for the other. Each pins the other by commit: the OS pins a brand pack, and this repository pins a copy of the OS contract it validates against. Neither is built from the other's working tree, so there is no build-time cycle. A new name flows in three independent commits: the OS publishes a contract that names it (its old pack stays valid, the name resolves to a local draft meanwhile), this repository adopts that contract and draws the name, and the OS moves its pin.

## What is the contract this repository validates against?

`docs/design/brand-contract.json` in the OS, generated there by `scripts/brand_contract.py` from its own sources (OS TODO-01 §11) and checked current on every commit, and copied here as `contract/os.json` by `tools/contract.py pull <OS commit>`:

- `profile`: the SVG elements and attributes the renderer accepts (paths, basic shapes, fills, strokes, linear and radial gradients, opacity, transforms, `defs`, `use`, `symbol`, `clipPath`; no masks, filters, text or CSS)
- `tokens`: the theme token names an icon may reference, so an icon can follow light, dark, accent and high contrast
- `sizes`: the sizes the OS packs into `icons.ires`; the nine committed fallback renders (16 to 256) are this repository's choice and cover them
- `icons` and `cursors`: every name the OS code references, with its provider (`colour` or `glyph`) and what it is used for

Only `colour` names are this repository's work; a `glyph` name is drawn by the Fluent font and never gets a draft. The check here lists every `colour` icon and every cursor in the contract that the pack does not yet hold.

**Where is the OS checkout?** `tools/os_probe.py locate` reads `paths.impossible_os` from `.conclave/local.toml` (ignored by git, one per machine), and without it searches `../*` and `../../*/*` for a checkout whose `.git/config` names `rizonesoft/impossible-os`. Every read is of committed refs (`origin/main`), never a working tree another run may be editing.

**Colours.** Today the seeded SVGs carry literal palette hex values and the OS theme has no tokens for them. Phase 2 adds `palette.json` here (the art palette, with light, dark and high-contrast values) and migrates every source to reference palette or theme names; the engine resolves names to plain SVG colours when it renders, so the OS renderer never sees a name it cannot draw. The check refuses a literal colour only after that migration lands.

## What is the brand pack?

A pack is a commit on `main` of this repository; the release owner tags each approved pack update and announces it to Impossible OS through `tools/release.py` after pushing. The first OS import publishes the wallpaper and cursor subset with `wallpapers` and `themes` lists before the full inventory and contract metadata land. `pack/manifest.json` is generated from the sources and lists every asset:

```json
{"schema": 1, "contract": "<OS commit>", "assets": [
  {"name": "printer", "kind": "icon", "status": "generated", "source": "icons/src/printer.svg",
   "sizes": [16, 24, 32, 48, 64, 72, 96, 128, 256], "sha256": "<of the source>",
   "requested_by": ["impossible-os 09-desktop-shell/TODO-02 §4"]}]}
```

`kind` is `icon`, `cursor`, `identity` or `wallpaper`. The manifest also carries a `defaults` map naming the shipped defaults: `{"wallpaper": "<pair name>", "cursor_theme": "windows-11"}` (the light and dark files of the named pair are the default wallpaper). Changing a default is a commit here like any other, and a consumer adopts it when it moves its pin; Impossible OS adopts pack defaults through its own roadmap section. `status` is `draft`, `generated` or `hand-authored`, as the OS spec defines them. The PNG renders are committed beside their sources so no consumer needs an SVG renderer to build.

**Resolving a pin.** A consumer never runs or reads `../ImpossibleBrand` at whatever commit it happens to be on. It resolves the pack, engine and parts at its pinned commit the way `app_build.py` resolves `sdk.json`: a `git archive` of that commit into a cache, compared file by file, fetched from the public remote when no checkout is beside it.

Consumers pin it:

- **Impossible OS**: an entry in `todo/imports.json` with `"kind": "brand"`. The OS importer today accepts one destination under `src/` and replaces it whole, so phase 4 extends it with explicit, non-overlapping path mappings: `icons/src` and `icons/color` to `resources/icons/`, `cursors` to `resources/cursors`, `identity/png` to `resources/logo`, the logo and wordmarks to `resources/brand`, `wallpapers` to `resources/backgrounds`. A test proves an upgrade leaves fonts, boot files and every other resource untouched and still produces `icons.ires` and the boot logo.
- **Programs and Impossible SDK**: `brand.json` beside `sdk.json`, holding `{"commit": "<brand commit>", "requests": []}`. The SDK build copies the pinned assets into the build folder.

## What happens when something needs an icon that does not exist?

Nothing waits and nothing ships the generic fallback. Each repository writes only its own commits: a consumer writes its draft, its request and its pin; this repository writes the art.

1. **Detect.** The consumer's check finds a referenced `colour` name the pinned pack does not hold (the OS through its inventory scanner and contract, a program through its own icon references).
2. **Draft locally.** The consumer runs the engine from its pinned commit: `icon_engine.py draft <name> --metaphor <part>[,<overlay>] --into brand-drafts/ --needed-by <ref>`. A local draft composes only parts that already exist in the pinned pack, or the tile-plus-glyph floor; new parts are drawn here, never in a consumer. The draft validates against the contract and must resolve through the consumer's real build and lookup path (for the OS: the irespack list and the name table) before the section ships.
3. **Request.** The same command appends `{"name", "kind", "what", "metaphor", "needed_by", "draft_sha256", "draft_path"}` to `requests` in the consumer's `brand.json` (the OS keeps the same list in `docs/design/brand-requests.json`). Committed on main, it is the request; nothing is sent.
4. **Design here.** `tools/requests.py collect` reads the committed requests of every consumer in `consumers.json` at their `main` commits, keyed by asset name and state. It keeps one section per asset, adds every requester to it, and reopens an existing asset's section when the asset is back in `draft` (a rejection) rather than filing a new one. Collecting the same inputs twice changes nothing. The section designs the icon (with a new part where none fits), runs the polish loop for at most 5 rounds, and either promotes it or leaves it a draft with the failing points recorded, so one icon cannot hold an unattended run indefinitely. Its commit is the new pack.
5. **Replace.** In the consumer, `icon_engine.py sync <brand commit>` does one commit: it installs and validates the new pack, moves the pin, and removes each local draft whose bytes still match its `draft_sha256` and whose name the pack now holds as `generated` or `hand-authored`, with its request. A local draft that was edited after it was filed is kept and reported for reconciliation, never deleted. A local draft that duplicates a finished pack asset and still matches its digest fails the consumer's check, so a stale draft cannot outlive its replacement.

A person may reject a finished icon with `icon_engine.py reject <name> "<reason>"` here, which returns it to `draft` with the reason as an extra rubric point; step 4 reopens its section.

## What is in the repository?

| Path | Holds |
| --- | --- |
| `icons/src/` | Icon sources, one SVG per icon on the 48 grid; `recycle_bin_full.svg` is generated (see below) |
| `icons/color/<size>/` | The committed PNG renders, fingerprinted with their sources in `icons/color/SOURCES.sha256` |
| `cursors/` | The Adwaita cursor set (XCursor format) with its upstream `COPYING` notice |
| `identity/` | The logo, wordmarks and their sources, boot shortcuts, logo PNGs, the desktop preview |
| `wallpapers/` | Five 2560 x 1440 JPEG wallpaper pairs, with `silk-dark.jpg` as the default |
| `docs/icons.md` | The art rules (this repository's half of the OS's `docs/design/icons.md`) |
| `contract/`, `pack/`, `palette.json`, `tools/`, `consumers.json` | Added by phases 2 and 3 |

The OS script `scripts/site/gen_recycle_bin_full.py` at OS commit `75c468c32` generated the seeded `icons/src/recycle_bin_full.svg`. Brand now owns the drawing through `tools/generators/recycle_bin_full.py` (D06 T02 §6). Regenerate the paper with `uv run --no-project --with scipy==1.18.1 tools/generators/recycle_bin_full.py`, then assemble the full SVG and renders with `python3 tools/icon_engine.py build`. D02 T01 §2 retains the palette conversion. The same seed included Silk images generated by `scripts/site/gen_wallpapers.py`. Brand commit `bcc9eb8` replaced both JPEGs with selected raster masters and removed the seeded SVGs. The wallpaper catalogue retains the generated status of the Silk design for both variants. The replacement commit records the selected files but does not identify the tool that exported them.

## Wallpaper selection, 2026-12-12

The selected raster masters in [the wallpaper catalogue](../../design/wallpapers.json) supersede the SVG generation steps below. The five JPEG pairs are Silk, Vesper, Tideglass, Faultline and Strata. Silk Dark supplies the default background.

## Scope, 2026-11-25

The operator's decisions of 2026-11-25, which change who draws what and how much is drawn:

- **Design happens in session, with the operator, before the unattended run.** The session draws the options, the operator chooses on a comparison board, and the session commits the chosen sources. The run then wires, validates, scores and renders what the session committed; it never redraws a chosen design. A rubric point a chosen design fails is recorded on its row for the operator, not fixed by redrawing.
- **In-session design covers:** 40 Brand app families (three options each, chosen on comparison boards in family batches) plus the Handoff identity maintained by Heliograph in its own `brand/icon/` directory, the OS shell's colour system icons designed ahead of the OS asking for them, the cursors, and the wallpapers. The draft-and-request flow stays for anything still missing later.
- **Cursors are three themes.** "Windows 11 style" replaces Adwaita as the default; "Mac style" and "Linux style" are the alternatives. The Windows and Mac themes are original drawings in those systems' visual conventions (silhouettes, proportions, shadow and hotspot habits), never copies or traces of Microsoft or Apple files: the OS and SDK specs forbid Microsoft assets, and Apple's are equally off limits. The Linux theme is GNOME Adwaita with the approved vertical hotspot corrections for `copy` and `no-drop`, under its own licence (`cursors/COPYING`, CREDITS.md). Every drawn theme covers every cursor name in the contract.
- **Wallpapers are five pairs, dark and light:** the current silk and four new ones.

**Where the session's work lands.** Each design set is committed with a manifest in `design/<set>.json`: `{"set": "<set>", "approved": "<YYYY-MM-DD>", "board": "<comparison board link>", "files": ["<path>", ...]}`. The sets are `apps`, `system-icons`, `cursors-windows-11`, `cursors-mac` and `wallpapers`. The roadmap sections that wire a set wait on a Need of the same name (`designs-apps` and so on), met by `tools/os_probe.py designs <set>` when the manifest and every file it lists are committed on this repository's `HEAD`. The layout of the sets:

| Set | Sources |
| --- | --- |
| `apps` | `icons/apps/<name>.svg`, `<name>.24.svg` and `<name>.16.svg` under the public key `app_<name>` |
| `system-icons` | `icons/src/<name>.svg`, with a row per icon in The set of `docs/icons.md` |
| `cursors-windows-11`, `cursors-mac` | `cursors/<theme>/src/<drawing>.svg`, `hotspots.json`, animated drawings as `<drawing>/<frame>.svg` with `frames.json` |
| `wallpapers` | `wallpapers/src/<name>-light.svg` and `-dark.svg` (or the generator that writes them), rendered to `wallpapers/<name>-light.jpg` and `-dark.jpg`, one name per pair |

Updated 2026-12-14. The shipped pack supersedes the proposed Linux move. Windows 11 and Mac sources live in `cursors/<theme>/src/` and their Xcursors in `cursors/<theme>/xcursor/`. Linux keeps the loose Adwaita files and COPYING directly in `cursors/`. The registry is `cursors/themes.json`. Consumers read the folder and licence for each theme from `pack/manifest.json`.

**Cross-repository needs this creates in Impossible OS** (filed in the OS roadmap, never built here): a cursor theme setting that picks one of the three themes, and an import mapping that takes the default theme's cursors into `resources/cursors/` and the others beside it; the five wallpaper pairs in the OS wallpaper picker; and the names of the designed-ahead system icons wired into the shell as its surfaces arrive.

## In what order?

| Phase | Done when |
| --- | --- |
| 1. Seed | The OS's art at `75c468c32` is here with its licence notices and the art rules, and pushed |
| 2. Contract, palette and pack | The OS generates `docs/design/brand-contract.json` with providers; `tools/contract.py pull` copies it; `palette.json` exists and every source references names; `pack/manifest.json` is generated; the check refuses an off-profile icon or a literal colour |
| 3. Engine | OS TODO-01 §8 to §10 are built here (parts, generation, draft, score, polish, gallery), with the two generators and a renderer that writes this repository's `icons/color`; the OS sections close behind their import, as the app sections did on 2026-11-23 |
| 4. OS switch-over | Brand runs `tools/reconcile.py run`. OS runs `tools/reconcile.py check <OS commit>` before removal |
| 5. Programs and SDK | Every program pins Brand in `brand.json`. See the Phase 5 ownership rules below |
| 6. Cursors | Three themes: our own Windows 11 style set, drawn in session, replaces Adwaita as the default; our own Mac style set; Adwaita kept as the Linux style. Every drawn theme covers every cursor name in the contract |
| 7. System icons and wallpapers | The OS shell's colour system icons, designed ahead in session, and the five wallpaper pairs are wired, validated, rendered and listed in the pack |

**Phase 5 ownership.** The run wires the 40 approved Brand app icons from the pack. Heliograph keeps its own Handoff icon and native drawings in `brand/icon/`. Impossible SDK's identity images (`brand/`, MIT, notice kept) move here. (Changed on 2026-12-24: they stand in `identity/sdk/`. The SDK and Impossible OS take them as copies through `site/family.json`, without a pin. `tools/brand.py` of the SDK draws them again in a checkout of this repository that `--brand` names.) Fonts stay inputs from where they live now, and the WinUI comparison stays in the SDK's reference workflow.

### Phase 4 switch-over

In Brand, refresh the OS checkout's `origin/main` and run `python3 tools/reconcile.py run`. The first comparison starts at the seed `75c468c32`. Subsequent runs start at the last reconciled OS commit. Resolve reported conflicts, including deletions and renames, without losing local work. Commit the art, manual decisions and `reconcile/state.json` together so reverting one commit reverses that reconciliation.

The OS importer uses the path mappings and imports the pinned pack. Use the checker, map and state together from the verified archive or clean checkout of that exact Brand pin. From an archive, pass the OS checkout explicitly with `python3 tools/reconcile.py check <OS commit> --os <OS checkout>`. Confirm the OS import record's reconciled revision equals the full `base` in that state. Run `python3 tools/reconcile.py check <OS commit>` with the full SHA of the actual OS revision immediately before removing copies. A check of the recorded base alone is only a smoke test. Keep the copies on any mismatch or failure. Reconcile changed art in Brand, update the pin and repeat the check if the removal candidate moves.

After a successful check the OS can remove its art copies and keep only the interface half of `icons.md`. Its missing-icon check drafts and requests through the pinned engine.

Until phase 4 lands, the OS's copies stay authoritative for anything the OS run changes. Until phase 3 lands, this repository has no renderer of its own, so an icon change is made in the OS and carried here by the phase 4 reconciliation.

## What is out of scope?

- The renderer, the icon cache, theming code and `icons.ires`: OS code.
- Fonts: the Fluent glyph fonts and the text fonts stay where the text system lives.
- Product identities with their own homes (Recto, Office, Isotone, the Resolute tools).
