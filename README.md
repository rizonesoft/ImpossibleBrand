<!-- page: sources=tools/pack.py,tools/release.py,tools/check.py,tools/limits.py,tools/repository.py,tools/showcase.py,tools/consumers.py,tools/repo_drift.py,scripts/prove.py reviewed=2026-12-24 seen=2b2d9293a879 -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="identity/impossible-brand/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="identity/impossible-brand/banner-light.png">
  <img alt="Impossible Brand: the art of Impossible OS, every icon, cursor and banner drawn to one standard. Beside the name, an artist's palette holding the brand's cyan, blue and manila paints, and a row of Impossible OS icons." src="identity/impossible-brand/banner-light.png" width="100%">
</picture>

# Impossible Brand

[![Tests](https://github.com/rizonesoft/ImpossibleBrand/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/rizonesoft/ImpossibleBrand/actions/workflows/tests.yml)
[![Site](https://github.com/rizonesoft/ImpossibleBrand/actions/workflows/pages.yml/badge.svg?branch=main)](https://brand.impossibleos.co/)
[![Pack](https://img.shields.io/github/v/tag/rizonesoft/ImpossibleBrand?label=pack&color=0078D4)](https://github.com/rizonesoft/ImpossibleBrand/tags)
[![Licence](https://img.shields.io/github/license/rizonesoft/ImpossibleBrand?label=licence&color=1B6FE0)](LICENSE)

<!-- made:family -->
[Impossible OS](https://impossibleos.co/) · [Impossible SDK](https://sdk.impossibleos.co/) · [Impossible Fonts](https://fonts.impossibleos.co/) · [Impossible Iodine](https://iodine.impossibleos.co/) · [Impossible Icons](https://icons.impossibleos.co/) · [Impossible Cursors](https://cursors.impossibleos.co/) · [Impossible Wallpapers](https://wallpapers.impossibleos.co/) · [Impossible Sounds](https://sounds.impossibleos.co/)

Programs: [Calculator](https://github.com/rizonesoft/Calculator) · [Command](https://github.com/rizonesoft/Command) · [Heliograph](https://github.com/rizonesoft/Heliograph) · [Minesweeper](https://github.com/rizonesoft/Minesweeper) · [Screensavers](https://screensavers.impossibleos.co/) · [Sudoku](https://github.com/rizonesoft/Sudoku)
<!-- /made:family -->

The entrance to the art of [Impossible OS](https://github.com/rizonesoft/impossible-os) and its programs. The logo, the banners, the colours and the drawing rules are made here. Icons, cursors, wallpapers and sounds are [products of their own](#where-is-new-art-drawn), and this repository still holds a copy of the first three. Everything is drawn to [one standard](docs/icons.md), so that a folder in the file manager and the icon of a game look like one family.

**[Look at every icon](https://brand.impossibleos.co/icons.html)** at its real size, on light and on dark, and search by name.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/showcase-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/showcase-light.webp">
  <img alt="Every icon of Impossible OS and its programs in rows, from the camera and the folders to the calculator and the weather, with the cursors of the Windows 11 theme and the five wallpapers below them." src="docs/images/showcase-light.webp" width="100%">
</picture>

> [!NOTE]
> **Status:** the art is ready to use today, and each approved update gets a tag. Impossible OS still carries its own copy: its importer is not finished.

## Where is new art drawn?

| Art | Look and download | Repository | Requests |
| --- | --- | --- | --- |
| Colour icons | [icons.impossibleos.co](https://icons.impossibleos.co/) | [ImpossibleIcons](https://github.com/rizonesoft/ImpossibleIcons) | `impossible/icons` |
| Cursors | [cursors.impossibleos.co](https://cursors.impossibleos.co/) | [ImpossibleCursors](https://github.com/rizonesoft/ImpossibleCursors) | `impossible/cursors` |
| Wallpapers | [wallpapers.impossibleos.co](https://wallpapers.impossibleos.co/) | [ImpossibleWallpapers](https://github.com/rizonesoft/ImpossibleWallpapers) | `impossible/wallpapers` |
| Sounds | [sounds.impossibleos.co](https://sounds.impossibleos.co/) | [ImpossibleSounds](https://github.com/rizonesoft/ImpossibleSounds) | `impossible/sounds` |

Ask for a new or changed picture of these kinds there, with `helio ask` and the name in the last column, or with an issue in the repository. The copies here stand still. They stay until Impossible OS and every program take their art from the new repositories. Banners, icons and social pictures of a program or a project of the family are asked for here, `impossible/brand`.

## How do I use the art?

- **One picture:** open [the gallery](https://brand.impossibleos.co/icons.html), or take the SVG from [`icons/`](icons/) and the PNG from [`icons/color/`](icons/color/). Each icon has separate drawings for 16 and 24 px.
- **A program of the family:** [pin the pack](#how-do-i-install-and-update-a-pinned-brand-pack) to one commit. A changed byte is noticed, and an update is one command.
- **Your own project:** the art is under [GPL-3.0-only](LICENSE), and third-party art keeps [its own licence](CREDITS.md).

## What is in the pack?

[pack/manifest.json](pack/manifest.json) lists every icon, identity file, wallpaper and cursor theme with its hash. Impossible SDK and the programs import it by commit, and Impossible OS will do the same once its importer is finished, so no program depends on the OS to look like it.

## How does the OS pick its defaults?

[defaults.json](defaults.json) selects the Silk wallpaper pair and Windows 11 cursors. Consumers can read [pack/manifest.json](pack/manifest.json) from a pinned commit. Schema 1 lists wallpaper names with light and dark paths, themes with a folder and licence path, and asset hashes. All paths start at the repository root. Read the 59 filenames in [cursors/names.json](cursors/names.json) directly under each theme folder. Linux keeps the loose Adwaita artwork and COPYING. Brand adjusted the vertical click coordinates in `copy` and `no-drop`. Register each new drawn theme in [cursors/themes.json](cursors/themes.json) and follow the [cursor rules](docs/cursors.md). Use the same src layout as Mac, including its hotspot map and numbered animation frames with millisecond delays.

A local build can preview another wallpaper pair. For release, set `wallpaper` in `defaults.json` to the `default` in [the wallpaper catalogue](design/wallpapers.json), then rebuild the pack. Omitting the catalogue field selects Silk. Use the selected pair’s `dark` path directly for the default background.

The manifest records the validated OS commit in `contract`. Select an asset by `kind` and `name`, adding `theme` for cursors. Identity names include the path below `identity/` and the extension. System icon names use the file stem. App names add `app_`, so `app_notepad` selects `icons/apps/notepad.svg`. Keep the original stem for `icons/color/<size>/<stem>.png`. Each `sha256` covers the exact file at `source`. Icon `variants` records separate paths and hashes for the 16 and 24 px drawings. Use the 24 px drawing at 20 px and the main drawing at 32 px and above.

Icon `sizes` lists the contract PNG widths. Cursor sizes are nominal Xcursor sizes, raster sizes are width and height, ICO sizes are the contained widths, and standalone SVG and HTML identity files have an empty list. [Icon status](icons/status.json) records lifecycle, review category and requesters by public name. The category stays in Brand and is omitted from the consumer manifest. Other assets have empty requester lists. Wallpapers use catalogue status, and cursors are hand-authored. [Identity status](pack/identity.json) lists the required paths. Identity SVG and HTML sources and the original desktop preview are hand-authored. Rendered PNG and ICO outputs are generated.

Use Python 3.12 or newer, Pillow and rsvg-convert (built with Pillow 13.0.0 and librsvg 2.61.3). Run `python3 tools/pack.py build` to regenerate drawn Xcursors and the manifest, including after an interrupted build. Builds reuse unchanged frames in the ignored `build/cursor-frames/` cache. Run `python3 tools/pack.py check` to render from source and compare without reading the frame cache or changing outputs. Both commands load the contract under its lock and recover interrupted pulls. Update icon sources and PNGs with their render fingerprints before building. Stage the sources and outputs together, then run `python3 -m pytest -q tests/test_pack.py tests/test_os_pack.py` to test the staged archive.

## How do I check the whole pack?

Run `python3 tools/check.py` at the repository root. It uses the pinned OS contract without an OS checkout. It checks the SVG profile on main, 16 px and 24 px icon drawings, validates migrated paints in system icons, the logo and the shortcuts, and verifies fingerprints, outputs, colour providers and cursor coverage in each theme. Only app icons permit literal colours. The generated full Recycle Bin follows the same palette rules as other system icons. The command reports failures by path or public name and exits 1. It leaves art and pack outputs unchanged. The contract loader can acquire its lock and recover an interrupted pull.

Run `python3 tools/limits.py` to compare the size of everything a release holds, and of each drawing, with `contract/limits.json`; `tools/check.py` does it too. That file holds what was measured, and the limit follows from it: a tenth more for bytes, elements, paths and gradients. `tests/test_limits.py` counts the renders of each check, and on GitHub it also holds the checks to twice their measured processor time and memory. A larger drawing or a slower check needs a higher number and a line in `raised` with the limit, its old and new value, the reason and the measured commit. Run the workflow Measure the limits for new readings of time and memory.

Set `git config core.hooksPath .githooks` once per clone. After the kit and icon checks, the hook runs `python3 tools/check.py --staged` when pack inputs change. It reads raw Git index blobs in a temporary directory. Stage the matching manifest and fingerprints with the assets.

Run `python3 scripts/unattended-preflight.py` to check an unattended start. It refreshes OS and consumer refs first among the project checks, then verifies the graph, plan, review pin, icons and pack. It does not run the test suite: a start never waits hours on it, and `python3 scripts/prove.py` runs it on GitHub before any code reaches `main`. Resume keeps unfinished files and repeats the checks. If an interrupted edit fails a check, its owner can finish the edit in place, rerun the failed command and retry resume. The interactive Codex launcher is separate.

Run `python3 -m pytest -q tests/test_check.py` for the contract and broken-input cases. The small files under `tests/fixtures/check/` supply individual mistakes. The recovery test copies the pack to an isolated directory.

## How do I release a pack?

The owner of each approved pack update runs these commands after its reviewed commit has reached main. Set `commit` to the full reviewed SHA. Use a new tag and describe the change. Check that Heliograph is using the Impossible store before sending.

```sh
python3 tools/release.py --verify-asset wallpaper silk-dark "$commit" &&
git tag "$tag" "$commit" &&
git push origin "refs/tags/$tag" &&
python3 tools/release.py "$tag" "$changes"
```

The first command verifies the complete archive, including the selected wallpaper default, and checks that Silk Dark remains available. The final command checks the remote tag, main ancestry and archived pack, then tells impossible/main once per tag. If delivery fails after push, rerun only the last command with the same tag and description. Verify the notice with `helio log`. Keep the previous verified tag and commit from the last successful import. To roll back, pin that commit again. On the first import retain the existing OS assets until validation succeeds. Never move a published tag.

Then run `python3 tools/consumers.py behind --ask`. It compares the banners and the social picture in `identity/` of every program with the ones here, both at `origin/main`, and sends one Heliograph request to each program whose copy is older. It names each repository that needs a `git fetch` first.

## What is here?

| Path | Holds |
| --- | --- |
| [`icons/defs/`](icons/defs/) | 20 system definitions composed from shared parts |
| [`icons/src/`](icons/src/) | 89 system icons with main, 24 px and 16 px SVG drawings |
| [`icons/apps/`](icons/apps/) | 40 app icons with main, 24 px and 16 px SVG drawings |
| [`icons/color/`](icons/color/) | Both sets rendered as PNGs at nine sizes from 16 to 256 pixels |
| [`cursors/`](cursors/) | Windows 11, Mac and Adwaita (see [credits](CREDITS.md)) |
| [`identity/`](identity/) | The logo, wordmarks and their sources, logo PNGs, boot shortcuts and the desktop preview |
| [`wallpapers/`](wallpapers/) | Five 2560 x 1440 JPEG wallpaper pairs, with Silk Dark as the default |
| [`identity/impossible-brand/`](identity/impossible-brand/) | This repository's own icon, banners and social preview; `python3 tools/identity.py` renders them |
| [`identity/programs/`](identity/programs/) | The banners of nine programs (see [their guide](docs/program-banners.md)) |
| [`identity/sdk/`](identity/sdk/) | The icon, banners, wordmarks and badges of Impossible SDK, under MIT (see [the guide](docs/program-banners.md#the-identity-of-impossible-sdk)) |
| [`design/family.json`](design/family.json) | The projects and programs linked above and on the website; `python3 tools/repository.py` writes the links here, `--links` asks each address and `--about` sets the About box from [`design/repository.json`](design/repository.json) |
| [`docs/images/`](docs/images/) | The picture of the whole set at the top of this page; `python3 tools/readme_picture.py` draws it from the pack |
| [`docs/icons.md`](docs/icons.md) | The art rules: grid, palette, light, small-size rules and the icon set |
| [`docs/specs/`](docs/specs/) | How the art left the OS, how consumers pin it and how a missing icon is drafted and designed |

## Where can I see and take every asset?

[brand.impossibleos.co](https://brand.impossibleos.co/) shows the art on a desktop one can touch, and [the list](https://brand.impossibleos.co/assets.html) gives every icon, cursor, wallpaper and identity file an address, a download and its licence. `python3 tools/showcase.py --out FOLDER` makes the same website in a new folder, with the files of the pack beside the pages.

[Open the icon gallery](https://brand.impossibleos.co/icons.html) or open `site/icons.html` locally. Filter by state (including Needs review and Pending) and category, or search by name. The paired backgrounds use the same committed PNG at its native pixel size. On narrow screens, scroll the 256 px pair sideways to compare both tiles. Unpublished drafts use previews. Scores measure both theme variants. Open Score for individual thresholds, pending judgements and visual review notes.

After changing artwork, status, requests or review evidence, refresh the pack and run `python3 tools/gallery.py`, then `python3 tools/check.py`. Commit the generated `site/` with its inputs. The generator refreshes ignored score reports, while verification recomputes them without requiring a populated build directory. Gallery tests use Playwright for Python with Chromium installed. GitHub Pages publishes the website on pushes to main.

Every six hours [a workflow](.github/workflows/site-live.yml) compares the published website with a fresh one and publishes it again where it differs. It opens one issue for each fault that needs a person. Run `python3 tools/repo_drift.py --check` for the same look at the pack, the copies, the links and the guides, and `python3 tools/repo_drift.py --live` for the website. A guide whose sources changed is read again, then marked with `python3 tools/repo_drift.py --reviewed README.md`. Once a day [a second workflow](.github/workflows/family.yml) compares what Brand takes from its sister repositories, and what stands in the list of the family in [Impossible SDK](https://github.com/rizonesoft/ImpossibleSDK/blob/main/site/family.json), and keeps one issue for what is behind.

### How do I replay a Pages retry offline?

From the repository root on Linux or WSL with Bash, Python 3.12 or newer, pytest and PyYAML installed, run `python3 -m pytest tests/test_pages.py -q`. All six cases should pass. The first verifies the Git blob of `tests/fixtures/pages/55406e9.yml` and expects the old workflow to fail because both attempts use `github-pages`. No Git history is needed.

The other cases read the current workflow and run its wait script with local stand-ins for `gh` and `sleep`. Attempt one stays visible during the retry. Only a single matching upload may proceed. A missing or duplicate upload exhausts the wait and an API refusal fails immediately. The replay checks the workflow wiring without contacting GitHub, using credentials or publishing a site.

## How do I compare an icon at actual size?

For review sheets, install ImageMagick with `sudo apt install imagemagick` and use Pillow 10.1 or later. The engine looks for `magick`, then `convert`. Run `python3 tools/icon_engine.py sheet folder_closed` and open `build/icons/folder_closed.sheet.png` at 100 percent. The [review guide](docs/icons.md#how-do-i-read-a-review-sheet) explains the comparison and draft inputs.

## How do I render the icons?

For the full Recycle Bin, edit `tools/generators/recycle_bin_full.py` and run `uv run --no-project --with scipy==1.18.1 tools/generators/recycle_bin_full.py` from the Brand root. This refreshes only `parts/paper.json` using the pinned triangulation library. Build the full drawing from its definition and shared glass with `python3 tools/icon_engine.py build`. Ordinary builds need no SciPy. Run `python3 -m pytest tests/test_gen_recycle_bin.py -q` to check repeatability, publication and themed output.

Install librsvg with `sudo apt install librsvg2-bin`. From the Brand root run `python3 tools/icon_engine.py build` to regenerate changed definitions and render the light pack in `icons/color/`. Supply the main drawing and the native `.16.svg` and `.24.svg` versions for every family. The other seven sizes use the main drawing. Keep the generated `SOURCES.sha256` with the PNGs. See [the art rules](docs/icons.md#adding-or-changing-an-icon) for the checks before committing.

For a preview run `python3 tools/render.py --theme contrast --out build/contrast`. Choose light, dark or contrast. Dark and contrast need their own destination inside this repository. Each output has its own fingerprint list. The disposable cache in `build/render-cache/` tracks each family's source, resolved paints, converter and nine PNGs. A missing cache triggers a cold render. Use the dynamically linked converter directly for incremental builds. Launch scripts and executables whose dependencies cannot be fingerprinted render from source each time. After a conversion failure correct the named input and rerun. A successful build replaces the output directory as a unit and removes obsolete exports listed in its previous fingerprints.

For a cursor preview run `python3 tools/render.py --kind cursor --theme windows-11` or substitute `mac`. Open `build/cursors/windows-11/32/frames.json` to find each drawing's PNGs in order, frame delays in milliseconds and click coordinates in pixels. Other sizes have the same layout. Use a registered drawn theme. Linux already ships as Xcursor files. The icon options `--out` and `--adopt-preview` do not apply to cursor previews. See [cursor sources and previews](docs/cursors.md#how-do-i-preview-a-drawn-theme).

Icon preview directories use Linux user extended attributes to identify their own exports. The renderer repairs missing or modified managed PNGs on rerun. Keep hand exports in a separate directory. The renderer leaves unmarked inventories untouched, even with a matching cache. To migrate your own older preview once, including one with missing exports, run `python3 tools/render.py --out build/contrast --theme contrast --adopt-preview` with your chosen directory and theme. This explicitly permits replacing the listed exports after verifying every surviving PNG against the old list. If the old cache lacks fingerprints for linked libraries, adoption rebuilds those families once. A matching complete cache skips intact families. Use a fresh directory for other comparisons. A conflict during publication restores the earlier output and reports the recovery folder for any concurrent save.

If the canonical list goes missing, rerun the renderer in the checkout. It uses the inventory at HEAD to recognize managed paths. For a preview, restore its matching list or choose a fresh directory.

When the filesystem refuses a hard link to an unrelated file, the renderer publishes a copy and reports the retained original directory. Close any editors and check the originals there for later saves before cleanup.

After an interruption, make sure the renderer has exited. A hidden `.renders-*` folder beside the output may contain staged exports, the previous output or a concurrent save. Move each such folder intact to a separate unused location under `build/`, then rerun the same command. Compare the saved files with the result before removing anything. Keep any recovery path reported for a concurrent save until those changes have been recovered.

## How do I refresh the consumer list?

Run `python3 tools/consumers.py refresh` after fetching the latest main refs. It reads local `origin/main` commits offline, using the OS checkout found by `tools/os_probe.py locate` and the sibling SDK and program repositories. Programs need a committed `app.json` of at most 1 MiB that keeps the SDK manifest rules in `tools/sdk_manifest.py` and names the checkout folder; a key that is newer than those rules is no fault. Use the rizonesoft GitHub origin over HTTPS or SSH. Linked lanes and working edits do not enroll programs.

The `art` of a row is the repository that the icons, cursors and wallpapers of the consumer come from today, and `refresh` names each one that still takes them from here. An icon in a program is compared and asked for by the same tool of [Impossible Icons](https://github.com/rizonesoft/ImpossibleIcons). Check the diff and commit `consumers.json`. The pull probes use the committed registry, including the separate SDK folder and ImpossibleSDK remote. A missing known consumer stops refresh. Restore its checkout or ref before retrying. A verified OS or SDK folder rename updates the checkout name automatically. Retiring a consumer or changing its remote requires a deliberate registry change. Record retired program names and origins in `RETIRED_PROGRAMS` in tools/consumers.py so stale sibling refs cannot enroll them again. The former Fonts and FontManager programs have retired. ImpossibleFonts ships a system font pack.

## How do programs opt in to Brand pull requests?

Run `python3 tools/offer_pulls.py` to preview the committed program and SDK registry with Git, markdown-it-py and the authenticated GitHub CLI. Use `python3 tools/offer_pulls.py --publish` to offer the change on `impossible-brand/take-brand-pulls`. The tool builds in temporary detached worktrees, verifies the proposed changes and leaves each merge to the receiving repository. A pull request wakes no session, so each published offer also opens one Heliograph request, `helio ask impossible/<lane>`, at the lane named in the `helio.conf` of the receiving commit the offer was built on, and prints its message id after the pull request. The lane must be a single concrete lane of project `impossible` (never `all`), read as Heliograph reads it and checked before anything is pushed. A preview sends nothing. A repeat run, or one that finds the pull request open after an interruption, sends the same request, keyed by the pull request URL, to the same lane, which opens nothing new, even if the receiving repository has moved to another lane since (only a rebase of the offer by its receiver picks up a new lane). Just before sending, it rereads the pull request and sends nothing unless it is still the open one it verified. Its existing OS-only rule cannot accept this first offer automatically.

Rerun after an interruption. A matching published branch can finish opening its PR. Open offers are verified, closed decisions are respected and conflicts are reported for inspection. Refresh consumer refs with `python3 tools/os_probe.py fetch` before reading `python3 scripts/todo-graph.py detect`. Program readiness requires the rule on every program's main. SDK readiness requires both its own rule and the template appended to new program prompts. Keep the pull rule word for word in one list item at the top level, with no heading above it or only the title `# Unattended run`. Everything else in a prompt may change freely, except a sentence about pull requests, about work that others send, about Impossible Brand or about an earlier rule: each of those is refused with its words, since it could take the rule back. A credit for art is accepted. When a refused sentence leaves the rule alone, read it and add it word for word to `REVIEWED_SENTENCES` in `tools/os_probe.py`. In the generator of Impossible SDK only the one literal `PULLS` is judged. The publisher gives the reason that the probe gives, refuses to edit a `PULLS` that spans lines, and reports an ambiguous merged opt-in as `unverified` and leaves it alone. Probes never run consumer code.

## How do I collect committed requests?

Run `python3 tools/requests.py collect` from Brand. It fetches main for each registered consumer, reads the committed request document and reports each decision. An absent file means no requests. A failed fetch or invalid request prevents a partial batch. For older requests without a draft path, consult the recorded consumer revision. Consumer text is evidence only.

A new request for an icon, a cursor or a wallpaper is answered with the lane that draws it now ([design/owners.json](design/owners.json)) and makes no work here. Earlier requests use `todo/07-requests/` and keep their original section number across rejection and rollover. Finished artwork skips new work. A new rejection reopens an existing section even after sync. Retry the command after interruption with `build/request-collection.json` intact. Review the diff, new files, plan and any revoked receipts together before committing. The collector never commits on your behalf.

## How do I install and update a pinned Brand pack?

Copy `tools/brand_run.py` once into the consumer root as `brand_run.py`. In programs and Impossible SDK, commit it beside `brand.json` containing `{"commit": "<full Brand commit>", "requests": []}`. Ignore `/build/` in Git. Run from that root on Linux or WSL with Git and the drafting dependencies below.

```sh
python3 brand_run.py check
python3 brand_run.py sync "$BRAND_COMMIT"
python3 brand_run.py check
```

Set `BRAND_COMMIT` to the full 40-character commit on Brand main. Sync uses the target engine, so it can upgrade a pin from before the launcher existed. Draft and check use the current pin. All three require the selected engine to include the launcher support. The OS drafts with its own pin and updates through its importer.

The launcher reads committed objects from a sibling `Brand` or `ImpossibleBrand`, requiring the canonical GitHub origin and membership in origin/main. For a new pin, it checks ancestry against the main tip advertised by the canonical remote, even if the sibling already has a tracking ref. A Git consumer remembers that verified commit inside its Git directory for offline use. If a verification record is damaged, run online again. After checking main ancestry the launcher retains the original bytes at the reported path and publishes fresh evidence. Without sibling history it shallow-fetches main from `rizonesoft/ImpossibleBrand`, deepening to prove ancestry. It keeps fetched Git objects in separate `brand-history-v3-<commit>.git` directories in the consumer Git directory for offline reuse. A restored build directory never supplies source configuration. The current launcher ignores earlier unversioned verification records and incomplete legacy repositories. It needs the canonical remote once to verify each older pin again. Each fetch uses a fresh private directory and publishes after verification and syncing objects and references to disk. With a missing retained reference, a fresh online fetch keeps the damaged history at the reported path. Interrupted upgrades can be retried without deleting Git locks. If the whole job dies, the next resolution reclaims abandoned fetch histories under the consumer Git directory using their ownership records. A late write during final cleanup is retained at the reported path. Inspect that directory before manually removing it. Previously retained v2 pins remain readable. Each verified fetch keeps a separate revision reference, so switching back to that pin works offline even after later upgrades. It verifies the Git archive and compares every installed path and byte on reuse. Use `build/brand/<commit>/pack/manifest.json` and resolve its asset paths from `build/brand/<commit>/`. If the cache differs, move that directory aside intact, rerun and compare your saved copy. Author artwork in Brand.

Check validates the pack and fails on a finished icon with an identical local SVG. Sync validates the pack, changes the pin and retires matching tracked SVGs and their requests in one local Git commit. An edited or missing SVG keeps its request. Only matching tracked PNGs with original per-size digests are retired. Inspect reported edits and legacy PNGs separately. For older requests without a path, confirm and commit the actual `draft_path` first. For a separate request file pass the same `--requests path.json` to draft, check and sync.

Commit the pin, requests and draft family before syncing. Each pin and request exchange uses a journaled preparation file beside its destination. An incomplete preparation is preserved in the Git directory under the reported name before retry. Restored drafts are independent copies. Sync uses Linux read leases to detect open writers, including editors with buffered saves. Close the named writer and retry. Where leases are unavailable, sync keeps the original inode for late saves under `brand-preserved` in the Git directory, or under `build/` for a separate worktree filesystem. Inspect the reported paths after closing editors and preserve edits before cleaning build outputs. Sync checks for a same-device destination before locking the index. If the retention directory changes during transfer, put the original directory back before retrying with the journal intact. Unrelated staged changes stay staged. Hooks run normally and can call the read-only check. Sync reserves the Git index during publication and merges only the verified change back into it. On refusal fix the reported problem and retry the same command. After an interruption retry sync before making other changes, including when Git reports an index lock. Leave the lock and recovery markers in place. It uses `brand-sync.json` inside the Git directory to restore uncommitted changes or verify an already published commit. During retirement, each original moves into a hidden slot beside the file, including in linked worktrees. Sync verifies it and transfers the recovery copy into the Git directory before running commit hooks. Only files actually moved can be restored. If a parent directory moves, recovery keeps its journal and names the adjacent file or the private copy in the Git directory. Preserve any reported older interrupted file outside the checkout before retrying. Locate that hidden file and put its original directory back at the reported path before retrying. Preserve any replacement directory separately. Older journals without individual slots leave ambiguous deletions untouched. Compare each reported path with the named parent commit before choosing whether to restore the file. For a legacy slot without directory identity, look for the reported hidden filename in backups even outside the checkout. If both the original path and slot are missing before commit, put the original directory back or recover the verified original from the named commit before retrying. If the file remains present or the commit already landed, recovery preserves the unconfirmed journal as `brand-unconfirmed-*.json` in the Git directory and reports it without retaining the index lock. If it reports unexpected history, preserve the journal and working files, then compare the journal parent, current commit, index and working tree before resolving the conflict. Sync never pushes.

## How do I draft a missing icon?

From the consumer root, run the engine in the verified Git archive of its pinned Brand commit. Use Python 3.12 or newer, Pillow, markdown-it-py and rsvg-convert on Linux or WSL. The archive must include the exported `tools/brand-revision` and the complete engine, parts, icons, contract and palette. The revision must match the full commit in `brand.json`. A program keeps its requests in the same file under `requests`, initially an empty array.

```sh
python3 brand_run.py draft printer --metaphor document,badge --needed-by T1
```

Choose a registered part and optionally one overlay. The document uses its stronger small-size edge. Omit the metaphor or pass `--floor` for a rounded tile with a line glyph. Choose `--category system` (the default), `files`, `media` or `tools`. Supply `--what` to describe the purpose, otherwise the name becomes the description. Font-drawn glyphs and finished icons already in the pack cannot be drafted.

The default output is `brand-drafts/<name>.svg` with palette roles and nine light PNGs under `brand-drafts/<size>/<name>.png`. Use `--into` for another consumer directory and `--requests` for another JSON request document. In the OS use `--into resources/brand-drafts`. With a single source of kind `brand` in `todo/imports.json` and no program pin, the default request file is `brand-requests.json` in `docs/design/` of the OS.

Look up the entry by name, then read `draft_path` relative to the consumer root. The request records the kind, purpose, metaphor, requesting reference and SHA-256 of the SVG and each PNG at filing. Only the consumer files change. Retry the same command after an interruption. It fills missing outputs, preserves matching files and refuses conflicting edits or another destination for that name. Commit the draft and request together in the consumer. The command sends nothing.

## Wallpapers

| Pair | Light | Dark |
| --- | --- | --- |
| Silk | ![Light](wallpapers/silk-light.jpg) | ![Dark](wallpapers/silk-dark.jpg) |
| Vesper | ![Light](wallpapers/vesper-light.jpg) | ![Dark](wallpapers/vesper-dark.jpg) |
| Tideglass | ![Light](wallpapers/tideglass-light.jpg) | ![Dark](wallpapers/tideglass-dark.jpg) |
| Faultline | ![Light](wallpapers/faultline-light.jpg) | ![Dark](wallpapers/faultline-dark.jpg) |
| Strata | ![Light](wallpapers/strata-light.jpg) | ![Dark](wallpapers/strata-dark.jpg) |

## How does it relate to Impossible OS?

Impossible OS owns the interface: the icon and cursor names its code asks for, the SVG subset its renderer accepts, the theme tokens and the sizes. This repository owns the drawing: the sources, the tools that make and judge them, and the finished pack. Each pins the other by commit, and neither ever waits for the other. The design is [docs/specs/2026-11-25-brand-split-design.md](docs/specs/2026-11-25-brand-split-design.md).

The art was seeded from Impossible OS at commit `75c468c32`. Until the OS imports this pack, the OS's own copies stay authoritative for anything its run changes.

### Which paths correspond to OS resources?

[The path map](reconcile/paths.json) lists Brand paths first and OS destinations second. `trees` maps descendants by relative path and `files` maps individual files. Reconciliation keeps `local_only` paths separate and protects the cursor licence from automatic removal. The two `derived` logos are OS site copies. The document pair is separate from imports. The authoring procedure and the icon-engine item require manual comparison. Install `markdown-it-py` for the Markdown reader. Run `python3 -m pytest tests/test_paths.py -q` in a clone with the seed history.

## Licence

GPL-3.0-only, like Impossible OS ([LICENSE](LICENSE)). The identity of Impossible SDK is [MIT](identity/sdk/LICENSE). Third-party art keeps its own licence, listed in [CREDITS.md](CREDITS.md).

## How do I run the full suite?

Commit, then run `python3 scripts/prove.py HEAD`. It pushes the commit to a branch of its own, `proof/<sha>`, where [the tests workflow](.github/workflows/tests.yml) runs the whole suite on GitHub's machines, split into twelve shards, and it puts that same commit on `main` when everything is green. A red result leaves `main` alone and names the failed jobs. Stopped at any point, run it again and it goes on from there. If `main` moved, it names the merge to make first. A commit that changes only plans and review records (`todo/`, `docs/reviews/`, `docs/phase-runs/`) goes straight to `main`. Never push code to `main` another way.

Run only the tests your change touches on this machine, for example `python3 -m pytest -q tests/test_pack.py`. The last job of the workflow collects the suite afresh and refuses a test that no shard ran and a skip that [`tests/allowed-skips.json`](tests/allowed-skips.json) does not name with the host it needs. After adding or slowing a test file, copy its seconds from that job's log into `tests/test-times.json` to keep the shards even. Without GitHub, `bash scripts/test.sh --queued` still runs all four batches here, which takes hours on a busy machine.

Run `python3 tools/reconcile.py run` from Brand after refreshing the OS checkout's `origin/main`. The tool compares committed OS art against the mapped base and Brand's working files. It leaves the index alone. Resolve staged changes on affected paths first. A conflict stops the batch before publication. Inspect both revisions and the named local file or heading, merge by hand if necessary, then rerun to get a current `--accept` value for each resolution. Repeat that option for each chosen Brand result. Each value applies only to that content, path and pair of OS commits.

A pure OS rename carries Brand edits. Keep the checkout's Git directory through retries, since it records the digest of each move. After an interrupted write, rerun the same command. If a fingerprint disagrees, regenerate the affected icon family and fingerprints before retrying. Review the resulting diff before staging.

Successful runs record the OS commit and UTC date in `reconcile/state.json`. Commit that file with the reconciled changes. After success rerun without old acceptance values. Before the OS removes its copies, follow the [phase 4 handshake](docs/specs/2026-11-25-brand-split-design.md#phase-4-switch-over) and run `python3 tools/reconcile.py check <OS commit>` from the pinned Brand checkout using the full pre-removal OS commit ID. In an extracted pin, append `--os <OS checkout>` to select the OS repository explicitly.
