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

Measurement SHA-256 `99861529b8e77c7ac8862009ed4b8c7700282283863327b8185f2d9364511927`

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
- computer_management | 24 px | light pass | Cog hole remains open | dark pass | Lower corner still shows spokes | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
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
- drive_removable | 24 px | light pass | Blue body clears metal tip | dark pass | Two contacts read on plug | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- drive_system | 20 px | light pass | Blue inset marks left side | dark pass | Green lamp clear at right | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- drive_system | 24 px | light pass | Blue square holds open centre | dark pass | Ribbon sits above dark slot | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- event_viewer | 20 px | light pass | Warning triangle clears dots | dark pass | Yellow base anchors list | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- event_viewer | 24 px | light pass | Exclamation stem visible | dark pass | Orange warning clear of blue bullets | light clear separate visible matches normal offset edge-contained | dark clear separate visible matches normal offset edge-contained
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
- services | 24 px | light pass | Gear teeth clear right edge | dark pass | Dark hub contrasts with rows | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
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
- terminal | 24 px | light pass | Short baseline clear of chevron | dark pass | Cyan elements stay separate | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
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
- windows_tools | 24 px | light pass | Jaw stays open above shaft | dark pass | Cog teeth clear of wrench | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside

<!-- inspected camera 20 light 30c9148ba2b7dfed92dfa1f270ccaa0864ce389f0b08418a6ed73ee6eddb932c -->
<!-- inspected camera 20 dark 52389a144371ea48480a1e04e11cc75a3e29f9e7ae5368051e6471879d73097f -->
<!-- inspected camera 24 light afe5fad83b6109fb514f1d0257fa7ee1849acf554a9ac1f5d4d5534f8987c293 -->
<!-- inspected camera 24 dark 681f75a2f809a3e56351fd3587fc2497b3bbafa24c26a9618ecd72b49e1617e7 -->
<!-- inspected cloud_files 20 light 90f57c676267e6416bf510c29012430add9277d8bfd54f69411fd060f5943f1a -->
<!-- inspected cloud_files 20 dark d8d5bb1e4810adc5d18979a1f915339c907453299c6a05f55ce0c32f7e916fb9 -->
<!-- inspected cloud_files 24 light bea7ecc089d572ddae79165e9224efc981ad5794f2e85eb297800fe4fb72ed82 -->
<!-- inspected cloud_files 24 dark d6bc2df4bdecf1d83464f9bfd846b9a971beed4c21cdb0a25bf6db6e40ee70ba -->
<!-- inspected computer 20 light 38a1c58b37db320b8c0e830e257f3b2b27c882f4d8d1eefb9db183c69f1a7672 -->
<!-- inspected computer 20 dark fcc2eaf212989db622f89721296e3f0c948c09a51a921fb6baf02677cac566bf -->
<!-- inspected computer 24 light f713860a38c89679cf3decdced3671987ae499d379953618b4c756ac64d3d469 -->
<!-- inspected computer 24 dark e79576ef1cb81d80868277b9adfe699feb3c02e08f8679e52c74b858d67f90f3 -->
<!-- inspected computer_management 20 light 2e0f269e2433a628c197cbe509d56d4ac855cfd0ac3c4fdb6f049e8138efd476 -->
<!-- inspected computer_management 20 dark 6658576c33963bf3cae966e6bba7fe1d8a684f5b438b72fe0ccc7fcdaf0e824e -->
<!-- inspected computer_management 24 light aaa02b9d5d71c64c28988468be46ee60bd9959eb70e141f7722237fb0e119de0 -->
<!-- inspected computer_management 24 dark c079afb5327014694608f87b3a73d9ecd83dd2a780f71460e1e65a4fc542ff83 -->
<!-- inspected control_panel 20 light 643e1286b105a3bbc00838a4db35cb7f7fd2b40014e286e7d388d6070da8cd95 -->
<!-- inspected control_panel 20 dark ccb9ae506a16106ba632e446e271ac8b260142365bed007ed81f2f081e450027 -->
<!-- inspected control_panel 24 light cf8b416c2c2807b4b4d9fdf2367fef5c62ba85a366492311c4fd653055c4db1c -->
<!-- inspected control_panel 24 dark 016864896862b66b356de2ec3322648b0616de625f4edfbecc159efc18c7960d -->
<!-- inspected device_camera 20 light a8003e71962cbc1db3121de1cebfe8cd57dc70e9d19a13fd8b8a9361b2acd4fd -->
<!-- inspected device_camera 20 dark 0da113c3af43811e550034b9ad2bcaa1b8f071ed76081a36d8da377f7889ca48 -->
<!-- inspected device_camera 24 light 6d0ae59d981457076779cb990d1b5e06f6f50cf2b134332287d2544f4daa6b58 -->
<!-- inspected device_camera 24 dark 876cffb39f20564be8880c89ff9c296b69bf1e522edad59285b6d9cbd40acb59 -->
<!-- inspected device_generic 20 light 3342e51ddb1435cf1ef2127910386ba6bf740434288e8b161cfe2a701e5452ce -->
<!-- inspected device_generic 20 dark 8e36ed3e856a8f96285003f521bbcd2542a9369db0256cd4061a56a436d9ca8a -->
<!-- inspected device_generic 24 light 9ef1a24803d150e369edec4c1d5494e80c517fcb1959296b5f7e7459508b0e34 -->
<!-- inspected device_generic 24 dark 1713bfd2b646577ba421d2a04db1072a8afcacb1798dbda476816b929dcc9089 -->
<!-- inspected device_keyboard 20 light 4df1291745ca0bcf4e1e8695041ca862768e723ed8124ce7d17b37abd22dca4f -->
<!-- inspected device_keyboard 20 dark bd4191a558cced9a619d34557bf3bf1e31e2e3a7b266cac3ee22b74c98f3b863 -->
<!-- inspected device_keyboard 24 light 5eb3c89e281f4788a1462bede12ff5f018811040f474e0efed5d9771ca6a9d03 -->
<!-- inspected device_keyboard 24 dark 95459e7cc4772dbcf3eb742b363e233643249c4e9cd69305e3189bc04111e712 -->
<!-- inspected device_manager 20 light 50538a91a898de066b64480b24009ea7689e7163373aa110d91b122d5ec9aa17 -->
<!-- inspected device_manager 20 dark 816df3016d8b6254bf0a1f9f484420e4dba3cfa6bce361e49541fdbaa9e2e49e -->
<!-- inspected device_manager 24 light 8a0c9fbfed74a193c3fe931ff90e36d900858fb8e8cf9b387f3b6cf401650624 -->
<!-- inspected device_manager 24 dark 6e43034a80a6b2138d0ca0a7d87045bd1d240095e3c99f20a4e35070435d40d8 -->
<!-- inspected device_mouse 20 light 65d7b1265adecfd4087088c52c1887093882e0aa03efb7c03a1a45f69ece9989 -->
<!-- inspected device_mouse 20 dark c4acec7f9088183db36f25a2f655b31e3f866c61b2c003366faf4182cac999a3 -->
<!-- inspected device_mouse 24 light 0124f18d48bf0fce2c45000b493075a1f1cf92d62854d016381b2a5f8e3a82a4 -->
<!-- inspected device_mouse 24 dark 79cbee7badb7ca42054b284529854f7fab050c4c09ce35374afea175618529f8 -->
<!-- inspected device_printer 20 light 1fc3345bedb5c95d52c63476a6eb5ca43e2087459a7eac09b57a3d03ee848053 -->
<!-- inspected device_printer 20 dark 9437b9889dc3af72a0b448f321e3423cd54f8d184a2d98c9bd43174ee5c271f6 -->
<!-- inspected device_printer 24 light 0243de888f1e456ea28e019c0f90ad46b1e168b9e43c1b89d59cd5f8d4d4ffb9 -->
<!-- inspected device_printer 24 dark 7e420772a6b66392392afa7e2acc87fade426b3e6b47424dce99e7fce81dcc5f -->
<!-- inspected device_scanner 20 light d4be3449cb2c34ef2279f28515fdb111cae447bc982bcc9e8ef79c5b9a7d8bcb -->
<!-- inspected device_scanner 20 dark bde7979379f645cfc0796a6d8676f81f3a9937e526bfbd2917f32bcd50bcea1f -->
<!-- inspected device_scanner 24 light 585987d074ced9b7e20838acd59bfd33f92e62909f87d5ce627a50a94004511a -->
<!-- inspected device_scanner 24 dark 507cbf5603868152a05bce0ee4e3a7cc0032f02c96beba1b03729ed62bf4a166 -->
<!-- inspected device_speakers 20 light 1e7ff7fec270c0d039daf1db7d7015c32459b498c8a143660b287e3841a4d91c -->
<!-- inspected device_speakers 20 dark a0ad6d844b47f4227cfd6a43c5e892469171d07c4e65789f0b8f0c38ad6cdcf1 -->
<!-- inspected device_speakers 24 light 3e900c57a1ced6e72573be9cad5d87aa8eeaf7a88c1ef02b4b35de2e8d1ef4d3 -->
<!-- inspected device_speakers 24 dark 1481c0ba38a004b379e8cb9d94f2c6a4c3ad222ce670b184ad556dcd9d14cb77 -->
<!-- inspected disk_management 20 light 4869c0edce23e28ebdf5b979253d25d8da087a993398714d90373017469b8b31 -->
<!-- inspected disk_management 20 dark 952d706abe6d41112bdab123d5bd5d83d02c8ab82e3c679ca1e43ad0396bec1f -->
<!-- inspected disk_management 24 light c11d73b81f7c1f853dca910a06972dfe5ee2aa9a3e772a63317405ae5b9e7c54 -->
<!-- inspected disk_management 24 dark 9fa424bff9ff18549fc9b541f22c885b49cd6e23f755a1002ae9c94a87dba5b7 -->
<!-- inspected dll_default 20 light 8343775fffe19c0f7e06535053141d1fc427113b93d3404934fd51d045d333fc -->
<!-- inspected dll_default 20 dark 009426decf9ad483a531c3ead59c0108861ba750a3dd3c10bbbefeb46863dece -->
<!-- inspected dll_default 24 light f7cdd5b0df178919eb0a4e5447bb7d170d5d0dd952b3d822e2628c44d2b2ab79 -->
<!-- inspected dll_default 24 dark 872a956c698ea9f220052cca6e4496fac87e536806e0380fc1bca46fba394967 -->
<!-- inspected drive_fixed 20 light 441a4ec1622611593590a579331cd3f69be28c1b69f1144e39ac41298c894dbc -->
<!-- inspected drive_fixed 20 dark b907bb4adccde2814b0e32be12532d106e06ab2a49cf7cdd70dc1bcec5a61b89 -->
<!-- inspected drive_fixed 24 light 28e949e8478feacf8acec8b60193568fdc98f1061b8062c5b1de1fbcfaf77c33 -->
<!-- inspected drive_fixed 24 dark b0bb00369fc7ffcae747fda51dcf2a547e56c601d481db934c1c7e5df72c2735 -->
<!-- inspected drive_network 20 light d7a493cb362eb816f4284fcb5792c088de80907a65b37b04c1cdaa170b9ca310 -->
<!-- inspected drive_network 20 dark d28d92775f112a89412c75a67f48e321834c17e92178f571efbd5a2bba5a1c33 -->
<!-- inspected drive_network 24 light 8a853ace0958a764bf966bda4d31d7628ff3b4fb5222b1e6572033d5474fb70d -->
<!-- inspected drive_network 24 dark 647ab5c2e100d8e778bf8494b8311222f46eef85f8ff67b5a4f505544a32d995 -->
<!-- inspected drive_optical 20 light b66d5091a00c2a5a1bf22f5fa534ff401dfc565d1e17ae62d2a68bed2ed39479 -->
<!-- inspected drive_optical 20 dark 183f82f7578b09d81e6e027bc59ea421c32b1968e3e3730df1cae2421fc38a81 -->
<!-- inspected drive_optical 24 light f585507ff253f4fd213ec89c246cf5ab11264d26d4725299500daaf9cd6f7e9e -->
<!-- inspected drive_optical 24 dark fddf4ae8e4f08309fe92badbff73f846286a862d2b385740d8533f1abfbd6c2f -->
<!-- inspected drive_removable 20 light 35ff5c659fd62ba1895ab8cfcf0aac85687632d75cb85bb6f155ea9d418b9328 -->
<!-- inspected drive_removable 20 dark d46704598d53c013f8ebe122ad6f760197139bf921d535a801e37ab13bf0bd24 -->
<!-- inspected drive_removable 24 light be2f57839d2602a8d25ab00a1b657eb25ec389ddd9ec100d6827391636a44bf4 -->
<!-- inspected drive_removable 24 dark cc2f0eaad74ddd039b562cfb9c4aba575e837dcaf71bac0df4d481dab57af7fd -->
<!-- inspected drive_system 20 light cfe9972e8ff6efd4b3df6fc7a1fe5394d7e4cda0e1ac8a38dbb7084a492a8d9f -->
<!-- inspected drive_system 20 dark a737f959eecb3a7dd45bc13ddadd30fd9f928a22525adf2d67b0a6dc9e4f2fc3 -->
<!-- inspected drive_system 24 light 346d85fa3d6160302c8f9ad5bc2f440a36f014896c0d6e079eee78d6d285c892 -->
<!-- inspected drive_system 24 dark 37432138b91121445c1539b6d33eae7478ca70b128049116932debab724e5de3 -->
<!-- inspected event_viewer 20 light 30226d9fd4cc6f9d233ada0cac419811f3bd208855aec4805535ed5483dc4531 -->
<!-- inspected event_viewer 20 dark b76bb79e51d5a8dcb3dc0f022474f11d4e15256f22bccbe9fa785f7814543dc3 -->
<!-- inspected event_viewer 24 light f867169d53b0b57abf8d1c468afaae26126e61cc67b500e84b8890bb98369c1a -->
<!-- inspected event_viewer 24 dark 9d578bf8d99b6ac35a5ab2da564ba074ad074b21d23fb552d63392ee8af5347c -->
<!-- inspected exe_default 20 light 8c8157f1a5ddea984253cea8fc26e19ad919574469aa72eab60d124e7a89b8f7 -->
<!-- inspected exe_default 20 dark 158efd4d2687d0174abf582cbbd7dd823fb4417fea50c13f31cbf9156d26b09c -->
<!-- inspected exe_default 24 light 1af371688c54e2f27af263e9f4d056b9c6bcec02cd4b4f88c6502d89ec592be9 -->
<!-- inspected exe_default 24 dark 19e2fc85d29409df8b6a877e13f054d77e0612eb48d46f67a364ad5c118caab4 -->
<!-- inspected file_archive 20 light b020a35fe103f44491da1335ba9cf75af9d2777b71069ffd3b3bb1f2fce33f71 -->
<!-- inspected file_archive 20 dark bf95867e05939197c6418735d39da855765eaa30fdedd628aaddd0849fd29ceb -->
<!-- inspected file_archive 24 light 3bc1dd8ccefb3b710daa20a9585c922b56e90aabcb3282b7948c48d83e303c4c -->
<!-- inspected file_archive 24 dark 9378c7fd2fc8ae7b7f484734a19faa01a120eab87cf717af2636b5cc9920f80f -->
<!-- inspected file_audio 20 light f28215d7ce758f79deed5d3d12082f68ce171bf32b4c19f4b45bb41d157b078e -->
<!-- inspected file_audio 20 dark 3ba167d37bc5ea28d488c01dd07f76482816f2a7989a65432b82e96d3954bd4b -->
<!-- inspected file_audio 24 light c7a23d1e1a4c3a7fd129f7394ac64d8c43ff019b985996eb02425436d98031d0 -->
<!-- inspected file_audio 24 dark 7d49cb05e7d63ec784eba31ed100223ca81206b698b206a4277cfbe8371058ba -->
<!-- inspected file_calendar 20 light 191519439348724d4adc117fd3698aa91e577499ddf3f96614945ec6167d7124 -->
<!-- inspected file_calendar 20 dark 8a7658afd362d9c481185a7e3ec5807eaacc89a6a89194099ccaa9322ed15d0f -->
<!-- inspected file_calendar 24 light d91a30d44c884453deb1a3aef463635ef59269b920f7315b695e5ccf6877fbbf -->
<!-- inspected file_calendar 24 dark d496328916d6cc8f85e7df3e267cf2d9e6af1974fd1e0f9ff6b6d9fb64649797 -->
<!-- inspected file_code 20 light 4338da929122682411851ded7e35ac7ed7d189945e9354993a330eb870ba841f -->
<!-- inspected file_code 20 dark c70790ae0f44b82c0979a2edd47ff72b636b34811854115d7c8836fb7d23eb34 -->
<!-- inspected file_code 24 light 1cea119499c529a0fa45c4529149a5d6126f8b21cffe22f5bbff013ad96900e9 -->
<!-- inspected file_code 24 dark b1008b99e5c4b081730d1102655919f77359acc3546a9d868d11d702103c0e91 -->
<!-- inspected file_default 20 light 150517e804f7aafe0167ad2584d3a985772a079cb3a2b68be994eab09e885f1d -->
<!-- inspected file_default 20 dark 6a4b7152c5ed0253c208d4306202a00277f92a201f877ee80cba6f88d588bab0 -->
<!-- inspected file_default 24 light c8a63938b23b64fa2716a85eec2f9bfd71d443ad031a034b3e20306c023b1da1 -->
<!-- inspected file_default 24 dark eba2f1dffd1e5f3ba0f0504c034ef20fc874926261e4c292975925daf178a9f3 -->
<!-- inspected file_disk_image 20 light edae64c2a089489c91d265d962f243fb5fe507800c9e293747f1eee99423edc2 -->
<!-- inspected file_disk_image 20 dark 1f7099487db879798b2c56fa981f113269291d1240094dd307d1a191e036215f -->
<!-- inspected file_disk_image 24 light 1629b95f0345577dbeff1120d272545ec67eb8e8d2314ea3a6583f732b77986a -->
<!-- inspected file_disk_image 24 dark 5e8799c07609a227e82ba0168f5ccc2da5ff53e2ed089aa0c78a9df9617598ce -->
<!-- inspected file_document 20 light 11bdbd7815396748c10fb2921e543fef4eb573d5ef61f48dcc3809ddb143b8fd -->
<!-- inspected file_document 20 dark 2c879964704933155fc81b9eb350efd32219657f92ec5d18dae9150de46b2296 -->
<!-- inspected file_document 24 light 2465ba46980f34741258bb27a7d1628eeba30f980a8d93e181db02cf8c520815 -->
<!-- inspected file_document 24 dark 920e3c38fde3799127e14c0e402bca436dd90d930319ff08ce832eef3a06d3cd -->
<!-- inspected file_email 20 light 814a3705986413e06b7b95a8513c954b7f38b23fbbef15e365ee4f11818d58b8 -->
<!-- inspected file_email 20 dark 62f7744740328fbd4c90aacdac51933c69695b0a4f18830aa5baba48fa8bd28e -->
<!-- inspected file_email 24 light d34a973f4efc3f60701a6f71ee690676c944d2566b9fda337889443cdace5d33 -->
<!-- inspected file_email 24 dark 80a994a1104c142f4fb1644f61f2b4a4882dc756b088849c71d137c516dff1c5 -->
<!-- inspected file_explorer 20 light 27bf8392f3931eeddd5a0de90eee2b30295801c65fed4cba8faa2684b931a50e -->
<!-- inspected file_explorer 20 dark ed4766cbd4e5beae06deb3b9f6efa4c60bd74269af9e70f5fb48398bc2826b1e -->
<!-- inspected file_explorer 24 light 4828fe3db90d23acd68d149cc048c734b521592bd87f88f7b5ca0b99364395c2 -->
<!-- inspected file_explorer 24 dark be7e26064bd0b96bff5d2341c2b074b21725e16fa9a28bd6f87762244165cf20 -->
<!-- inspected file_font 20 light 976adfac00001e1a044b1312d3531e61389aaf8d8f191b592d59cee1857bd55e -->
<!-- inspected file_font 20 dark 762f345e8df0ee2f4f5aced721bb569829b42732d444a1674cbdf5a2232902d1 -->
<!-- inspected file_font 24 light 25ac20f30c1f09bcdca093461a335a85e20f65352428c62b383f685b6b6ebca5 -->
<!-- inspected file_font 24 dark 320111e971151a837ccd75a98a6f339a23ca19192d138a7eab855eefca461864 -->
<!-- inspected file_image 20 light 26b3a952060bba91d16f369d5a0f2c23d5e1bec2b4a275f252b50fe4402dfdb5 -->
<!-- inspected file_image 20 dark fa79b761656c8768874a554d3badef323e0317ec6770b6484a12b375239365aa -->
<!-- inspected file_image 24 light cd5c6187d388bd0c4d12dfd313b804b8427b3aa824097480d187572d25ff9a5a -->
<!-- inspected file_image 24 dark c05c318cd8d992910d9152dea42c6f2af0b563cdf893b774d0b534c15ea053b4 -->
<!-- inspected file_package 20 light 4cc92e3604f355d7ab3fab79859770c3098ebc450b6eb1e0f70e670123dc9fc8 -->
<!-- inspected file_package 20 dark 10fd8774a98228b3e1170ca6d732508fbae5944ec0bb7e2bcc2499b6981a4b2b -->
<!-- inspected file_package 24 light 0c575863542d8642422191767b1fc422f9002c38fa81a6223c5a0617feff4b04 -->
<!-- inspected file_package 24 dark 54dad8861a6e47ec3446b2052a342fc3a9adc49b8916d709796ae58eb40a4b45 -->
<!-- inspected file_pdf 20 light 1e87405880eac7737c0bd03938ead491e6e6b53370ff6c64f13b2839ad5ffa07 -->
<!-- inspected file_pdf 20 dark de9e62f8029fc083e819fd855b4fc9890d633dd337a3dd2f8581d5c2d1b39096 -->
<!-- inspected file_pdf 24 light 29dd49288dcda480c5fbfab76f17f3ab4430b0c5bdb4bac71ecb2e9a096f4e20 -->
<!-- inspected file_pdf 24 dark 3098d8d1a53fc1c4cd14726240c966998521137d55130737099be7b3fae59e47 -->
<!-- inspected file_recovery 20 light 0dae53427330167f7a4fef33119032de0a474db6afd262b24f89075ba22556ef -->
<!-- inspected file_recovery 20 dark 3c761ae5ad646114babc4da9b801984e9d85a26963fb2bab141b0fbfd3de4b6a -->
<!-- inspected file_recovery 24 light a5081a10100a43308bd9f31db22f9fc42b7952dc2079eea415a081d0f566e29c -->
<!-- inspected file_recovery 24 dark bd3d954c446578641a938bd9e7211e49fe420010b69a8dd121a90eaa2161be66 -->
<!-- inspected file_video 20 light 92f08073f71e1f869d7f2e9dad3ac3c7241519d794102baeb18b3c98f4d461ec -->
<!-- inspected file_video 20 dark 5a3c88322a64f1fb5ea9a9eb139d26dbb9b022166f0aa2a377ac74954139e474 -->
<!-- inspected file_video 24 light 2e9b63ba413d4fffa7ee6f62dedb630185b6ecee7ff50debc9a919adb087d05e -->
<!-- inspected file_video 24 dark 8ca07755b7a961b997b752d74627a806a1929005a8f1247c8126abc2f2cf37be -->
<!-- inspected folder_closed 20 light ada0d32476ee8fbf89dc492a122b743b3ee2b5681e407724eaa7c6824d8a8fba -->
<!-- inspected folder_closed 20 dark 7fad1ce5f41bcc23ad5bf5a88025d58da0196c87821f675598b8341d4ba6b869 -->
<!-- inspected folder_closed 24 light 5e46e329b0cb52f6dda55d564ce4187246a9586bf81f964689d079bed1a1687d -->
<!-- inspected folder_closed 24 dark 970df1d04a18b4735acbc2bddeb8969d0f6fa543a6b899d77deee823a698e0c1 -->
<!-- inspected folder_desktop 20 light bb4963a1ef19c97aee977fd4351abf346ac95764cc71693fba7f8e109fe8bdf9 -->
<!-- inspected folder_desktop 20 dark 2ec959af24f80d8dc04f8dc3f295be82ffba1bd6ba8462ca55f0e53fc8cdccf1 -->
<!-- inspected folder_desktop 24 light d80311d9904324ecb558715e707ba62274403260b425fd99878246ac9bf0725f -->
<!-- inspected folder_desktop 24 dark 52f4739f21e484421f61fcf91be1865d0dacb90237ba87efecf85fb001429c51 -->
<!-- inspected folder_documents 20 light 4ba7b7367879cf9e80545a04ae8c927f3ccef248ac24aa1f4495694f8e99f548 -->
<!-- inspected folder_documents 20 dark 0034bae5a3cd9e56c57ca61a22de00ac45fb90bed1bf8fd11abda62b5438a71a -->
<!-- inspected folder_documents 24 light 3258a8ae47cc03f51b961426f5ccd54cf138be751c74b2379a7f1271f9036bb8 -->
<!-- inspected folder_documents 24 dark 14b3f9a08a0374d176042dde0df5ef05655a8a9127ef7b797528229d1694772b -->
<!-- inspected folder_downloads 20 light 32b229c318ce71b699653f187d2345ec86ce140dc371ff78802d7801b667ebc5 -->
<!-- inspected folder_downloads 20 dark a8463c82e5de6a971706f4b0aac1576ff0f9aae7d4a3c544c799060055f3b85b -->
<!-- inspected folder_downloads 24 light 534094cecc4e813782222bf66f377834382d922d172dbdd48e793ac22b392c43 -->
<!-- inspected folder_downloads 24 dark eb637e97f8734d592313c3aabcd3de2079b547703efbb56500991216a01e2341 -->
<!-- inspected folder_libraries 20 light bc0cc6db4931419c0d88351c35b5c50b897ae72ef0f215a90f6901e35fd9e295 -->
<!-- inspected folder_libraries 20 dark 3859679cc66251f5bae23cc318e7df08a0304ac538d59947b037150cfc5a732c -->
<!-- inspected folder_libraries 24 light 3de996148f93f3c5ff9dd4444fd4d3e4c78135260ace037855d2899cbe1a77af -->
<!-- inspected folder_libraries 24 dark 7e18c5e0d994452591ad7ef49553fe480802c9574893331676f2fbd3a424bee9 -->
<!-- inspected folder_music 20 light 2a4686f864177862468e487adbbab6b171e92b75945eb310170f22dd04f00983 -->
<!-- inspected folder_music 20 dark 4ebd3563f9b1b0d3b05488b5f500603bf85cbdde649764b2785cc9f818300de6 -->
<!-- inspected folder_music 24 light 818f4228e81e8999979c42aa5ab211496cf7319ee61448ce7891da11ae73aee1 -->
<!-- inspected folder_music 24 dark f2273fc3eb4186ad849a989a48e00505c095bbfe43f8f04ea3142ee315683708 -->
<!-- inspected folder_open 20 light fdb3205ea2484fc211e0de92e50f64116d240a4c60b8856f9b62e27ddbad6a4a -->
<!-- inspected folder_open 20 dark e1be9795050262e9fd0adade521bb4532598c24b8348dee12bf5745111d8b154 -->
<!-- inspected folder_open 24 light 32e33773d1534cbecc298ca22ef5f42add74bb6e349744e24c0894e53458e758 -->
<!-- inspected folder_open 24 dark d1fbe3950c95fad386f8c32d52f01563fa02e1b7cf1f5bf13aa4c3cd3e631787 -->
<!-- inspected folder_pictures 20 light 27f91e3ff011d6e4740da1a1dc2c38f087634d6acf171db3f99c2ccca8b267d1 -->
<!-- inspected folder_pictures 20 dark 0ff8ff60e88bd5af18759148b875835d4361c1d437d50af58082c078ca85f574 -->
<!-- inspected folder_pictures 24 light b43eba6a07567ceec8ff9865ab0aa343e617b2e8b58c8c423015c590f3d7e0aa -->
<!-- inspected folder_pictures 24 dark ad298148f41cad8770fc8956e8e67db99bc0650b6d2db41cb3e5bbf34fdf25af -->
<!-- inspected folder_screenshots 20 light 01336080ff3ddcc0fb15752827c64de5df160143330c549abb5a6f8badbc31a7 -->
<!-- inspected folder_screenshots 20 dark 81f628d6c7390170969523bf59f39ed50d3c357944fec7f2566c43686d7d0a1a -->
<!-- inspected folder_screenshots 24 light 66433428bdf8bc5dc765e9e02de53557cff918af6dec25043755f74dc628ada6 -->
<!-- inspected folder_screenshots 24 dark f84c8829e12f1a9707b3f738ae6da09cd0029be613feb2063cd6aed4f0ee9627 -->
<!-- inspected folder_videos 20 light 134155a93c3c94f0910e2f5d32705d20b2e5f4c4ef53b5bd1cdc24665e29be22 -->
<!-- inspected folder_videos 20 dark ccafdecbab482ef9cf6a28a11355bd3763d2cd4c14ec85720ad7ff1fb57fd386 -->
<!-- inspected folder_videos 24 light 98b6e5027dd6e382050ce44c98c82915476bc3490fe6c2a98601a0f6ccff0dd4 -->
<!-- inspected folder_videos 24 dark 018be16d42936032ba2a739805d8d434c905ec4ea76b6d667ee84a9a7dd98917 -->
<!-- inspected gallery 20 light ae026c6371c578978b6254f526d863e757c7efffadf1d54a1e05ff6684b6ec61 -->
<!-- inspected gallery 20 dark 208be7ab7ee3716c87c4685f30cffb5e129d674536a3089feb62fdd8b4a30f66 -->
<!-- inspected gallery 24 light 416b34c24f27a37353d71a3a627a3bd0cde1647f04fc1600d8966f2712b43b7b -->
<!-- inspected gallery 24 dark a989e3d92981aa1f3527dfe85fedf2b594fcf1b2501f87409dacbb3c0dd1b75d -->
<!-- inspected home 20 light fef65777fe3ed8c9d350c74f3459a15ff3c0e9bb205165647dd8a43e2555139b -->
<!-- inspected home 20 dark 9ff4526d24e4c99aa8992298251975d18940df76bd6f025153bfa90e08fe78ab -->
<!-- inspected home 24 light 7f0eaaee4550b885fb6d0929e002e4b592f282eb85a05e8f37a7cde2fef6762d -->
<!-- inspected home 24 dark 0086148b27bfd82b20aafa121b051673d617348fcd0a3686cc19684bdccbe66c -->
<!-- inspected installer 20 light 19dccb765502d802a35f7dddcf1628eedc392c3abda02a067d4b8a1c09979f2a -->
<!-- inspected installer 20 dark c57583b55796245f100503489981436e894c32c906d655102186d792a206c54e -->
<!-- inspected installer 24 light fbc4acef2e2dd7d73edd06ae232c1eec2fb99aae56d1aa0ffffde18cf87ec305 -->
<!-- inspected installer 24 dark c98a7b9a9e4404d2ed7913966c81392229c4b423f0bf6bb5f1e68f2104097aef -->
<!-- inspected live_captions 20 light 3747717d17a2d3ee68426d68b5ac75ac950b81161548a55512c0af20c8655bab -->
<!-- inspected live_captions 20 dark 3c073c5dd311600566f7778a82d7ac1c54b7ccd734ac4f8eb380d9e17fcb9560 -->
<!-- inspected live_captions 24 light 910ff81f62da8331194e79832850c0925cead6e68bee87bd1575a937a6bff3ca -->
<!-- inspected live_captions 24 dark c976983a820777a5599ce13d6a6fa716bac4e083fff2fc0a37e71708232c5ecb -->
<!-- inspected narrator 20 light c2a8b124e6146fdcb22b3d045e4f929f1d6ceabe051e04822b18c513f973cbdd -->
<!-- inspected narrator 20 dark fb451dc19714ca41243c3135e05ee661f36ea24fd9761a4fdcc1937ba12c97dc -->
<!-- inspected narrator 24 light 39d94392130eadebbabae21c9207e3b9d41bba1a33705b5db2d779e40cc69304 -->
<!-- inspected narrator 24 dark a5e956310521cd5dd9b0ea2cd8a57ee18b8623cf07eca77e6be2da1937f2b4cf -->
<!-- inspected network 20 light d0c2c05a74a61626d52a16f0455439d31097a7d39d3814ee377dfdba6df2fb2b -->
<!-- inspected network 20 dark 0d7b0810366a2a054b7d481c611574d29ea118ed1ab581d9df09dff41ace8837 -->
<!-- inspected network 24 light 8640bd23a8b289c4165370230c6447b96f42b5eee7cd50b2319bdb20f85bb9af -->
<!-- inspected network 24 dark 952cc2294cef0d1cfdf70ffa22b351ad4ece33fb0d7be53e5117ab9e19f87d20 -->
<!-- inspected network_computer 20 light ca91d5f38a21f3428734313d44e67e56c618bb4f0ec46f1fde640170c7c84dfd -->
<!-- inspected network_computer 20 dark df908f641629425ac5e099ec11b409182d22b0ee0915589eae10bf34bdc10f83 -->
<!-- inspected network_computer 24 light 364bf55edace8954e1aff6583214ead1122aca36b0f8631430fe5c6a4f93fae7 -->
<!-- inspected network_computer 24 dark fab276898d9e42906ec16d07478e50e8395a794a0c72d57b873f0b064626f4c2 -->
<!-- inspected network_share 20 light 899e798a84a9cd119f49b7574a29bdd30099753b7f1d588b206a69bad3c2763e -->
<!-- inspected network_share 20 dark 6a19307809b852f82b23523efa02e84bc21767cde4884690218beda25e2080e6 -->
<!-- inspected network_share 24 light ae7a25f3c5a1863e8895731e3dd0af2cf9925894b612619651bd6cffad409b3f -->
<!-- inspected network_share 24 dark d4265a6bbbb6f65053480996045b32c1ddcee70181cbab74b5f3577e3ab7a17e -->
<!-- inspected obbrowse 20 light 9b9e832e3f73d1fedc843fbef0f4345a3fa09dac0ac09a7d0eedb44ca463fdda -->
<!-- inspected obbrowse 20 dark c35fd608c9a10bbe7317c5a15807883bebed853ca7f9a04f96a24a926e1de751 -->
<!-- inspected obbrowse 24 light 03ef42c7efdb002b8ec8090f2dc4d10a2e195d6ca06303b05042244143ccea31 -->
<!-- inspected obbrowse 24 dark 4d8f9fcc8610f6330185f4fa5c26452b719b30a92131bbc3d6c976715926dbfd -->
<!-- inspected optimize_drives 20 light 69c3a2cf74d32dca9d7be2dcf4ff388f97851938f441c2d6ff2d06ceff652f27 -->
<!-- inspected optimize_drives 20 dark b2b2695ec7eab94495e6edfe88c84b3677ee466a734716e1ec39edfa79659067 -->
<!-- inspected optimize_drives 24 light 4ba600319cb19e12ee289e7a15d99bb4a36e35d35ec0632628184c942b607068 -->
<!-- inspected optimize_drives 24 dark 60c48eb7952b0f8bec4709bb09bf0179815932c9e5037763b48243fa8cdcd073 -->
<!-- inspected recycle_bin_empty 20 light 685209c5fa51341669d045b041e03571f8af22dae295f39c867d05c42d3713a4 -->
<!-- inspected recycle_bin_empty 20 dark 791f58eb11f754f3ec0eeb64ef73580e8f774db78f2b7f0ad20348fa2df3fccd -->
<!-- inspected recycle_bin_empty 24 light 3f04ff1e81712531d675c61f3f22bf5202cac227a19c53d8804572221b405e80 -->
<!-- inspected recycle_bin_empty 24 dark a17b0f5e040f4ca97b4b1909e3ecd2fdb3d29d0f80883f5e467d91c780c75640 -->
<!-- inspected recycle_bin_full 20 light e88d824aff087de67846c865f45c13234acf825616f1332ad5dc8e14a8d0d614 -->
<!-- inspected recycle_bin_full 20 dark 8787aa9b3179f165683c0547a1aefd2f585c76b510dae8a6296a5001fcfd4b90 -->
<!-- inspected recycle_bin_full 24 light 665e0f6b4482ad873c80e9c38c95a707f4fe506150f41ed3dce5450eb9a5e656 -->
<!-- inspected recycle_bin_full 24 dark 13610ad0383ddabebe9d8783c601a58cda9ebb45786afe2480cd0466f929415f -->
<!-- inspected registry_editor 20 light 93ef276ffd85ce33392cca8960e010e16e2c0cf54544e25239cf965b2cea2999 -->
<!-- inspected registry_editor 20 dark 8d84c5a1312a319281fcc7a928a2cf9aec82b8ddf49643a858b507e5bddc9b32 -->
<!-- inspected registry_editor 24 light 545446a7da1f3f19d2439d4d0df95221cd4bc4ac86ef5cf748ac9c7bdc583402 -->
<!-- inspected registry_editor 24 dark d95ff8835865757f66dabdd0578b5bad99767fbf3a92e352685abd9c70c48587 -->
<!-- inspected resource_monitor 20 light 7476e349ba690d1c4af2acca5d0a130430128c5debb5b16bac4356348c87bfdd -->
<!-- inspected resource_monitor 20 dark ed89a58f8556a80d82c8156590999499e88a59d1e2d0c397f8b2f18a82e32e3a -->
<!-- inspected resource_monitor 24 light ec14cccb83ae37525bc1d29e9ef62f53ac0af73697d87dbd3b040d7865986a9c -->
<!-- inspected resource_monitor 24 dark e8bf6ca80dc614a035bf8fdb5ccd5a5d0f4b558e7b4a473d2b99f3f12381f282 -->
<!-- inspected security 20 light c5a7cd22437ed670a97b82b175a5d7e2ef7a2c1c3aebe9a06b0578b9e1c0aea3 -->
<!-- inspected security 20 dark 67248176d913df12fbfeaaa786cc4fd3a4edc3ccaa5799820ed2b9e8a554c874 -->
<!-- inspected security 24 light 61bef93468505a9ea5dd9b742d95ed7d5f6294f7fd097781e9abe42ae0f22996 -->
<!-- inspected security 24 dark eefa2f340aaf529010c1490409a44a4a08f8b487ce7d44038165faa9dcdb8e6f -->
<!-- inspected services 20 light 91d64d69e2ea2e23f7abe626574636c1936b1cea86a1b462be2f96894127639f -->
<!-- inspected services 20 dark 43fa3db00de3f314491f57d27fe8bf079de1a5071277261c1cc3a83c6ebfd315 -->
<!-- inspected services 24 light 059b476527f53d3b29d52afb1565ebc742ba18d61db631dfb9132cbdbe3ae40d -->
<!-- inspected services 24 dark 3cea8e218e457248eba14c692776e0380936405be32cdd43c45364c99d7a495e -->
<!-- inspected settings 20 light 6221eb5fca43f8f3d4f3d9665b990c9f5d35f013da5c30e8f8353348be5ccbc3 -->
<!-- inspected settings 20 dark 3b421f5143d1f2af5e5850989a30108d943b084153c1183ae2246e5eb2c4b747 -->
<!-- inspected settings 24 light a555c9d5b508d08cee874bcf5027eb5f65e2fc9558cdf09a1d53358db1a59eef -->
<!-- inspected settings 24 dark fea6a7ec4f5af6dcdd7f220d8079f2e54d0cb17229296285fff5848ab1ac7c51 -->
<!-- inspected settings_accessibility 20 light 559d2afeecc0c610d44dd8b331d39c8ca4119d2fc5fb95f1ffa0c9b3a5b56d95 -->
<!-- inspected settings_accessibility 20 dark 7c2967e0d9facb593fb6a603db75901c36bfdd12a290277078cd65b40284aa9e -->
<!-- inspected settings_accessibility 24 light 35fc65ac67fcee057cc511914ef1f47e1b072b1931ae39ced0ba84a374f522a7 -->
<!-- inspected settings_accessibility 24 dark dc8507d6e7d4bb3e6438cea1c146a875be44e7a7720af19e3496907f7737c2f0 -->
<!-- inspected settings_accounts 20 light 8c915c5726c5e7fa8e12a7446dc1bfe54445cf1876088fcd2d61ebb73af75e2d -->
<!-- inspected settings_accounts 20 dark 76da609231eb47bbcce8a62e5685e54c48ce350a7225da02a1afc867454f0386 -->
<!-- inspected settings_accounts 24 light 8c9833bd6c794bbfbcba83d14b728fae89ee06171d60a3add55e7947cd59b39f -->
<!-- inspected settings_accounts 24 dark 2b109a0eaf27a884fa546b274a6dff099fc0013f1a3fb7d4efdd8793035594b5 -->
<!-- inspected settings_apps 20 light ac46046c12b577eca7f9de04a2b7728e2e244b4c9ae807a45f4cd4840050d564 -->
<!-- inspected settings_apps 20 dark 04d931ed9214341bcef1c8d3b7299ecbeb9560b1a5c87b51211f228420716bc2 -->
<!-- inspected settings_apps 24 light 935dcd0180e2880e83f8226c3323b4fd08ebe313fca3fe56c6711185962704ff -->
<!-- inspected settings_apps 24 dark 4270519e26156c8ec596f3f73f69ead129e7c6165cbc08d137f19107af320f00 -->
<!-- inspected settings_devices 20 light 57fa76444b5a358cf086625f4ff62edd90327426f4197b36bad47a51fa0abe55 -->
<!-- inspected settings_devices 20 dark d4f19a1083a093bc609646c6940c8e6c75ff7f6015458f0ddf37f5c90109f34d -->
<!-- inspected settings_devices 24 light b288789676bbf816e1e1c5812b896839a13b16ae1fedbce62083402a7d016852 -->
<!-- inspected settings_devices 24 dark d9d92fd263d69afc1ae8007287c4b6f98d0bbfbae4708f7a5daa165c1bd92597 -->
<!-- inspected settings_gaming 20 light 7ad194afd2e4a88c43fe3cd03e82bf5f44e25b129233270cfb9f740efe637e08 -->
<!-- inspected settings_gaming 20 dark 1ea30c77d276ba5766b7dedccb544a9e40f9749a319250715b19a46b2ecfcf76 -->
<!-- inspected settings_gaming 24 light bf0ea639b95e78d6629f45c3a7e66618153de2b12cbb31635f63c41e8f2e9f95 -->
<!-- inspected settings_gaming 24 dark 53a460e55d574f2b3ea88397f195b9e092643908700ee2c03f1946c33cc96f61 -->
<!-- inspected settings_network 20 light 8bab99339b568a5cb05c502045e2edab7c31eec6dfe44654e4f14f40aff56f17 -->
<!-- inspected settings_network 20 dark 03719db0fd04385df613013190ebe0de4c60096be67075bdacced164927be288 -->
<!-- inspected settings_network 24 light 78fc93509ac00b24d6e9b841cced6745dffd6c3b1d3ec02347f5d4213e1c6f68 -->
<!-- inspected settings_network 24 dark 27a3899419a42495d2fc018f3f1318015891958023899226c4f3b410d6649128 -->
<!-- inspected settings_personalization 20 light b321f32c21ced6322dbf201ced31a49afd0ae698f2e16b319ea9230dcfcdfab7 -->
<!-- inspected settings_personalization 20 dark f9a49cb6e2a00d6a8bf5b8e2a1bb3130b3b146231ceb199465290331f226d00b -->
<!-- inspected settings_personalization 24 light adc068aa2a50d38ee4a1e2c7af8da22b049d2b03d2364ed444f7f31a5539c718 -->
<!-- inspected settings_personalization 24 dark c1a3e956a5e78a64c19fb728c18a8341ad4a45e51644ff556c867e8b8de679b5 -->
<!-- inspected settings_privacy_security 20 light 2160a43451491e40348f7c418903de3d36e927bef38e7d566808fa39e2c98137 -->
<!-- inspected settings_privacy_security 20 dark a0cfdab7757adbaf78d237c7e7d59698782cc7e619537101652b159c2741cdda -->
<!-- inspected settings_privacy_security 24 light 97dcd8b7df83394b776d98ae84ec319f28e1d9b4e8de9c69b5a1620b400a96b7 -->
<!-- inspected settings_privacy_security 24 dark f8bd0b797e87ee9a54e51f1271a5f8581a61a1cab56d82ffaa29a0b0e966cbce -->
<!-- inspected settings_system 20 light ea2ddb7f250499ae781b815dbaf68be5d65291740af8ac02ec3e795fa2f38ca4 -->
<!-- inspected settings_system 20 dark d265aa531b5056b064b4600b7a42cc4ac4603e52e95a95ea11bbbad82e189440 -->
<!-- inspected settings_system 24 light cae704a5c7f6d6ca8437618162b100e1c0559c8243ae9f8b65be70b1a48a219d -->
<!-- inspected settings_system 24 dark 0d4ebae6864de7df2c48b6dba538347ad206aa50e27fb4517ff0fc465ba585d3 -->
<!-- inspected settings_time_language 20 light c41f3f6367ad8a2cbcbdfb879f0ad12ba84d8d99c3f48fbb56ec34d64c565607 -->
<!-- inspected settings_time_language 20 dark f38e737895eb5f0924f8f19fab4de12f5f4a7bf073248ed43b71e912e76d081d -->
<!-- inspected settings_time_language 24 light f1b6bffab5c2c6a209739e0a894855a2539ca3f2cbcd28b876d65a8cb990cb31 -->
<!-- inspected settings_time_language 24 dark bca4c0a06671a5c8ceb64e8baa28d38332b136a13de723c2c231356d98b50ece -->
<!-- inspected settings_update 20 light fbcb13f374104582208e6dbebea68da9762e76f6862e0e7aef11f123bc8c427a -->
<!-- inspected settings_update 20 dark d2269fe4b90895ed160d31d699ee019234f867c28bf0904846d23ae4fa02ce1e -->
<!-- inspected settings_update 24 light 7364e19ce68dd4db9079eb5da89bf7e94cfcc344bfb6573456ece2ce29ce0477 -->
<!-- inspected settings_update 24 dark d32964450dd18b7b567e47838b4a7daceb7cff5c0b68294d7624919d08043c44 -->
<!-- inspected snapshot_manager 20 light 42652f32d53c36e19c1436b7176180464aa65e42f8f8c22d028a353980e96ea0 -->
<!-- inspected snapshot_manager 20 dark e7feb666c8440186b4bddb132c5bf935e456dee1f2f6cfee0d747e8e372f33ca -->
<!-- inspected snapshot_manager 24 light 8748db4d34e959a3c531f094d1a9be858e640cf238ca2f09ba5acd4880539219 -->
<!-- inspected snapshot_manager 24 dark d677425ad18f27be154faad02d6c9b5c902ec1fd3bc6615c7717aad050d5653f -->
<!-- inspected start 20 light e1a79361505635e0299431ad5d731fc56796b6d795d8e77f5f4f4ddf537c8976 -->
<!-- inspected start 20 dark 273ace4049a11a2424fe18e05f63c7e380a33835c3a5f0ceb47ab71f9625b037 -->
<!-- inspected start 24 light 62e01ddc1ac82e1b4186f29b67d24b0a2cf728777af05e45ce8ec38d1887076c -->
<!-- inspected start 24 dark 5484f02691402d1a9245304951af40f3e813105083630920a56c226e6052b79c -->
<!-- inspected store 20 light d2da672141ea763849d0b7ef73a719a8028deaf9997d55050b3681e4f37eca86 -->
<!-- inspected store 20 dark 431dc69af738bc237808db1a3e45b7c07ba6c2a0628a3f364c76640ad2a41e91 -->
<!-- inspected store 24 light 09c46d609b04130b142d57f769672066255db7aaa45802129a9b4377738e09fb -->
<!-- inspected store 24 dark 1089a845f9dd4d28a499bf8dc61c62f65ed0b81d3a2d87c5a0964f92148c67d1 -->
<!-- inspected system_information 20 light 803be16d7492da7d6c836c2353be87f9e261a783d2e1e86c6a7d7b756ca551b8 -->
<!-- inspected system_information 20 dark 8d4cb109b00962ddc0e230ad77346251d18e0ff9a7f9cd82a0388af959a03d50 -->
<!-- inspected system_information 24 light 13752844722199a228a80922579c58d8c3fda226b45024d79bfe14b769c13844 -->
<!-- inspected system_information 24 dark 3d11efdf85fb8df26e4ecc2f4d03d1d4fa6ee681d2e0c5b12acc2a5f495a1aea -->
<!-- inspected task_manager 20 light 2a03f68aeca45ef372a78cc6e8c501d9a042162754643cb346564c0692639294 -->
<!-- inspected task_manager 20 dark d950621a57e09b2ff7aaa95c97bf1e0830db9b1dd48d989ec248b23acecb9880 -->
<!-- inspected task_manager 24 light 52bcef28414b92e14c5569cdd74c6bf9e61c529935b8ed8cf006ef0bb2d72dc0 -->
<!-- inspected task_manager 24 dark e7279405ce21769e5d46b4a2269cc78b06f7a5b25eb3790ca9f7d96a664aa341 -->
<!-- inspected task_scheduler 20 light 8dd3b45ee94e8a026df404d18d900238b3b5bd537fb6173500f127c62544b753 -->
<!-- inspected task_scheduler 20 dark 488654d15cefe4bd6a10b38cecc876f842d55c884ff068d3a5da746d616bb496 -->
<!-- inspected task_scheduler 24 light 83258c64d8abacccbed5719dc8096ccb785febb855f7163570965d05cf53e219 -->
<!-- inspected task_scheduler 24 dark bfe713399c7aff1be4ed114503f1675c882a81208d384b45deb0e76e8d7a806c -->
<!-- inspected terminal 20 light 5ba98a32433e56bd384bbecfa467b73a05394d3720c808d30df4a7d93a1c1e58 -->
<!-- inspected terminal 20 dark e973e2479b1b6b3c39bea1e08082029e52d16c69293195fd7485015ee4faa8c8 -->
<!-- inspected terminal 24 light 467eb3a229d5333410d5dd5b122ebef8e18b977d7e023b899cb3ae20adac5a90 -->
<!-- inspected terminal 24 dark f810cf3351ed9d037748c7bf7b21aa32b6353a4100f3ec4ad43958da16e2705d -->
<!-- inspected text_file 20 light 80a3ebf652ef12d1b26a6296457d40d749a3832a592b2b8b4bb4c6987d261fbc -->
<!-- inspected text_file 20 dark 5ad9299059a5343f1b6b253ec99d4ee3449ed7a3923aab30ba5af7c3d4690251 -->
<!-- inspected text_file 24 light d8da218f210dc17c0b880c8c7c2f0b16d7f2a8ff66fc80b982e9f857b84a3494 -->
<!-- inspected text_file 24 dark 90edbe1d7296663b8af40bfd94bd6a2a9a78339767f8f52c044f7cdfa7923dec -->
<!-- inspected user_avatar_default 20 light afc9e775d293019a7803a916e3b1f969c14b04b1b965bed5d1a808e691f470fc -->
<!-- inspected user_avatar_default 20 dark d4b1d700ac27126e1cd6c261a78e70fe8ffd3b40d7d42e0a7beb666e0ba29a54 -->
<!-- inspected user_avatar_default 24 light 698e673db99365543083da322ceb6ed73126273afbbb61b7d2a02028161c5e9b -->
<!-- inspected user_avatar_default 24 dark 6a370f37de9418b7ed3075940fb95140f25e010cf1a48b27b03001b2c7565be5 -->
<!-- inspected user_folder 20 light c8d5baa4a9be5b37e5591aa9ef1f87ff02bd0e9ce925a214b14b13188f68cf1e -->
<!-- inspected user_folder 20 dark fbe3a4ed789f30a3907054aecb69eecfa21b824c0ba9527c07c3e25465cb99ee -->
<!-- inspected user_folder 24 light 4b91d84157872092f30b971aa92ab2e50920fdbb6005b0a406efba79f8711eec -->
<!-- inspected user_folder 24 dark 011fa219b597c544f99885bf20ee8dc0c37b65dea0303862cfd095a99153d210 -->
<!-- inspected voice_access 20 light 0f9fdc53123f3fb55dfb45bb530948140fd8034392d0ea8702dfaebce0bb67af -->
<!-- inspected voice_access 20 dark 9f431ff153893796d2bd91aa33202bca1935c58ccb9f25e9f3f0a3762e6ab3e3 -->
<!-- inspected voice_access 24 light 019cde859d09a53a2307f52291da100409917f78b7c5d693fc28a17076dd879b -->
<!-- inspected voice_access 24 dark b1e9efe69a431ce063451dfb50f19d4a33fdf4e9952b6bca32d6c1797b3cdaf0 -->
<!-- inspected widgets 20 light bb7ccf48e2c21c220c91075afe703764a2eb7f027337d6f41c1868ecb49b3cad -->
<!-- inspected widgets 20 dark c6093ed4ed293d2cf4b931484d7f8ae4b6e12425e9bf3a1f966376aea96b3115 -->
<!-- inspected widgets 24 light 852d239d56ea37eeb014e8c80913ef2f912d15509c208fcb62dfb0178f147bf7 -->
<!-- inspected widgets 24 dark d6e0b0b0a9da4dc2ab4e98035603657c94348c7cb07b35c4d3460e7a39c493e5 -->
<!-- inspected windows_tools 20 light 6bd6ff9429a4d983c2a6a73b068477417f10fe92a0f3476c9d3389132559e7b3 -->
<!-- inspected windows_tools 20 dark f462fed9a1dbd2bf803fd2a2eec104ca85a35eca6033fda388f0a86c1e2206c0 -->
<!-- inspected windows_tools 24 light 71300bf258e461619d5568592543ac3e6fd12566c1bdcd14cdb84d842f672edc -->
<!-- inspected windows_tools 24 dark aead590a6507b3cbdbe4648c0b3e0ad63ad8bdf109aecd3ad56f416c356fe9aa -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
