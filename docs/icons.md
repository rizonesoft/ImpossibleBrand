<!-- page: sources=palette.json,tools/icon_engine.py,tools/check_icons.py,tools/consistency.py reviewed=2026-12-23 seen=26dd8da5eb2e -->
# Icons: the art rules

New and changed icons are drawn in [Impossible Icons](https://github.com/rizonesoft/ImpossibleIcons) by these rules; ask there (`impossible/icons`). The copies in this repository stand still.

The colour icons are original artwork that reads instantly as Windows 11 while every shape and gradient is our own. This page is the art half of the icon spec: how an icon looks and how it is made. The interface half (the names the OS code asks for, the system SVG profile, token names, sizes and rendering) stays in Impossible OS, in [docs/design/icons.md](https://github.com/rizonesoft/impossible-os/blob/main/docs/design/icons.md), and reaches this repository as the pinned contract described in [the brand split design](specs/2026-11-25-brand-split-design.md). Sources live in [`icons/src/`](../icons/src/); the rendered PNGs are in `icons/color/<size>/`.

## At a glance

| Rule | Value |
| --- | --- |
| Grid | 48 x 48 viewBox, 2 px outer padding, so live art sits inside 4..44 |
| View | Front-facing with gentle depth, never isometric. Registry Editor and Installer are accepted exceptions |
| Light | One key light from straight above |
| Fills | Soft vertical gradients, lighter at the top |
| Highlight | A 1 px lighter edge along top surfaces |
| Edges | No black outlines; a 1 px edge at 25 to 60 percent opacity only where a shape would vanish on a light or dark background |
| Corner radius | 2 px on containers, 3 px on devices and windows, 1 to 1.5 px on small glyphs |
| Sizes shipped | 16, 24, 32, 48, 64, 72, 96, 128 and 256 px |

## Palette

Folders use warm manila. The front runs from `manila.front.top` to `manila.front.bottom`. The back and tab run from `manila.back.top` to `manila.back.bottom` in the `manila.tab` family. A strip of `paper.white` sits between them.

System objects use `logo.blue.light`, `logo.blue.mid` and `logo.blue.dark`. Glyphs on folders run from `folder.glyph.top` to `folder.glyph.bottom`.

Neutrals run from `neutral.100` to `neutral.900` for device bodies, the gear and page edges.

The Recycle Bin is clear glass. Its dark interior runs from `glass.interior.dark` to `glass.interior.light` under an open elliptical rim from `glass.rim.light` to `glass.rim.dark`. Light falls from the left on `glass.body.light` at 92 percent to `glass.body.dark` at 90 percent. Use one soft reflection band and no ribs. In the full bin, crumpled paper balls rest on each other behind lighter glass, with the top one in the opening. Lumpy outlines, small flat facets and creases catch the light unevenly.

The terminal runs from `terminal.slate.top` to `terminal.slate.bottom` with a cyan `terminal.prompt`.

[The art palette](../palette.json) records one role for each distinct paint. The current drawings are theme-neutral, so light and dark share the original values. Numbered blue, neutral and paper facet shades run from light to dark. The usage index preserves explicit opacity spellings and source paths separately from the paint names. Run `python3 tools/palette.py extract` to reproduce that index from the pinned pre-migration drawings.

Run `python3 tools/palette.py lint` against the OS checkout's fetched `origin/main`. Each role names a token in `contrast_tokens`. Until OS theme section 9 publishes `color.themes.high-contrast`, Brand uses white text and cyan accents on black, with black marks on cyan. Lint requires a contrast ratio of at least 7:1 for each of those three solid colour pairs. This checks the palette before opacity and compositing. When the OS key appears, its values take precedence. Update the mappings and each role's contrast value together and rerun lint.

## Small-size rules

Every icon is checked at 16 and 24 px on `#202020` and `#F3F3F3` before it lands:

- Glyphs on folders are at least 12 units wide so they survive at 16 px as a coloured blob in the right place.
- Strokes that carry meaning are at least 1.6 units wide; anything thinner is decoration and may disappear at small sizes.
- A shape that relies on a light edge for contrast also gets a faint darker edge, so it holds on both light and dark backgrounds.
- One source file per icon by default: where detail collapses, simplify the source first. A hand-authored per-size override (one file for one size, which wins at that size) is allowed only when simplifying would spoil the large sizes, as with Impossible SDK's own 16 to 32 px drawings.

### Checking one family

Run `python3 tools/icon_engine.py validate folder_documents` or use another key from `icons/status.json`, including `app_browser`. Install Pillow and librsvg's `rsvg-convert` first. This reads the definition and fingerprints for generated art and checks the main, 16 and 24 drawings. The same rules run in `python3 tools/check.py` and on staged pack inputs. A single-source draft must match a fresh composition of its registered parts, including overlays. Use the document part's `strong_edge` for a draft without native variants.

On the 48 grid the main drawing uses the 4 to 44 live area with half a unit of rounding tolerance. Start has its own 2 to 46 area. Native drawings allow translation only. Count inherited strokes above 60 percent effective opacity as meaningful except translucent circular rims. Thinner highlights and rims still contribute to rendered visibility.

For decorated folders the face mark is the group of inset shapes below the tab (top at or below grid line 14, each narrower than 30 units). It must span four device pixels, 12 units at 16 or 8 at 24. Compare the complete drawing with the face alone. At least four columns must change by 32 or more in a channel. Count only columns over the opaque face. This includes User Folder, Windows Tools and ObBrowse. File Explorer uses a full-width lower band. Network Share uses a cable below the folder, measured against the canvas. Plain open and closed folders have no face mark.

At each native size composite the light palette over each ground. At least 10 percent of pixels must differ by 32 or more in a colour channel, counting partial alpha. The approved set of 128 families had minimum counts of 44 and 70 on light and 60 and 96 on dark at 16 and 24 respectively. At least a quarter of the silhouette edge must darken the light background by 32 or more in one channel. The edge consists of pixels with alpha at least 128 touching a lower-alpha pixel or the canvas boundary along a side.

### Do the three drawings look like one icon?

Run `python3 tools/consistency.py` to compare the main, 24 px and 16 px drawing of every family. `python3 tools/check.py` and the commit hook run the same rules.

- **Margin:** at 16 and 24 px every pixel on the edge of the canvas is empty, down to the faintest alpha. A disc is at most 14 px across at 16 px and 22 px at 24 px.
- **Outline:** the outline of a small drawing, stretched to the same box as that of the main, shares at least 0.75 of what the two cover together. Leave out detail inside the shape, never a part of the shape.
- **Shape:** the width to height of a small drawing is 0.8 to 1.25 times that of the main.
- **Colour:** the mean colour of what a small drawing paints is within 30 of 255 levels of the main in every channel.
- **Centre:** the middle of what a small drawing paints is at most 1 px from the middle of the canvas on both axes.
- **Size:** the longer side of the main fills at least 0.88 of the live area, which is 35.2 of its 40 units.

Run `python3 tools/consistency.py --sheet settings_network` to write `build/icons/settings_network.shapes.png`, with the three drawings at one size over their three outlines. A drawing that breaks a rule is redrawn. Only a drawing that must break one gets a record in `icons/exceptions.json`, with the measured value of each part outside the limit, the section that owns it and the reason. No part may get worse, and no other part may join it. The limits and the values behind them are in [quality/consistency.md](quality/consistency.md).

## How is an icon judged?

Run `python3 tools/icon_engine.py score folder_documents` with any key from `icons/status.json`, including the `app_` prefix for applications. Read `build/icons/folder_documents.score.json` for the measurements and source hashes. Run it again after an edit. A failed mechanical point or missing measurement exits 1. An invalid paint, for example, leaves the affected pixel counts null with a reason. An operational failure such as a converter timeout keeps the previous report. Check the command result before using it.

### What does the engine measure?

- **Grid** requires zero grid, padding or alignment errors. Use the 48 grid and live area above. Snap horizontal and vertical edges within 0.01 device pixels at both native sizes.
- **Palette** requires zero unrecognised paints. Use named roles and pinned tokens. Only application drawings can use literal hex colours.
- **Profile** requires zero SVG, ID or empty drawing errors across the three sources. A generated main must also match its definition and recorded inputs before scoring.
- **Native** requires zero additional validation errors, including cap, stroke, folder mark and light-edge checks at 16 and 24 px.
- **Contrast** requires at least 10 percent of the canvas to differ from its background by 32 or more in any RGB channel after compositing. Resolve each theme separately, light on `#F3F3F3` and dark on `#202020`. Use the current 16 drawing for 16, the 24 drawing for 20 and 24, and the main for 32 and 48. The summary is the smallest pixel surplus over the required count, rounded up to a whole pixel before subtraction. Zero passes.
- **Distance** requires at least five pixels differing by 32 or more in any RGB channel from every other 16 px drawing on each ground. The summary is the closest match in pixels. Documents and Desktop set this floor among the original 8,128 pairs. Inspect close matches even when they pass.

### What does the reviewer decide?

The seven visual judgements and each recorded rejection start as `pending`. A mechanical pass alone cannot approve an icon.

- **Optical size** passes when the silhouette looks the same size as its category neighbours at actual size, with no apparent shift from centre.
- **Light** passes when top edges catch the light and shadows fall below their forms under one light straight above.
- **Stroke** passes when equivalent details look equally heavy across the family and no stroke clogs or vanishes.
- **Corners** pass when equivalent forms match the radii above and retain their character in smaller drawings.
- **Legibility** passes when the distinguishing detail stays clear at 16, 20, 24, 32 and 48 px on both grounds, including against a bright page edge.
- **Recognition** passes when a reviewer can name the object or action with its label hidden and distinguish it from its closest match.
- **Cohesion** passes when the icon fits beside its neighbours in perspective, colour, finish and detail without looking like a different set.

### How do I read a review sheet?

Run `python3 tools/icon_engine.py sheet folder_closed` using the public key. Open `build/icons/folder_closed.sheet.png` at 100 percent. Hide the terminal while judging recognition. Each half shows ten actual sizes, from 16 through 256 px. The first half uses the light theme and the second uses dark. The 20 px view uses the 24 drawing. The remaining sizes above 24 use the main drawing.

The lower strip on each ground starts with the subject at 24 and 48 px, then up to six finished neighbours in category and key order. At 16 px the subject is on the left of its closest finished match across all categories, selected by the distance rule above. Ties use key order. Hand-authored app sheets and approved system icon sheets show the same pair again at 24 px below the 16 px comparison. Check both pairs before recording recognition. At the right, check that the distinguishing detail remains visible where a white page crosses the icon. Read the keys in terminal output after judging. A draft can be the subject. Only generated and hand-authored icons qualify for comparison.

For an unpublished Brand draft, place the single drawing at `icons/drafts/<name>.svg` and its record at `icons/drafts/<name>.json`. For example, a system floor tile from the draft command uses the following record.

```json
{"category":"system","definition":{"status":"draft","parts":[{"name":"tile","params":{"category":"system"}}]}}
```

The drawing must match the registered composition byte for byte. The sheet uses it at every size. A font glyph key cannot have a draft. Keep the draft key outside the published inventory until it has a complete family. A published subject always needs both native drawings and its main. Correct any error and rerun before reviewing, since a failed command can leave the last successful sheet in place.

## The set

| Icon | File | Used for |
| --- | --- | --- |
| This PC | `computer.svg` | The This PC desktop icon and Explorer root |
| Recycle Bin (empty) | `recycle_bin_empty.svg` | Recycle Bin with nothing in it |
| Recycle Bin (full) | `recycle_bin_full.svg` | Recycle Bin holding deleted items |
| Folder | `folder_closed.svg` | Any folder |
| Open folder | `folder_open.svg` | Folder being opened, drag targets |
| Documents | `folder_documents.svg` | The Documents known folder |
| Downloads | `folder_downloads.svg` | The Downloads known folder |
| Pictures | `folder_pictures.svg` | The Pictures known folder |
| Fonts | `folder_fonts.svg` | The Fonts folder. Aa on the shared folder, never a font file and never the font viewer |
| + | folder_fonts | Score 13/13 in 1 round, attempt 1 |
| Music | `folder_music.svg` | The Music known folder |
| Videos | `folder_videos.svg` | The Videos known folder |
| Desktop | `folder_desktop.svg` | The Desktop known folder |
| User folder | `user_folder.svg` | The signed-in user's profile folder |
| File Explorer | `file_explorer.svg` | The File Explorer app, pinned to the taskbar |
| Network | `network.svg` | Network location and the Network desktop icon: This PC's monitor (reused, at 80 percent) with a cable running out from under its stand to three devices |
| System drive | `drive_system.svg` | The `C:` drive, badged with the OS mark |
| Removable drive | `drive_removable.svg` | USB sticks and other removable media |
| Settings | `settings.svg` | The Settings app |
| Control Panel | `control_panel.svg` | The classic Control Panel |
| Terminal | `terminal.svg` | The terminal and `cmd.exe` |
| Generic file | `file_default.svg` | A file with no specific type. Light contrast fails at 32 and 48 px |
| Text file | `text_file.svg` | `.txt`, `.log`, `.ini` and similar. |
| Image file | `file_image.svg` | `.png`, `.jpg`, `.bmp` and similar |
| Archive | `file_archive.svg` | `.zip` and other archives |
| Application | `exe_default.svg` | `.exe` files with no embedded icon |
| Library | `dll_default.svg` | `.dll` and `.sys` files. |
| Start | `start.svg` | The Start button on the taskbar |
| System | `settings_system.svg` | Settings category: System (a desktop monitor) |
| Bluetooth and devices | `settings_devices.svg` | Settings category: devices (headphones and a mouse) |
| Network and internet | `settings_network.svg` | Settings category: network (a Wi-Fi fan) |
| Personalisation | `settings_personalization.svg` | Settings category: personalisation (a painted screen and a brush) |
| Apps | `settings_apps.svg` | Settings category: apps (a window listing apps) |
| Accounts | `settings_accounts.svg` | Settings category: accounts (a person) |
| Time and language | `settings_time_language.svg` | Settings category: time and language (a clock and a letter) |
| Gaming | `settings_gaming.svg` | Settings category: gaming (a controller) |
| Accessibility | `settings_accessibility.svg` | Settings category: accessibility (a person within a circle) |
| Privacy and security | `settings_privacy_security.svg` | Settings category: privacy and security (a shield with a check) |
| Update | `settings_update.svg` | Settings category: update (circular arrows) |
| Task Manager | `task_manager.svg` | Task Manager: a window with a usage graph |
| Device Manager | `device_manager.svg` | Device Manager: a monitor and a chip |
| Disk Management | `disk_management.svg` | Disk Management: a drive with its partitions on its face |
| Optimise Drives | `optimize_drives.svg` | Optimise Drives: a drive with its blocks packed together |
| Snapshots | `snapshot_manager.svg` | The snapshot manager: a drive under stacked layers |
| File Recovery | `file_recovery.svg` | Deleted-file recovery: the glass bin with a restore arrow |
| Event Viewer | `event_viewer.svg` | Event Viewer: a log with coloured levels and a warning |
| System Information | `system_information.svg` | System Information: a monitor with an i badge |
| ObBrowse | `obbrowse.svg` | ObBrowse: a folder with an object tree |
| Registry Editor | `registry_editor.svg` | Resolute RegStudio cubes. Isometric view |
| Services | `services.svg` | Services: a service list with a gear |
| Task Scheduler | `task_scheduler.svg` | Task Scheduler: a task list with a clock |
| Computer Management | `computer_management.svg` | Computer Management: a monitor with a gear |
| Resource Monitor | `resource_monitor.svg` | Resource Monitor: a monitor with two live graphs |
| Windows Tools | `windows_tools.svg` | The Windows Tools folder: a folder with a wrench and a gear |
| Security | `security.svg` | Security: a shield with a green check |
| Camera | `camera.svg` | The Camera app: a camera body and lens |
| Narrator | `narrator.svg` | Narrator: a page with speech waves |
| Voice Access | `voice_access.svg` | Voice access: a microphone in a blue circle |
| Live Captions | `live_captions.svg` | Live captions: a caption bar with a CC mark |
| Store | `store.svg` | Store: a shopping bag carrying the logo in white |
| Installer | `installer.svg` | Download arrow and logo on a turned carton |
| Fixed drive | `drive_fixed.svg` | A data drive: the system drive without the OS badge |
| Optical drive | `drive_optical.svg` | A CD, DVD or Blu-ray drive: a disc behind the drive |
| Network drive | `drive_network.svg` | A mapped network drive: the drive with a cable to network nodes |
| Printer | `device_printer.svg` | A printer: paper in, a printed sheet out |
| Scanner | `device_scanner.svg` | A flatbed scanner with its light bar |
| Webcam | `device_camera.svg` | A webcam or other imaging device: a camera head on a stand |
| Keyboard | `device_keyboard.svg` | A keyboard in device lists |
| Mouse | `device_mouse.svg` | A mouse or pointing device |
| Speakers | `device_speakers.svg` | Speakers, headphones or another audio device |
| Other device | `device_generic.svg` | A device with no class icon: a USB plug |
| Audio file | `file_audio.svg` | `.mp3`, `.wav`, `.ogg`, `.flac`: a page with a note |
| Video file | `file_video.svg` | `.mp4`, `.avi`, `.mpg`: a page with a play screen |
| PDF | `file_pdf.svg` | `.pdf`: a page with a red PDF banner |
| Document | `file_document.svg` | `.rtf`, `.doc`: a page with a heading and text |
| Font file | `file_font.svg` | `.ttf`, `.otf`, `.ttc`, `.fon`. Large A on a page |
| Package | `file_package.svg` | `.ipkg`: a page with a box and a download arrow |
| Mail message | `file_email.svg` | `.eml`: a page with an envelope |
| Calendar file | `file_calendar.svg` | `.ics`: a page with a month |
| Source file | `file_code.svg` | `.c`, `.h`, `.asm`: a page with code brackets |
| Disk image | `file_disk_image.svg` | `.iso`, `.vhd`: a page with a disc |
| Home | `home.svg` | Explorer Home: a house |
| Gallery | `gallery.svg` | Explorer Gallery: two photo prints |
| Cloud Files | `cloud_files.svg` | The cloud sync location: a cloud |
| Network computer | `network_computer.svg` | A machine found on the network: a monitor with a cable to one node |
| Network share | `network_share.svg` | A shared folder on another machine: a folder with a cable to network nodes |
| Screenshots | `folder_screenshots.svg` | The Screenshots folder: a folder with capture corners |
| Libraries | `folder_libraries.svg` | Libraries: a folder with books |
| Account picture | `user_avatar_default.svg` | The default account picture: a person in a circle |
| Widgets | `widgets.svg` | Widgets: three widget cards |

Where an icon shows the Impossible OS logo, it is the logo from `identity/logo.svg`, embedded and never redrawn; its 24 and 16 px drawings snap the logo's own key coordinates to whole pixels, as the Start button's do.

Registry Editor retains the Resolute RegStudio drawing with masks converted to clip paths. Its cubes and Installer’s carton show two sides at once. The operator decided on 2026-12-22: "Keep both". They keep their angled view as the two accepted exceptions to the front view rule. Every other icon keeps the rule.

Every icon in the set, like every app icon, has a hand-drawn 24 px drawing (`<name>.24.svg`) and 16 px drawing (`<name>.16.svg`) beside its main drawing, held to the rules under App icons; `tools/check_icons.py` checks `icons/src/` and `icons/apps/` alike.

## The logo and the Start button

The logo in [`identity/logo.svg`](../identity/logo.svg) keeps the original identity: four 64-unit ribbons on a 368 grid, arranged as a pinwheel whose slanted ends give the octagonal, impossible outline. The redesign keeps the geometry and changes the light: the top ribbon is the lightest cyan, the bottom the deepest blue, and each ribbon darkens where its inner end tucks under the next, which sells the impossible loop. `identity/png/` holds its renders; the OS keeps copies in `resources/logo.svg`, `gh-pages/logo.svg` and `resources/logo/` until it imports the pack.

The Start button (`start.svg`) is the same mark inside the standard 2 px padding, and reads at 24 px on both frosted taskbars.

## Which icons go where?

- **Colour icons** (this set, `icons/src/`) represent user-facing objects: files, folders, drives, apps, places and system items on the desktop, in File Explorer, in Start and on the taskbar.
- **Impossible Symbols** (UI symbol glyphs) are drawn and owned by Impossible SDK, in its `icons/`, so SDK programs carry them on plain Windows where neither this repository nor the OS exists; the OS takes its glyphs from the SDK (operator decision 2026-12-09, OS `todo/answers.md` Q124). They cover commands, toolbar and command-bar buttons, menu items, tray and status glyphs, and object types in developer tools (for example kernel object types in ObBrowse). Controls supply their colours as described below. This page stays their style authority: they follow [Symbol glyphs](#symbol-glyphs) below.
- **Elevation shield** (UAC) is the SDK's shield glyph at `size.shield_glyph` (16), tinted `accent`, placed before the label of any button that elevates.
- **Status** glyphs follow the [status colours](https://github.com/rizonesoft/impossible-os/blob/main/docs/design/controls.md#status-colours) rule.
- The only temporary third-party exception is the [Iodine fallback](#symbol-glyphs). No colour icon is copied from Windows.

## Symbol glyphs

**Owner decision, 2026-12-15.** Impossible SDK owns and draws every Impossible Symbol for controls, menus and status. Claude Opus draws the remaining symbols under [the SDK symbol plan, sections 15 and 16](https://github.com/rizonesoft/ImpossibleSDK/blob/916656da8cc2c87b93925f121d9b8ebcc0108190/todo/01-interface/TODO-02-text.md#L406-L427). This drawing standard applies to both Impossible SDK and Impossible Fonts. An original symbol may share a metaphor and bounding rectangle with the Segoe glyph it replaces. Never trace or copy a Segoe or Fluent outline for an SDK drawing.

Iodine, the icon font in [Impossible Fonts](https://fonts.impossibleos.co/), carries the SDK drawings to Windows programs that request Segoe Fluent Icons or Segoe MDL2 Assets. Until the SDK has drawn them all, Iodine fills gaps where a suitable glyph exists in Microsoft's open [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons). Impossible Fonts records a verdict for each exact SDK drawing before importing it. Import a new or revised drawing only after acceptance. Return a refused drawing to the SDK with the reason. Preserve the current mapping until approval, whether it holds an earlier SDK drawing, a Fluent fallback or no glyph. This temporary exception applies only to Iodine. No other third-party icon set is used.

| Rule | Value |
| --- | --- |
| Grid | The longer side fills 1..15 at 16 px or 1..19 at 20 px unless the glyph is deliberately small |
| Drawing | Front-facing, font-ready filled outlines using the matching colour icon’s metaphor where possible |
| Stroke weight | 1 px for lines and details, 2 px for a mark that must outweigh its frame, such as a check |
| Corner radius | Containers have a 1 px outer radius and square inner corners. Open ends and joins are round |
| Styles | Regular outlines. Filled keeps the silhouette for active states. Knockouts stop inside the outline |
| Sizes drawn | 16 and 20 px, each on its own grid |

**How the light translates.** Glyphs use flat colours without gradients, highlight edges, shadows or opacity steps. Depth is shown only by overlap: where one part sits in front of another, the back part is cut back by a 1 unit gap around the front part, as the colour icons' front surfaces hide what is behind them.

**How the palette translates.** The source fills with `currentColor`, and the control tints it with `text_primary`, `text_secondary`, `accent` or a [status colour](https://github.com/rizonesoft/impossible-os/blob/main/docs/design/controls.md#status-colours). The third style, Accent, colours only the part that names the action. A glyph without such a part has no Accent style. A status glyph is a filled shape (circle, triangle, shield) with a 2 px symbol knocked out, so the symbol shows the background and holds in both themes. Nothing is recoloured per item.

**Small-size rules at 16 and 20 px.** Judge the ink on the target grid.

- Horizontal and vertical edges and circle extremes fall on whole pixels. Centre 1 px strokes on pixel centres (x.5). Run 45-degree strokes through pixel centres. Diagonals and curves stay smooth and anti-aliased. Draw curves as true arcs or Béziers, never chains of short segments.
- A glyph shown at 20 px has its own drawing on a 20 unit grid (`<name>.20.svg` beside `<name>.svg`), because a 16 unit drawing scaled to 20 puts its edges on quarter pixels. Sizes above 20 scale the 20 drawing. Centre the ink, except for a glyph built on one centre stroke or apex. Place it 1 px above-left of true centre because an even grid has no centre pixel.
- Separate parts keep at least 1 pixel of space between them, and an enclosed counter (the hole in a padlock, a magnifier lens) is at least 2 pixels across, or the part closes into a blob.
- Where detail will not fit, drop it rather than thin it: the 16 px drawing keeps the silhouette and the one detail that names the glyph.
- Directional glyphs (arrows, back, forward, indent) are drawn for left-to-right reading and mirrored by the SDK; clocks, media controls and checks are not mirrored.
- Judge each glyph on its actual pixels at 16 and 20 px, beyond the magnified vector, in `text_primary` on `#202020` and `#F3F3F3` before it lands.

## What about cursors?

The pack defaults to our Windows 11 style theme (`windows-11`). The other choices are our Mac style theme (`mac`) and GNOME Adwaita (`linux`, [credits](../CREDITS.md)). The two original themes use [Windows 11 drawings](../cursors/windows-11/src/) and [Mac drawings](../cursors/mac/src/) approved on 2026-11-25. Each supplies 59 Xcursor names in its own `xcursor/` folder. Linux uses the files directly under `cursors/`. The [cursor guide](cursors.md) covers drawing, export and installation of the separate Windows schemes.

To change the default, set `cursor_theme` in [defaults.json](../defaults.json) to a name from [the theme registry](../cursors/themes.json). Run `python3 tools/pack.py build`, `python3 tools/pack.py check` and `python3 tools/check.py` in order. Commit the setting and generated `pack/manifest.json` together. Impossible OS adopts the change by moving its pack pin to the new release. To reverse it there, move the pin back to the previous release. To restore the Brand default, restore the previous setting and repeat the build and checks.

## What happens when an icon is missing?

A missing icon is never shipped as the generic fallback and never parked as a stub. The consumer that needs it, an unattended run included, drafts it locally with this repository's pinned engine and files a request; this repository then designs, polishes and promotes it, and the consumer's next pin move replaces the draft. The full flow is in [the brand split design](specs/2026-11-25-brand-split-design.md#what-happens-when-something-needs-an-icon-that-does-not-exist).

A draft is drawn from the existing parts and metaphors (the This PC monitor, the folder, the document, the drive), following the palette, the small-size rules and the system SVG profile. Most new icons are an existing part plus an overlay (a drive with a badge, a document with a glyph).

A consumer's local draft composes only parts that already exist in its pinned pack, or the tile-plus-glyph floor below; new parts are drawn only in this repository.

**When no part fits.** When the icon needs an object nothing in the library draws, such as a printer or a camera, the section here that designs it adds that object as a **new part** first, drawn to the same rules (palette names, one key light from straight above, the small-size rules), and the icon then composes it. The part is listed in the drafts table too, so polishing it improves every icon that uses it, and the next icon that needs a printer reuses it instead of drawing its own. If an object cannot be drawn credibly even as a simple part, the floor is the **tile plus glyph** draft: the standard rounded tile in the icon's category colour with a simple line glyph built from primitives. It is plain but on-palette, legible and clearly named, which the generic fallback is not.

Polish does not wait for a person (decided 2026-11-14): the section here that designs the icon scores it against the rules on this page, revises it and scores it again, and promotes it when every rule passes. A person can still polish by hand, which makes the icon **hand-authored** and never rewritten by the engine, or reject an icon, which sends it back through the pass. Promotion removes the icon's row from the drafts table.

From the root of a Brand checkout with its original Git history, run `python3 tools/icon_engine.py part new printer --needed-by T1` to create `parts/printer.py`, register it in `parts/registry.json` and add a dated part row below. Omit the reference to record `null`. Use a single line without a pipe or backslash. Retry the same command if interrupted. The command refuses conflicting edits and keeps its recovery record in `build/part-new.json` until the three writes agree.

The starter tile has a top light and a line glyph. Pass `width` from 12 to 24 units and `stroke` from 1.6 to 4. Replace the drawing in the registered module, then run `python3 tools/icon_engine.py build` and `python3 tools/check.py`. The engine regenerates the families that use the changed part. When the part is polished, its author removes only the row with that name and `part` in the File column. Keep the registration and any icon row with the same name.

## How is an icon polished?

Work in Brand on a draft. Use its public key throughout. A published draft has `status` set to `draft`, a category and three drawings. An unpublished draft has the matching SVG and definition record from the review sheet guide. Add one icon row below the drafts header, for example `| first_tile | first_tile.svg | T1 | 2026-12-14 |`. Use the exact public key, the main SVG filename without directories, the real request reference and UTC date. For application key `app_browser` the published filename is `browser.svg`. Keep any same-name part row separate. Leave operator-selected art unchanged and record its failed points on its existing catalogue row.

For each round, run these commands from Brand. Substitute the draft key for `first_tile`.

```sh
python3 tools/icon_engine.py score first_tile
python3 tools/icon_engine.py sheet first_tile
sha256sum build/icons/first_tile.score.json build/icons/first_tile.sheet.png
```

Read the score and inspect the sheet at 100 percent. A completed failing score exits 1 and names its failed points. A measurable failure such as insufficient distance or a low-contrast single-source draft counts even when every visual point passes. If a drawing is unavailable, the command reports an operational error or the sheet fails, correct the input or dependency and regenerate both files before judging. Earlier files can still be present. The recorder recomputes both and refuses stale evidence without using a round.

Write `build/icons/first_tile.judgement.json` as one JSON object with exactly these fields.

- `round` is the next integer from 1 through 5 within this attempt.
- `score_sha256` and `sheet_sha256` are the respective lowercase hashes printed above.
- `revision` is a one-line description of the initial design on round one, then of the change since the last failed round.
- `judged` maps each of `optical_size`, `light`, `stroke`, `corners`, `legibility`, `recognition` and `cohesion` to its own result. For example, `"light":{"status":"fail","reason":"The right edge is brighter than the top at 48 px"}`. Use only `pass` or `fail` with a specific, nonempty one-line reason. Include every numbered rejection point from the current score. For example, `"rejection_1":{"status":"pass","reason":"The top edge now reads at 16 px on both grounds"}`. Apply the rubric yourself.

Run `python3 tools/icon_engine.py polish first_tile`. A recorded round exits 0. Read the outcome before continuing.

- `pass` ends the attempt. Keep the evidence for promotion.
- `revise` lists failures. Revise the subject definition or its own drawings. Before changing a part, search its name in `icons/defs/`, `icons/drafts/` and `icons/fingerprints.json`. If a finished family shares the part, change the draft parameters or give the draft its own part instead. For a single composition regenerate the SVG with `parts.compose` from the same definition. For instance, changing the tile parameter to `files` in the JSON goes with `PYTHONPATH=tools python3 -c 'from pathlib import Path; from parts import Part, compose; Path("icons/drafts/first_tile.svg").write_text(compose("first_tile", Part("tile", category="files")))'`. Run `python3 tools/icon_engine.py build` and check that finished drawings and exports are unchanged. Re-run the three commands above, judge again and submit the next round. Editing only a note or a peer cannot count.
- `capped` leaves the icon a draft after five failures. The File cell lists the points in `[5: ...]`. A following `+` row continues a full entry. Compact codes A through M mean grid, palette, profile, native, contrast, distance, optical size, light, stroke, corners, legibility, recognition and cohesion in order. No sixth round is accepted.

Commit `icons/polish/first_tile.json` with the draft and guide. It holds the complete round history. The ignored `build/icons/first_tile.polish.json` is a copy. If interrupted, inspect the tracked history and repeat the same submission. A retry restores a missing or older copy from the accepted history if its filename still matches the guide, even when a moved drawing prevents the next round. A divergent copy is preserved for inspection. Restore the drawing and regenerate the evidence before submitting a new revision. An already recorded round cannot be counted again. Repeating after the fifth failure repairs a missing annotation and reports the cap with exit 1. Resolve any conflicting edit before retrying. A later rejection after promotion starts a separate attempt while retaining earlier rounds. An existing icon can also enter its first recorded attempt after rejection. The score includes the rejection history. Read the reasons and regenerate the evidence before round one of each new attempt.

### How do I promote an icon?

Run `python3 tools/icon_engine.py promote folder_closed` with the draft's public key. The command checks the latest accepted round against a fresh score and sheet. Every mechanical point and every visual judgement must pass. An unjudged score alone leaves the visual points pending.

For an unpublished draft, prepare the native family before the final judgement. Add its catalogue entry first. Keep the category from the draft record and copy the requester identifiers from the request into `requested_by` in `icons/status.json`. Set the status to `draft`. Move the original draft pair out of `icons/drafts/` together. Supply the main, 16 and 24 px drawings in `icons/src/` or `icons/apps/`. For a generated system main, put its definition with `status` set to `generated` in `icons/defs/` and let the build create the main. Keep that definition while polishing. An original hand drawing has no definition. For an application such as `app_nibble`, set the draft row's File to `nibble.svg`. Its catalogue entry uses the Repository cell `Nibble` in App icons.

Run `python3 tools/icon_engine.py build` and `python3 tools/pack.py build` before scoring the family. Regenerate the score and sheet, inspect the actual sizes and submit a fresh judgement through polish. A changed score or sheet after a pass starts another attempt at round one and retains the prior pass. A failed round still requires a revised drawing and counts towards the five-round limit.

Promotion removes the draft row. Read the score, round count and attempt directly below the icon in The set or App icons. Run `python3 tools/gallery.py` and stage `site/` with the promotion. Check the ownership in `icons/status.json` and `pack/manifest.json` with `python3 tools/check.py`. Commit those files with this guide, the artwork, renders, fingerprints and accepted history.

If promotion reports stale evidence, regenerate and judge it again. If interrupted, keep `build/promotion.json` and repeat the same promotion. It restores the prior state before rechecking. If another edit conflicts, preserve it separately and reconcile the affected file before retrying.

### How do I return a finished icon to draft?

From the Brand checkout run `python3 tools/icon_engine.py reject folder_closed "The top edge disappears at 16 px"`. Use the public key, including the `app_` prefix, and one printable, nonblank line. This applies to any finished native family. The command leaves all three drawings, the generator definition and the requester list intact.

If the reason starts with a hyphen, put `--` before it. Quoting alone still lets the parser interpret options. Run `python3 tools/icon_engine.py reject folder_closed -- "-blurry"` to record `-blurry` exactly. To record the literal text `--help`, run `python3 tools/icon_engine.py reject folder_closed -- "--help"`. For command help, use `python3 tools/icon_engine.py reject --help`.

Read the new draft status in `icons/status.json` and `pack/manifest.json`. The catalogue score disappears until the next promotion. The drafts table shows the UTC date and the latest rejection number in Needed by. Short reasons appear there too. For a long or formatted reason follow the link or look up the icon and ordinal in `icons/rejections.json`. R1 is the first entry. Repeated wording on later rejections still gets a separate entry.

The command writes a fresh `build/icons/folder_closed.score.json`. Rerun score and sheet after any change and inspect each pending point. Start polish at round one with a fresh judgement for every point, including `rejection_1`, `rejection_2` and so on. The five-round limit applies to the new attempt. On a full failure row, R numbers refer to the same entries. For a list too long to fit, read `failed` in the latest round in `icons/polish/folder_closed.json`.

Run `python3 tools/gallery.py` and `python3 tools/check.py` and commit `site/`, the ledger, guide, status and manifest together. If interrupted, retain `build/promotion.json` and repeat the same command with the identical key and reason. Preserve independent saves before resolving a conflict. Promote again only after all points pass.

Older drafts can retain their original Needed by reference. The score still requires every rejection in the ledger. Finish an interrupted operation before running score, polish or a build.

[rejections]: ../icons/rejections.json

### Drafts awaiting polish

| Icon | File | Needed by | Drafted |
| --- | --- | --- | --- |

## App icons

Brand owns 40 approved app families in `design/apps.json`. The OS font viewer and the Fonts page in Settings are the intended uses of `app_fonts`. Keep all three drawings. The Fonts folder has its own key, `folder_fonts`. A consumer whose pinned pack is older than that family keeps `app_fonts` for the folder until it moves its pin. The four font file extensions in The set share `file_font`. The OS owns the extension mappings. Impossible Fonts is the system font pack and has its own repository identity. The public name is the pack key and the file is the main drawing in Brand. Heliograph owns Handoff in its own repository. Its path below is relative to that repository, where separate 16, 20, 24 and 32 px drawings accompany the main icon. Keep that identity with Heliograph.

Review each Brand family with `python3 tools/icon_engine.py score app_browser` and `python3 tools/icon_engine.py sheet app_browser`, substituting its name. Inspect the sheet at actual size on both #F3F3F3 and #202020. Record each visual judgement and reason under the polish rubric above. For approved work, record any failed point on the catalogue row and preserve the selection.

For a hand-authored selection, use the three source paths in `design/apps.json`. Record the review in `icons/approved/<key>.json`, following `icons/approved/app_notepad.json`. Use the public key for `name`, the three path-to-SHA-256 entries from the current score inputs for `sources`, and the SHA-256 of the decoded sheet's RGB bytes for `sheet_pixels`. Copy the light and dark nearest keys from the sheet output into `closest`. The seven `judged` entries use the same statuses and one-line reasons as polish. Keep draft polish history separate. The gallery returns a changed sheet or source to Pending and recomputes mechanical scores on each build.

Run `python3 tools/gallery.py` and then `python3 tools/approved.py <full pre-build commit> notepad wordpad`, substituting the family stems under review. The checkpoint uses Playwright with Chromium to open the score disclosures offline. It compares the working tree and committed sources with the baseline, checks approval, compares the manifest, fingerprints and PNGs with HEAD, rerenders all nine exports and reads back the gallery verdicts. End the final catalogue cell with the exact failed points in brackets, for example `[failed: grid,light]`. Keep each row within 120 characters. If needed, split the point list across adjacent continuation rows such as `| + | app_soundrecorder | | | [failed: optical_size,recognition] |`. Omit the marker when all points pass. Resolve validation errors and unavailable measurements before completing a family. Run `python3 tools/check.py` for the complete pack.

- **Subject and recognition.** Cover the label. At 16 and 24 px the free-standing full-colour object must read as its listed subject and remain distinct from the closest neighbour on both grounds. Fail legibility if a defining gap closes or a mark disappears. Compare apparent size and stroke weight with the adjacent family and check cohesion across sizes.
- **Silhouette.** Transparent space must follow the object. Reject any backing tile, including translucent plates. The live-area allowance for faint shadows does not exempt a backing tile. Ask whether removing the panel would leave the same object. Icon Editor needs its selection handles and canvas, Minesweeper its raised game square and Sudoku its grid. The shared check rejects full-canvas paint and plain square plates including the rounded 4 to 44 draft tile. It checks four opposing straight sides against painted bounds and checks each candidate panel with all of its foreground, in paint order, until a backing tile is found. For clipped main drawings it fits the visible corner arcs using local edge opacity. A circle has no straight sides and a folded page has unlike corners. It also checks composite near-square silhouettes with at least 90 percent coverage, including small plates behind a mark. Folded pages, solid inset colour samples without a subject and objects with opaque, contrasting side rims and top-lit faces can pass. Inspect framed or irregular plates by eye too.
- **Light and corners.** Check that the brightest modelling faces straight up, with any shadow below. Fail side lighting. Trace rounded edges at 48 px and inspect both native sizes for spikes or unintended square corners. Keep intentional sharp details like a paper fold.
- **Paint.** Match the system palette in hue and tone. Prefer named paints such as `palette:logo.blue.mid` and `palette:paper.white`. App sources also allow profile-valid literal hex colours. Check paint resolution with `python3 tools/icon_engine.py validate app_browser` and compare the result with its neighbours.
- **Original shapes.** Verify the source paths against the author’s construction and design record. Reject third-party glyphs, traced outlines, uncertain provenance and lettering used in place of an object. An original specimen A on the Character Map card or Fonts page and the digits on a Sudoku board are part of the subject. Draw those shapes directly. The checker rejects SVG `text`, `tspan` and `textPath` elements. Paths alone cannot establish origin.

- **Sources:** three drawings per program, all on the 48 grid: `icons/apps/<program>.svg` (the main drawing, used from 32 px up), `<program>.24.svg` (drawn for 24 px, used at 20 and 24) and `<program>.16.svg` (drawn for 16 px, used at 16). A drawing aligned to one size is not aligned at another, so no small drawing is used at 32 px, where the taskbar and Start show icons at 133 percent scaling. Gradient ids start with the drawing's own name: `<program>-`, `<program>-24-`, `<program>-16-`.
- **Small drawings are redrawn for their size, never shrunk,** as Windows 11 does. At 16 px a pixel is 3 units and at 24 px it is 2, and every horizontal and vertical edge sits on a whole pixel: outlines are one pixel wide and lie inside the shape's edge, never straddling it; strokes are one pixel or more and centred on a pixel; shadows and highlight lines are left out, because they turn to blur. Diagonals and curves stay smooth and anti-aliased, as in Windows 11; never step them into visible pixels. A letter keeps its smooth legs while its apex, crossbar and feet sit on whole pixels. The small drawings keep the main drawing's silhouette and colours so all three read as one icon, recognisable and clean at its size.
- **The small-drawing language:** a 16 or 24 px drawing uses plain paths, rectangles, circles, ellipses and lines, gradients, groups and `translate` only: no `<use>`, `<symbol>`, clipping, nested `<svg>`, rotation or scaling (the main drawing may use the whole profile). An open stroke that ends in a curve uses a round cap. This keeps every edge readable, so the check below is exact.
- **The check:** `python3 tools/check_icons.py` refuses a missing drawing, a wrong grid, anything outside the system SVG profile, an id without its prefix, and blur: it reads each small drawing's geometry (path segments, rectangles, lines, both sides of every stroke and the ends of open butt or square lines, after transforms) and refuses any horizontal or vertical edge that does not land on a whole pixel, naming the edge and where it lands. It also refuses a diagonal drawn as pixel stairs (five or more alternating edges that keep one direction, in steps of up to two pixels). Shorter stairs, and stairs built from separate shapes, are the reviewer's to catch on the sheet. In a main drawing it also measures the art (curves and arcs sampled, transforms and stroke widths applied, faint shadows and glows and clipped shapes aside) and refuses art outside the live area 4 to 44; the Start mark has the 2 to 46 given above. Diagonals, curves and gradients are not edges here. Visibility also requires rendered alpha at 16, 24 or 256 px, using rsvg-convert and Pillow. Add `--measure` to compare blur shares for the small drawings and the scaled main drawing. It runs on every commit (`.githooks/pre-commit`, reading the drawings as staged, deletions and renames included) and before every unattended run.

| Program | Repository | Name | File | The icon shows |
| --- | --- | --- | --- | --- |
| Notepad | Notepad | app_notepad | icons/apps/notepad.svg | White pad with blue spiral binding |
| WordPad | WordPad | app_wordpad | icons/apps/wordpad.svg | Page with a heading, picture and text |
| Markdown | Colophon | app_colophon | icons/apps/colophon.svg | Page with a heading hash |
| Hex Editor | Nibble | app_nibble | icons/apps/nibble.svg | Byte grid with three highlighted cells |
| Compare | Compare | app_compare | icons/apps/compare.svg | Pages with red and green edits |
| Character Map | CharacterMap | app_charactermap | icons/apps/charactermap.svg | A specimen card over a grid |
| Photos | Photos | app_photos | icons/apps/photos.svg | Landscape print in a white border |
| Paint | Paint | app_paint | icons/apps/paint.svg | Brush and wooden palette with three paints |
| Icon Editor | IconEditor | app_iconeditor | icons/apps/iconeditor.svg | Blue canvas with selection handles |
| Color Picker | ColorPicker | app_colorpicker | icons/apps/colorpicker.svg | Hue wheel with a picked centre |
| Screenshot | Stillframe | app_stillframe | icons/apps/stillframe.svg | Window inside four capture corners |
| Magnifier | Magnifier | app_magnifier | icons/apps/magnifier.svg | Magnifying glass with a plus |
| Media Player | MediaPlayer | app_mediaplayer | icons/apps/mediaplayer.svg | Blue disc with a white play triangle |
| Music | Music | app_music | icons/apps/music.svg | Record with a blue and violet label |
| Sound Recorder | SoundRecorder | app_soundrecorder | icons/apps/soundrecorder.svg | Microphone with red light |
| Screensavers | Screensavers | app_screensavers | icons/apps/screensavers.svg | Monitor with a crescent moon |
| Chess | Chess | app_chess | icons/apps/chess.svg | Blue rook |
| Minesweeper | Minesweeper | app_minesweeper | icons/apps/minesweeper.svg | Mine on a raised game square |
| Solitaire | Solitaire | app_solitaire | icons/apps/solitaire.svg | Two cards with the ace of spades in front |
| Sudoku | Sudoku | app_sudoku | icons/apps/sudoku.svg | Number grid with marked cells |
| Perihelion | Perihelion | app_perihelion | icons/apps/perihelion.svg | Golden planet, orbit and probe |
| Browser | Browser | app_browser | icons/apps/browser.svg | Blue globe with white meridians |
| Mail | Mail | app_mail | icons/apps/mail.svg | White envelope with a blue flap |
| Chat | Chat | app_chat | icons/apps/chat.svg | Blue and white speech bubbles |
| News Reader | NewsReader | app_newsreader | icons/apps/newsreader.svg | Newspaper with picture and columns |
| Weather | Weather | app_weather | icons/apps/weather.svg | Sun behind a cloud |
| FTP | FTP | app_ftp | icons/apps/ftp.svg | Server stack with up and down arrows |
| SSH | SSH | app_ssh | icons/apps/ssh.svg | Terminal with a padlock |
| Remote Desktop | RemoteDesktop | app_remotedesktop | icons/apps/remotedesktop.svg | Monitor showing another monitor |
| Heliograph | Heliograph | heliograph | brand/icon/icon.svg | Cyan beam between the arms of an H |
| Calculator | Calculator | app_calculator | icons/apps/calculator.svg | Calculator with orange equals key |
| Calendar | Calendar | app_calendar | icons/apps/calendar.svg | Month page with a highlighted day |
| Clock | Clock | app_clock | icons/apps/clock.svg | White clock face in a blue ring |
| Sticky Notes | StickyNotes | app_stickynotes | icons/apps/stickynotes.svg | Yellow note with a curled corner |
| On-Screen Keyboard | OnScreenKeyboard | app_onscreenkeyboard | icons/apps/onscreenkeyboard.svg | On-screen keys |
| Fonts | OS | app_fonts | icons/apps/fonts.svg | Specimen page with a large A and sample lines |
| Disk Map | DiskMap | app_diskmap | icons/apps/diskmap.svg | Drive under a coloured treemap |
| Rename | Rename | app_rename | icons/apps/rename.svg | Blue name tag with a text caret |
| Zip | Zip | app_zip | icons/apps/zip.svg | Folder with zipper teeth, slider and tab |
| Image Writer | Imprint | app_imprint | icons/apps/imprint.svg | USB stick with a green arrow |
| Command | Command | app_command | icons/apps/command.svg | Red toolbox with a command prompt |

## Adding or changing an icon

1. Edit all three drawings for a hand-authored system icon in `icons/src/`. For a generated main, follow the definition workflow below. Reconcile independent OS edits through the phase 4 handshake. Use `palette:<entry>` for solid paints and gradient stops, or `var(--accent)` for a published OS theme token. A gradient reference must stand alone as `url(#id)`. The OS profile rejects a trailing fallback colour. Prefix gradient and clip IDs with the drawing name, including `-16-` and `-24-` for overrides. Make Brand paint syntax corrections here, verifying that all delivered pixels stay identical. To convert a new drawing from literal colours, run `python3 tools/palette.py migrate drawing.svg --out named.svg`. Omitting `--out` migrates in place. Edit the paper generator or the shared glass for the full Recycle Bin.
2. Resolve the drawing before opening it in a browser or passing it to librsvg. For example, run `python3 tools/palette.py resolve icons/src/terminal.16.svg --theme light --out "$scratch/terminal.svg"` with `scratch` set to a temporary folder. Choose `light`, `dark` or `contrast`. OS tokens resolve to literal colours from the pinned theme or its declared fallback if that theme is absent. Use paint attributes in migrated artwork. Embedded CSS cannot be resolved by the palette tool. Omit `--out` for stdout. The logo and shortcut SVGs use the same command. After editing the logo or its palette, run `python3 tools/os_identity_quality.py --refresh-wordmarks` to update the light logo embedded in both standalone wordmark pages.
3. Check with `python3 tools/palette.py lint`, `python3 tools/check_icons.py` and `python3 -m pytest tests/test_migrate.py -q`. Inspect 16 and 24 px against light and dark backgrounds. Run `python3 tools/icon_engine.py build` to validate ownership, build changed mains, render the nine shipped sizes and regenerate `icons/color/SOURCES.sha256` with them. It fingerprints the stored XML. The system inspection CSVs identify the resolved light input and measured pixels. For an isolated preview, run `python3 tools/render.py --theme contrast --out build/contrast`.
4. Run `python3 tools/pack.py build` after updating fingerprints. Run `python3 tools/check.py` to verify the local contract, the drawings and the assembled pack. Commit the SVG, regenerated PNGs, fingerprints and manifest together.
5. A new name reaches the OS shell only when the OS wires it (its interface half says how); a program reaches it by moving its `brand.json` pin.

### Bringing in an approved batch

When the operator hands over approved drawings as an archive, run `python3 tools/import_drawings.py batch.zip --sha256 <digest>` to verify it and add `--copy` to replace the drawings. Its `items.json` names each drawing and its destination. The tool writes only bytes from the archive with that digest, only over the tracked drawing each id names, and refuses the whole batch when one of those drawings has another uncommitted edit. Rerun the same command after an interruption. Then follow the steps above: an approved picture shows the wanted look, and this page still decides whether a drawing passes.

### Building a generated system icon

Keep the icon's row in The set and its entry in `icons/status.json`. The entry owns the lifecycle status, the list of requesters and a required `category` for review sheets. Use `app` for every `app_` key, `drive` for drives including drive utilities, `folder` for folder silhouettes including File Explorer, `file` for file types and `system` for other system objects. For a new generated main, set its status to `generated`, draw both native variants and add `icons/defs/<name>.json`. For example, a monitor with network detail and a check badge can use this definition.

```json
{
  "status": "generated",
  "parts": [{"name": "monitor", "params": {"network": true}}],
  "overlays": [{"name": "badge", "params": {"corner": "bottom_left"}}]
}
```

The definition declares its generator mode with the fixed value `generated`. Use a nonempty list of parts and an optional list of overlays. The engine draws each list in order, with all overlays last. Each occurrence takes a registered name from `tools/parts.py` and optional parameters from that part's `PARAMS` in `parts/`. Duplicate keys, unknown fields and invalid values fail the build. Keep original art safe when converting an existing main. Archive the approved drawing in Git first and move it out of the destination before the first build.

Run `python3 tools/icon_engine.py build`. Keep `<name>.16.svg` and `<name>.24.svg` hand-drawn. Each wins at its own size. The main supplies all seven larger sizes. App drawings stay in `icons/apps/` with the `app_` prefix on their status keys only. The full Recycle Bin definition uses the bin part with `paper: true`. To change its paper, edit `tools/generators/recycle_bin_full.py`, run `uv run --no-project --with scipy==1.18.1 tools/generators/recycle_bin_full.py` to refresh `parts/paper.json`, then run the engine build. The shared glass lives in `parts/bin.py`. Ordinary builds use the checked-in paper without SciPy.

The default `scope` is `occurrence`, which gives repeated parts their own IDs. The 19 migrated definitions use `"scope": "icon"` to preserve published SVG IDs, comments and inspected bytes. This scope requires unique IDs across all parts. The palette tool checks ownership even for mains without a generated notice. The eight original folder variants share a folder body and the six decorated ones use folder glyphs. Page marks, drives and monitors are separate parts so a folder glyph edit leaves them alone.

Commit `icons/fingerprints.json` with the generated mains and the normal render and pack changes. The file records the definition, generator version, composition code, used parts, referenced palette entries and tokens, and output digest. A changed input can require a new composition even when its pixels stay the same. The renderer reuses unchanged families. Run the build again after an interruption. Pending digests identify the exact old and new drawings during replacement. A different drawing stops publication. Save the edit separately and apply it in the definition before rebuilding from the last approved generated main.

To take over a generated main, set its status in `icons/status.json` to `hand-authored`, preserve `requested_by`, remove its definition and run the build. The main and both native drawings stay in place and the build retires the fingerprint. Remove any generated notice when taking over its editing. Run `python3 tools/check.py` after rebuilding the pack. It checks generation independently of render hashes. The commit hook checks staged files, so stage the generator and its drawings together.
