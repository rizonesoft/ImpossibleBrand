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

Measurement SHA-256 `db8e83747dd29a4fbda866d429dc48a3948f878ba7f534996beacd79631d1bea`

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
- security | 20 px | light pass | Shield retains pointed base | dark pass | Green circle holds white check | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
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

<!-- inspected camera 20 light eedec5e53e4ce4ad9692bf7be9c4781f6bb9f333c7ad048479b154daa249eb21 -->
<!-- inspected camera 20 dark dbd8f65d640feff510ab2e87b6d8e574a8e275bd4450c5add4e4c253c79b3f5a -->
<!-- inspected camera 24 light e6f251160404c872da753c7b4455910aa8e90659792ce0c2ab2053d4e4704d45 -->
<!-- inspected camera 24 dark be204a3fdbe1a151ad6b43fdf9ef6ab0d9c5d751235737c1303dedbf86a43607 -->
<!-- inspected cloud_files 20 light 6ec6272825f6ff2912bccc807e6cd605044d56bfc1cba29d44870a5a63fdd754 -->
<!-- inspected cloud_files 20 dark fba9b016b7138ce4d0afac770fc1342a3656c3dee4db534aa33f9b142a0f8e00 -->
<!-- inspected cloud_files 24 light 40253ca372e7fad2bad6c8018193934d858cae9af591e7a2ba2bcab181d872b5 -->
<!-- inspected cloud_files 24 dark 077bf7ccd44f469a70b1483a4bcd9c12ece331df914d9669d65fe94699d370b6 -->
<!-- inspected computer 20 light 3a2773044af5e1e18635d1fbbff3f8f718c2a17a360779fb96ee31d764e5787d -->
<!-- inspected computer 20 dark 142408f10a87731676622b64cf60e1d1f6abb3ceead332028ebbf89fcfb434ac -->
<!-- inspected computer 24 light 97bd16019e9b1a2dd87dc4270f914ca41a966b865318897afce230d260f4765b -->
<!-- inspected computer 24 dark fe552ee21d64101137e6396841ec8da586fbcbb106103a0c4ab244bcb2fab0a5 -->
<!-- inspected computer_management 20 light 51c81bc0de6eef58a1b029182843baa9aa18d156b03dd408b5cc9816a30ca226 -->
<!-- inspected computer_management 20 dark c0f63ce695fa6ca5006895c5d453b454b13c456d33ce934684816f46585df490 -->
<!-- inspected computer_management 24 light bd7fbddd5f2e70bb1bbd2eef5d76d1446013f218c176e4dde2c880e14ffd7b7b -->
<!-- inspected computer_management 24 dark 522f56c97aa1befd4a08aecad91f9a2f960a984ea57a73bef27328ef01b8f016 -->
<!-- inspected control_panel 20 light 4eed89501aad8717093534430cff1040782a62d0c8b5a1642a6aef0472f08c21 -->
<!-- inspected control_panel 20 dark fbba992732e03e6fdc2f1fda77a6d475de0ba458c3b15abd7a6c6ad67ef21a56 -->
<!-- inspected control_panel 24 light c011f39e950b6e3fab0dbe25397f703a3287a8ea2dd083a1dab9e1bf3206c518 -->
<!-- inspected control_panel 24 dark 56d5ec02d35c87a2489f20e31dfc5a67ed38a17d63cdd121e3265b7714b0406c -->
<!-- inspected device_camera 20 light e102fc8b4679c48f1aba155dc41d248725e65b9c100c2af62bef7b4aceab0985 -->
<!-- inspected device_camera 20 dark 4bf2c601b5d0be644477692a3cb265192d94fc363748f5763db673f2d0c8760d -->
<!-- inspected device_camera 24 light fbdd43f93e0e2f7cebb922876add71c63f9ae9974bfc87354c9b9b9b916ec0a8 -->
<!-- inspected device_camera 24 dark b8bb4a2e00af45be1fb1309f970d78f0229d0ee9d029871af1676cac8fbbd53c -->
<!-- inspected device_generic 20 light 1f526c144c41d85d5e6e59c7461cf46787c4c4c277f87fa3dedc75d9d6c49d5c -->
<!-- inspected device_generic 20 dark 901ea0b0c92a5091734a2e41474a0d172dafbe364420fad68f9125a258a3daa8 -->
<!-- inspected device_generic 24 light b022e36bbb43fe1dfbccf10117b5de5789ad716e0055d903b4ac15f28f8c7575 -->
<!-- inspected device_generic 24 dark 640796f60a59e72bc9af6a648d3d1ddaac95a6011e45643e1e53fbc8099b9923 -->
<!-- inspected device_keyboard 20 light 914d4f49d2371ab3cbcb3028fbf3ba412c7a47829b885264048d450a89ef88a7 -->
<!-- inspected device_keyboard 20 dark 157437a309e26b076b6f5ac85cbbb8b81439781261da5f30e05705c940f81298 -->
<!-- inspected device_keyboard 24 light 4140aaf1be4ca8cf0fb4706300d64531f2799ef5e8c0a57e54594fed01684f95 -->
<!-- inspected device_keyboard 24 dark 8b71b546a8094f8702f1dea567dc8af783eabeab4e1a4c0d4638bd1ea7ed4453 -->
<!-- inspected device_manager 20 light 261a2c8c06875ea21340a06392f7a2b842ab0f375d0db5a624bc38ff87bc78a4 -->
<!-- inspected device_manager 20 dark 02414dfc5108178c33d8a3948fdeb81b82b2ca965c9bece6b0f6da121d9d0e34 -->
<!-- inspected device_manager 24 light 8f0bbdcf12e303a9c17be9857cd5ddae1523b6aacc0dc4c5c3e0e814e98e8926 -->
<!-- inspected device_manager 24 dark 9be13b3ff3e4fa1b64f2a5bff0ebb7f25890777fcb5cee48286d8ad27b51823e -->
<!-- inspected device_mouse 20 light ab7685ed6c5584458e1a340a466809bff455084af95448ebd17b36aad4517882 -->
<!-- inspected device_mouse 20 dark 6de851fba5070a9bc07e39f3bf3823dbaa56207604c71b8878a1fd7770a6e81d -->
<!-- inspected device_mouse 24 light 29dc9917f2798cc4e4bc6eeb88cf6d5e577d7e8afc03887a011b65d2731c3e4a -->
<!-- inspected device_mouse 24 dark 7ca9f8a538c1b7edf6a8f0f09966b4f0dbfe429e3fb0dc941508fa2b5ed3b6ac -->
<!-- inspected device_printer 20 light b1c670e91c07262e35f374744431eedb3a3bdbd9be7bdccaddcd790a040960ea -->
<!-- inspected device_printer 20 dark dc60839f8d6542619a5c260642044619443d02bfb542edb56a3cfac63859a63a -->
<!-- inspected device_printer 24 light 23f3b67fcf628238d294cd1ebc6f8487879bc0ae22eedd10edb973fc48fe3e4a -->
<!-- inspected device_printer 24 dark 8079d5828a710033691bf951873ec2d0544dbcedf642beee09047c13d9820363 -->
<!-- inspected device_scanner 20 light e06a00e9517b7dcf850397ab2f5d11e623a119d0227654a4534aaf728979d44c -->
<!-- inspected device_scanner 20 dark 5aa9c14028c30277e7dcb1152f5c5750f5423391a4f912544fa067b74a4cb813 -->
<!-- inspected device_scanner 24 light ecdbf3f4e25c6b41a65a17d680dd8493fe8c3f7fa5785dccd165d537b624bd6a -->
<!-- inspected device_scanner 24 dark e8ea8ddd9b3b84cf52fe9d5b2b1324c7b46a2182928012bd31194aa2b95de22b -->
<!-- inspected device_speakers 20 light 33d95f606ed41159db6282b809954d09d524ec684b3b860963542c29f7e8e94f -->
<!-- inspected device_speakers 20 dark e32ad0135741172f0e8b2a1ae4a5f33e58042dd383531d4a6bbbe13d84bf1878 -->
<!-- inspected device_speakers 24 light 7d0de807f38b180352548a61abff862391c6bbd45c3d5be44fdd293bc7f490dc -->
<!-- inspected device_speakers 24 dark 2473d654bdd29ea16768856521bceab4e69e21cebd9aaa4ae625f4128e729db6 -->
<!-- inspected disk_management 20 light 041e121409be8ae224b37095b151268eba1ab9a44ad1eff46c6953e387c996a4 -->
<!-- inspected disk_management 20 dark ad42050e48466ccde796e86b9e044b3e17c227bab90cb1441e986cfe3ef70bc4 -->
<!-- inspected disk_management 24 light 4d92c80591112ab94a8ee0347e41478e7346880eac381460d6114fdac0b5ca3a -->
<!-- inspected disk_management 24 dark 1aba335f642fc61808b98ae1a2f1ae6487131961fbbd7b77abe55b2aa96bf9cf -->
<!-- inspected dll_default 20 light 77876b3c0bdd5923a4d2676a313872cf2a509203417789536cc5e07f47bf3e00 -->
<!-- inspected dll_default 20 dark 8b6e36e70d875efa1652eb890eb35ad2d5267f9fc864bcc76f640779f249dc9c -->
<!-- inspected dll_default 24 light 9ed696950e17ed4403be5be4aa7bffa6048097fae7e90ef91e9dd4c62a75ec2a -->
<!-- inspected dll_default 24 dark 9a14cffcecf6294a6233db9b500338a1b707c03af7fc1f0f4cd7799628f827e6 -->
<!-- inspected drive_fixed 20 light 185250126d24d9c391bbb05a169ffa1e6c500650b9dd01bf6b2ef9cf643e397a -->
<!-- inspected drive_fixed 20 dark 13e03928fd1f95650facd71486667441f1ffea2a60d158c0feab917dd1697fb5 -->
<!-- inspected drive_fixed 24 light 8db3f52fbcfc49991c08a0e669510fd1c55214fbb68fe4132633d8950b07300e -->
<!-- inspected drive_fixed 24 dark 2147faa8f5ca89ee984bd04c3845c5dcd8de2377ed2adbd9cf72e2e90ea188cb -->
<!-- inspected drive_network 20 light f4d8401c5e6216a4c5a791c9cc942559bb4f9dbc940f26866735c9f0ada39cb3 -->
<!-- inspected drive_network 20 dark 4a723e8d647857b4db5902a4f62555d166ace97fc4b696f54b884314c19b0f0c -->
<!-- inspected drive_network 24 light 4762c601dec4f82ce53e75361a15129b781df8ac34c3f6e4824982ba61c31ab8 -->
<!-- inspected drive_network 24 dark 005f8653c272eed83d3aa91d8e8bc49f991a7bf3dab95855dc450777b9a39453 -->
<!-- inspected drive_optical 20 light 1bf7e0b310b5b0b79dc5fcb4aea282eb032a2d42f2fc36d3beb14702a221f91c -->
<!-- inspected drive_optical 20 dark 4af76951f01fb2f354707b0499577b39aa06129b5e5c8599d86f6e00da9b3f6b -->
<!-- inspected drive_optical 24 light e44f6042912563f1120f3b880564bbcd5285a99c0092045b32bb375a2a1ae50d -->
<!-- inspected drive_optical 24 dark 697f53d596fcb92345bd722bd8b511666c19708a91738595a81e7c90dcb7cced -->
<!-- inspected drive_removable 20 light 62f934d92ad00b58ad036bdd42967fbfdcf7f976edf01b356a0ed7aacd5358a4 -->
<!-- inspected drive_removable 20 dark 07cef0edf60b38a607a50fb9d7dfd58f4b38f05ebdca81699e1ae0e7f02a0b94 -->
<!-- inspected drive_removable 24 light 0768983658d84bf109a84523a1045e43f82ad1c18ff273f091b6ade22cd9245e -->
<!-- inspected drive_removable 24 dark 2d443ca4acd8f33befb0b498c866c8f4caf372ad7dcd8324768c2a829ae5f968 -->
<!-- inspected drive_system 20 light 934016e3fa897110dc388df7454bdfe850efe09070962ed5475c949a2dffd9e0 -->
<!-- inspected drive_system 20 dark 0c4cc511e572b9253d7031fa8472f1c5473775dd50e889cecdd0260ae9164fcf -->
<!-- inspected drive_system 24 light 3331b6523e72961b742c6635d2fba17c3ff9406d3beddaf9a179371440de1bbb -->
<!-- inspected drive_system 24 dark 6730d35cca401d64c2b79659a09fbb89e874e380bd7fb8d798a6df01614e88c4 -->
<!-- inspected event_viewer 20 light f945d0aa4b953f8924fcf095252fd5eeb9747bd60c55bd89221a5e72f61f284c -->
<!-- inspected event_viewer 20 dark c73917c91450f7bf5cb2ff6a807c3967a6e0c3338921246ae8d0e8ac67e58ae6 -->
<!-- inspected event_viewer 24 light c486a0038f121927f0832f32bb933a3ca7f08bb99e00de457ccca2d89447024b -->
<!-- inspected event_viewer 24 dark d7bd146c9e3c6ea5d94907f4556706a8455774c6c411f0df8ff5440bf332eaf1 -->
<!-- inspected exe_default 20 light 45b9e5adec8c8a4c1220b2ea1f6b4a33190f23960f169c42123ab7df6e242790 -->
<!-- inspected exe_default 20 dark 2c6ffe68426a8d5d86483e4fe29a8534d4bb48c441ee589be4df33dbde4d26cc -->
<!-- inspected exe_default 24 light 3afbecdcb04fd69a130968ab078df33caf9128fa5813d451780f3a07ce9214a2 -->
<!-- inspected exe_default 24 dark cd3b8ced9de6116a220485367fb21ba79e1db062038a142461a7788994826caa -->
<!-- inspected file_archive 20 light 651c7a93da48e8de610f0b694d8e031ce268c2e2b8ed04cb9a3da748d7e997a6 -->
<!-- inspected file_archive 20 dark a76eb244cee2a749dbe9474696d1585f888806a06ad436fb10d4fab5b8d42612 -->
<!-- inspected file_archive 24 light 73b381489c6ea0b1eba5a8b29829495e3fb1b3d78bba18d15e1715fd48c635bc -->
<!-- inspected file_archive 24 dark 8ffb1ecfce38432ec26a156df6c9dd5c122cdf22b3c724fd0d306d50900565c8 -->
<!-- inspected file_audio 20 light 366feddce02a5f6b2faa70e25ba7e6170f8e1ea116336b354a879b3233a2010c -->
<!-- inspected file_audio 20 dark 02421581084b3400336a889b52d06c948d429f1098499f2031b2b0e40ff47278 -->
<!-- inspected file_audio 24 light 38774130fe5bff17a45fa68ad47af039c518740609f74efdb2497ce512abfe6b -->
<!-- inspected file_audio 24 dark d2b2e1d5fc36652faf613d8a74216c0aeb2e076e840d1f8b44743df8cab5e759 -->
<!-- inspected file_calendar 20 light 63ee4a9c18b14c844d91756beab9ccd94785013a33b57941e2f4fe5249512915 -->
<!-- inspected file_calendar 20 dark 807539cae19897e0d512f5551b4cf6e328205f9217cc8e0453af4fe460cf32a6 -->
<!-- inspected file_calendar 24 light 48ced2149694944b7cf469694a180f953fe0964e5c66792feede42cbbcab481b -->
<!-- inspected file_calendar 24 dark 05ffbf2aff015d3d3b93241f7e9a132c7bf53ccc84df81a85427755bf2593136 -->
<!-- inspected file_code 20 light f9f81e532e51c3ebbcd7052cadb5068f28cd2f20fcff63d7f9c13568259d436c -->
<!-- inspected file_code 20 dark 0399b0ab382d530400da63aabdadbb7af8c71aef707451cda5dbfffe9611449c -->
<!-- inspected file_code 24 light 2b3f7d3bbb1a81fd6157524bda0886ac57dda34bf07f3e69664c7a577c0c620f -->
<!-- inspected file_code 24 dark 4d52401e55e0375aa9b4ce2f9ff980ece3fb6deb312b7249fefe032fe17e5b5c -->
<!-- inspected file_default 20 light f0a51a759aa73c12f397c3f989d4a137ec2fd089cab2ea32ab614746a7fdb438 -->
<!-- inspected file_default 20 dark fe5e31b3ec116e65e05475de466173403d1fee2557f7b23c13982d9762566c06 -->
<!-- inspected file_default 24 light 2ecf9da55d01ad8334811628f5c641c25efaa00ef6996975611421e91c82347f -->
<!-- inspected file_default 24 dark 2e0210fa93bffa06262fd806e519666c0d94975d2a2cb1c4c46832dc7dd750df -->
<!-- inspected file_disk_image 20 light f626d420f23d214ec01aea65fcca90fdf255c7ae322373ea58d4e75a0c39df12 -->
<!-- inspected file_disk_image 20 dark 9ba28426df12589e871853fd410019c3a8450d910390a915fdad6a67f664bd44 -->
<!-- inspected file_disk_image 24 light 85261deea2ed03fef436000bdd555b70b6a2b570b79254dfe47594a2a670d484 -->
<!-- inspected file_disk_image 24 dark 70d5f95611a9203f739fe9330b8c76e802b6ff32627de883815b81a93bbaa039 -->
<!-- inspected file_document 20 light 83d2069424a13805422c018a5e2bb9a87e35957147edabd756830889dbcb2f20 -->
<!-- inspected file_document 20 dark 47160791614e98dd5630ce041cc7133e531b0743f48cfc02b3c53cc504747c65 -->
<!-- inspected file_document 24 light 4d8b2c99f276892cf7fa22df4f0b81227cd4124c3ed137c58cb83b64f94250c9 -->
<!-- inspected file_document 24 dark 8332926f55ea690b509fdd1e4d604f5459653f153cde9c35c11bb8e79730627c -->
<!-- inspected file_email 20 light cf066adbdf05c96a63acf5c6d6fd2c0dd5b824f645d4ce31dc291ac6f934700f -->
<!-- inspected file_email 20 dark 43782c350be804ffbca1519a10f73599db0b5ca44efab931a2dc46969e8bdb4c -->
<!-- inspected file_email 24 light c165fffa12f67e17845b73e2a4dec5d02443c70b69fe49b8e5f184533f83eb2c -->
<!-- inspected file_email 24 dark 67940b5b51ec8d946ba1a773203d4db3ed9a329bf5a185a0f68c5753c8e77b54 -->
<!-- inspected file_explorer 20 light b09e2ed719e5ae6b5f6407490f4300dd555c8c139f4921f897b5397516a8da92 -->
<!-- inspected file_explorer 20 dark 533d8ee1c2bfdcab3a7ab71419f4bc476381757b3770fa25b949bb83faebb86b -->
<!-- inspected file_explorer 24 light abb0c6ec30a8e01047ee47a58076b09c314b1ea5d025f1b2e0243849ffd47456 -->
<!-- inspected file_explorer 24 dark 759e800d503601f63426aa225006faa7ea5ca5952f4c33d1a0a94c46fbf38335 -->
<!-- inspected file_font 20 light d40ee2c97ef1a6de01f827e34a5b2fb6129a6c42e7e47455f066d8012188daf9 -->
<!-- inspected file_font 20 dark b88ee89318f726c5eb5b605f65120919c49fb0dbf8dc6f92c603bc4914101868 -->
<!-- inspected file_font 24 light 007745b3995b4245d8e0175b94c11293f24bd3aad2a45d55f19ea1590ca837b3 -->
<!-- inspected file_font 24 dark 2b3df54124aeb35580a949823302486fdc057aa8b316c7d3c58fd5951a1070c8 -->
<!-- inspected file_image 20 light 853296501ac0d657b515357a572e9323f41e5f8709e811494331e5a259c08d40 -->
<!-- inspected file_image 20 dark e58f98b5d92905b6b867402e6e984b7b5a8eda4828281ab9a8345d6c4ba2f9b5 -->
<!-- inspected file_image 24 light afb6866a0a22a17a8ab67fbb97a858d275554c70a397d4ccad88579c1d03c8d3 -->
<!-- inspected file_image 24 dark 72cf3ab96e0aa304268a4c6ec7c1b8b099973a6507b7b822623fde867ca90309 -->
<!-- inspected file_package 20 light 65475efd5833d812e5d1445214180b3d66bc62d3b3f3660d77eaf4941e828d85 -->
<!-- inspected file_package 20 dark 459e0da94bf6dfc167889149efccf65dd146aaa6f5525c86b293d3ca23343033 -->
<!-- inspected file_package 24 light 8ba94c08340dd97e173001887d7a9af07fbe97a09e39dab2bea23bad8223b9dd -->
<!-- inspected file_package 24 dark 64af848d22a395a38b5b580880392e6942b8c2e359d8bdbd5e9e5c9f17c2e60b -->
<!-- inspected file_pdf 20 light 7b8eeecfb62ea30bc3cbd9434679aa994848ebbfa152d56f45d568ba52dcd265 -->
<!-- inspected file_pdf 20 dark a09e17acf784c68a85da55ba3f9f90547b392af861f25017ddfd05862fef72b5 -->
<!-- inspected file_pdf 24 light 9a11ecb248e3c7522158f39d180dafef4f5b5a5461435b5e38baf17a4d9abff9 -->
<!-- inspected file_pdf 24 dark b65848b7acc4c8793d35a365b1fb0d7f59c97a8b820fd2cbea06ce5a4c8f50f0 -->
<!-- inspected file_recovery 20 light 2562fc8db6a5a667312ee9636d956a794d89f46d3eb12d818d884ecffd513cd7 -->
<!-- inspected file_recovery 20 dark 6df1540cd9ef9742ef204b3d32ee5de2984c61d559dee625794b1ba61f932ef6 -->
<!-- inspected file_recovery 24 light 793aad9db1dffb5f5366ff98c4c20a0c90979d7b09e457d2ed38c2bc95922593 -->
<!-- inspected file_recovery 24 dark dddd2eae44f91d50131b3a79fc2fc1713540fea2115c4e77d72ac50c6ec7b062 -->
<!-- inspected file_video 20 light 0a2d5bc8f88261f13da9496b95fa1d97e96df9cbcf0e68fe7ab4bbd65157142a -->
<!-- inspected file_video 20 dark 3e10bb3780ce99206e8d59f54a28c4eff158986f9819a35cf3de290ce0f9f8c4 -->
<!-- inspected file_video 24 light 18d2ae2695c9f27628a5de9e828fd69cd5460562d2eac2c4413bbd43a8fd4867 -->
<!-- inspected file_video 24 dark 0ad93370d1c133fc8879dba369098d4c18cc497a2c02760e7222d323b0fd7d2b -->
<!-- inspected folder_closed 20 light 032cc24bcf76fdd2af9d2f7a52b31dccdae9c10000e035681b50fb4c7e0d2d1d -->
<!-- inspected folder_closed 20 dark 05304d3d426dae511bcbaab8a90f067ba114ea7d2cb58aac46152d58108e6b36 -->
<!-- inspected folder_closed 24 light 590c7c660f03699dc6ac8622b30a6026fd98808646791fb85a9125ab8fd7b656 -->
<!-- inspected folder_closed 24 dark a28bd7385ecd29dfc1d295074e631febf4827c0e7768b0e3cc19cab0a8ba414c -->
<!-- inspected folder_desktop 20 light f5058604e9d074b3cf1064e3656499e3996c963b6a3f55aa3cede8348d0b1e95 -->
<!-- inspected folder_desktop 20 dark c00070e68ca5e79e6c623eeb48ebcdfda66faf581171e6e1dd9852f22d40f081 -->
<!-- inspected folder_desktop 24 light 591435a0d333ff29f9fd7467280f1cbdf5c32f7be75150cc76015dc85898f297 -->
<!-- inspected folder_desktop 24 dark 22c05320f8a703fda075aa3c458fb314ec8668a1e6d2bc33eadbff044fc68b87 -->
<!-- inspected folder_documents 20 light 903bfbc4b3e63a0d8fe55d143913105ed07b8e173716fa2561f0703120d41b9f -->
<!-- inspected folder_documents 20 dark c765d5797fb3f8562931b9359e8503d5ed28815fc01692273956973e6b0fe0fd -->
<!-- inspected folder_documents 24 light 8d7cbebf1f45d9c847477f5b0bdec9ffd55269e9f402686a4185571a417cc622 -->
<!-- inspected folder_documents 24 dark e6f765b4852939b56327b88e3393b6c36f969b8e0680102aa5844c02552ae5a0 -->
<!-- inspected folder_downloads 20 light 2706c8a7ac05c0840a70e4e8a619e45766723837188e0d9c70a3e588a06f8546 -->
<!-- inspected folder_downloads 20 dark 096c7f2777921d5e8d94877c6de1f336256f1880cd99aa2945333ef47b6b59af -->
<!-- inspected folder_downloads 24 light 369a75b15feed91fd027b5317e382fc6cf674d36580487172ee2da9234f6bb5d -->
<!-- inspected folder_downloads 24 dark cd9b2b1f0ab7d9412b1201ef6b31e0bedce21e2c9fb358ba631d3db4581bad6c -->
<!-- inspected folder_libraries 20 light 0a59989b8be5e71559b3ef1e6c023b49f3aea6333394c47ccf36bfb908d05343 -->
<!-- inspected folder_libraries 20 dark 34f29093cd413a8bb6cb7993a9e4702e8d5593956e5a994d22bcd356bbeedf4b -->
<!-- inspected folder_libraries 24 light a57b4133cecfa0ba791bf3ef2a433cb5240f4ab5c5dc5495e3bedf40af1cee1f -->
<!-- inspected folder_libraries 24 dark 007055151ef60c7efdc34f64c5fde9db1b519589b723b402491111c47931007e -->
<!-- inspected folder_music 20 light 54ee9c5d2044d10cdd03bd228fc6083799c57497a7a905e3490916d7eddef4ba -->
<!-- inspected folder_music 20 dark d2d1ad89e8eae765e5c61c6facb1f35eced91a460e9d4dd88731ec77b305cc4d -->
<!-- inspected folder_music 24 light e5b9172d1a87c0f87b0c956a7370808dac0d4621fb3f94d58c306520e1ab63d2 -->
<!-- inspected folder_music 24 dark e1327e15cd2dc83a3fd4623231b9b33748f134b4b74bcf27c50eb4c2b407b24d -->
<!-- inspected folder_open 20 light d2c62ffabaaec7a01393c6def7078e8f0308d2b7c51f208c00891327181811e1 -->
<!-- inspected folder_open 20 dark ecd36f1480529a7e9dcf504bfb1ab56926b677b917da63e435aab8d10f1d3094 -->
<!-- inspected folder_open 24 light d0db027670d3b2f8fb4384ba46211a0be05e97e5701a5ed27da100bd0a2e06c5 -->
<!-- inspected folder_open 24 dark c4edcc2928c5ea656d58415a0d99456f133934e4d81b3dda7cbcbb16e0a41604 -->
<!-- inspected folder_pictures 20 light a5a2ab0fb131011946b6e75d08e10b27bd383a503f686cab812ee2e67ce680df -->
<!-- inspected folder_pictures 20 dark bfe171c0566afb034d4fe6a11b375aa8889367ad8a5cc44497fb2013a97ccd21 -->
<!-- inspected folder_pictures 24 light 1674b913676b3c5a4bbf11237373734988e12f910e104dd97a8ee752795f0df9 -->
<!-- inspected folder_pictures 24 dark a03c89790c8982e21f6c73c34ef64766e28b27f5b5628bd9e42f73e3f96eaa73 -->
<!-- inspected folder_screenshots 20 light acf3b1233ebf08cdbac6c0067e37d8f66ec4adbbb18a10438e37838aaa7a35a1 -->
<!-- inspected folder_screenshots 20 dark dc6c2105ce023cb08a059fcf7500a2344b5678262baa7b7887934574b8f116a5 -->
<!-- inspected folder_screenshots 24 light 6f42d20e152005bf77b44794a175aa555d4301f6a18c1562bdbe64c9ff520a3c -->
<!-- inspected folder_screenshots 24 dark 6956bb0a93488fda1fdc8e8d88b4a7e78594f554fb2b9786d3a6f0b380c59ac1 -->
<!-- inspected folder_videos 20 light ae6fba2400f70c0b10c9aeeb468fafb98cb1ef7edf3bee957f3cf57fa58139fe -->
<!-- inspected folder_videos 20 dark 204bb4b2760f1a66811ceddc23e08917494710d2cc94701280203aee2cd28821 -->
<!-- inspected folder_videos 24 light 086912351be43fbe03f6b93dd963aac537f6a3f053c58e14c71c5f2772650117 -->
<!-- inspected folder_videos 24 dark 5aeb2d512745347a9d9f1ac6c6e7fd3ed9d490d92afa181fc28387f749f23977 -->
<!-- inspected gallery 20 light e49a3ee6c6ab41b6df95d40c8a0e555ad358b96dd6ed12eab703324d3165d505 -->
<!-- inspected gallery 20 dark 04d3c2e76962fc4dc0e1a8b88df691ae05879740ade65524e8f6ff67bdfb5f95 -->
<!-- inspected gallery 24 light 94e07f28ddb95920f2833b21437264eaac45d5279534a6f686882341ffc51433 -->
<!-- inspected gallery 24 dark 31d066d716a6c90683d1b2248d99c213ac067b7170e2fa480cc47a2b8267ebe1 -->
<!-- inspected home 20 light 4b9e0bc37ba4ebd504aadf2b3822f20d21540cc83af772f8712dbb213a6d15b5 -->
<!-- inspected home 20 dark b14f35622f69bbd679b09e0901934146841645adb195be5c82ec0e9b509afcef -->
<!-- inspected home 24 light dbb908d8e4717f20da5ca59367ca7ff20bdbe908e05c4d27a076b32afd907c62 -->
<!-- inspected home 24 dark 1dc9bde03e48ea17623ef4dd2bde7f1b1a73faee122af23f54e69019890731f3 -->
<!-- inspected installer 20 light d7398d732b725a38e9d24ed9266d6edf0c7f2a8b188fa86485a1778ce0ba505f -->
<!-- inspected installer 20 dark 90181606dee8feab65227d884167128d3ce28c3fd6722d71417fb8ad3b1e58b8 -->
<!-- inspected installer 24 light a9091caed6af01fa8b2026f154043283f55dc4610958bdee3652003bc96b7caf -->
<!-- inspected installer 24 dark f6d9cb0cc092f65b82380ee8eecd6e93025b2e02c2a0b4196d7a51552a0f7d0d -->
<!-- inspected live_captions 20 light fff3751f596fdecb2c2acf87af8c08662a6ce2ace1faa4997eb07f655eb44a72 -->
<!-- inspected live_captions 20 dark 20b0ba86d79f26748936ecefc974e65d7e1e3263c7c4b30c9caa3ace19ad40c8 -->
<!-- inspected live_captions 24 light 14cc186bae9531686e64ca77aec7472d03af63ed1dc875ef142f631f1ac0a967 -->
<!-- inspected live_captions 24 dark 6c5db2dcc79a3b7d729c85498e3056aff9338d01b16bbab7ee015b73c5897beb -->
<!-- inspected narrator 20 light 87cf2b21986c45a7b67de74e9537dd185d06aa8ef6335643a6873ebff71dd1bc -->
<!-- inspected narrator 20 dark 00af7a79f149b55c7594518d1f3c18f953d10ce594d4ba368bcdb455927bb08d -->
<!-- inspected narrator 24 light 8071bb3fbceb6407eb0e94d9d6f30741309b508dc7d359be1fcc7601ed8b02c6 -->
<!-- inspected narrator 24 dark aa10c53e8c332124bfc8cb6e9a78247b6250524235474e0aaf6f70b19a8eeaa8 -->
<!-- inspected network 20 light e3ec9f0b46a7e98dddfa0fedf85767f8c006a27cf1d18579d58c40b47af21685 -->
<!-- inspected network 20 dark 7a829842b1b8c38a7462a83231ff8291b3fb516b07175104904df9416a397f44 -->
<!-- inspected network 24 light 3d49afb5203c45e2a808581403ac69238b638b6cae067f052ee6dfc10f21b990 -->
<!-- inspected network 24 dark 30aa8ab675463264f39b49914a57fdaf95c424e6ae7fe1c82b7fb76f3871b102 -->
<!-- inspected network_computer 20 light 0f08e87ca8d25e7aa7fbd8bf8ae639df5abfae3c9455eb90aa244a2c2018dd73 -->
<!-- inspected network_computer 20 dark f22fcd80d64d5cb56bdf5e0213bebb95a725d66477c4a3e1735f58219c00c297 -->
<!-- inspected network_computer 24 light 3c7e875881ea6a54bab10fae400fd20fb04bb6ba07ed40fc2181c43d5df42e37 -->
<!-- inspected network_computer 24 dark 034d279d8c7f6fc91ff78ac7b870d63b8815408eba53f0016feba0f3a3618f84 -->
<!-- inspected network_share 20 light 259d3023e542979cf63f6f2b343ab4e0e963d48fc2887a37a003ac383bf811bc -->
<!-- inspected network_share 20 dark f9aaff9e6d1a44a0e3efb32ba2bd65c117a6d9ccd5ccdbfcbd7cb88fdd503e86 -->
<!-- inspected network_share 24 light 37a4f8f549e257a6955f35c8df60bb507bbdace48cd5029a6a6c48dbb959e42b -->
<!-- inspected network_share 24 dark f5fd1c7186acf8d3c32e81dfd21f633fc1eb9ec80a6b2536fc9623b3d319d43a -->
<!-- inspected obbrowse 20 light b5ed1e38de0cb344fda1689b8d1710c529b2919e2a1364ca167c084307ff7d0f -->
<!-- inspected obbrowse 20 dark e7f65252c4d3776b071b700f78f88fd1a40b0962e7021ee31e55e8fb9a00c747 -->
<!-- inspected obbrowse 24 light 2ca27c67fde0582d06da2704a2098083b829fddb40d5ac212bf4ae295b100e8f -->
<!-- inspected obbrowse 24 dark 827e7d6b2ec37709da103e454fb0f2573bf19cf33cc9dadd5df0db9974f67b41 -->
<!-- inspected optimize_drives 20 light a510398bf7f450bcd265c3516f21c11d75293c69c9419d332b816fbfaab4c2f0 -->
<!-- inspected optimize_drives 20 dark 049021299a34058155c83ebf0fbbf1e0cdbec537462793c4227825ac44ed9fed -->
<!-- inspected optimize_drives 24 light c8394d2c520f419f3f371a6b5fe96abbc2fd4a65d07c260df9e5046702a79f47 -->
<!-- inspected optimize_drives 24 dark d86d67f35bd1154b9edbb85d23126fa8e4bbf8d5e4dc594b7353c02fb87f5f89 -->
<!-- inspected recycle_bin_empty 20 light 1057745f677216a5316ae1ec53a341a7f446ecde8fb01d83e1471d51f3653735 -->
<!-- inspected recycle_bin_empty 20 dark eac68db95e529a79a916c7d49c1e50754824e141b9de74bc4746ec020b0fc874 -->
<!-- inspected recycle_bin_empty 24 light 939b3d5799c73ccd97fa165f24394118cff396a37c1b61e1d08c1d0071c91595 -->
<!-- inspected recycle_bin_empty 24 dark bcc6cf70f8937374bef31c3adb1a2ce16b75f9d3a18b4e5eb77ff8e8571393aa -->
<!-- inspected recycle_bin_full 20 light e97769e2abf773b80eadc3baa0078355fa8b87b3d71c91bfad86b337f15a1e68 -->
<!-- inspected recycle_bin_full 20 dark df1cc282fc66c9ff0884da8c12593bfd8f623dde112a7eae152edd3762316633 -->
<!-- inspected recycle_bin_full 24 light be82582d7d24ad423c1c324d7f3c0dc1f5877a0dab12a24e47fcc46a8a3b25dd -->
<!-- inspected recycle_bin_full 24 dark 5c16c1ca8f8b4c8ab8332c7eea5387d5b413ff75792c95f78aea1e3e79d40572 -->
<!-- inspected registry_editor 20 light be0e39f0eddcb53a0c0c4cc681eb409556e71b3edaacdbd24d1235b17ca46de7 -->
<!-- inspected registry_editor 20 dark 1a978870d02ca02bce0e0dcf0820d0027c5070ac83a1c2e99647c0ee6ca5eef7 -->
<!-- inspected registry_editor 24 light 0fcea8ba4c9fb7ca84cf278f8e65276b2a9b57dfe7cf77fc30e58db5ca5762cc -->
<!-- inspected registry_editor 24 dark 9311ce4915d6a5fd21ead4255f168799ba1251c1451e31b033c1803d0a6b8601 -->
<!-- inspected resource_monitor 20 light 8d4297d4bbc9d344a967f71b734426855bae719cd6b6e5a86e5a1776b6110629 -->
<!-- inspected resource_monitor 20 dark 874fe7df9759281c1a4498cfd63b7113c3c7da4d7737e1423b32eed9794d9664 -->
<!-- inspected resource_monitor 24 light 65512384933bd3d942afc1308f833a5352949f3d1da6fba2463b4cf93c302bb2 -->
<!-- inspected resource_monitor 24 dark 40600d28b93271a309f431cba32eb5093f0a7de7ac1aada705b31c0575381474 -->
<!-- inspected security 20 light cdbf49035f5ee9c1f69b8313a16c8b828657ebd355011e44c189efe90af38e9d -->
<!-- inspected security 20 dark e630cf7a2060a9d913af8cd308c0baa060d8e94ed8e5bd72fce7c435c24302b3 -->
<!-- inspected security 24 light 5f1adb3fea3c990e67ac210ba3a062f5f70b9b59a9ea56565a0b4e66a07c3c7b -->
<!-- inspected security 24 dark 5cea72042db9e26b36875531a41e647f1e3be3fc24768c69f70922ec41cad3c3 -->
<!-- inspected services 20 light 0494dba254531383e089a0c399ac0b9135ddea71e7a1473e27069d0d0271d973 -->
<!-- inspected services 20 dark 018efc9e21e8883740ed75e90c917a0c2f71b4da1db048987a79175fcd7919bc -->
<!-- inspected services 24 light aa5b4272f4e129465afaf44ba67d119ef27900ea9244d42cfdc57c3b4a80df28 -->
<!-- inspected services 24 dark c43bd0cb0c309ca670d3b73ed3ea983f58835e8c64742d85c40560b83ba8810a -->
<!-- inspected settings 20 light 4eed65af27c51e1d07214e58c0ee6db096230e12818833e83ee667043d9e8121 -->
<!-- inspected settings 20 dark 8b58b43b92bf08e6aa3110176e40bf21c54c32cc144e061ead6862cc4ed599fb -->
<!-- inspected settings 24 light cbb9cd987c84d52c8c9ec94c6557b7c911f40d03c2f57a732d61028e17d57aee -->
<!-- inspected settings 24 dark 01406c9f7b52d63b7c2f2fa964cfc294662f277fe9dcec8bc79ae9fef1fadf8d -->
<!-- inspected settings_accessibility 20 light 85ecc846abadeff05a497cb75c1b97b969efbd0cc275a0c91bbd117efa932e64 -->
<!-- inspected settings_accessibility 20 dark 72bbc4f7c0b8a8dec2eccd922890351a5fb592745503a8225a6fd463f2d30095 -->
<!-- inspected settings_accessibility 24 light c22f0da63d80bf5c11dd54dd5ac9e6515a7d0483de3a5c39723a2049a717d4f2 -->
<!-- inspected settings_accessibility 24 dark eb9a75122abbf856110632c9a6ef23f903bd592baf1df88f8c7139de4c4c2c99 -->
<!-- inspected settings_accounts 20 light 664b063822a3f936cec3e7c78c7f81e8b81f3673ca353f2598cc1a8e3ecc6382 -->
<!-- inspected settings_accounts 20 dark 8be6a11c52700dd58213d57f48d0cd758750fd4b117ac8ec57812140568cb130 -->
<!-- inspected settings_accounts 24 light 9ec3f38d25c211aa2b20073653b5064610c1c94c7ad69febf820d22e7a2caa8e -->
<!-- inspected settings_accounts 24 dark ad5acbcb1faaaeb207940712ce5accfc3c8d60a310ee19410ed3d5e9a2d150f6 -->
<!-- inspected settings_apps 20 light c448efc81430f0628613a7fa8e6d067dd5fbd983899ed42892d603802685a3e8 -->
<!-- inspected settings_apps 20 dark 0bba3e4d953f55b8e6da4e3a615ae7005dd964b5931a31296c9d2f40306379c2 -->
<!-- inspected settings_apps 24 light f35f9c77cace26709ef7e03ee0ce4c3bce7915a7197696f9b9c95e1cda5dc79f -->
<!-- inspected settings_apps 24 dark db30f7f64835a528e6ded5889e2ec418afdaa24833cd065261c1a9b632828f67 -->
<!-- inspected settings_devices 20 light ea881f4e952ed4df19d5fdf59b1872793eed3ac4c3df4072e6df118db372dacb -->
<!-- inspected settings_devices 20 dark bd3bb1b61154633aec61209368fdd03d419d96f2dfb9bad2891ef70b9cb58351 -->
<!-- inspected settings_devices 24 light 7af8bda87f592804767971b3802c72d18953c8420cdd807c0b8f0d68f9f3f36a -->
<!-- inspected settings_devices 24 dark 41949097aee231de30fb72065243fd7b115b7230b51c336c00039c561b153c5d -->
<!-- inspected settings_gaming 20 light 24b777723abe4bc674809b2bbd2da11559c09927ca9651111a19dd2617c96a88 -->
<!-- inspected settings_gaming 20 dark 1ce20e5f48743e09476c73164f69f496408d4146fcf7b58a4496970394593f89 -->
<!-- inspected settings_gaming 24 light e88586ad7a0fb39deedc5ef02e1434a9469fb14e957a5ee685de4ad393bef341 -->
<!-- inspected settings_gaming 24 dark dd9f8ebfde0eb88a51a64bee709bed331da2e1fde881daa4e3de7e7cc792e7dd -->
<!-- inspected settings_network 20 light 3b08416e41d279c68058c1d1a50849a8e7946657ec6f4974756297589ad51ff7 -->
<!-- inspected settings_network 20 dark 1e6cc52750c2efee910d5d4d5b966180956ac0b3602dfea7d7811e5f56721427 -->
<!-- inspected settings_network 24 light 08575911e0ee1613adc8eed8bbf66be6966473fdb9563d5eca920a14b056a8f1 -->
<!-- inspected settings_network 24 dark e592b715230bbca4806ac3ea4f0886d4036951a1f490032651bb99479df8512c -->
<!-- inspected settings_personalization 20 light 1bc789205df2fb78d6ccb48bcbb71f06887661fea9bdfb7e54606224fb3f8f78 -->
<!-- inspected settings_personalization 20 dark 0abdcd28e26a81739c2d066286671f2d9b16fa35ca0b25c7b10a0c651035f0f8 -->
<!-- inspected settings_personalization 24 light b0e3a5012512b94276534f27d82cf82af86a37f46fb29c17f553f6dcead7dd17 -->
<!-- inspected settings_personalization 24 dark 451959709bf0d0c59990d78ddfbf4524ecba5593696f5a9e3cbfbab86926b2b1 -->
<!-- inspected settings_privacy_security 20 light b79f98cd98d3ec34b9d524c4e93406c4988e0f102b0f497659a4120c8c17c732 -->
<!-- inspected settings_privacy_security 20 dark 176e2c8aed141936570f10eb611ecc6248b07ecb98df72a1b43844743a6e2855 -->
<!-- inspected settings_privacy_security 24 light 8f8d82f37645e4705c7d09abc61f2ddd2ad71ef6d3a8305407c597c7a30e8567 -->
<!-- inspected settings_privacy_security 24 dark 9fa3608a46561f53025a95b5dca6a49579bf8dcc16d76b73f845b76a888f232d -->
<!-- inspected settings_system 20 light 0eb3f350335670b6b60d0929ab5a07e7d04d32e52499f93ac3b423a5523b0f83 -->
<!-- inspected settings_system 20 dark 33c7af66bfd645f62ec54b0d302e17dba541d38ed48782d53514966a74547fe0 -->
<!-- inspected settings_system 24 light e8cd803ae7ae9645340734616b88902ed4b53eec147414662595e7b7ff5a4185 -->
<!-- inspected settings_system 24 dark 8660577989318696333a8fa4358e45bf56453f19a664133b3fbd72246d45e00d -->
<!-- inspected settings_time_language 20 light 3a9d1a4202665a5259c7dd610c03933f6c20a4b933e38770ed6bba9c0f489211 -->
<!-- inspected settings_time_language 20 dark 065a573576a3a8095b5f279bcecb8cf55f46413fd0d655f9c7683670efdf4646 -->
<!-- inspected settings_time_language 24 light 71ae9a07c45c7fa38e9420f4a8404466453c73bb52220f1e3c27900d5ec3bacf -->
<!-- inspected settings_time_language 24 dark 998786c892e794294284d33d444806f46f23624659db5baf5693d46a08cc5504 -->
<!-- inspected settings_update 20 light c8cb6815b531dcf1efed2ba7ceeb345dcf538df25b4bf2716681a1667c582a79 -->
<!-- inspected settings_update 20 dark 804097c8fa1ca903659b6b70deed1b9ed63397451263ec8c4ed1cb4fb817d321 -->
<!-- inspected settings_update 24 light 712ad660b418ca941ce2b9d2f24bed34742a7ae87cc9593202e2d882c8ef21fa -->
<!-- inspected settings_update 24 dark fd991fcd69534f31b8b2d2719209a8747bcca69e6737009f715ac12280bc07e0 -->
<!-- inspected snapshot_manager 20 light a1cedc15e5cdb55a879a16c1e0b6d0aa271732a809d81ee7c40b254cc996c21b -->
<!-- inspected snapshot_manager 20 dark 343bba700f1ab951f9be30d9e046451c5f17f12e7d9fbb30a45566b1f9d9775c -->
<!-- inspected snapshot_manager 24 light fa031633d4dfdf414dc6f2f5ee8d4d4af8f5bcd1d955ebac3ab5c93b2b749840 -->
<!-- inspected snapshot_manager 24 dark 00e4d2106f2de97712bf7ffaca70ddb7528b20fb5e5fd7d1a05380955ab058b5 -->
<!-- inspected start 20 light 9d9563e1d4559f8e64adb9dd5a49e177c4352103eba830cd1fe322e97b160c67 -->
<!-- inspected start 20 dark b55bb804d949e9744f2786b15fb8849c56012132132969d06c5ac52e6368107f -->
<!-- inspected start 24 light b4e82dd64aae9a14b99de787488c61a36a04aff4e3e3b8169f2378c04567e874 -->
<!-- inspected start 24 dark 32870bf189f57b8780b115dc43e78adde7ba7c3471c0de661efadaaf9be772ac -->
<!-- inspected store 20 light bb8d46771ba83098b3c13bdd7e0281c70e0905b9adc8869d12151edcb8b8f577 -->
<!-- inspected store 20 dark 2283c01604f8045094500a4a409979ce4f33016c7944f2c995a3c6e58c4c86a0 -->
<!-- inspected store 24 light 39f47204202e9e03432115427c7aea993c38d78ce30f38830fc4a24450583648 -->
<!-- inspected store 24 dark 48b9adb2a3f1752201a9fa4fd99fbd97a8fc159a6c9fd16f07db579fc1b86168 -->
<!-- inspected system_information 20 light 61b27ed195f7786ada200708b21ee3f1ee452dad2b45437ac4b83f3b24916d7a -->
<!-- inspected system_information 20 dark ee7032bd536045467d42c4cc92360d7fe444ef8517c9d9383af1a480c21e512c -->
<!-- inspected system_information 24 light db410fef1cf228a985cd16a96c09c9b8794b04ce1c32cea789116695d505626d -->
<!-- inspected system_information 24 dark 4dfd1018328ea227ca5eb0ad9eaa148e983d1ee196ff2b6d78118d3c7661931d -->
<!-- inspected task_manager 20 light 2f160ef6a48f3d5a891a2c23e479343a1c46365f4d1308d8ac411619de4478d2 -->
<!-- inspected task_manager 20 dark 56da7ae7c12b39f66c9a7ecb995f825d7965b24c9f08edd3df33fc139e47a61d -->
<!-- inspected task_manager 24 light 1d33d48c7757de3b08cded559a28df693fa58b755ad3db2d7cef5506d975eb3a -->
<!-- inspected task_manager 24 dark 5957b094900da728bd4742c99cd174487895133af527445c978f9fe6dca90220 -->
<!-- inspected task_scheduler 20 light 54616625fb4bdc6280e7189f37deed9683cf661ddb3fd4b5ae1bbd1f52fe9f47 -->
<!-- inspected task_scheduler 20 dark 240135c02c1d94b00c94a7275e0d7f999b5c8f17a4bcf25ada364c40e54dca22 -->
<!-- inspected task_scheduler 24 light 819f5d605dd8e056b674fcaa8e71413730199fdbdb9aee6a601544d516b56058 -->
<!-- inspected task_scheduler 24 dark c7801c8784f70562bd08a8c3ce55c0ca10d4a76c1a9daec0e74fbad72adc2e1e -->
<!-- inspected terminal 20 light 2370cee2043e46823ba749e524ed41d847ce6b8d81cccbe10208b8357d48b8db -->
<!-- inspected terminal 20 dark f618fda4e37294219dbe582bbf7476f01b142a7bb89e91eda1014d41a6f13b56 -->
<!-- inspected terminal 24 light 07f00edc06f04cdf63c716334fbdd11bb88d0d7e5b1c68cd57a70657a52cd17b -->
<!-- inspected terminal 24 dark 08bf9857f2564d5a717b6ef49e8659372dfe5ebf660d56b55a81f5cf96eab998 -->
<!-- inspected text_file 20 light de7aadcca1e86d0d0fc52a78728b91af3b5515654b776e0bdd3c71fef36ed5dc -->
<!-- inspected text_file 20 dark 57f91172668bb7e78548d8b1f306b5e719fbd889eb7a489e88cb6b4942c363db -->
<!-- inspected text_file 24 light aca863cb148e687ea13565ce01c1c9aec8e8a8dac48ac67dde41c1a33fdb6781 -->
<!-- inspected text_file 24 dark a72669302464991e7ae7d5657b854acb28a8d7ce481b87669df1e06c2cca543c -->
<!-- inspected user_avatar_default 20 light d393b6885bc4cf2f2cba6b126728f116ebb56ed894f82c83b11063f61a5c6683 -->
<!-- inspected user_avatar_default 20 dark 310b68ff7486f2d4bb2b2031129d3dbd8488b71c42a93fc581e2f6a0d6c0c266 -->
<!-- inspected user_avatar_default 24 light 7eaeebe35ecdb8354acecb14a61dca4f9ce06ec9607e4b5ee31458845f3726b4 -->
<!-- inspected user_avatar_default 24 dark 7ad8f61b2ba488d8ce4bbee0f444ace3c80558df0a6dedba4674fab4b7e1409b -->
<!-- inspected user_folder 20 light 8136bd354c4059f961f18304e5d3a90fcc1a37c627601ae516576290f522f836 -->
<!-- inspected user_folder 20 dark 6f346b8c523e9890af6ff7906a03d60908c2cc8957aad0d139282fc7619633d1 -->
<!-- inspected user_folder 24 light 9b76ee501072af23442f5a1087cc46ad41c2bc321a3bf0ae08b80d84a7cbeefa -->
<!-- inspected user_folder 24 dark e58be5cc4e7ce85ff256205ea8a1bb77e801aab5ee398de1aba22e13216eeecc -->
<!-- inspected voice_access 20 light 7f5a1c692a5bb1640f02709f8a288e9523f79d403d9970e00ddf190e617cf7fe -->
<!-- inspected voice_access 20 dark d1ee017529d1fa040ebc557dd53db5f7933c5aff65008f032c217d70f5dde509 -->
<!-- inspected voice_access 24 light dee2f2522e22b18cfd222d978dd9654930e7636a0490eb362138d7bcb6a2754c -->
<!-- inspected voice_access 24 dark 3138fb157c6df9a4b4d44787acfc2cd1069f420f9a80546d51335cdcaa594e57 -->
<!-- inspected widgets 20 light 3d002efd4bdcf3ed30425ef2addcb415bba949c8185d1c6428332561a996c81a -->
<!-- inspected widgets 20 dark 968c352ec904755ffcbde2a659971603baa6b12acef96c74f185bbe6835ea527 -->
<!-- inspected widgets 24 light 94156c3d9445889a51689675fcd25a86b324b33f64b05320f75bfb3b4c02462c -->
<!-- inspected widgets 24 dark 5e23e1309220c0f943cab5d50ab46fbd33cf656deb7a84bff3e2c6b5651832dc -->
<!-- inspected windows_tools 20 light 9130a802f7c03a744d68c17f36d54adb86b64280196fe552a9bd05a904250b10 -->
<!-- inspected windows_tools 20 dark ebcd76e3f190e6af3c5c678a2254dad9fde46baacd7df95b2c3dbd5f3dc8d8b3 -->
<!-- inspected windows_tools 24 light 1c24fd7c3c87706d564cfd7836ffebe21d7a165a31ea04eaffb0554a3b9d8731 -->
<!-- inspected windows_tools 24 dark 95caa00b8cd82d6da95a4d5e1ff780816f1465252c03352d4151c000970d8ad3 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
