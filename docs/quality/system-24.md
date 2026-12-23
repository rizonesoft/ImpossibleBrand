# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests. The downloads arrow head was redrawn smooth on 2026-12-22.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer, network, network_computer, resource_monitor, settings_personalization, system_information.

23 December 2026 inspection (D06 T03 §3). One drawing of the drive for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_fixed, drive_network, drive_optical, drive_system.

23 December 2026 inspection (D06 T03 §6). One drawing of the USB stick for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_removable.

23 December 2026 inspection (D06 T03 §5). One drawing of the window for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: control_panel, exe_default, terminal.

23 December 2026 inspection (D06 T03 §7). One drawing of the recycle bin for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

23 December 2026 inspection (D06 T03 §8). One drawing of the gear for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, services, windows_tools.

23 December 2026 inspection (D06 T03 §9). One drawing of the picture for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_image.

23 December 2026 inspection (D06 T03 §11). One drawing of the shield for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: security, settings_privacy_security.

23 December 2026 inspection (D06 T03 §4). One drawing of the page for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: dll_default, event_viewer, file_archive, file_audio, file_calendar, file_code, file_default, file_disk_image, file_document, file_email, file_font, file_image, file_package, file_pdf, file_video, text_file.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, dll_default, drive_removable, drive_system, file_archive, file_default, file_email, file_image, services, terminal, text_file, windows_tools.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, dll_default, drive_removable, drive_system, file_archive, file_default, file_image, services, terminal, text_file, windows_tools.

23 December 2026 inspection (D06 T03 §7, repair after the completion review). The green badge of File Recovery is back in its own place at 16 px, and its white ring now separates it from the bin only. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

Measurement SHA-256 `981e94f42f3b5fb797939e56eb85658d8578259e1906d1f8c0782e07900bd092`

Replay with `python3 tools/icon_quality.py system-24 --check --sheets "$scratch"`. View the four pages at native size. Each group shows 16, 20, 24 and 48 from left to right. I compared each name against the two outer references for identity, weight, spacing, edge definition, alignment, contrast, counter gaps and clipping on #F3F3F3 and #202020. The CSV binds both reference RGBA hashes and both measured views. Every exported PNG matched the fresh pixels. The two bin states differ at both sizes. Measured bounds, weight and per-ground greyscale differences use the definitions in [the 16 px record](system-16.md).

At 20 px weight ranged from 0.11377 to 0.78220. The lowest mean differences were 13.61 on light for file_default and 31.50 on dark for resource_monitor. At 24 px weight ranged from 0.11430 to 0.76324. The lowest means were 15.68 for file_default on light and 36.47 for terminal on dark. Clearance ranged from 0 to 3 at both sizes. The checker rerendered all 68 edge contacts at 20 and six at 24 using twice the canvas and viewBox `-24 -24 96 96`. No ink outside the original box. The keyboard repeats the 16 px contrast deviation from the main drawing. At 24 px, (3,8) is grey 108 on a 219 deck, giving 111 levels of separation where white would give 36. At 20 px resampling softens the rows, with 152 at (4,8) beside 197 at (5,8).

## Before and after

Use `git show REV:icons/src/NAME.24.svg | rsvg-convert -w SIZE -h SIZE` with the two revisions above, redirecting to separate scratch PNGs. Compare at native size on both grounds. The table gives the first twelve hex characters of each decoded RGBA SHA-256 before and after. Use `python3 -m pytest -q tests/test_icon_quality.py -k 'cover_one_pixel or caption_counters or disc_hub'` for the regressions. The stroke and both caption tests failed with the input drawings and passed with the corrections. Removing each hub subpath in a scratch copy also failed the four native hub checks. Optical centre alpha rose from 0 to 255. The disk image centre lost the light paper, dropping its minimum RGB component below 205 at both sizes.

| Drawing | 20 before | 20 after | 24 before | 24 after |
| --- | --- | --- | --- | --- |
| drive_optical | 4f946fa7bfef | 0e071693bbe6 | a4f6073d2d01 | 1822e32f7a88 |
| file_disk_image | 5493efe468f3 | d7a9aa43c2bf | e8d1b32c13e1 | 78cc24af60cf |
| live_captions | 372957803463 | 61c9b03445bd | d79f7acec0b4 | 5702d2321168 |

Both disc rims were only half a pixel at 24, fainter still at 20. The disc almost disappeared into the page, especially on light. Both sources now use two grid units for the rim and a four-unit hub radius. The hole shows the ground on the drive and the page on the disk image. The old caption arcs looked like two dots at 20 and nearly closed at 24. Filled Cs have a clear opening and separate bars at both sizes. The source drawings own these shapes. No shared generator exists here. The same stroke regression now checks both dedicated source grids.

The initial sheet run took 4.281 s. The corrected run including references and expanded bounds took 3.536 s. Archive `915bae4` checked in 3.418 s and measured again in 3.854 s with identical bytes. The section review records both hashes. Against fdd3139 only these three SVGs and matching PNGs changed in the asset trees, with exactly their six recomputed entries in `icons/color/SOURCES.sha256`. No 16 px, main, design, cursor, wallpaper or manifest change. All three corrections belong to Brand alone and are available in Git. Schema 1 contains cursors and wallpapers. Brand D03 T01 §2 owns three-way reconciliation. OS D08 T01 §12 owns resource mappings and §13 owns pack pull and consumer read-back. No repair requires operator action.

## OS bitmap comparison

I inspected all 26 shared names listed in [the 16 px ownership record](system-16.md#ownership) on both grounds at OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625`. Extract `resources/icons/color/16` and `resources/icons/color/24` from that revision with git archive. The OS converter takes `resources/icons/src/NAME.svg`.

OS Makefile line 1195 packs the colour directory through `tools/irespack.c`. Its accepted names at line 76 match the kernel table at `src/kernel/icon_store.c:109`. Only computer, control_panel, dll_default, exe_default, file_default, folder_closed, folder_open, recycle_bin_empty, recycle_bin_full and text_file enter this path. For these ten the ascending sizes in `tools/irespack.c:96` and strict improvement in `src/kernel/icon_store.c:465` select 16 on a 20 px tie and 24 for 24. I compared those native selections alongside Brand 20 and 24 respectively, before any compositor scaling.

The packer skips drive_removable, drive_system, file_archive, file_explorer, file_image, folder_desktop, folder_documents, folder_downloads, folder_music, folder_pictures, folder_videos, network, settings, start, terminal and user_folder at line 158. These 16 lack delivery through icons.ires. I compared their stored 16 and 24 px PNGs only. OS D08 T01 §12 and §13 own mapping and delivery verification respectively. All 52 OS files differ from their same-size Brand counterparts.

On both grounds the 26 bitmap pairs kept their intended identities. The OS control panel uses rings in place of dots, the settings gear is lighter, the terminal has a heavier chevron, and the filled bin has finer scraps. The OS folders have smaller badges and its paper and monitor edges soften at 16. The empty and full bins stay distinct on dark and show less separation on light. The three repaired drawings have no counterpart in this set.

I also compared the two 24 px Start bitmaps on light and dark balanced taskbar previews. Following OS `docs/design/shell.md` lines 20 and 33, apply three successive Pillow BoxBlur(30) passes and 1.25 colour enhancement to each corresponding Silk wallpaper, crop (1155,1392,1405,1440), blend with #EEEEEE at 161/255 for light or #1C1C1C at 169/255 for dark, and paste the OS and Brand icons with alpha at (60,12) and (170,12). These previews approximate the frost without grain or edge effects. Both have alpha bounds [1,23) in each axis, preserving two grid units of padding. On light the cyan fold stands clear of the pale blue tint. On dark the deepest lower ribbon stays distinct and the central opening shows the backdrop.

## Brand observations

I reopened all four native sheets from the artwork at `5b0dd87` and compared every 20 and 24 px drawing to the two outer references on each background. I recorded edge and contrast differences per ground, assessed spacing, alignment, identity and optical weight against the references, and checked the live bounds against the expanded renders. The earlier free-text results alone did not determine those judgments.

The last two fields on each line report light and dark judgments respectively. In order they cover edges (clear or soft but readable after resampling), spacing (key details separate), contrast (visible or subtle but visible), identity (matches the named subject), optical weight (light, normal or bold within this family), alignment (centred or deliberately offset) and clipping (inside or confirmed edge contact without spill). Any failed aspect requires a pending verdict with a handoff. The check refuses unknown values, a false pass, and changes to the evidence. The independent reviewer must inspect all rows, compare them to the native sheets, and reject unfinished or contradictory descriptions even if someone synchronized all the records.

The independent [field notes](system-24-inspections.csv) are the record of the native inspection. They come from the original sheet observations, one decision per measured ground. Describe what the pixels show in your own words, such as “Red shutter remains distinct” or “Lens has no clipped edges”. Keep instructions, questions and scheduling outside the observation. Only a new native inspection and review can change those decisions. Never generate field notes from this report. Record a pending repair with the owner and disposition on both rows of that view. Each HTML comment below the list is a consistency check on the corresponding report cell. Refreshing it with `observation_digest` does not update the inspection record. The checker compares every result, description, assignment and measurement with that separate record. Human review determines whether a new description matches the pixels.

- camera | 20 px | light pass | Dark body frames blue glass | dark pass | Lens rim picks out the centre | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- camera | 24 px | light pass | Shutter block clears lens | dark pass | Tiny red dot offsets blue glass | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- cloud_files | 20 px | light pass | Low blue bank has two shoulders | dark pass | Light upper lobe stands out | light clear separate visible matches normal centred edge-contained | dark clear separate visible matches normal centred edge-contained
- cloud_files | 24 px | light pass | Raised centre keeps its curve | dark pass | Deep blue base holds a clean line | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- computer | 20 px | light pass | Pale foot visible below blue | dark pass | Screen edge separates from black | light soft-readable separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- computer | 24 px | light pass | Stand stays centred | dark pass | Highlight runs across display | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- computer_management | 20 px | light pass | Cog clears the blue centre | dark pass | Steel teeth break monitor edge | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- computer_management | 24 px | light pass | Gear hole remains open | dark pass | Flared teeth stay apart at the corner | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- control_panel | 20 px | light pass | Staggered blue handles read | dark pass | Pale plate separates rows | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- control_panel | 24 px | light pass | Three stops sit on distinct rails | dark pass | Blue stops pop against panel | light clear separate subtle-visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_camera | 20 px | light pass | Dark head surrounds blue | dark pass | Blue iris picks out lens | light clear separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- device_camera | 24 px | light pass | Lens centred above pedestal | dark pass | Bright foot marks the base | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_generic | 20 px | light pass | Silver tip above blue body | dark pass | Light slot crosses body | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- device_generic | 24 px | light pass | Two plug holes distinct | dark pass | Bright plug reads above blue | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_keyboard | 20 px | light pass | Dark matrix softer but visible | dark pass | Bar remains darker than deck | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- device_keyboard | 24 px | light pass | Dark dots retain light gaps | dark pass | Space key stays continuous | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_manager | 20 px | light pass | Square chip clears most of screen | dark pass | Bright core survives dark surround | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate subtle-visible matches normal offset edge-contained
- device_manager | 24 px | light pass | Pins spaced around chip | dark pass | Cyan centre framed by pins | light clear separate visible matches normal offset inside | dark clear separate subtle-visible matches normal offset inside
- device_mouse | 20 px | light pass | Cable curves above pale shell | dark pass | Wheel marks the upper centre | light soft-readable separate subtle-visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- device_mouse | 24 px | light pass | Dark lead keeps its bend | dark pass | Silver sides flank blue wheel | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- device_printer | 20 px | light pass | Blue line separates lower page | dark pass | Paper stands proud of case | light soft-readable separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- device_printer | 24 px | light pass | Two rules on output remain split | dark pass | Green lamp clear of sheet | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_scanner | 20 px | light pass | Lid edge above blue slit | dark pass | Bright horizontal stack reads | light soft-readable separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- device_scanner | 24 px | light pass | Pale lid outlined at top | dark pass | Cyan strip clear of bottom edge | light clear separate subtle-visible matches normal centred inside | dark clear separate visible matches normal centred inside
- device_speakers | 20 px | light pass | Two cones in slim case | dark pass | Small upper highlight visible | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- device_speakers | 24 px | light pass | Lower cone has nested rings | dark pass | Grey edge traces both sides | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- disk_management | 20 px | light pass | Three colours across the drive | dark pass | Green partition keeps width | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- disk_management | 24 px | light pass | Purple separates green from blue | dark pass | Dark slot below coloured blocks | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- dll_default | 20 px | light pass | Gear cuts into bright paper | dark pass | Light hole centred in gear | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- dll_default | 24 px | light pass | Cog teeth clear of fold | dark pass | White sheet frames grey teeth | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- drive_fixed | 20 px | light pass | Slot follows lower edge | dark pass | Grey case separate from ground | light soft-readable separate subtle-visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- drive_fixed | 24 px | light pass | Green lamp sits apart | dark pass | Grey slot reads on pale face | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- drive_network | 20 px | light pass | Three blue nodes below drive | dark pass | Nodes stay separate | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- drive_network | 24 px | light pass | Stem meets rail centrally | dark pass | Blue dots visible below slot | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- drive_optical | 20 px | light pass | Stronger arc above case | dark pass | Hub shows ground through ring | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- drive_optical | 24 px | light pass | One-pixel rim clear on white | dark pass | Open centre contrasts with silver | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- drive_removable | 20 px | light pass | Silver contacts face right | dark pass | Blue stick remains horizontal | light soft-readable separate visible matches light centred edge-contained | dark soft-readable separate visible matches light centred edge-contained
- drive_removable | 24 px | light pass | Blue body meets the metal plug | dark pass | Two square contacts read on plug | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- drive_system | 20 px | light pass | Blue badge at the left above the slot | dark pass | Green lamp clear at right | light soft-readable separate visible matches normal offset inside | dark soft-readable separate visible matches normal offset inside
- drive_system | 24 px | light pass | Blue badge keeps its open centre | dark pass | Badge sits above the slot | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- event_viewer | 20 px | light pass | Warning triangle clears dots | dark pass | Yellow base anchors list | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- event_viewer | 24 px | light pass | Exclamation stem visible | dark pass | Orange warning clear of blue bullets | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- exe_default | 20 px | light pass | Blue left pane twice as tall as wide | dark pass | White panel divided into rows | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- exe_default | 24 px | light pass | Title stripe clears blue pane | dark pass | Grey lines separate on white | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_archive | 20 px | light pass | Zipper contrasts with pale page | dark pass | Gold outline holds the page | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_archive | 24 px | light pass | Alternating teeth stay aligned | dark pass | Pale page matches the main | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_audio | 20 px | light pass | Single note keeps purple flag | dark pass | Stem distinct against paper | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_audio | 24 px | light pass | Note head separated from fold | dark pass | Purple curve clear on white | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_calendar | 20 px | light pass | Blue header above grid | dark pass | Rows of dates discernible | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_calendar | 24 px | light pass | Calendar sits inside page | dark pass | White margin surrounds blue header | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_code | 20 px | light pass | Slash sits between brackets | dark pass | Blue angles stay open | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_code | 24 px | light pass | Left and right chevrons clear | dark pass | Slash descends between separate arms | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_default | 20 px | light pass | Light edge faint but continuous | dark pass | Blank centre and fold clear | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_default | 24 px | light pass | Grey border defines empty page | dark pass | Upper fold breaks white outline | light clear separate subtle-visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_disk_image | 20 px | light pass | Hub lighter than ring | dark pass | Grey disc stands off page | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_disk_image | 24 px | light pass | Outer edge clears page margin | dark pass | Open hub distinct from silver field | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_document | 20 px | light pass | Blue rules below short heading | dark pass | Lower lines separated | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_document | 24 px | light pass | Wide strokes keep white gaps | dark pass | Last line stops short | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_email | 20 px | light pass | Blue flap points down | dark pass | Pale rectangle inside page | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_email | 24 px | light pass | Envelope corners remain square | dark pass | Dark tip clear of bottom | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_explorer | 20 px | light pass | Blue band below gold | dark pass | Paper line separates tab | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- file_explorer | 24 px | light pass | Blue base spans front | dark pass | Gold silhouette clear above stripe | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- file_font | 20 px | light pass | A keeps small pale aperture | dark pass | Legs diverge clearly | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_font | 24 px | light pass | Counter open over crossbar | dark pass | Blue feet sit above page edge | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_image | 20 px | light pass | Green hills on cyan field | dark pass | White frame surrounds scene | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_image | 24 px | light pass | Sun above two hills | dark pass | Blue sky clear below fold | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_package | 20 px | light pass | Green arrow above tan box | dark pass | Box faces differ in shade | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_package | 24 px | light pass | Arrow centred over seam | dark pass | Tan parcel stands off page | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_pdf | 20 px | light pass | Red sash retains white letter shapes | dark pass | White strokes legible in red | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_pdf | 24 px | light pass | Letter openings survive | dark pass | Band clear of paper fold | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- file_recovery | 20 px | light pass | Green badge with white arrow overlaps bin foot | dark pass | Bin mouth clear of badge | light soft-readable separate subtle-visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- file_recovery | 24 px | light pass | Round badge has white arrow | dark pass | Rim and lower edge distinct | light clear separate subtle-visible matches normal offset inside | dark clear separate visible matches normal offset inside
- file_video | 20 px | light pass | White wedge in blue | dark pass | Blue inset below page fold | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_video | 24 px | light pass | Point faces right with clear space | dark pass | Wedge separates from white frame | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- folder_closed | 20 px | light pass | Tab and paper strip visible | dark pass | Unmarked gold face continuous | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_closed | 24 px | light pass | Flat upper front edge crisp | dark pass | White line separates flap | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_desktop | 20 px | light pass | Blue display above short stand | dark pass | Inset clear of corners | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_desktop | 24 px | light pass | Screen centred below tab | dark pass | Foot visible on gold | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_documents | 20 px | light pass | Wider page shows folded corner | dark pass | Two lines on the blue page | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_documents | 24 px | light pass | Folded corner on wider page | dark pass | Blue page stays clear of gold edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_downloads | 20 px | light pass | Pointed arrow head visible | dark pass | Blue shaft clear on gold | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_downloads | 24 px | light pass | Wide head above tray line | dark pass | Shaft stays centred above tray | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_libraries | 20 px | light pass | Blue and purple spines spaced | dark pass | Orange spine tilts left at the top | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_libraries | 24 px | light pass | Tall books bounded by gold | dark pass | Separate spine tops visible | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_music | 20 px | light pass | Single note has blue foot | dark pass | Flag projects right | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_music | 24 px | light pass | Note head stays above base | dark pass | Blue curve distinct on yellow | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_open | 20 px | light pass | Flap ends before the edge | dark pass | Sloping edge clear on right | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- folder_open | 24 px | light pass | Flap keeps one clear pixel | dark pass | Pale sheet above angled flap | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- folder_pictures | 20 px | light pass | Pale peaks inside blue inset | dark pass | Gold border visible | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_pictures | 24 px | light pass | White mountain points distinct | dark pass | Blue field separates peaks from paper | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_screenshots | 20 px | light pass | Fine corners keep centre open | dark pass | Four breaks around frame | light soft-readable separate subtle-visible matches bold centred edge-contained | dark soft-readable separate subtle-visible matches bold centred edge-contained
- folder_screenshots | 24 px | light pass | Blue corner arms evenly spaced | dark pass | Gold gaps interrupt capture frame | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_videos | 20 px | light pass | Wedge remains white on blue | dark pass | Gold border around badge | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_videos | 24 px | light pass | Play triangle stays inside inset | dark pass | Bright tip points right | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- gallery | 20 px | light pass | Pale back print offset left | dark pass | Green ridge defines front print | light soft-readable separate subtle-visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- gallery | 24 px | light pass | Blue sky above hill | dark pass | Rear frame distinct above front | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- home | 20 px | light pass | Roof overhang visible | dark pass | Blue doorway marks base | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- home | 24 px | light pass | Roof apex aligns with door | dark pass | Pale walls flank doorway | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- installer | 20 px | light pass | Green arrow over box | dark pass | Blue corner badge distinct | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- installer | 24 px | light pass | Badge clears upper face | dark pass | Arrow lands above brown seam | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- live_captions | 20 px | light pass | Both letters open right | dark pass | Two caption lines stay apart | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- live_captions | 24 px | light pass | Twin Cs have clear gutter | dark pass | Dark stems remain distinct on gold | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- narrator | 20 px | light pass | Blue curves beyond page | dark pass | Sound arcs stay separate | light soft-readable separate visible matches light offset edge-contained | dark soft-readable separate subtle-visible matches light offset edge-contained
- narrator | 24 px | light pass | Page rules have equal gaps | dark pass | Two blue arcs clear right margin | light clear separate visible matches light offset inside | dark clear separate visible matches light offset inside
- network | 20 px | light pass | Three nodes below screen | dark pass | Grey bus links blue dots | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- network | 24 px | light pass | Rail centred on monitor | dark pass | Nodes clear of display | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- network_computer | 20 px | light pass | Single node centred under stand | dark pass | Short link under stand | light soft-readable separate visible matches normal offset inside | dark soft-readable separate visible matches normal offset inside
- network_computer | 24 px | light pass | Blue endpoint clear of foot | dark pass | Silver neck above link | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- network_share | 20 px | light pass | Folder stands above rail | dark pass | Blue endpoints stay distinct | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- network_share | 24 px | light pass | Three nodes aligned | dark pass | Folder keeps the main proportions | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- obbrowse | 20 px | light pass | Fork contrasts with gold | dark pass | Branch visible below tab | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- obbrowse | 24 px | light pass | Connected blue nodes stay apart | dark pass | Separate endpoints sit inside front | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- optimize_drives | 20 px | light pass | Blue stripes above drive slot | dark pass | Pale margin frames row | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- optimize_drives | 24 px | light pass | Fine vertical gaps remain | dark pass | Green lamp apart from bars | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- recycle_bin_empty | 20 px | light pass | Clean pale interior | dark pass | Dark oval rim above taper | light clear separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- recycle_bin_empty | 24 px | light pass | Smooth front without scraps | dark pass | Pale side walls separate from ground | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- recycle_bin_full | 20 px | light pass | White scraps interrupt blue | dark pass | Paper shows below rim | light soft-readable separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- recycle_bin_full | 24 px | light pass | Faceted scraps fill middle | dark pass | Bright contents distinguish full state | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- registry_editor | 20 px | light pass | Two loose cubes separate | dark pass | Top faces brightest | light soft-readable separate visible matches normal offset inside | dark soft-readable separate subtle-visible matches normal offset inside
- registry_editor | 24 px | light pass | Both small cubes stand clear | dark pass | Left faces darkest as in main | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- resource_monitor | 20 px | light pass | Coloured traces cross in dark panel | dark pass | Frame faint but continuous | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- resource_monitor | 24 px | light pass | Two traces remain distinct | dark pass | Pale foot visible below graph | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- security | 20 px | light pass | Shield retains pointed base | dark pass | Green circle holds white check | light soft-readable separate visible matches normal offset inside | dark soft-readable separate visible matches normal offset inside
- security | 24 px | light pass | Badge clears left flank | dark pass | White tick separates from green | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- services | 20 px | light pass | Cog at end of list | dark pass | Coloured bullets spaced | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- services | 24 px | light pass | Flared gear teeth clear right edge | dark pass | Dark gear contrasts with rows | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings | 20 px | light pass | Gap rings the blue hub | dark pass | Dark gap rings the hub | light clear separate visible matches normal centred inside | dark soft-readable separate subtle-visible matches normal centred inside
- settings | 24 px | light pass | Teeth follow the main outline | dark pass | Hub stays round | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- settings_accessibility | 20 px | light pass | Open arms read across disc | dark pass | White legs visibly split | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accessibility | 24 px | light pass | Head separates from arms | dark pass | Hands clear of blue edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accounts | 20 px | light pass | Round head above shoulders | dark pass | Gap beneath chin visible | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_accounts | 24 px | light pass | Shoulders curve evenly | dark pass | Blue shape rests on flat base | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_apps | 20 px | light pass | Three rows evenly spaced | dark pass | White panel separates rows | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- settings_apps | 24 px | light pass | Each row has two grey lines | dark pass | No square flush on the frame | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_devices | 20 px | light pass | Pads and mouse apart | dark pass | Pale mouse separates at right | light soft-readable separate visible matches light offset inside | dark soft-readable separate subtle-visible matches light offset inside
- settings_devices | 24 px | light pass | Band joins both pads | dark pass | Blue wheel visible beside headset | light clear separate visible matches light offset inside | dark clear separate visible matches light offset inside
- settings_gaming | 20 px | light pass | Buttons spaced on dark pad | dark pass | Cross visible on left | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- settings_gaming | 24 px | light pass | Grips curve inside margin | dark pass | Colour dots remain distinct | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- settings_network | 20 px | light pass | Two bold arcs above dot | dark pass | Lower arc clear of dot | light soft-readable separate visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- settings_network | 24 px | light pass | Two arcs keep their gap | dark pass | Blue dot sits centrally below | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_personalization | 20 px | light pass | Gold brush clears monitor edge | dark pass | Pink landscape visible | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- settings_personalization | 24 px | light pass | Brush tip meets screen | dark pass | Stand clear beneath blue frame | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings_privacy_security | 20 px | light pass | White tick centred on blue | dark pass | Shield point visible | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_privacy_security | 24 px | light pass | Long arm rises right | dark pass | Check clears rim | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_system | 20 px | light pass | Hill curves inside display | dark pass | Foot visible below bezel | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- settings_system | 24 px | light pass | Blue arch fills lower half | dark pass | Light neck aligned with stand | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_time_language | 20 px | light pass | Purple letter tile below clock | dark pass | Dark hands remain clear | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- settings_time_language | 24 px | light pass | Clock hands point up and down-right | dark pass | White A separates from dial | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings_update | 20 px | light pass | Bold arcs around open centre | dark pass | Arrowheads face opposite ways | light soft-readable separate visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- settings_update | 24 px | light pass | Heads wider than the arcs | dark pass | Two blue arcs remain distinct | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- snapshot_manager | 20 px | light pass | Layer edges above drive | dark pass | Blue diamond separates levels | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- snapshot_manager | 24 px | light pass | Stack centred over case | dark pass | Slot visible beneath layers | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- start | 20 px | light pass | Top cyan ribbon distinct | dark pass | Dark central opening visible | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- start | 24 px | light pass | Four folded bands meet cleanly | dark pass | Blue lower band clears ground | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- store | 20 px | light pass | Bag handle remains open | dark pass | Light handle shows on dark | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- store | 24 px | light pass | Curved handle clears logo | dark pass | Light handle loop visible on dark | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- system_information | 20 px | light pass | Info badge offset right | dark pass | White stem legible | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- system_information | 24 px | light pass | Badge clears stand | dark pass | Light dot above stem | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- task_manager | 20 px | light pass | Green trace crosses pale field | dark pass | Header visible above chart | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- task_manager | 24 px | light pass | Peaks stay below header | dark pass | Green graph has white margins | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- task_scheduler | 20 px | light pass | Clock overlaps upper right | dark pass | Short rules below clock | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- task_scheduler | 24 px | light pass | Hands distinct inside dial | dark pass | Blue bullets clear of badge | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- terminal | 20 px | light pass | Teal prompt stays open | dark pass | Thin frame encloses prompt | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- terminal | 24 px | light pass | Rounded corners at the title band | dark pass | Cyan elements stay separate | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- text_file | 20 px | light pass | Short grey rules retain gaps | dark pass | Fold visible above lines | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- text_file | 24 px | light pass | Alternating rule lengths crisp | dark pass | White margin below last line | light clear separate subtle-visible matches normal centred inside | dark clear separate visible matches normal centred inside
- user_avatar_default | 20 px | light pass | Blue head inside pale circle | dark pass | Shoulders follow lower arc | light clear separate visible matches normal centred edge-contained | dark clear separate visible matches normal centred edge-contained
- user_avatar_default | 24 px | light pass | Head gap distinct | dark pass | Blue bust framed by light disc | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- user_folder | 20 px | light pass | Blue bust sits below paper | dark pass | Gold space above head | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- user_folder | 24 px | light pass | Head remains apart from body | dark pass | Shoulders clear bottom edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- voice_access | 20 px | light pass | White capsule inside disc | dark pass | Cradle visible at base | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- voice_access | 24 px | light pass | Stem clear below microphone | dark pass | Blue gap separates cradle sides | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- widgets | 20 px | light pass | Tall blue tile at left | dark pass | Green and purple tiles split | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- widgets | 24 px | light pass | Yellow spot distinct in blue | dark pass | Right stack clears tall tile | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- windows_tools | 20 px | light pass | Dark wrench against yellow | dark pass | Gear beside handle | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- windows_tools | 24 px | light pass | Jaw stays open above shaft | dark pass | Flared gear teeth clear of wrench | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside

<!-- inspected camera 20 light d891b0fc0eadabdadc6c8ab7b4529c09de7d6bb25a236947ef9bacb2834f8a6b -->
<!-- inspected camera 20 dark a404ad58e5f0cf563d1900ed0648f6b768d60f38be9537d64c4040063d118bee -->
<!-- inspected camera 24 light 23aafda9c29624c40b3b9155ef5b0faaa11bfa229c1a7e2117144bfc82bb4ea3 -->
<!-- inspected camera 24 dark bf3c0e17cdfc704e5a3f4b52a282aef298dbbe338c4d7cea77c11d52f218af2d -->
<!-- inspected cloud_files 20 light 68f046cf6b77a531099d4c73f19d59747cf0d44fb4ecfcde46a1cf519d21a0c2 -->
<!-- inspected cloud_files 20 dark a50b748b9b99ae1d33a38e3a781b8597b3429fedb3eb3a74f9bc632b640569ff -->
<!-- inspected cloud_files 24 light e1fa0f899cf741afb8566febdaa0680706bac91f80ea760046b78f5f5fe7aebb -->
<!-- inspected cloud_files 24 dark c2a282f8f58df23450550238bb4b1357e41359ee9268506500759f04fa81f6d6 -->
<!-- inspected computer 20 light 68c239192a99c2f27a4bcf0aa5f49d22750debd5895355a96aae54c72053baea -->
<!-- inspected computer 20 dark 76287eaa21d90bbaa5096cdf7e5f5f0d28ad7324ad5904689136cc2ae30b44cf -->
<!-- inspected computer 24 light f6b7b579fbd1515c97e9dcd9f0d49016099938bfcbd62a73a5ab39cd25079a0d -->
<!-- inspected computer 24 dark 5687b96874d0b0190dfc036cd31d4e15e669f5176785514ccba9fd15b51e6177 -->
<!-- inspected computer_management 20 light 9e8ad1489fb11c2f6332bdcc558fb1ae29fa9a78f4610da7c5c76ef3ee11c859 -->
<!-- inspected computer_management 20 dark f959e56e35b7b3472694f2e6c9a459cdf68dc32d2747df2d5c2eddd6ca886cbd -->
<!-- inspected computer_management 24 light 1eff1b52647b71bef262299a1ae143be0cf87ab55bcb04831916fba53d2ba778 -->
<!-- inspected computer_management 24 dark ebe9ca11d4fd9d04d5ce03e6ee0426f65a83fe69c7eafbc3f3938da2bfc37244 -->
<!-- inspected control_panel 20 light 93edf30f16f75b7db674335d6dfe06b92c365a1da393a1ab76c354d3127b917e -->
<!-- inspected control_panel 20 dark 0035a39c38429644a09e82e50a43d40f1bbaba3114f8c1d1e3964932b135235c -->
<!-- inspected control_panel 24 light ccf7dbdfaa759fdd04599d20c3625ee8d60cf1417e9a20504de36e2bb5c2b443 -->
<!-- inspected control_panel 24 dark f6a4bbc3303c8b10f802c684c0cd8113c883535f523808247447fb8eeec07ec9 -->
<!-- inspected device_camera 20 light 4bbac1980d9e765bc7a61f199d968595f1d11357b791bdcf67aa634beef334e4 -->
<!-- inspected device_camera 20 dark bfb0cbbbcbbd5622d6e34010dbf1f7b3d9a0af4e1adec760921783393157b9ff -->
<!-- inspected device_camera 24 light dbf0c81ba3c605779da5e0f9d55eeda68440bb96da33647e415e6464c9b1a4e9 -->
<!-- inspected device_camera 24 dark d1264043fdf956c774c4305f0fc1227eceac761cdcd2dbd9d377ce40fddd1aa2 -->
<!-- inspected device_generic 20 light 9bd76690e577aa842d031419b6c801db733fb9beabad94c17f2dafcce0ba68ed -->
<!-- inspected device_generic 20 dark aec463990106c384903b2a39a37d9faa2ec0983893ff5bb1d4c034e38caf21ea -->
<!-- inspected device_generic 24 light aac16e4868f5e963430e9484e87ef0cee4279f755f8232d575f73c94d80236c0 -->
<!-- inspected device_generic 24 dark dc8eda61cd9f0eb92286cb5b4a826add7a704810814dec9adc5fbfeef7dd9640 -->
<!-- inspected device_keyboard 20 light 7578a2ced0ee094a6d4bd289c737c5c2dc767bc3085c42fff7c816cad5135b48 -->
<!-- inspected device_keyboard 20 dark 8de6336dac83d0a5307942862810cb6145d89b14c27ca7536fc4505887cdcf68 -->
<!-- inspected device_keyboard 24 light 2290d63fb788016abcce2e504644b8c630ed37f8bfbefea0211b1aac6aa444e9 -->
<!-- inspected device_keyboard 24 dark f02fe2b485f7ef54da9c29e59081fa1af129a494653f9e42a6f1b9c5cb5a54ee -->
<!-- inspected device_manager 20 light ebd2209bfe15e15bab36608076919f3242fe23d2e78a7771d807a6691561e0f6 -->
<!-- inspected device_manager 20 dark 53b68b17af973196cabfeb062e7ba921dc02f38c826846543d993e27ad608fa2 -->
<!-- inspected device_manager 24 light 18d74e9c989920943e9c1637303a20c8485038ed617657fa0f846ad9d3d6c8f3 -->
<!-- inspected device_manager 24 dark 357269f8c45de0da7fec2d69c197f91aa5a62a54cecf9d26f2ddb737adf84cdb -->
<!-- inspected device_mouse 20 light a34929ddbbf92b70f7946402d1bd7672490789d23e6c17458936ee74339156ae -->
<!-- inspected device_mouse 20 dark 3dbb92a2451aa15ae27fa7739ac3319ca153a1c398804f7442f85c0ce119166c -->
<!-- inspected device_mouse 24 light 8021da810374b046e8aa597270719edb39fd5e59ecbfba41364cf12d0b80fc55 -->
<!-- inspected device_mouse 24 dark 25b217f05c5cf64dea8f56f642c1f1aec1e0ac01243d60b550232ea14a79bed2 -->
<!-- inspected device_printer 20 light 0c9eae7c270e824ad88635e8bc2eff1cf9656d965ac3839ee21a0cb4d8d9c55d -->
<!-- inspected device_printer 20 dark ec6c346898df0a0809fc4e189ca6222fc1b50df2e2867928f7efc0937e029474 -->
<!-- inspected device_printer 24 light 569beda4a503fcff56c5e8c087dffa24194fb86ea883e9053f77e046ba4700e3 -->
<!-- inspected device_printer 24 dark a7341ae6acebcf00c6931de4e7c46b17d46a3af9c538b855c3bf5698e9307e08 -->
<!-- inspected device_scanner 20 light 7adfdbc9c61d385c9b48e8bf7013851025868f3c42c9018ee7c4d7446e1e3fb2 -->
<!-- inspected device_scanner 20 dark 8effff719b05919705ce1ddb342a57502453f73e1f6a9afed344dba214feb6d4 -->
<!-- inspected device_scanner 24 light 03b41641682ee4c418245927f24e310dbdbcde33e3e3ba2ec71638cc0202f48d -->
<!-- inspected device_scanner 24 dark 585c8560ca98c966a19b719dd0e146ad12606d837d53b1d487300c23f98ea079 -->
<!-- inspected device_speakers 20 light c396d19bb7fad21a0adb146d08e47c9ba185f42dda9cbb0d312d721a32be5502 -->
<!-- inspected device_speakers 20 dark 3ac038dee0d90ab64bafcdee406ce77502ee8274c514d95d3407e994a462ae52 -->
<!-- inspected device_speakers 24 light 0f620792ddd092928de5be0ddfdc32c6249ae0cef1a60cfd4466265bdaf9d4a2 -->
<!-- inspected device_speakers 24 dark f097d489716e0542920ca8915c7a087e1ceac98551e8ccf5cd7a77cab94882ed -->
<!-- inspected disk_management 20 light e34a91f6a1ce9a1d01bf64e17784d04659e30dc9e7fbfcb875cf4b6eaf680f53 -->
<!-- inspected disk_management 20 dark 0dd3fe5e0fddf225d1d8f99e03dd4543987b7807d80bfa961fdcd5c0b2c7d22d -->
<!-- inspected disk_management 24 light c6fc56a840afdf6f80e56fc7bbd9619d6093730105a1e7bae67e1a634e97796a -->
<!-- inspected disk_management 24 dark f02e8992af5459dc01851a63fd6a23736663a50214812592e97f5b686549d936 -->
<!-- inspected dll_default 20 light 7c8e939dbbee1954a998a73ec37bb5318cb11ce5067f816463a4a33c7427452f -->
<!-- inspected dll_default 20 dark c4f869ab09ca04b5d401717955e3aa1c1a3160a6bac172c6e25048b1525f6e14 -->
<!-- inspected dll_default 24 light d19486803299ba1a70869a200415e8ee35dd2000ea567ad089c976df8ba6af78 -->
<!-- inspected dll_default 24 dark 21a723bd82d31aa6a1e93e9435424d8e216809c5fa3d14a71106ff44a5ab65ad -->
<!-- inspected drive_fixed 20 light c2eb96f49681ae8816600de9bc2f2b934572a235436d48edb8bf92ed391391cb -->
<!-- inspected drive_fixed 20 dark 0ba793d18d47b7c09814b896eb8d3aa0f81dad75acd98892afbd3aae8fadcd4a -->
<!-- inspected drive_fixed 24 light 97ff74d1add8ec95fc8f980e59a54846dc34d5b69be45fea924a8c4b0c029145 -->
<!-- inspected drive_fixed 24 dark 953f2219d503a65e979f80c796baea3e649f87a063ddd6bcf40b22cb729f8c11 -->
<!-- inspected drive_network 20 light 39547f68cfa0c783d02610131de39f0fafe45e445b6b42b17a242f73ad98e5ba -->
<!-- inspected drive_network 20 dark 7049c5fd1f80fefdd1bb626d48fb59b30f04790d4c1a2639159cb64cba57eae1 -->
<!-- inspected drive_network 24 light 0b514a7f979bfe550bf37c519d2385bf390b05e574d59fa1da824ca319ff82f9 -->
<!-- inspected drive_network 24 dark f049609063a36d64a45d873d49a456e0b5bf63b7a6c512d161a49198845f74db -->
<!-- inspected drive_optical 20 light e8856bb656c447f312cfba725d012780d90352a3442786c8067929bb83b18834 -->
<!-- inspected drive_optical 20 dark 32e97dbfe22cb621364a9d5daeb013e14f7b386123a4fa148bdd99b19b10f160 -->
<!-- inspected drive_optical 24 light 5c48b2fc0e8d3ea436ff277aa51a814925827d44c2c917231fa1bee3bba6e3e0 -->
<!-- inspected drive_optical 24 dark b9e654650e963efa30a2c538a3534e7658ecea2baa6796f004815df16bc96d74 -->
<!-- inspected drive_removable 20 light ced937e07b811e471b2a958d5495839b9b516c78d6415e89448047614a04baf4 -->
<!-- inspected drive_removable 20 dark f0ae485632785294a56f47cc3fed7f0212211f42f12be1898ba09bf53511561a -->
<!-- inspected drive_removable 24 light 77bbcdc44e7e27b1dea1094813b43a5fdbcb474e2630f94a978217d2ba64e8de -->
<!-- inspected drive_removable 24 dark c048bd3bf9a8d630dae94549263df33af0ba1e151d42acd1c8bc8d4580539d56 -->
<!-- inspected drive_system 20 light 4072cfe32cfbf6b32f56f50e564d0dc94ed89866a46427390d7071613d8f77c5 -->
<!-- inspected drive_system 20 dark a6edaab49d6df9c5f4e1016edb07023b40688d0c65a16571332c57ff29575e08 -->
<!-- inspected drive_system 24 light 4686ba9f9f6eb527fbdb6314e3212e21b8167efee00eb8e531fa3ab2fad573f2 -->
<!-- inspected drive_system 24 dark afe4ec50e7c42d84634bf343e0211a7759ae7ef6db238f8dacc25a99a9220879 -->
<!-- inspected event_viewer 20 light 57ee2070248b69616935c6ac2bf110c677bd776bd7385cf0e6324ce916b3b998 -->
<!-- inspected event_viewer 20 dark 54cae3a30a071144fd10518e550a1f8a9a87e1671c6df3f29f2b1f6582acc5a6 -->
<!-- inspected event_viewer 24 light 75dfef890e15fac31d295090f3b096900d596c9f5bc172651f4a47d15e43df72 -->
<!-- inspected event_viewer 24 dark 287096ffa3b571ce22de2a9f24322280b776bcc7dd4ce148178dd40bd5efe0b2 -->
<!-- inspected exe_default 20 light d0a22736ef786b9a3c546361d89d81020e76d4c6b6117e10cb24edf780ef7fc9 -->
<!-- inspected exe_default 20 dark 518102a10541dbf24045ba0cbf3362a92ab40607413451eef294379038b78de8 -->
<!-- inspected exe_default 24 light c54ef1b07b06376ebe355d1b41b2462c5378de285fabc15e3b18d05763462cba -->
<!-- inspected exe_default 24 dark 1eb477342f7f11ed1e95bd92215782efddd44b8d0da0ddccf9e9ac453c4234e3 -->
<!-- inspected file_archive 20 light 58a0b362c040e390c5176ea040d9ea40a14127f458e358f89c589280725006b6 -->
<!-- inspected file_archive 20 dark 092976c8cf2b70eca51afe431091902cf75f61490834fe1ff13de8f284a07754 -->
<!-- inspected file_archive 24 light 10b86910a131b2334aef38a9b676825da15835d252099dfb64b76d968ae8486e -->
<!-- inspected file_archive 24 dark 968331056566958b56b613690711869b510d63e94b02b9692bc2bc3291ca6dbc -->
<!-- inspected file_audio 20 light 92b05b1238354c6099a643b441932820fb5519b4bf2ffcf5c7dffcc1481d6d6f -->
<!-- inspected file_audio 20 dark ab4c6bf601d3be83c776a97ae07c7bcff17ef4ef631c7f9a433b00673800c328 -->
<!-- inspected file_audio 24 light 8b3e95106cb8ee54f18621139c8b14b3a1795cddf39c18a1c80150c370f16279 -->
<!-- inspected file_audio 24 dark 91a59037cd01ae6a7495a8145d17630eaa113a7af65a9c243ea82c0c52c694ec -->
<!-- inspected file_calendar 20 light 6d198b8fe3d0830c6005d7ad8312db626d62dc048e317ec976fea183e1a6fb7a -->
<!-- inspected file_calendar 20 dark 21930ebeaa3d617ac32d4245f9aaa4fa2c01770774347aa52d4d77a389bf6caa -->
<!-- inspected file_calendar 24 light 345716b7064ed357f22b1086da902ca54095a94676a663d7e148c84822ce2784 -->
<!-- inspected file_calendar 24 dark 55d8605bc27609e2cd1797ba93e0bde08d6a9e172f60d1fbd6fac45e6b6211fd -->
<!-- inspected file_code 20 light 1fca33730a994c7d745bfb48297c1cfae6571981344c515ee47133fe66965ece -->
<!-- inspected file_code 20 dark 234f66046f0c6f41ee0a3ea3046167fde2370532ac60af60fa4cc7b25736dcd9 -->
<!-- inspected file_code 24 light d746f1665302a22f3ac978f79dc7016e6ff8d5de41d4370adabb282024dcb1f2 -->
<!-- inspected file_code 24 dark 2d0bb603de0ddccfec67bf8aeca171a22e8a062b455b55250f7fef62cdd65ca7 -->
<!-- inspected file_default 20 light 9ccfb1e4a5610169212918a9f5513401556f42cf61fac61d9271407e6476af23 -->
<!-- inspected file_default 20 dark d1a8a2345d5b02572880256bc0bda110f2feb3cf271ad1a84f2209766cfbf7eb -->
<!-- inspected file_default 24 light 7aa276fb0d4968db3d6ff3272bf52ff2f98d9a15092e06574aefa4320a084df7 -->
<!-- inspected file_default 24 dark 6b19bd9e7964c6f911f21db2949f58534f2666b8653d0d833f7d6d9bb23c69c4 -->
<!-- inspected file_disk_image 20 light 3aaa0d6e8f83a3b4773912d1fab25d9a5f2ca1219954f2ddf18e3de811be4120 -->
<!-- inspected file_disk_image 20 dark 668a74c4ed88e5902a9bf361663c368f76e364e87de5b1aa8796cc8d86be8b70 -->
<!-- inspected file_disk_image 24 light d097e44a69a1ece725796efdbfbca853d196fcd02833295dbf67184b3d23ede0 -->
<!-- inspected file_disk_image 24 dark b62ba3c47b29f335478352b77f9f1f9d622ec7442fc93924f38e49b8041d5764 -->
<!-- inspected file_document 20 light 8b694ee530dbe0e0a34c36aa34fed3a4759d62224e9afda6478c0ab796d50966 -->
<!-- inspected file_document 20 dark 6f851f1d1bca6854497cf59c6bdfda3d5da0be1c1cb2545da6f9a9f3765539a5 -->
<!-- inspected file_document 24 light 352a1f687c644fd8e5783ab379faf2061092647c831bf1d11cf14fddf782e657 -->
<!-- inspected file_document 24 dark 80e0eabc3fed6ea029aa2e8e3ee17af1f7053c47b0b3245161def2c3a6a2a730 -->
<!-- inspected file_email 20 light 0bebc7274280e02bee9bee859768a17742a6daee0aeae940e11227de24182fda -->
<!-- inspected file_email 20 dark 94fe3b44c0e2ecec7fbbb7dc3a4e8067e32b6b806f8db8ad6722737fae6637ac -->
<!-- inspected file_email 24 light 2ef797b6d732eb2d432e782b497f328e27c327156232effe8d029cd428b1e05b -->
<!-- inspected file_email 24 dark 01d1dd0f8562c8f0cbcab8390a90c13537422dad32c32a755be6b35ce60078f3 -->
<!-- inspected file_explorer 20 light 36d2234f73e768d71969c575c16ddd04617de309f8ec84be5750d3b2c4fe1a2a -->
<!-- inspected file_explorer 20 dark de2c1010c51a64b106a24922ba986ae022b8cdbcf35b3b64ba4cf1567774ddf5 -->
<!-- inspected file_explorer 24 light 5cf656a36f86637d86ad8f44200207e57be3e0be9e8af713a9c18ca1d3ac6953 -->
<!-- inspected file_explorer 24 dark 2211dd11d3a87bf84bf97c278c51899294199e5258ce044fb41da11718f37bd3 -->
<!-- inspected file_font 20 light 74a32ec91ec7505a18474bb6865c6067d665915d4edbc3d3d4c396d5157ee04b -->
<!-- inspected file_font 20 dark 06a39a5ecd562b8beb47517b01837641a855e704b2752f3131f8681787a8b09f -->
<!-- inspected file_font 24 light 4aa9a84540a8f7d4bb182cc71a22245b95bf2682ce04adc1f9bb17f63d8efa70 -->
<!-- inspected file_font 24 dark d3f309bbaab3282dc81c753c7e0b0fc2285e0ea24938754bce2c4db65769804c -->
<!-- inspected file_image 20 light 2b3dc1e93c3c6da214cd8d4c6cf7d0dc0be58c7e6ae84aeee92ba7ea174ced04 -->
<!-- inspected file_image 20 dark 55e527d5031470e01d3f248d12365d9f4c166736d0456dda5a983e508a0e73db -->
<!-- inspected file_image 24 light d8a42e9e2b41aee95e6a7134400cb01614c85734b0f6462c74b3b43e2c708a86 -->
<!-- inspected file_image 24 dark da980b0b745850ff8e5853e0d9e97971babdf6434658a9391009cf469f769333 -->
<!-- inspected file_package 20 light 90fdaae71c5c3b75dfc88805d587aa9870df209c69d7a29bb850fb872f7e7165 -->
<!-- inspected file_package 20 dark a91032a8c94d8a21b2c4adc3f68a8ef8262a162031e1380685d4c2263cc9a3be -->
<!-- inspected file_package 24 light de8f8895b1df60dcb0cc40db1f958da0fe287da022b5adcfeb615dc022ff848d -->
<!-- inspected file_package 24 dark 2b0cc112259120f3594a8683f9e80356814791fc2ad39438980deaf1a6457610 -->
<!-- inspected file_pdf 20 light 7017d8cf6c8202cf4068449e9b26c254a0318ab006d590ea08528cd3afc1b8e4 -->
<!-- inspected file_pdf 20 dark a85d7591e7cc257e4066734f6e9665ed43ed046bd24c54c1dad697ad9c8eb25a -->
<!-- inspected file_pdf 24 light 14894bfc5445566b3d528ef55c16d61ce0f40777460e2f1df34cd77d494e0a3f -->
<!-- inspected file_pdf 24 dark c544632db141bb56a007d78d26de44be2b1013a1c81f9b2e92868e40bf9018f1 -->
<!-- inspected file_recovery 20 light 62d292f1c6a89e5f8e7c427bc7e743ff6cfd0edc69d704b013255a6b7019e1fa -->
<!-- inspected file_recovery 20 dark 53c2e619f26e5144b90509b018bb82076b07258d6f954713e3165f4a92b4f743 -->
<!-- inspected file_recovery 24 light 86f69c79f60cb0961f23aee31ad22f98b6c6397c11246dae7ec5edeea9591689 -->
<!-- inspected file_recovery 24 dark a45fa23d0b54211e206f26aa18ad9be1ad4e73d752e925ad8cb820375c588f52 -->
<!-- inspected file_video 20 light 6d486f97f4f03a9df18caedd247cfdfb0b8b8fdbd624452f7170f9fec4899cc0 -->
<!-- inspected file_video 20 dark 7e3ee2b8d2274a2beb79f5db5732cffd07b7c7172b53ae088904d90b0cb1a035 -->
<!-- inspected file_video 24 light e8f2718efdcd1cbf2a3aa1a6eca207eace423faa689181634ffd113342d5beac -->
<!-- inspected file_video 24 dark 66fdc7fb080737557e5a0318fc836ad2aa3b8b2f4f66f4462b0e2993f31802f0 -->
<!-- inspected folder_closed 20 light a2edb954d0383dd30edb0fc8c3d3e0fa948791b1960840db2c46be15362abb99 -->
<!-- inspected folder_closed 20 dark c857bc9447a1edc0564a1f9433e96210e9247dd097a26dc963d5141ab5cc63ce -->
<!-- inspected folder_closed 24 light cc7f3315b448d1a0c97652ea6d17795ec4fef3040a97370d255ab69e1f327083 -->
<!-- inspected folder_closed 24 dark 187a847e8c5cc5ae32704c9b040ff87e21be119ebba018fb1ebcada1fae31738 -->
<!-- inspected folder_desktop 20 light 4a3a4cb211a23f3fa002e84e581ee8fde6646b7852b901fde3b3964045cfb5c5 -->
<!-- inspected folder_desktop 20 dark 7bb01ec889989ceb2d0e324017ba12b2bccf4416e0ab3563fcc211ee77b68f9b -->
<!-- inspected folder_desktop 24 light 2ab0ebfb3a8f3f557a78a34bbf27276b363ffb861e10b355472cc0098d8ecd1e -->
<!-- inspected folder_desktop 24 dark 678ebe2935cd2ddfdd4b0ab8e409f417d481b6557f8014ddf9af4244cff3c0a4 -->
<!-- inspected folder_documents 20 light ab08aa207a4410f210756da89e9423538b7a6a346ec465278e63362e2a218bcc -->
<!-- inspected folder_documents 20 dark 375949632777f206d1d394f4ee06db4d0f1fafdde32e821a7968b305fc3ed14f -->
<!-- inspected folder_documents 24 light c794001facea27091d0127336384059b055c3fc512e758a6567ebde30001c179 -->
<!-- inspected folder_documents 24 dark fffb2185b0256a5aedaa27ff2b18e8be886ea3136e4953b2cb1c97a636572201 -->
<!-- inspected folder_downloads 20 light 9e8f5986a73903139f2bc079f73b1e602060107bdf230763c9a8700cbb85b364 -->
<!-- inspected folder_downloads 20 dark bc01bdb13ab0274a6b051be9a89fc0291d2353c0d963f333546012d310e4a43f -->
<!-- inspected folder_downloads 24 light 90645210a0e14aa2e33895e1e954175987e882ccb3dd092a403b9610e7ceb2d6 -->
<!-- inspected folder_downloads 24 dark b33d301a20a108fe718650366bf6f03a9c81f573b03c9ab5aa1c764d41bf928e -->
<!-- inspected folder_libraries 20 light b923ab89ebb5049fa09dd58ae3ca7f364ed86cee307749221bdbd9cb206a4e0e -->
<!-- inspected folder_libraries 20 dark 72a1672a7e7a22ea12b35513b7813409c41e01f80efc839da835f19f875cec3a -->
<!-- inspected folder_libraries 24 light 30d3c3fc7257459130a5f465b922815bb8c9638166d3ac1ff7fc376ce7852e42 -->
<!-- inspected folder_libraries 24 dark ada7adbc160fb3914dcbe030245eead6f602819c825989cb3b259f682d674107 -->
<!-- inspected folder_music 20 light ac7659ac7eec12a407c916c42a03e23155b2b051ce50384468b2d9eaec8fc353 -->
<!-- inspected folder_music 20 dark d375399ac0333a1c75d1f6d8298d29507aa1300e7bf01062d1c0fc6e0f604114 -->
<!-- inspected folder_music 24 light 6768fa6a82a7010fc9cdcefd66a4078b1fd56713762ca027e3c81eb035757986 -->
<!-- inspected folder_music 24 dark 6215b4dc05e6b254c9fd1e258f0068c0375282e5a74f034ac49c104a2f10f558 -->
<!-- inspected folder_open 20 light db28a38fd3257b4ce7ce9f9d15b85ce643c8e61a650da9729457149ecfcf75d6 -->
<!-- inspected folder_open 20 dark 0bd4332517febd23394b266d5f4677c4de92d1423e573e7ba5412da1974eef52 -->
<!-- inspected folder_open 24 light fc5e51a14bad271f3d1a580adf6c0156fea8d70fd5c60c2c06047abe7e8b256d -->
<!-- inspected folder_open 24 dark 726dfbe7ca0207a1b9f4141b10a7fb1d6adbfef7c8a17d63fd3c62d5575cf214 -->
<!-- inspected folder_pictures 20 light 390e3f27d006ce4be5ac5dc4606babb8370e1c188683961f2a1688d99f32c157 -->
<!-- inspected folder_pictures 20 dark a84d8c51883d9390aecdbbfdd1206a4c00d4b0c5f86483944b9d404bd926e112 -->
<!-- inspected folder_pictures 24 light 86bd5e14959c57c568183ef16211739fd0aeeda07d9ee3dff7ec48882cb285ed -->
<!-- inspected folder_pictures 24 dark 0793421f5206c23f8aed9f86a64dab1efb7f61a68b0e0a40596b668b2b4e7c98 -->
<!-- inspected folder_screenshots 20 light b8cde4b9d6bd9e5d0e3def8158795e45e3de31981dbf76abc05ff12e6b28d88d -->
<!-- inspected folder_screenshots 20 dark eb16f04128e55946b5d7cadb2fa1ef3edd7523aed55d38e2d7e764d26a1cef4e -->
<!-- inspected folder_screenshots 24 light 75470853e7eb36f866c01fb8fa697d8e5e516aab9e8ce68c46c79623aac42c56 -->
<!-- inspected folder_screenshots 24 dark d8d0dcfe115b0780639b23d2e66cacb6eeb606586ae96481e2054af20ec21da8 -->
<!-- inspected folder_videos 20 light 48528e7f409260a189d032f4a20fe25140e4949c625a2f72a7c6904fd1b8e81c -->
<!-- inspected folder_videos 20 dark 645f80bc4f03fc38f1e7dadf87c8f4f9cb9dc98f638a5d2ba91678e2693c7d2c -->
<!-- inspected folder_videos 24 light 0280a690b4dff29c9ef34eb9a7d881efd85efdeaea0978914e424df8e978c15c -->
<!-- inspected folder_videos 24 dark 7b6ae791ca046e5cd643db5e0a4c54eed079c62ad89520dfa7074bc60d10c950 -->
<!-- inspected gallery 20 light e0cc0487f85cc7c4f27fd2027f7678fa393728a3ca97c63ef2f2b9373d2501a7 -->
<!-- inspected gallery 20 dark 0857f58841964fc6729c04ce22f90d457c323f444cf0d3075fb84462b72fbd8b -->
<!-- inspected gallery 24 light be1f5fb25913f22bed292d8b69631eba5e0a35feccd42e8d2df86b2a851bd516 -->
<!-- inspected gallery 24 dark 6690a8c2cdbc89593c2dc4d2cae510a02712a800aae53b7166f90de3f4ddae98 -->
<!-- inspected home 20 light b28ec2ebafc3569af036cdaf9ac845968ccb021f595ad9e789ce150b8293063e -->
<!-- inspected home 20 dark f27b4d46f0b1a86c36c89302002c81ae63d2cc8e8179077ba238c15247addfcd -->
<!-- inspected home 24 light 1179b1dfed57afdd9d177be21dfdaa52df6e8450225b5b1b4c9ac15f53a4f770 -->
<!-- inspected home 24 dark 7db8dff2969b7b8f2b8fd5f8d476a52802c5b0fcea16eaa7756340d1690765dd -->
<!-- inspected installer 20 light 35df98398dd69e4ca42af3cdfd817dad20352cce6b19c3b9e7b582606c38c639 -->
<!-- inspected installer 20 dark 15dcabd77e8a17fec8d54c286999504a96c8224fe994439941433fd2366c6b58 -->
<!-- inspected installer 24 light 6ac83f8335c538c8eb68d9b35c5595261c60fab8e964a51271499ee958fe9f9b -->
<!-- inspected installer 24 dark 9d703ac042956acc6465a6c3e0c4665586b155e270b01502c11434989c76ad40 -->
<!-- inspected live_captions 20 light 669571887835eb7d43a56259040c58d1f6bc2b9f90635939c13aef5f68c6d046 -->
<!-- inspected live_captions 20 dark ae31d61045b09900b82767877386f586b5717f61ce5040c82be5e7f750a02cab -->
<!-- inspected live_captions 24 light ad310be0f784b522b6a4464e90b53e61a7ecdd913fdcd8959d7aa7605e3581d5 -->
<!-- inspected live_captions 24 dark 3f7910351da47c15b642fdfdc7c2507b33bae630fcf2de616a31ad8881686c98 -->
<!-- inspected narrator 20 light f03bcb7e1c4236af99449b386e250903cfeef2cb4a11445aacc078cb512143ce -->
<!-- inspected narrator 20 dark a3656fa0bbdc5d60383eec0c3e6996e112f98a407a298edf4bcae2001e2d5d6e -->
<!-- inspected narrator 24 light 10bcd409c31a1d75d9584cdbbcbcb55db462d87d71813776610ba4a8fa7a2a18 -->
<!-- inspected narrator 24 dark 5b775e34c3c73a5427e665cc5613556a062ecfa003c95adaf185bebdf98823fb -->
<!-- inspected network 20 light 298bc9f09eb5a0f4d6207cf7c2cc70a05ed520f761e1517937dde710ef8e47d7 -->
<!-- inspected network 20 dark 17ca7b83f54b2973ab4dd4033aee7bd807ffb2fd6a8264a97de0b933313b2b05 -->
<!-- inspected network 24 light cd77ac45589da95877a7c3f92f012a3083ea8943edd7b46f5b59322aeb3cd49b -->
<!-- inspected network 24 dark a3c4e5f93f71103f189caf71cde6c62214853518f96d3af9ff6540f335585eb3 -->
<!-- inspected network_computer 20 light 35815a2e3325b70562a449351482a6828a88dc14927ca31df66fa718f9b2bbd4 -->
<!-- inspected network_computer 20 dark 7420f9ba34dfefeb7d90dd1efe1fd916fb588e3dfbcc02dcbfb704b4719be4fd -->
<!-- inspected network_computer 24 light 40e7eeb6279faa1c3f12c7425578187fecbea1745e58d6d77f1e7a9aff2208b6 -->
<!-- inspected network_computer 24 dark 4e94eb8e7eb45e892afa4c53a3a52cfc027ca670d3c6e8f47d9d7c9f12c067df -->
<!-- inspected network_share 20 light 8f519272c60152539154b8dae4075456baa2dd41dbe6bb791f5bae4d94ee291a -->
<!-- inspected network_share 20 dark 6fd989feb750eb1e7caf3a129b550ea5b7854ae03e38e2f2119cc4ee65bcc9f3 -->
<!-- inspected network_share 24 light 9e540c1b9ad97f9ea57cdf46d6925c5ebd432f23a9f75243df29fe791bdba8b4 -->
<!-- inspected network_share 24 dark 98659824acf6838430f9c026707c4197f82428f929c79bcc692a47250093354a -->
<!-- inspected obbrowse 20 light 11f4ffa3d5a4abf00d299850d067b404cabc91fb5d1024424c6e2463adec42a7 -->
<!-- inspected obbrowse 20 dark df6d7f6d1b5b532e8de56a56f4d623f23f6cb406d951e0c4bfc58ca1f8be34a2 -->
<!-- inspected obbrowse 24 light 26676a6aa64b62106d1147ae881d170f3ea97ff19d220839badd42cb8d1bd19f -->
<!-- inspected obbrowse 24 dark 28ec7a3ecc03f61a414c38887cc35cfc8cafebfe380699d8d07f078904d6ef95 -->
<!-- inspected optimize_drives 20 light a25b5b3091aca49c2220c303aca8208d7fd11e23305dd126e7792aed480c12f6 -->
<!-- inspected optimize_drives 20 dark 605301d8f6c0491d2d3fa14926ef34e5627fc1795f4bab0a79220f2ddd7816b7 -->
<!-- inspected optimize_drives 24 light 91d6173e2c1cfd63587072276c9e1ac963de6965abab49d392093ff69ff2350e -->
<!-- inspected optimize_drives 24 dark b3c7b684c9aff903a40003781457d3a44c37e76eb70342775bfcd1012efb85fa -->
<!-- inspected recycle_bin_empty 20 light 0cf19a131ec20bc9e07026db76b6cda5485d3bb12a628fe75f288305acccfc53 -->
<!-- inspected recycle_bin_empty 20 dark 62c151cacacfb12e62a5b942a1f36a235bb9ff9d97b95eb0982187f5f74e5082 -->
<!-- inspected recycle_bin_empty 24 light 14705e682b8b322b31f61bc3e3d314cd56a2bd2079e7f818089229c38b1cabc1 -->
<!-- inspected recycle_bin_empty 24 dark d1791cb637a9940d7a66d8357fa3b8e1339ac143b9445867544ee67affd9ac99 -->
<!-- inspected recycle_bin_full 20 light 533c3b9da65804c7f93ebb2e615fab1504a32f2efff10a01bf4d51c1b401663d -->
<!-- inspected recycle_bin_full 20 dark 6bdaba267549e6160ee275f90d0609bba44b4396494540e34fcab42b8180faf1 -->
<!-- inspected recycle_bin_full 24 light 47c4c281c2b9d4b75e07bacc0914dabb59234d1b71c9ec76c3e770891b45fa15 -->
<!-- inspected recycle_bin_full 24 dark 53050618ddb0da86cc546620c9f7163a021bb3a92b9b7739f647c35785e66812 -->
<!-- inspected registry_editor 20 light 0a5ce9ac3da1ca8943d987780f3027d97299a8303073d7654a2a4cb48961bdf2 -->
<!-- inspected registry_editor 20 dark 5aa7d1face6ac0170f5f7ed9c8d8095186e1a3d4fb679ca2045c47e338ee9233 -->
<!-- inspected registry_editor 24 light 068df5856f23834a51794a5e07b907b80bf0e316e8d53ec4fd1688c387bc6fd8 -->
<!-- inspected registry_editor 24 dark bc5db86e9a728063c70e357de82877b3313ce43f0a3391714182e646713ed378 -->
<!-- inspected resource_monitor 20 light 7e6ec63994c281cbf3b1ca389968c2ff42801ba65957a0472001d57a1b800adb -->
<!-- inspected resource_monitor 20 dark 1fc860baee3d7d89feab7ff686f73ccdda43ec8fae873f6401c03fcc480d7fde -->
<!-- inspected resource_monitor 24 light 36d31bb68ad5f3c91b7a709339cb1b7826cdea989bab1c7d25656a0c496edd15 -->
<!-- inspected resource_monitor 24 dark 3cd3851d277cac203cd87f0acac7bba680db39ac1f1dec69f7172b9c3f084590 -->
<!-- inspected security 20 light 5562ea6e0c87ae1e098a9f38aa2ed50491d9760bde331495ebe52578136f58c3 -->
<!-- inspected security 20 dark 974144dee69616f93fac135f41b5462d47a942049b1f615f3a156c9ae4274ed8 -->
<!-- inspected security 24 light 9ebace360e2758fb9e830ba975f34e9cfc9371467dcb14db83887ac84bd64660 -->
<!-- inspected security 24 dark 8157dd9e5f850db3e492d43a87a14d9739189fb06e9b2e1c95a565df306e6eed -->
<!-- inspected services 20 light 3528a8aaec60f448d41634439195d4881008b171f93e5800c5a760b712738fe6 -->
<!-- inspected services 20 dark 3466ed9d8a3c499d1b0df5994b03e236296a1872225b53e330d8b7461e7af949 -->
<!-- inspected services 24 light fb808b6aefb274308d34ce2e91b6b21a02076d57214a723dac34192392704f53 -->
<!-- inspected services 24 dark 69eaa4720660b56c1ce59f31da9b15b490a74734e874899967795573a57f82ce -->
<!-- inspected settings 20 light 2b7c381a552452cb32463ea3e664511f05a16b4aabdfc4386622d0796e9ad318 -->
<!-- inspected settings 20 dark 9ca1bc30d0c91d5d3857fd83d233ab0d75eb18c543a3f2a3d0dafa88746cf937 -->
<!-- inspected settings 24 light 88babfc81015ca3a623208aba348024ca76f29cec8e8a35dce66112b64d0eba0 -->
<!-- inspected settings 24 dark 669f478db340006ac05e55b6baa63a974c5dbd1d2dd37c72ae96b299c5a28b7d -->
<!-- inspected settings_accessibility 20 light 5f01a5161eaa309e06fbe5552704fb3a5c0ec061ff0e50d5df9e846099d9ba9b -->
<!-- inspected settings_accessibility 20 dark d234b7520c333f56716c94313e603b556a222b7da3fb2c895408579ad2215497 -->
<!-- inspected settings_accessibility 24 light 61d3d1b161bf3c329f70f7d8e1b3ea3195e58f111ead838cf0a3f29a567658ae -->
<!-- inspected settings_accessibility 24 dark 15cec025826a6b4a012e65ef2f28f803ed6dd2637f0dcccbf7e9e7195b13b2e7 -->
<!-- inspected settings_accounts 20 light 992fa299319a9dc981e7c8bab8c62bda519dfa66cfaa621fef9d9e813586dd5c -->
<!-- inspected settings_accounts 20 dark 5bea41cee66a57ccd1cd718e1f64c73112058a43ed778d4193d537a36509c7a7 -->
<!-- inspected settings_accounts 24 light 390a2f34680ad6502ca259a8feba4d4e7243268d818b3739206f00489f2dfe2e -->
<!-- inspected settings_accounts 24 dark 097d92d7c11ce5b0b9cd7ce11e66433c7d1c564988f1c465a651cd020b79d7d7 -->
<!-- inspected settings_apps 20 light 96dd755b591dd57cee3d7e7f3dd902eed428254d7cf965147606d14bdc136658 -->
<!-- inspected settings_apps 20 dark e94d6f322dce22ea3111a177722699f728aaf4a880f688e23ca8d11f73c11418 -->
<!-- inspected settings_apps 24 light 9ee0421580c9caf8773713c0fa1968cd4dd4e68f5ad9a326316053959178dea8 -->
<!-- inspected settings_apps 24 dark dae6b469a930d04aac59212c6b26968e6883f49dee7a6a045ec198fccdb3ea02 -->
<!-- inspected settings_devices 20 light 1ff07ef84e7aa7c3bc5a0328061d8575680d518d0aa491d1ecf95cfca2c668b1 -->
<!-- inspected settings_devices 20 dark e6220aba4ba8b95f7b16db24e03a8cce66d1ff4c92eaca7e57815b1af928e7f0 -->
<!-- inspected settings_devices 24 light 385065871534601afa3c989b828d66a806281f3c47e00b2c67d91186b1dbac67 -->
<!-- inspected settings_devices 24 dark d93ec6b8d06466ceab6d6c9f578b2a439b2373170f7133cb15e3480177404f4b -->
<!-- inspected settings_gaming 20 light 627ea27264221d52405f0e03676a7f98b0425d08388652bb7b2c5e99a8507514 -->
<!-- inspected settings_gaming 20 dark de1460308142a8da1c82e662ceb412ac9a31537e77c17d20751a291339944ea2 -->
<!-- inspected settings_gaming 24 light 22e34af326deadc85a403ab6d5f52cdd1bb32d7ea39f1aea2c0eb8f1761c5d9a -->
<!-- inspected settings_gaming 24 dark 080d7270ca04930275add808fc498c980ae340ed0be3a390b9b321725f55f3fc -->
<!-- inspected settings_network 20 light 5a936ebaf09b6910a9cee9e54412a1395e3cfecb3333c0aa24e79d9a4215112c -->
<!-- inspected settings_network 20 dark 473d54d638f1791bdd3fbd8c7cb38dfd0dc63f17a7d6431fc046b58dff9ddb7a -->
<!-- inspected settings_network 24 light c03b921bc061b976f8b25cc42fd1e371436bf56c3cccc457c5c153532a19c8ba -->
<!-- inspected settings_network 24 dark 70e704d62572a1d1b12764a004a7a9468030b6cc293f753909c41798dd46b9fa -->
<!-- inspected settings_personalization 20 light f13ea46d6418dcc62e3b8235f91066bdfa63e3e56f90ce4723471b21b4c01b00 -->
<!-- inspected settings_personalization 20 dark 0cd9fcc5ac3e101de699549230667d1e69f91d7efef69a4e7b126102442c25c6 -->
<!-- inspected settings_personalization 24 light b767732d2e56da4d249e1f2db5561326bb0aaf72e0130f6516fe22c3154729f6 -->
<!-- inspected settings_personalization 24 dark 93079c53d1d67e227162efcebd7778c64fc444aeb2f4bf073203828554f9fd69 -->
<!-- inspected settings_privacy_security 20 light 11f83f02ac8d78304a17f2f64a13f6159c82a028da05d320bdfb50f73c6c85a4 -->
<!-- inspected settings_privacy_security 20 dark fbf7c3208e5f0c0996b724d86f1f3f87fa11f3f80b399b8eb364ca291917bc34 -->
<!-- inspected settings_privacy_security 24 light 7ee0c1865f0269909113443ac5e467a89dfdb26ab117c66112bb35ccb19fa173 -->
<!-- inspected settings_privacy_security 24 dark 1d706072c30bc38bdb06f4d81b4d25659babce1fe1bc6b64aff1a8fd98380b08 -->
<!-- inspected settings_system 20 light a7b54e48f1f61f809bd1324ef9254b534658f239bea516d361a1678245f0d6c0 -->
<!-- inspected settings_system 20 dark c81445b4cb121df181d55a628653858d52fcc7e0aef5a64e32bbe640fda05986 -->
<!-- inspected settings_system 24 light 13f61bb01d0d6584fa357fd52aa3bb96ee41cdecf8ef1797c6f8c64e1494ae02 -->
<!-- inspected settings_system 24 dark 7a6dc7a660201f4f3f2059021b51d1eb1617b538334602552632c4ed11705866 -->
<!-- inspected settings_time_language 20 light d1adb665a0bf337c223f5c737d1c1197526bc908c796ec46a83a912eb477d43f -->
<!-- inspected settings_time_language 20 dark 73d5d4383ea6c1e52bc670f94196d6800eafa66d75ebe81ef33bfa8c6150a8b8 -->
<!-- inspected settings_time_language 24 light 6689f759b9107b20cfa30f5ce7304f6bbc82a6bae5e441f148cb81479af05edb -->
<!-- inspected settings_time_language 24 dark 2d1eb986535fcdeb61e219e8e4fb62e4d20bc87d877392518ac1d878b82f9718 -->
<!-- inspected settings_update 20 light 14cc13325585be0f1071e5f842289689fdad4a8a44b58ae19f2493f63d8d074c -->
<!-- inspected settings_update 20 dark b0b4823aba8a5ec2610f196c20e510c82e6ac94aa62f9405970797b31b8beceb -->
<!-- inspected settings_update 24 light d43a8b5dec36e19c88521a23e658ebee08cecf5ff2a1692f90a043d5eb017646 -->
<!-- inspected settings_update 24 dark 9a2a49440f2bfb0be00c66c58bfa3e008a451fb15a7eb3eeb1ce075734565411 -->
<!-- inspected snapshot_manager 20 light e74a6cfc8e81cacd00dc2576098111225ab3df15fade5602776a75d974b0f53f -->
<!-- inspected snapshot_manager 20 dark 98a410099f7514f20ae39c7b16e7102463f9e0d330085685f641fb9ed534da7d -->
<!-- inspected snapshot_manager 24 light 5374428173c5392fce8fd028cc98384f4e36d18899e60db524c1693097e563e6 -->
<!-- inspected snapshot_manager 24 dark 0eb19b64299124520997345b7964a1a65ee4c2b587117bb91c705c8f7536303d -->
<!-- inspected start 20 light 326ba35ac1ba41934f39dacb44698df1184780f651f5e7a3a1572d2f6fc9a884 -->
<!-- inspected start 20 dark 32ee939abb05d30d8b940724069029cf222b5407555dd5345f99bd55f2d44ba9 -->
<!-- inspected start 24 light 33ff4cb56740403e9b87647d28b8f929ab3969440d8ddc304be976fafdf7eaa7 -->
<!-- inspected start 24 dark f6586c41bf69eae23d5ca7629e86a90462bd8c1db4b16bb4df1d62047610de16 -->
<!-- inspected store 20 light 2236bf2979c2ffed1b91c472bc1bc4b8b4f5476684b2b41710d140964f058f64 -->
<!-- inspected store 20 dark 1e5a9ee3b77e6b990a92c655ea9d42731a81544cfc9c2e21d63233ed3b19796a -->
<!-- inspected store 24 light b9a13b351d4b5ee0362b3c0fc3fc9cfcd3cb2ea7dcaa04f303c889091da220e1 -->
<!-- inspected store 24 dark 7ce65b20608fcf32d0314885601c93e73736d3f24b1ccb2357bfbdd22d6f08e4 -->
<!-- inspected system_information 20 light 0a89544b05cba77aa1f7da019f2c27d281edafa8082d0e988199f6032721529b -->
<!-- inspected system_information 20 dark 2392ee71aa5140bb734360c6e32b3781c83091ecb2d0bf3e4a68c74902599395 -->
<!-- inspected system_information 24 light c6f56dc7d1cd35766ac43aa4eafcb944cd17823366ff3366a67530539ae2b635 -->
<!-- inspected system_information 24 dark c5f1096692740c3189360158bea359c17fdfe3e98f8da291ee148aa04bc35082 -->
<!-- inspected task_manager 20 light b1eee4f9230dab3b6ffa718c4f795654eff2bc43b3a6af66c39a3a9dabf02d4e -->
<!-- inspected task_manager 20 dark 5aaa26aa100441c0182c3b2083f776e9accec2de1b37db0f7179cd2b56046fa2 -->
<!-- inspected task_manager 24 light 42f8f1b85535cf40973b3e06e66c50b54164ecf1a19ebfd5c276b9f7a5d1aba1 -->
<!-- inspected task_manager 24 dark 6adae3afa7b9dc8f103250321b98df019a00c081ff7d5d7393e1b6348ab0afb7 -->
<!-- inspected task_scheduler 20 light c5dcf94e43051c46af1e4ca4765241f17ca7631cf52973109934991d25b6a017 -->
<!-- inspected task_scheduler 20 dark 51b51510c11e6e0322d987450c0da182194f8d88f1ed3842c93437b76024d822 -->
<!-- inspected task_scheduler 24 light f9e2d6235f3d67159db64f6592cb4c72d25345a4e7d2e1b0d885a2a75c6ac87a -->
<!-- inspected task_scheduler 24 dark a2674154aae47810ad84cd0a8f5c9e8c3f2ff58a297ea223ee761085a9326b90 -->
<!-- inspected terminal 20 light 7e8bfa8583179a576813af78dee39475c55d0fc4e88be23410edc553bf5f7976 -->
<!-- inspected terminal 20 dark 27b61da1c67a37451160f167c9c616836ae785c45e9256b27bd078c97befc787 -->
<!-- inspected terminal 24 light f732e0c8ed7c5ece9bc6d77484093f84500052ac3a01d1489d46e312e86c5883 -->
<!-- inspected terminal 24 dark b68d45937856238f60bd60cc894d1d320ac5f5c69d14cd1db46ad68f55334569 -->
<!-- inspected text_file 20 light 2371d4ac5765d71759b6fd98514fbbda5db7d8cb86be0bf5e0bb77c0b4bdd7e9 -->
<!-- inspected text_file 20 dark 3e3148dc78c670ebd7a5f7e7917fc9bfefa97fc05eecbfbb58ea52e9c7ccd16a -->
<!-- inspected text_file 24 light b478bc4429d45696d1fc8631b566aac9239c40e635f987cbe8245ddea57ee3de -->
<!-- inspected text_file 24 dark ac1bf9899bad23f86433eb16897c3d395f0d1ff25abbedd984b446eea571a411 -->
<!-- inspected user_avatar_default 20 light 7b5796580e8f83a50e3d345180bc50d04375f68f86d066c3948ffa2b56f8341f -->
<!-- inspected user_avatar_default 20 dark f718a96d5970f1d02e06d245531bee93d4744d7b560e88dd4fb11893e0958938 -->
<!-- inspected user_avatar_default 24 light 66e449b8812d613e03fa2f996fac8d9b82073abef2d4e0b87f4b209e0fe090b1 -->
<!-- inspected user_avatar_default 24 dark f8d8176d0e5c75771ca316d5c273b68ab16ff5b2d8b477db4e2b06109e2354a2 -->
<!-- inspected user_folder 20 light f9900fb2035a9e47e5d491d06261eedf1b319d4ed385a9a24d79088cdf363b83 -->
<!-- inspected user_folder 20 dark d5abadd80d856d74e3101911014fda382750ca7eba80b0de8ec959f2cbb748db -->
<!-- inspected user_folder 24 light e4192c518b468301273f22204ca5f3380b71f717621434cae8f43bdc54d4960f -->
<!-- inspected user_folder 24 dark 0dfae5bd4f2e2f14469d0abd2c78259fb6c6f39c92cc595d911ff00ef94ede1a -->
<!-- inspected voice_access 20 light 324975fb8d7628cd885040bb8f7076a679513cd108545b1c9b2177ca6da7b74a -->
<!-- inspected voice_access 20 dark 4ba13153d627f5d348043dfed6948ff6309adba92cef2b991591a36688e4c276 -->
<!-- inspected voice_access 24 light 460d18879464895f1dd03647ab86cbe2f52f7b1354b9e07120244d0420b209c0 -->
<!-- inspected voice_access 24 dark b70d27424ef17d6fefb00da34287a2dab114f1eac40e1e82a3f5387063c35ac4 -->
<!-- inspected widgets 20 light 1391655d387f48eba70bc9582b834c45fb1cb4778eee8666c0de0a9bf9c9bf64 -->
<!-- inspected widgets 20 dark 80b8a3a5bb3ecd9e93d7e8955599d85e6d819a0c769a94a968cd74e88469940a -->
<!-- inspected widgets 24 light 43d147141a751fa834064dbe6472321e2d23e7fa662ebc024d527bd4561efc2c -->
<!-- inspected widgets 24 dark adf449abb3dcc3b8824ce0064fabae47157b76c50c98c8a0fc3e05ed4d8a5a2e -->
<!-- inspected windows_tools 20 light 9fe5084a42555cf8a523d4c4db9cb7745cdeb30dfbb84e921f90ddda52989e87 -->
<!-- inspected windows_tools 20 dark 7a306b8b10859ce6581848113d91a8345fc2550f73fe5d85a44c8ca6ce34779d -->
<!-- inspected windows_tools 24 light 12a78a14f17d2c278456ac3331a5df286183c8076fdcc2b40e001e6c8b9a67a8 -->
<!-- inspected windows_tools 24 dark a63de925678dc36ebc3a9a227b78a79123667a32a5f0b73dc3855d516ae3c6eb -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
