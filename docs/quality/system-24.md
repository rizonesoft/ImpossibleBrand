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

Measurement SHA-256 `fe9053d31295fb51030f7e3537e23e4fa52b4625653669ec58ccf281c2253250`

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

<!-- inspected camera 20 light 4c9637d9221df70845e2c62200575762093fee0c21a91c10e91739956cfc1829 -->
<!-- inspected camera 20 dark 5b2c0dce59c04452b2ee5955bede07728f65f61d0a02419ed2ff513b36398205 -->
<!-- inspected camera 24 light a7e15959b2ad7783673f5fe03a02d01a14023d9cf72d866b405195a5868bac50 -->
<!-- inspected camera 24 dark a2d9a7c0dd35ee5529b6b63a47bf8ab4da6daef3c0114487f00c6e7419aef493 -->
<!-- inspected cloud_files 20 light e76ed1cae6ea5911901674ac34f0ee11400ed2f0e384b5f8cca6560eeb125290 -->
<!-- inspected cloud_files 20 dark 539eb196efeae85bb436d8fce5397657f63dca11e4472c545068825a7ad6bbfe -->
<!-- inspected cloud_files 24 light 67b1c6ed104b6d6e6e8c1a5e60e7474f748191729e7e3d0e56112fca4d9169e3 -->
<!-- inspected cloud_files 24 dark 5a8a23d776ba0117d4a280981cb0f5720e138cb99b815d674411338f27be2d96 -->
<!-- inspected computer 20 light 574e9859904f0e3ed0d853373c23da417470582c8074a21295b6e72c51a894a5 -->
<!-- inspected computer 20 dark 46640d91ba06f5ab8551be42be99bd78dee8c4404873b6021ba210373d3d51d5 -->
<!-- inspected computer 24 light 7440b159a73ba7e20fdf608734e4c5c80c2f4683e321183a123f4bdb27184139 -->
<!-- inspected computer 24 dark a55f4b3b402a6a04fd36233a79a53a1afff6dd3ad7b2a2423d2292d1ca600e8c -->
<!-- inspected computer_management 20 light 5c72e3711d79003984cde8cc644ee3a6b13937bc68afcb4f15f5cef5036fc7a0 -->
<!-- inspected computer_management 20 dark 0903f357c4ab02a049eca21797b62a93d3336d8064900aaf54271945dea58272 -->
<!-- inspected computer_management 24 light 9c2aec015fc90edadde68dbb728421d3abba6629885c7fe871cf01f80488ba24 -->
<!-- inspected computer_management 24 dark 621a377b8b9da41dc5bd937bb6d64e4655831dc19a61643b5297fc3ab35eb29d -->
<!-- inspected control_panel 20 light 22c2f20aef4428ea1819343a717a024342f77037cec3b5d17314252c7f2884ee -->
<!-- inspected control_panel 20 dark 8f71598fec16b2c1d43210670657b47e143a08a2cd3a4f66722ff9d9ddfedffe -->
<!-- inspected control_panel 24 light a153525a865a6a0d1faa592c7c124fc0a3e18db3b36bf161bbd51b120f780dd3 -->
<!-- inspected control_panel 24 dark 59d7aee8a5c359a9b4fd7130c451e3db203f1c90d676591cfb3b2a610b6879dd -->
<!-- inspected device_camera 20 light 61fa4f8380ae88f4aebed90006071a8c01bd4ac8ebc8f053151d6e3d2532e354 -->
<!-- inspected device_camera 20 dark 8607b61042575745f77f27ae72d3ccc256438f0e6ab8d590eb8c1688ba56cdc1 -->
<!-- inspected device_camera 24 light 9139dab9807e31b5124581b92ab79ef6671ef3754f4367868c020ad208fe9781 -->
<!-- inspected device_camera 24 dark 161bd41ac88a41f90bc05dc26d830d8578b489a7b5a180efdfd490f83f142e2d -->
<!-- inspected device_generic 20 light 1a6290ce2a4dccdf4bad0095ffb80d3e36d0f8a178e8d948b9230693935afbd6 -->
<!-- inspected device_generic 20 dark 2dc34db894088664324a3c6549c9af5374d48ac30aab2f79263d01989fc3dc78 -->
<!-- inspected device_generic 24 light d4a134e01a9a703e9326e97088ca75186561c20b0073edc3a5cc92345011d473 -->
<!-- inspected device_generic 24 dark 33fef9b6eadc9fd761f5d77e92c13ef19c134ef3deed894c88f06323123b4795 -->
<!-- inspected device_keyboard 20 light d7db1c9657e243228b95f5dfd7dc6d06f3ecc873e977a3fd69285487b78069ae -->
<!-- inspected device_keyboard 20 dark bdb78588c2e83a534f0bd2f3d5f064cbe951b9e9a223391474e02b34691d53e6 -->
<!-- inspected device_keyboard 24 light 641c5f4c61cc8aeb3008998345aef289a58ee5559cb774059348c3b7250f98fa -->
<!-- inspected device_keyboard 24 dark 905c357bef7d475875a225ca5bbeb8feb38c5d7f349dc6c8a3df79132eeaa05f -->
<!-- inspected device_manager 20 light 54894b8bd1ccf276c777153d7916fcfcb67777404dcac401838ffe3c0759a354 -->
<!-- inspected device_manager 20 dark ac8a9ed0c5039bd5c5c9336836a4c4ee556ab1d8b8376b4e16e6786054583e7a -->
<!-- inspected device_manager 24 light da44d626ee24ce8b04931d3ca09c57ca8ac79d33ef595c883fe83604d77fcf4c -->
<!-- inspected device_manager 24 dark 5d47d3947898c51a5acaa577dc97c1144b713476beb06657771c00f9d37aa186 -->
<!-- inspected device_mouse 20 light 45c6b8d222e8838983bc008bf2529601b497030f2be7b3f17bfba4c242d842b8 -->
<!-- inspected device_mouse 20 dark cb0ae44e7d935e11f839cf238cc83d6f4dc368e10fc5e4ec95454063dae9af2c -->
<!-- inspected device_mouse 24 light 56c357905092b2bbcfe8741360ecd7c23f7f96746a2b452760e134e00f3f6b47 -->
<!-- inspected device_mouse 24 dark 9c4845d5fb16c479c4094d245d6a70add5c32a681538a6909bd591db91fe7455 -->
<!-- inspected device_printer 20 light d4f3836c1869b86f51ff5711a5a568f7fc7a0a7f65698024c63ccd36cbc0b95b -->
<!-- inspected device_printer 20 dark d4c6f18d312a04c00ee79ebc84b928c67deb2374a425fbdb44e3344c4ba5ac42 -->
<!-- inspected device_printer 24 light 2d24859a042a58ade426ea96c3e39364a420d4b71eb80625204e4d31939281fb -->
<!-- inspected device_printer 24 dark 02c9bd58f45acc42619dc142d4321ebbfd1be3912fb2bbdeb3c6c8ba78c965d8 -->
<!-- inspected device_scanner 20 light ea0a1a627ef7b84c49d6377c57144ac9ba60f7eb2a0eedadce21f857b6c444c2 -->
<!-- inspected device_scanner 20 dark 724df0b1859f3dd7b576b4734d5df14b85927c12da0141c6d797029dcb96e660 -->
<!-- inspected device_scanner 24 light 9c217d37d3715a59a2e3f9f51cd8bd6e66e220f923dfa119f63a8806e2425cd7 -->
<!-- inspected device_scanner 24 dark a753994eec92eb0416680713360d6b4ed2578ed00b0d012dae734a25365f7b9f -->
<!-- inspected device_speakers 20 light bc6d8320e0ded8228d0ce99e75874b736115db352d5baffa4607c4dd9e85639e -->
<!-- inspected device_speakers 20 dark 62f83680d015c326677ccd5565e3d7e2e000f17162e6d53a3b919c3bf2dcaa6f -->
<!-- inspected device_speakers 24 light f4198b41838748f5b3696a477f860beef40796d4445efbeaf57e90f72d618733 -->
<!-- inspected device_speakers 24 dark 0a1059bd32356aee9bb7bd04bf1437917cded7b435d24a84c9fc28a203eabb0c -->
<!-- inspected disk_management 20 light 838169f014bd1a3c73c56cc1e7fcbd2aa7bcd2d150e40ed6d35011eb3a56d059 -->
<!-- inspected disk_management 20 dark 4ed9f020bfa8de116a3a6a0a40f535dc18c081bd2204664b84c4adfcf2eec0c0 -->
<!-- inspected disk_management 24 light eb91bfab69655ea6741fa484ac7c8f344bc52c6eb3b5d888788f94b8be5936b9 -->
<!-- inspected disk_management 24 dark 82c3069d5786cd61debffc7636559b91ed7935ac9141fea7c0503b986ffe712f -->
<!-- inspected dll_default 20 light 972db74286ce619d23593eaf43edfab8b27d37cc78e3ee763ae3186e14edc61d -->
<!-- inspected dll_default 20 dark 8a8189e8057dddea1b136af48254280409d623773a1ec6cb3f8fbcd90807a246 -->
<!-- inspected dll_default 24 light c6464e9a2929664e70870af507bf6aeecdd57d0f8cb00c98a0959dce76f65855 -->
<!-- inspected dll_default 24 dark 77e5187c9e345364a083bd4797878db1625dc46d15e561157d03f80436b1e48c -->
<!-- inspected drive_fixed 20 light 40907e1938db1f233f6b138065a323434049c17ddc660afb3244fbb2a5f6e186 -->
<!-- inspected drive_fixed 20 dark d216d3fb9d3ff6e8aa306a46703d860b1056179b9494aef916cd182e5f45b487 -->
<!-- inspected drive_fixed 24 light bda80232bcda9427d6c40dd633191f5f160d6f96a6ce4b71b178cb294757be4e -->
<!-- inspected drive_fixed 24 dark 91fbeedb968695f69e53b1ec486fa1b1f0cd76ec0ca4c44e649c676c0e679afc -->
<!-- inspected drive_network 20 light 18659ae9a33bd18c05407bbc6d1e0e38c1bb436fd4e854c17cc0072894177d0b -->
<!-- inspected drive_network 20 dark cedc4e33d37e2f79d9b1a097856ca2fb358aed65b2d5047298b56b7b3d7430c1 -->
<!-- inspected drive_network 24 light aa2faeabde9b0152454ad9c51470c1f03b175c908764248945d4428f975cfd04 -->
<!-- inspected drive_network 24 dark f215f008544741a773be9ac642953061b66af4c59f3ea783d3009e07858cafd1 -->
<!-- inspected drive_optical 20 light 9c66ec5be4f3451f9b2ee77c452297ee36ec5e7600b17a312cfae1725da04f69 -->
<!-- inspected drive_optical 20 dark 5c4df64258a1600865564d8b317845bf024c4d14039377ee8ab34baa8e5ece04 -->
<!-- inspected drive_optical 24 light c14a1e10383246c29e5b161168cb8504c9c21ae8b99fb76eb11b945a835e349e -->
<!-- inspected drive_optical 24 dark 022c9cca7c2bfce0c1a7957f45b62dbb7ed91d8c443ab83a4e067c7bd07357d0 -->
<!-- inspected drive_removable 20 light 1cde7fb9e639916524f964de8ae27d0d5e591fb519017e04f56ab6930a402702 -->
<!-- inspected drive_removable 20 dark 6f15757117d111864b99ce0fcaa6d395202c38a3e964bfcc547052e45b99070f -->
<!-- inspected drive_removable 24 light 43ed70a26e5f83c5171520f1ba72d4b058d43789ba86045fdf80bc9f39c2fa03 -->
<!-- inspected drive_removable 24 dark 8960d5e5cccebae2a6072775b11f1afddd70929c2a1d73b082a77172ba6397f8 -->
<!-- inspected drive_system 20 light 2f452b285f7ddc04ab305663b581bee68c418d676fe35092e13700d8abc1dc47 -->
<!-- inspected drive_system 20 dark f8edf47d0f541988a9fbbf598f97cbdb09b2a45823add031d4dab818494a3d13 -->
<!-- inspected drive_system 24 light 3f8a0828649c96640195dd9fa664d91bbfb8bb054cea14581f2b538286a800de -->
<!-- inspected drive_system 24 dark b58eb0b846f97448ea63d52aa2793405a9a9ee4ad9d144a9fe6e6607c4abd183 -->
<!-- inspected event_viewer 20 light 638b5c3657dc4ad6bbf04b02209dc639295afce8e1629282f4cdb686b3ebf8bb -->
<!-- inspected event_viewer 20 dark 5e721d3e7800cfa73c39bd737a8603cceade58d24895448d0c64e45ec4d2c658 -->
<!-- inspected event_viewer 24 light 7cab1a54211ba3e79a7658b25567a99dcab8d308ec2507de2e8ad5ca67820efa -->
<!-- inspected event_viewer 24 dark 1382269b6664527e892343856667aee10371c81daba7437c988682ff4bc22ce0 -->
<!-- inspected exe_default 20 light f138dc81e8a5cbf02e60e4f4b1cfabd8525ea2b9cc4d86223d77ca675448cf41 -->
<!-- inspected exe_default 20 dark 063aa12c4976a7be202064dd5211071ad140c4fc3e35408a463526e7f59c19a0 -->
<!-- inspected exe_default 24 light 230d604d37c3ec290f17010631d3ba2c5f0b732d8f19de04f78c0965b1bba223 -->
<!-- inspected exe_default 24 dark 22a5810b19235caddd06edcc6ba0d95e5c94b9b7f5a9e2624fb966cb5a998fb4 -->
<!-- inspected file_archive 20 light 5d0cde5fc9f266f8c16569c365e6239bdbf50ee6eb3dba5c5aa29a0aace61c09 -->
<!-- inspected file_archive 20 dark 44eb1b226dd7b924ac70233943d0bbc152bdda1ba4d4e46883da1f27ba75c79a -->
<!-- inspected file_archive 24 light b9e03764d3ecfec53e3db3d2e8f347a72f03e89e7a4129859869cdc7870740db -->
<!-- inspected file_archive 24 dark 8cc29cee1d18512edee06996ce744eb5787900c29140dc041edb373fb3185d0e -->
<!-- inspected file_audio 20 light d5c3c6f97f4e476cb70f1e819a839ef46875b30c0136446891bd43b654d28c97 -->
<!-- inspected file_audio 20 dark e89b3e10963ff593f7c997d039c8139c52c5deccf4f380700e7bad02bf8694cb -->
<!-- inspected file_audio 24 light c90d91f7e849b16bfe88bf4120dff7cf84f20de979e582d0fc96a27c8579d539 -->
<!-- inspected file_audio 24 dark ed833dd145863d73dfdae6bba5078728a9c32dce713b6e6b0827754d35407c9c -->
<!-- inspected file_calendar 20 light c4b05d1811bde3bd6fe8cfe2c597fa60266132bded44babf7eef45b0cded5313 -->
<!-- inspected file_calendar 20 dark ae2ff58791f75222ed50c4061fe47f1e9cda36396e1ca315d10ef6fc548857de -->
<!-- inspected file_calendar 24 light 432b3b98cba54b1e5838ca1d5d22838f320357b695c4d08138217ef852327622 -->
<!-- inspected file_calendar 24 dark 4d28108a34a3c7db90eb58545d86c6d1d264cdefa3411f8b05ea298307d8916f -->
<!-- inspected file_code 20 light 32cd6e57f13b51a9e6b4d9037e0fed5c56547a3d59c9380c492e035634232a8e -->
<!-- inspected file_code 20 dark 5e5669debc6e218cf645bc78a9a403dbabf8cee8128777168968de045423ba67 -->
<!-- inspected file_code 24 light 28b07cec5545bceb98d812261861280c406771da67b6c249b1e9c9bc7fe5e115 -->
<!-- inspected file_code 24 dark 227fd81614239b346eca99ba4d2e26bd208585ba828710d04b19fc5461d5aa62 -->
<!-- inspected file_default 20 light 1e20eaf8e450e7c1111ebbfcb658580ae166f8f58260c5ea19b17b6437c8db9e -->
<!-- inspected file_default 20 dark ebd1989a944a4e5f8c8a0aa9a928dce39fe4aa9555e8d3b2376106f68fbd0b72 -->
<!-- inspected file_default 24 light 2f1bb06030a68c4c716a2c5a597a0a747f25757b4087b263643b9de940f6442d -->
<!-- inspected file_default 24 dark 379d0bdf57ef2769b9c04c7f14a2a4653b6083a658ca6a71d8f90a427d724eee -->
<!-- inspected file_disk_image 20 light 16aa659e47b489658aa1cdd320c7866a00567a7ec79e35adc7057174d412e086 -->
<!-- inspected file_disk_image 20 dark 74925fddeaf3def6f6b9a06dc0172f8cb0c0c0fb06847ab2f74e9584b4df4ddc -->
<!-- inspected file_disk_image 24 light 459d52c56b5cfdb2c4504739d00e180ff70f356db03353f27aa726a7a5aab2ed -->
<!-- inspected file_disk_image 24 dark 3affdc9429eb1b0c4752c6e382ef43ca8f79918197e3f934795f2046cb4e17df -->
<!-- inspected file_document 20 light 93f0b4c61451ec3334592c9b3a1246a8d4539adee3adb52e1e352afc63623f9a -->
<!-- inspected file_document 20 dark 1e67d9d82fa5689a70ccb2f1216d31a7c5cb6f1525c5799d015fb4e4e224d917 -->
<!-- inspected file_document 24 light f38e499cfbc0b16ef9efd3f4f7fddeca65676dd6eeba7d065e6361ecc83bcabe -->
<!-- inspected file_document 24 dark 822b5ed139cea74f18cbfee119240d73895bdd3e1e3d719cefc67b785e5495b9 -->
<!-- inspected file_email 20 light 13d3471e3bcab385f096039f6bfbfa6c069a420d43f973b04f594dc6cd0369d3 -->
<!-- inspected file_email 20 dark b23c4da66133da44f2c160836460c4fac2de343495b03ba245fb0ae963ebdcb4 -->
<!-- inspected file_email 24 light 4e50563aa4bfaabf4be64f4def788530d946b61c9dcbd1c34701457de2d6c7b4 -->
<!-- inspected file_email 24 dark 47056349030607864524e16d4c4f85018bf7cae1c469437a834e85aeca5eb775 -->
<!-- inspected file_explorer 20 light 4ea538d8dcd2b9aec09d25f23589cfe52bd348140e608c3772fd47160b2398c3 -->
<!-- inspected file_explorer 20 dark f250e3167bb57dddfd7b55c00e056034459b937686a4ac207489cffafa028e78 -->
<!-- inspected file_explorer 24 light 73b05211a4a1e1842bed4ab7a404cb476cbda7b0fcdec73636030b5307472937 -->
<!-- inspected file_explorer 24 dark 80f8cc13f144829cf323ab94b0c8b2dfdc1818e84d00514229a732a6424f5147 -->
<!-- inspected file_font 20 light 137448dfa301c1134d5e8efe63a4ccd774c82b04321147dae199fb0eadf75b73 -->
<!-- inspected file_font 20 dark a55270684ac6e0d0a06f793701037e0fadc242b2688ea4afd218a38f294c26ef -->
<!-- inspected file_font 24 light 2b28b390eb99c61cb0ed2a9159ae380b39e528ecc2948fa2d0edeb8ba9c59430 -->
<!-- inspected file_font 24 dark 039362c43184e1512193ace24d74ac907b8277af24e1140767e25c1f1b145cef -->
<!-- inspected file_image 20 light 4f6dabfd8fe6e162257e9a2cca3a27d865e7ae6cb9f8ad5b22029161659e0c9d -->
<!-- inspected file_image 20 dark 16e6c710f7cf04ffc006c5b53556dcf3a5c180ce25674b84d25941afd522714d -->
<!-- inspected file_image 24 light dc81b686b4994a8d03f90f865311d0f9532dcd677f756f00425d2d0ec960ac40 -->
<!-- inspected file_image 24 dark c428a3bd5379d2b116ae70388179cbacba19245ef3b99bb5888c1a90c7ce7b17 -->
<!-- inspected file_package 20 light e37c3a45fc208f3e045505d3fa2f3448d23fb9ca23ab1fdbd9bce211c1587012 -->
<!-- inspected file_package 20 dark a5b3b17cf30810724eef0e4fc9350f0a47e4e780ad277aa9193af4cbd0555c71 -->
<!-- inspected file_package 24 light e50e372e99c892888634df21344c8a0633f9f75d4fd2eefd88a534fa886dbfa9 -->
<!-- inspected file_package 24 dark ac8db14222b77e51a3f26a4181e35ff6346a3e693ad35fe6f640b8db8e57677b -->
<!-- inspected file_pdf 20 light b6117ce231174e440d2053dd96c4b6e4b28fa2fd680ac845b383fa3e4c257538 -->
<!-- inspected file_pdf 20 dark e2bf66d05bf5f64d95d65e16bb4a3b97c4c71424df7e510e116532ce3beb3b33 -->
<!-- inspected file_pdf 24 light 1aeea26960c244f7a76b11afb6ec2ba697cd5a7ff8319a45b7aa563c305a84a5 -->
<!-- inspected file_pdf 24 dark d0a72961af0ef2c48b4b253fd85795f57fda8fa0089e79fecc971b716b0de3c9 -->
<!-- inspected file_recovery 20 light 25cc888ea2922c117cff6c1e96f9fc91f59f077ad7731cb921557bbb5ecc70b4 -->
<!-- inspected file_recovery 20 dark f6851c2d2199f69ef70f3179d432056aff94b9938b1a572e2ffbcab02fe0a4f9 -->
<!-- inspected file_recovery 24 light bb57815ff9c75c08dde1d1c5a5e44ca355bb251fa89e5ac4928852d89a532d70 -->
<!-- inspected file_recovery 24 dark eac188ab73cdea197befc9d12f8b3821b147fda453d256ea4dab81e5f3231dce -->
<!-- inspected file_video 20 light 1175192f503627f76dddbc64d51e680448be87eed3e387ce255e4ba896a68f3b -->
<!-- inspected file_video 20 dark 9d12ed6abaf8f120da59cebf357b0fa2e248e69af50bd9f7975b828e785a0da6 -->
<!-- inspected file_video 24 light 8f965977f3f20660b4d559fceddd0f3ee4332ae64c886acf2ca115477d42b98e -->
<!-- inspected file_video 24 dark 793bd0cc876eefc735e8bd5e1faa9634a2acca397e3a9b4414d7c708412a0107 -->
<!-- inspected folder_closed 20 light a17766dc39b3bebfd12a62f7f1a8d58e68b64182da5e66a94b84264d2c072e17 -->
<!-- inspected folder_closed 20 dark fdf831036101486660d37620e852bdaf87fce433d04dff8e72fe7b8a159cf41d -->
<!-- inspected folder_closed 24 light 5d0a5de532d4d931bf6f26b7c69695b7fc3030adfa6e5f48e2d9a438e22de411 -->
<!-- inspected folder_closed 24 dark 28a26bb1bc4b27a1524006d38c6080a7eaea7682c88324b6312a9b373626b44a -->
<!-- inspected folder_desktop 20 light 01fab2692d5568ddf9cea6604588d1e4ac4994b21ef40cd41cc4b2e23ac07e20 -->
<!-- inspected folder_desktop 20 dark 25b51ff9084c3fd1e41bccf5a1159f37d7adfdc221057790b36ca4c4779e616f -->
<!-- inspected folder_desktop 24 light c4ccccdeec8438291067c7c7567e232fb0f2b9071803ffc2580814bc1beeaa87 -->
<!-- inspected folder_desktop 24 dark 0bcc451188007af96e5ddbbdd3b2faf3bf4262013e17287bb0e75f5d78f26b77 -->
<!-- inspected folder_documents 20 light 724ecbe89bae3f91eb5e746dec0e8ab2bc5804918089df6e05586ea4c79d520d -->
<!-- inspected folder_documents 20 dark 382fbcccbddedd9458be4fad875b124cb89b3cc72b71b1a7d5be22d32dfd684e -->
<!-- inspected folder_documents 24 light 44a236cb8f5419c3dd542394b770a7d3f8401b899d0f16b818cec0db9f7fa9fd -->
<!-- inspected folder_documents 24 dark d2cf0fe9bd8315d868de3ff09735ec98d1377c489c42a2ad8b31c66391877060 -->
<!-- inspected folder_downloads 20 light ab6fe36d5d6fa97f901f69705fe6fd19610b827a0bd99623e0d30c9142f3ab20 -->
<!-- inspected folder_downloads 20 dark efa2e14ae9f4dbe2420c66b9360834d3be32b1e5116cf4e97111037c6c554e2e -->
<!-- inspected folder_downloads 24 light b41d9c3b90b565c72e3f98abe6f1d8304c054041a960810f07c9b92f89bb2bf6 -->
<!-- inspected folder_downloads 24 dark bb0b3b9b26a1a99a6c45b689fc721d089d6782486c260c5ca04a95674b695384 -->
<!-- inspected folder_libraries 20 light 53212f6ec3d37e3de8eba1108c9760b1980323e3ec4ece37751322cf4289a046 -->
<!-- inspected folder_libraries 20 dark c276188ae26f694dc62c711296f5392461b52b425071fe3af71739b94ca2b610 -->
<!-- inspected folder_libraries 24 light fd712afca918fabb5e594465d8f56db3b19295eddcfcd14e3a321e25b515c477 -->
<!-- inspected folder_libraries 24 dark 75956bbc8d43ed33f38775e1c84a9f64b52b12594a6c626ca291aad4664aebe4 -->
<!-- inspected folder_music 20 light 695822954971ca6a55e814b81750d2144f0067a6342a1034ef459b5a648f30e4 -->
<!-- inspected folder_music 20 dark a6352154134c0c2459b0cbb477f07965c7116d8a9d117a5989b81fc160deebde -->
<!-- inspected folder_music 24 light 748e12fc3c5b37ecae3d4165a13354b22301a599d94c64b1ad5529e06e41bae7 -->
<!-- inspected folder_music 24 dark 80b0f37fec15afdc3a27b8895d2e37d70694a4e5d5994d8c85afe310e32af013 -->
<!-- inspected folder_open 20 light 27f2c66d56bd9f9558f88eb5f5c3837849b3a7f16d87757519fdecf7f2a90fe6 -->
<!-- inspected folder_open 20 dark 2b05a4e2690e108ae281c401d4dbfce6c5b99b65c20532ac5bbad25796372abe -->
<!-- inspected folder_open 24 light 29d9570526bf2341f9a2886a6e9549c07ba66a444c2ba5cfd9ba9212c74e8492 -->
<!-- inspected folder_open 24 dark 18ed6282e2a79c0b88160e4dfda546582582ed7762053a2543116b643007b46c -->
<!-- inspected folder_pictures 20 light 433b75ed79731d2262a55c6bfc77b778a900e9b8402a68393126519e4832d793 -->
<!-- inspected folder_pictures 20 dark 988b8311a114b7f3b8d56dfaaa2d072de31afa81db6d5ce5b051093404dadb85 -->
<!-- inspected folder_pictures 24 light 9bd96e60b374d4f5d8c195832a5ade34f7d383f9960a3e977b6bde348769deef -->
<!-- inspected folder_pictures 24 dark e086c8800f09e4caffaed9fae05383bf3b1ca528249f473e024b3a048e25c20b -->
<!-- inspected folder_screenshots 20 light 9fa03ae0702038a5915240b2c11bb41ff1e8f134ff3eca4a8853c16d5fb3aca2 -->
<!-- inspected folder_screenshots 20 dark 9d160b3db3523819d55b05dc3abe90d570c9ceeaabb2bbf3362cf954861a14b1 -->
<!-- inspected folder_screenshots 24 light bef951f498ddb041172822a8fb75010a35ddd41576f3d6013efd5651a3bd9e07 -->
<!-- inspected folder_screenshots 24 dark 8b9e466c1f741f039c67ba7ce7d02ed602b9ed61697ed79910a381f33d037838 -->
<!-- inspected folder_videos 20 light 1017b6acc3c98350e40ca8c802f4c14a66e61e6ac4dfb329da59d87407b29afd -->
<!-- inspected folder_videos 20 dark 68d14e6fb7cd503c53d3f8aa8c2a0a856347ec7e29a5f32d1a17ebc750afd91f -->
<!-- inspected folder_videos 24 light 6e6abd06a2698c40b1dfbdfd9037412bde5e140b11cdc999bd015989049ec2ed -->
<!-- inspected folder_videos 24 dark c59dc98a26d53f590c5e931508f3d4d8a2fe992b677ac2c4cf649362b5f2d835 -->
<!-- inspected gallery 20 light 31dd04d15aae81443fbc6e6875342171ad3d292ae17ff81b6a1d0b8e1ffc66c5 -->
<!-- inspected gallery 20 dark 76a824852c4823247f73290a07a6e9189cb74b0306c7e64aff7fc7e34bb536ac -->
<!-- inspected gallery 24 light 549a1d5d344fb40935c00c20e97605250d90f02406951c3527b0070a635c430d -->
<!-- inspected gallery 24 dark e95bd3b5f577c9032bb942dc8ee78101907e338d11d97291db7ac8f8d46fec5e -->
<!-- inspected home 20 light a9dd530fdff3b69d3b7fae6c82a0212b76da6009dbe1013b66f5d3ecae2829bd -->
<!-- inspected home 20 dark 3c2ab4fa3d946c4347072d0ba3bd4804f52c66e83b3eca6748d72ed81a6aae0e -->
<!-- inspected home 24 light 151ea280fee1bc6dce9162e7a96d35aaaf528590e0ef3c57fd1850e34f1f0ad5 -->
<!-- inspected home 24 dark fc55b92e7c0256095c167e95a71cfd7c3257b3090b06f80a616efee22f465e14 -->
<!-- inspected installer 20 light 5207282a373c311e445f0843d77d721bbdd02357e30bb4d975d09175631e96e5 -->
<!-- inspected installer 20 dark 49b62bf8c0d3ac1a91992e84ac0ad7aae26e998dfd962a4964ea9db16c742f99 -->
<!-- inspected installer 24 light 34d46e1628b90c8a947b8499dfe993e8ea9b0fbe16ba2a331bae97c5de98257d -->
<!-- inspected installer 24 dark f06102a4435ca50bc0fe8012caa06a76a3afb10ba370e9648537058d41fb3913 -->
<!-- inspected live_captions 20 light 9ba1da2ac7c20aec98a74a1cf742afe48d7fff13ced9dd31a182f94d2bb31ca0 -->
<!-- inspected live_captions 20 dark 1f2b9c17f24777602897acce3f48f506175efd84848b60fac4ccf38ebc6b64e1 -->
<!-- inspected live_captions 24 light 20126df02d5596ab1bf5472f5668a2efcbe4e7f482871dedd742c18768c446f0 -->
<!-- inspected live_captions 24 dark a79abf65fe93c81dc5f2cf88babc11923c2e92b46657fe78e3e864186fae4828 -->
<!-- inspected narrator 20 light 7a051a3ee4d55d7b1dbf66d098428998ef0524cd8611e017bb6622a41227cc14 -->
<!-- inspected narrator 20 dark 45581f536886c375934eea6d847ddb188fae8f0be71ce22cbeeefbb03abaa4f2 -->
<!-- inspected narrator 24 light 41ed4d7224674d99533c2080605f4e097e2c8498df4f415e104a598858c33594 -->
<!-- inspected narrator 24 dark 8042e73588fa450d175533719665f72852ff9f8560ab0535f5fa6e6f759afba1 -->
<!-- inspected network 20 light fb7281af8f586770a79d0a2e63f30097f840efe46e1b7e770203f7a9b43082d3 -->
<!-- inspected network 20 dark 4fd7fcc622a688bf419547aea1cca86a45b02516c3d63491ae5d641e7d470cb5 -->
<!-- inspected network 24 light 553cfdadc8a0e696130c9597cb7647ef8966e80aaf839c5c00e45ba0671de43a -->
<!-- inspected network 24 dark d30f98e8d13446cff6ac5586fd9abfc7200a0a34c3c5bb55d529d2f68d0533fc -->
<!-- inspected network_computer 20 light ee96e21619672f1667ad02e0a62a8c054a7d9444cfe883ad6f9c083af5501799 -->
<!-- inspected network_computer 20 dark 3416fbe19413e0b1d215fd9aa59a6700a7e367c5e3f657e80ce475e63c94d7e5 -->
<!-- inspected network_computer 24 light 9e407a010fa9f3a944c68bae973d225c93262d89e7f53256403f7106f560c211 -->
<!-- inspected network_computer 24 dark d366153e2237130464c692a5515893e5e76f1a9a303c10c1c065cea52bdbd636 -->
<!-- inspected network_share 20 light 0d1139dc2560ae2478c06903410d55e92469f5b196448f1066db68ddf02f2fe3 -->
<!-- inspected network_share 20 dark 661af841350d48ffe20391da4bd9dfa0a0f0b14af40a144488a74d094036eb94 -->
<!-- inspected network_share 24 light a2fe8094479c44cc368229622d6c2394562d8dba7ca2d74b401566b8d2f2632a -->
<!-- inspected network_share 24 dark 7a41bd8fb8aa99a6103bf32381acf249fc4ca46c8ae25119bd1491ae34c1b0f3 -->
<!-- inspected obbrowse 20 light a07c213f6f43803f94ea3493b94e6c0033e85d500dfe7fcdc8821e3c605c3895 -->
<!-- inspected obbrowse 20 dark 00fcedaf9f43bb1be0169f239a2dc64467ea6d0ee8aa7ce3485fd2f3b4bf5212 -->
<!-- inspected obbrowse 24 light 65893e0eab3cb0a06fd39edc2f8a735e6ddf6d1920bb1b9f87683619e117b6a2 -->
<!-- inspected obbrowse 24 dark 4e60b0c5c8001fd060636a0b2e45d86ff28ac0899468f11b29a9e5376986263b -->
<!-- inspected optimize_drives 20 light 9cda420e34ec1dfd66b3df0afaf0cb33122ca8b13bb1f92aba16591c84294eb6 -->
<!-- inspected optimize_drives 20 dark cfc27a0d188e4484c483ea83443335221727180056460b4b92041e750936502f -->
<!-- inspected optimize_drives 24 light 802c1f1a4f0af9edd49b45ba268decff96acd43e5c56aef9cdf5287e8de7b53d -->
<!-- inspected optimize_drives 24 dark fdfca707b015474692302e66cc74a045174393090ced418ff49b2d6dbd819860 -->
<!-- inspected recycle_bin_empty 20 light ec9d858a8fea1cabf64098ddb2c8a7b24c9591a2807098c35eced5d33fc886eb -->
<!-- inspected recycle_bin_empty 20 dark a1d19b3e807d26adff1a022d2df74da5d04c024f3cd80873a1597827a91a0f9b -->
<!-- inspected recycle_bin_empty 24 light 0c11f0631f7c0473d5e4ace91f50973ed5b43f42cb6d40e999b516f88697dc7d -->
<!-- inspected recycle_bin_empty 24 dark cb3824a0d5295b8810da2c2c031ac15188cde338b0243f06cafece1e08a86650 -->
<!-- inspected recycle_bin_full 20 light be6d7ed2c0aae7f3d890906a635dc01ea54665f2fe37926ccc41a9194ab78cb8 -->
<!-- inspected recycle_bin_full 20 dark 9a957e4af5ad987085173a62873a5e1e579e5cf2c9016bbde1047837e394f2fc -->
<!-- inspected recycle_bin_full 24 light f03afbf14f7ae8f049c7ce016854a9f92a519bcb002a1d3d2be1dd4a8d1d6494 -->
<!-- inspected recycle_bin_full 24 dark 331b93d47e4db02065064c9f11440758005127dd36422e75f8a5c9b9f88c4389 -->
<!-- inspected registry_editor 20 light 79dd187f3c74150fcebf2b004acc19e88780b82ce0974cba494767aa73e4c329 -->
<!-- inspected registry_editor 20 dark f6a5d20344ebd31615bcf13ea2423b4460bac8a3183c80e4c6ee153af3a098a0 -->
<!-- inspected registry_editor 24 light 798400700941bf508bc343a7cdb0b77e813c0c5e70f8877e3a27eabc69351a66 -->
<!-- inspected registry_editor 24 dark 3fbd845903cd309deaf9b447e81f825e4ad1d3827e112f0e72dceaebf1645eb6 -->
<!-- inspected resource_monitor 20 light efcb0afec27d63834b2aa5592203a3b097eb4a8af3870ce3061b897cf7b685bb -->
<!-- inspected resource_monitor 20 dark 814df6d6f713f2a14e0f38de89430bd85ed929470393f3279227d031ea1e0422 -->
<!-- inspected resource_monitor 24 light 75a1d9ea62fc40a5eaee88b0caec0ec277dffd8e12c5c5d353226993ac333880 -->
<!-- inspected resource_monitor 24 dark ad8f40b767dad7d0478f147f81fda61f9cf5dec3524fb5f95cb5857ba051a07f -->
<!-- inspected security 20 light d0c4130feb87f519f2a5e6937c55113be3bf760c5d694e4f21297b06798b379d -->
<!-- inspected security 20 dark 7c5c99c8a89d6071957370ba19917988a877c9d68c5350c296750043ff20d3a6 -->
<!-- inspected security 24 light 47a5a3a03b587d1b899c2f0cea95121742bdbdc44c301beb3d73d69ff7de27a2 -->
<!-- inspected security 24 dark 562035017067f93b68da4aade53c657d3ca3de8164580c6c658755f36971d5b9 -->
<!-- inspected services 20 light b25cb5c793f269e1dd8b47270623c36b0f0811277e74ccd85645bdb2290e1019 -->
<!-- inspected services 20 dark fb35083a7ecabb7fad77d9a79daf4eac53a0468a3aa8014363232a3bcadf679d -->
<!-- inspected services 24 light 8e756fcd9d47e03a3bbad7bb21245de6c8ea42987049b9d53c9401c2bf3f6472 -->
<!-- inspected services 24 dark c8e7f6f4651e552eecc253e37e98df95c9ba5183661df23e5d112b2717b3d0e8 -->
<!-- inspected settings 20 light b7f09ece3b9b7d44c29bdb28d4dcc01cac6f251151077bb4e9c1297fa99b9c6c -->
<!-- inspected settings 20 dark 3df55a35ea1680ba0a8a3bac08c58974f119f13ce2c5224100e31f801c95a2de -->
<!-- inspected settings 24 light edd01af02f7520bf3a637b5c9fdaf3a4fa744ceb9ac6ed9c619bda7f0e78863d -->
<!-- inspected settings 24 dark c6d981cb544de88d15c4e21121ec364459434a045b8dbeea74b454b893662f01 -->
<!-- inspected settings_accessibility 20 light 3aa85c4c4fab418e6ce7a588b94d59b0a3bb328d521d0fa3e56e5609fa4317ce -->
<!-- inspected settings_accessibility 20 dark ee139f24de32fcb37791e2a783661a2ae98183ade53efc241f5b3bb9ac72cdb5 -->
<!-- inspected settings_accessibility 24 light 21c4111602e5c31d0ae36575c9dec9961f10eb03b70bbd2e6b8df1fe93ef8974 -->
<!-- inspected settings_accessibility 24 dark 43e75fd1891cb5cc1132cafc1c1df74b9e35ba64bb97c58f75843a100ba4ce33 -->
<!-- inspected settings_accounts 20 light bc30ec21222cb8edc4f0465f826c2f07cdc2266113dd355b053a8f0fb85dd56d -->
<!-- inspected settings_accounts 20 dark 3d296c015aa08d8f7dcffd973223de0e2d59d78430879218792045fc8652b0a5 -->
<!-- inspected settings_accounts 24 light 86f0de5ba8c0d65d781b637a2fc5d8ee4ea719c2e68c40d993b9cd34b541bda3 -->
<!-- inspected settings_accounts 24 dark 595e5323f4d9f3d51df24959542455bfb41a5702391a5ef169a30c36cc875d9a -->
<!-- inspected settings_apps 20 light 3c792306f2c77449a0a17a4365514b9a32e86c8fa7ff24d66508b203af70f128 -->
<!-- inspected settings_apps 20 dark 1536dc6947c4b1f5f6e6f7b667772547bebc2e7a7f954522c600a778e2e84c52 -->
<!-- inspected settings_apps 24 light 16d0f1b6727d44bcca59bed5150657631d1b0a7a5946c8a17e830d5f0c61e292 -->
<!-- inspected settings_apps 24 dark aa55e4bb62823bd86ec683461b454117ddf33dfe8b550a4fcc3a6b6529f080ba -->
<!-- inspected settings_devices 20 light b5b5710d20c5d22058dbc331a71a3dc373ad2b78cf05a25e6da9435ed9dbfe4e -->
<!-- inspected settings_devices 20 dark c79f4cb14af8623d753f04c06f59bba5d9d29cd4ce56792fdb281ef4995826c4 -->
<!-- inspected settings_devices 24 light e790e0c27f6501a44e383b45ae8680a68961384e482627e3a47cc7c20940b5d9 -->
<!-- inspected settings_devices 24 dark e543086c17f4f75331ccfdfde803f25a64b9f9a63be19e00970bcd7238a7f287 -->
<!-- inspected settings_gaming 20 light db738c3562ac9c23c85bf97bd432c579d7600a3b79a3edab9b93d65c3d5ab0a8 -->
<!-- inspected settings_gaming 20 dark 387b1e0de64c3eb246feba3f8d2d24384cea19a57868c1f16fcbf256f4107d87 -->
<!-- inspected settings_gaming 24 light 43add3153aba1df137cfd6514f00d7479649d5f52de5e8cb16a3dd531c0bfcd7 -->
<!-- inspected settings_gaming 24 dark e07f2a57ba22161d7c95825bb0bf80ea26ce33ca5429a59c8238797ae59978ac -->
<!-- inspected settings_network 20 light 0dd16d87768749cc68e793071e805161c7408b96b9eff484b9a94390b6e4a54f -->
<!-- inspected settings_network 20 dark 61d3fda69fca61122872b93831d7b112c30cec7371c3a305ab2226297d535e92 -->
<!-- inspected settings_network 24 light da03c62e179a8b4374b2332360c4ea298480d37e9c6713f0a55b92b93cbe268b -->
<!-- inspected settings_network 24 dark ebe2b2b9cde2c52c5fb824faa14eba2360d5ea125508c73a8014974131763851 -->
<!-- inspected settings_personalization 20 light 1feb0ca3c4b6ec2e5be59efc0b663dc02448ddfa150f17023cd1c564ed3c0ce8 -->
<!-- inspected settings_personalization 20 dark fd7b9d231e14b77b9b39807fd65f95acaff1a678ef499d83afc77523f55df412 -->
<!-- inspected settings_personalization 24 light 25499790f101f06496b472e413973b8c728f005288da16d3b6e7c31d10c54410 -->
<!-- inspected settings_personalization 24 dark 8701240b749fcc77460bb481a2d1e5b65decdedda11ff3c2709f3d9092ad516b -->
<!-- inspected settings_privacy_security 20 light 91751681aec182ba9dfcefce2fb6328fdcb694316f7c42ec6651ab8aa9f4c0ca -->
<!-- inspected settings_privacy_security 20 dark 39d94f920794f3ce068a682d5c277c08f216abe1d86293459cfa1d4fa4248db4 -->
<!-- inspected settings_privacy_security 24 light 3bf694f6887c0ddcbb6be1085728cc0fe28758ff37abe06c5bc1a9fa67071630 -->
<!-- inspected settings_privacy_security 24 dark 1de51e70c5020b686dadfe0c787dbfda06fb77d0fc1c548d9ec2db0cc7088fc2 -->
<!-- inspected settings_system 20 light 87f10211c4cb8247e24dcfc7bcbbd4b2b38bfc1c2810eebea0944da081f05b24 -->
<!-- inspected settings_system 20 dark 9608a42d2c8c4097189f9021218ae6ad35e27a8923d5dfb8189f35f1402ffd12 -->
<!-- inspected settings_system 24 light 38b771b69a2913482d740d5f2c07a99589c4dafd1772c36fea16631c6696a5c4 -->
<!-- inspected settings_system 24 dark 13fb818fd20fa72cbcadc30364e0581a4bb42f6ab2deeed4969f3cc9b4921433 -->
<!-- inspected settings_time_language 20 light fd37e977974934599dd624878e9792b64ae7a331ee2f66b8eee7d0dc6f857235 -->
<!-- inspected settings_time_language 20 dark 5574adeaea09cba6373cd3e977355951a52161c9eaffdce5a7d0edc29e44f3f8 -->
<!-- inspected settings_time_language 24 light 83a3eee585a7158f468baf845ad71668ae214f246a538375b6976e45037149d0 -->
<!-- inspected settings_time_language 24 dark ac8b6e10b184e7a36293c94d31dcb1a4e2ab856d1808152793f9a777e496c822 -->
<!-- inspected settings_update 20 light 5ae5bdfefa256e5a2015d697c818312a25795e3b32d2ea2c23783a7c85fec573 -->
<!-- inspected settings_update 20 dark bd74ae6cb1c4ead7bcf4b9fa6ec44aef14215a4feeb9b42009ccc2ce25370bb6 -->
<!-- inspected settings_update 24 light 87cc8645798c455c1413fecfda0479421fb9b3fa3a4d13ae04a88e7e629eb5f5 -->
<!-- inspected settings_update 24 dark 9a70adf1dd62c56da6a90cca295fecdfaa5670f65d046c47c52db6ce9c1a3f03 -->
<!-- inspected snapshot_manager 20 light 37d83fb29695ab54d135044399691398614c05a32640b526e526c3dc5b7294fd -->
<!-- inspected snapshot_manager 20 dark 4aa292a37c3d60dd66ed9c197307b28d38ac8fc17e0cb5e10b9aeae0aefcaf60 -->
<!-- inspected snapshot_manager 24 light 3d4d560077d349ac91ffe07d95a905706166ae8a1024c742827b7e8a9a7764a3 -->
<!-- inspected snapshot_manager 24 dark 9dc46ded8114f5292bc8f73acbbedd96dcdda58d0c2568bf137fe01713756325 -->
<!-- inspected start 20 light aed18349c39c1133508d55afb0ff51ced95e8547f942aa5cda462cc9dd7d72dc -->
<!-- inspected start 20 dark b203d45b9207fda7a5195106b6f34af0f12e187f5f8a17523b44b3e0ee8b2096 -->
<!-- inspected start 24 light 0820dd3f92cba7547949b8bb080e230b0e3437833ee712bbc1f806452091264f -->
<!-- inspected start 24 dark b5ea789fa0f0decc5fe7b64e6ea409c05f75e50904f15c6053c3870eb37d489c -->
<!-- inspected store 20 light 73296c3e4214af524db3c04c30c9c41b92bc589ed344be277345842a8ce2a6ee -->
<!-- inspected store 20 dark a768754aa7d38fcd12ab2dba028de0ecfdd95a9565f99a1c7c89b611b82d0a38 -->
<!-- inspected store 24 light 6b774cd9ca8605f587608837d444f09b88574f1bb3dbbcc2a0693e5d463f02af -->
<!-- inspected store 24 dark 8d2ef47801f6098814282ab701e69e2cbd7a7d2823bdd8209b70e304a2aeffa4 -->
<!-- inspected system_information 20 light 11686eddc3bf74b0542a6f6411c6f604a5c38ad7b3db4191f6295e6105cf15f9 -->
<!-- inspected system_information 20 dark 6b4d33f7c9d54bf8a5ea3bde7df67c2d9ef9c5892bc45a0cad832c50af6762b7 -->
<!-- inspected system_information 24 light 9ad47699afbfbd5ed009e5be3a88a1203636ef03067a85a6b8c72d9471c5760d -->
<!-- inspected system_information 24 dark 11c79a56d229046bf93c8c4378a238102b1861e1a9782ab788576f14b8cb1b6a -->
<!-- inspected task_manager 20 light 3e59a0a71fb2712a46eb7a65cb94cdb0d4b5ffeed3cbeabe274330323aa7e605 -->
<!-- inspected task_manager 20 dark 78efbc698055e8b6155e85eb95440b9c00e35d2072e45afbb98a13f5085d3e91 -->
<!-- inspected task_manager 24 light 108ac2e73c33402117aed27a628b4bdf2824b20ec0b8451f94206a3eb8388935 -->
<!-- inspected task_manager 24 dark 7d34a3c0ad3915ffee71d7ebcaf8e7ddd79a00df0703af65b0f7ed743e40cdac -->
<!-- inspected task_scheduler 20 light 9db7d42e9c7886e39894b1444bd19ce451019e14eeca5abc10aebd4fceff5500 -->
<!-- inspected task_scheduler 20 dark 098e64a44325679e4f8ee01b1cad22feeb395516516bea9d1465cb73d8af0458 -->
<!-- inspected task_scheduler 24 light d30785277f6f2d34417c0f19a8e3271308bb4d7dbd2c88d0c571914edf7cb60f -->
<!-- inspected task_scheduler 24 dark f5f1506ee244decff4c83d9791d56a7b05f238ff4454711facb770f000887694 -->
<!-- inspected terminal 20 light 895782dce98a2168be26620979703e628ba5e2074d3ed179ebe3d17b33acb643 -->
<!-- inspected terminal 20 dark 60de64925da2a931ac95560a0dab6088383841e91f064c8cddf9097fa8b59561 -->
<!-- inspected terminal 24 light 13576cb9b7c6d04984aab08a6566b2c1317166ef9ac0ff8e6cf9acf1586ddf10 -->
<!-- inspected terminal 24 dark 08392a359351c0fa5ff040d96a30002cee6a6de566b799555df7623e703013d4 -->
<!-- inspected text_file 20 light 04d96dd52c46167f57a14917af0056ddc230fb45abd9186e8042dd47346d80f7 -->
<!-- inspected text_file 20 dark a084fb91705c477c0a0ad95eab50138ec663d87d0b9ecd716b966f61b634e09f -->
<!-- inspected text_file 24 light 9139d6d8a191e5c118a3b3fe8116fa113dd5389c86eb2142f6bfc3c7ffbd6e1d -->
<!-- inspected text_file 24 dark 4ac60b93e1de9d741db48901dee4e771736e6a8b5102483c6c82a05efdacdb5b -->
<!-- inspected user_avatar_default 20 light 9d586b8f80b89684ad25bd698cecd32278d83549ec6fbe13deede3a36a25de39 -->
<!-- inspected user_avatar_default 20 dark 5be4fde28f6b970b692958b7ab5d2443d077429d9bed7bc890ff7a7552dcd23b -->
<!-- inspected user_avatar_default 24 light 5016330ee1ce5a08dd91dd99e3f29ed1ed8ff2aac7f3a4d909561dd104f24223 -->
<!-- inspected user_avatar_default 24 dark 278e0ee719dcf1070489ccb09bdfafa02d4f0e58d559361b61fb9eb99be6a51c -->
<!-- inspected user_folder 20 light 2f8e3127f621d300031428e26ce26f36c146d6d1389d29a3ba90c37e85e10014 -->
<!-- inspected user_folder 20 dark 7f2b528630914dab5fa307044bb58d4a9da978195a27064d727e07507d3d5bd9 -->
<!-- inspected user_folder 24 light 1e79649a2b9c43e7041ce7abb183cbe35c8651b4b1fa721ee69fcd41ebe276dc -->
<!-- inspected user_folder 24 dark 3e98a2ff02148b2820507f7a4e9e650afe999f31177c511ba25bedf3f252ae0c -->
<!-- inspected voice_access 20 light 10617d8a4aca72489de91f1e15a08b8f2993cc3bd0c3d177fa779edc20c9472b -->
<!-- inspected voice_access 20 dark a1bf2b5d3046e6aeae6a1ae30f337c688bd223a6e6b0eb9165b1f0bd95cb8838 -->
<!-- inspected voice_access 24 light 4c56a65e916a8aa3ba943b78000943fd4f31247a5a4a64b2db4ff98af5fd7778 -->
<!-- inspected voice_access 24 dark 6e7d7c05743c9aea3ad121915d79c3dc3363bbabe70d9538a19db30e6205adca -->
<!-- inspected widgets 20 light 7525ad8ca5125b7a6bce57a7d38e0c23e53c241a7043dba3f10f985425e0ee96 -->
<!-- inspected widgets 20 dark 7b17af10d7054ffe68ff1f6b433176ed8feed6b82620bc66c14536df47bc158f -->
<!-- inspected widgets 24 light 5ed19f8050375a24ea5e2e26a0d00e2eb4011017b47e8321e8c886e203d76859 -->
<!-- inspected widgets 24 dark 84abd6f8ef71040b19e5e5ed51470ad7a0798305f146aa6bdf0a270af9618478 -->
<!-- inspected windows_tools 20 light 994d54cab15ccb8eac014b59212e78f5130817c5802f6c921ae9e08b45720710 -->
<!-- inspected windows_tools 20 dark 7b2214cfd46e6ae2f89290c78fefbafd108151a066325bc075154e4582f09d6f -->
<!-- inspected windows_tools 24 light e07bb2096c7af8caf2f0fa6789eadd2a1a1a17f373fa20dafbe9b5a611f13968 -->
<!-- inspected windows_tools 24 dark 3065cd455e0dcda503efbdfa463b1c00b89f9c0df247d7bf9a836d59faea7937 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
