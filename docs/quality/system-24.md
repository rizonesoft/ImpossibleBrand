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

Measurement SHA-256 `c8faf0ac7df68dbdc02024551555be36b834fff0c35a04971e313d207b50ebcb`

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
- file_image | 20 px | light pass | Green peaks on cyan field | dark pass | White frame surrounds scene | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_image | 24 px | light pass | Two peaks at different heights | dark pass | Blue sky clear below fold | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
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

<!-- inspected camera 20 light d8e93c979cd75b8f6591845e787906b2e8988099107d4ee95696606cef61788b -->
<!-- inspected camera 20 dark d97c4551f039a5897fca398c4199f0d3d519f72d27509ce04be9457ac0e9217b -->
<!-- inspected camera 24 light 4da262cddc64569790036cfd82f1953047371e99a930b3b965588269e6d21a0a -->
<!-- inspected camera 24 dark 8ff16348e84e5a852154854eb065ff91c67a26f80867a6674649e5766679a942 -->
<!-- inspected cloud_files 20 light e1f7ea069af5f8607762bf4c17861d885a89b6a3ea4c6bf744aefd9f7a8bd836 -->
<!-- inspected cloud_files 20 dark 076b06edac56aaf4e8b976d7a3beabeb29a5fe9e4eb5e77d4d0bd2c380f23e0a -->
<!-- inspected cloud_files 24 light c682d1ea6e7a16847ae22909e587fac38abbd27bd5e2ea177150cd3687f23ebb -->
<!-- inspected cloud_files 24 dark e462ad61100862cfa65f94b89f540419743e73315fb45254865824610947fb47 -->
<!-- inspected computer 20 light a02b67aac2775a6e3c19d2fc0b33fa13c54cfb9bfdc0f5baae2947ab900b6bb6 -->
<!-- inspected computer 20 dark 49a98a5849ec55d50b0e855f035e0cc0bbe5a8919250891e427b469333cb743f -->
<!-- inspected computer 24 light 493721980dbdcd08f7c102d657764268628c774e8d20f51455b865cd20fe84fa -->
<!-- inspected computer 24 dark bf01a0fa46ca29b7339d960074caafec0e1a7281c59ebbf0293534cc566cf6ce -->
<!-- inspected computer_management 20 light b4ad6bea71d90328b5b122d1bbc95b51eb1a0d04aefe85cb97ce5d8955b31972 -->
<!-- inspected computer_management 20 dark 33158709a34cba7a3984caf36958004eb1262daa9531283dadbebd6aa02ce6c9 -->
<!-- inspected computer_management 24 light a341ff05e3a05fa4b3d25a69cb68504fc19225be116b86a6b9165bd1ef8a5189 -->
<!-- inspected computer_management 24 dark 33aef90fa1c1e43856d5f39b762d54f6cb379ec6ff34357e0bd9417fd05bd90e -->
<!-- inspected control_panel 20 light c6d6fc5ca2f814020ad10854f14122bee819692c71b3bf7289846ac10a362747 -->
<!-- inspected control_panel 20 dark 7fea85ca74a8f4a96eb166cc679341bd2e036ff4812ff33a70388febf340b0db -->
<!-- inspected control_panel 24 light cf082df9c7c6ab92ab9899f78a92362118cc999376f47d3b369250905bfdce8e -->
<!-- inspected control_panel 24 dark 375f377d0b97df3fc4ddfffdd837eb48a7f93c1046a62ba6feb8bd62c5823f1f -->
<!-- inspected device_camera 20 light c100ffb42d682c865a2587c6583a4b206665b800d6d279fdab4c771afb502961 -->
<!-- inspected device_camera 20 dark 9dfc3224bea07d27451be8e872d571d136356eb517dd391eea8e95e432ffb774 -->
<!-- inspected device_camera 24 light b273bbd3b1172a153b9e2d7caaecd9b9ff9b9ad10fdf45c0596420aea12a22a4 -->
<!-- inspected device_camera 24 dark 4cc4538d139d261a12aab5c8c6f0ca4ac925a565e67dbf674de4e3aaf1ad3dcb -->
<!-- inspected device_generic 20 light 44954949fe18add0e9fde66bb9540a84c5579f9580ec7787da83778e9e520e6c -->
<!-- inspected device_generic 20 dark 2a17fef59e3c399b9a3fc9d31bedfa3d025583a1aa711bdbeff87ca3d81afc6e -->
<!-- inspected device_generic 24 light e9fed27a955bab79355002090c7b14c21ebf8776ca8534682f16b481a128fad4 -->
<!-- inspected device_generic 24 dark 8f04144f2d3342e47e5fec046b34f2ede39a04dbfe17a0d12e7d356f0d1d2449 -->
<!-- inspected device_keyboard 20 light 4f4a675d352837af6d09cc9c319169497680ee372fde283274e1c253c8797607 -->
<!-- inspected device_keyboard 20 dark 067cc2a54df286fc8ea60cfff0898c3e67000b218cd0447530a470d008241453 -->
<!-- inspected device_keyboard 24 light a10e1f967f346e872741b870fa27a2b6867345143bc80c0a5d43f45e01377cee -->
<!-- inspected device_keyboard 24 dark 21f79226b762c5c6ced51d2bf4684d016835a8bf7276b9540ef49ad00d541ac8 -->
<!-- inspected device_manager 20 light 1bd90c0664d4e1e5aff710242ac366b50909b0cb77f10e0b13e121b288d3ec27 -->
<!-- inspected device_manager 20 dark 0aeb9959cbc8a83cf63bae4e51babc456957b1d7685ddad7bba144c973227ac8 -->
<!-- inspected device_manager 24 light ae89944a845c25174f5bda36c73babeeec1abf66cda680c5fad8b1fe4d11725c -->
<!-- inspected device_manager 24 dark c9186e471a2e1cb5a76f04036c56d7a6f1af2333f333abdb29cc492c151b77be -->
<!-- inspected device_mouse 20 light 62d27acc7c9cbf7ffff481d02abf7a1cf74b3b071d01c058d3448e7ef5753c6e -->
<!-- inspected device_mouse 20 dark 5d6a7a0113964485445c311344d890acfd4f0d925a1809e95e3356fe9f780027 -->
<!-- inspected device_mouse 24 light 37945c8214f78febb118f59e80fa795779d0dee25721ad3ddd4f8546ca5b064e -->
<!-- inspected device_mouse 24 dark b8822973e73f49b4d469d3f1440b3d07464c9a9d70abe0723a3abbb4baecc675 -->
<!-- inspected device_printer 20 light 374c09444b5ea66c4e6a4f2c176a98db3b55e46740a9a9178d22d9f34a536682 -->
<!-- inspected device_printer 20 dark 5b9bfe8a342aac576b759201e77a222c8a134644fba45b7e0800e08a113f3a54 -->
<!-- inspected device_printer 24 light 765ffed08dd3714b6a11ae1a26bac099b2a24c0932a65b7f33e2acd712b32b88 -->
<!-- inspected device_printer 24 dark 0791e7205722d70a3ed4e69ad387c9131c075d7aa0d4dac5f4a7791e135075f7 -->
<!-- inspected device_scanner 20 light f408eac8337bea239e0532e525948f8f6685ae311486683e298d2b4415bb3c92 -->
<!-- inspected device_scanner 20 dark 9f88e7add0054569b3be6d3dea1c890e93bc9b3936db517f2a5f09d3283fac03 -->
<!-- inspected device_scanner 24 light 6641364860cf4f30078cacd1bfc225ac3d7cdfd506e13fa1c9ded47167637e6e -->
<!-- inspected device_scanner 24 dark 93815f25569e1031e05a67dc7f1eebf7bcbff6d4cfc972e181e30daa9ea9466c -->
<!-- inspected device_speakers 20 light 11153702971c263a1b6d7da368d093cc6a3c24910d7e9b73f38ed72bd901e8b2 -->
<!-- inspected device_speakers 20 dark 055c645c77dd4da6e171ac7d054aabfdaa601913fe54fe7069744ac38edc8301 -->
<!-- inspected device_speakers 24 light 5f4b7f01382c63e352f560d57924f76efde827ddb906c17170d4f08504529bd2 -->
<!-- inspected device_speakers 24 dark 4e092c33146bd26985a6af8e7028f24794ae03da6de2bbd8ccf005e23a634739 -->
<!-- inspected disk_management 20 light c34cf6f10e592c4e66a181c9a40874a6dc4c8b36ac83007cccb6e9e18c31c297 -->
<!-- inspected disk_management 20 dark e52ab28530110eb5ea04dd6bb04f4e80b2e89963b860a6b8954c7ef3e50dad56 -->
<!-- inspected disk_management 24 light b21562dd4708c379f049360550cc555d89da93b492b064120332db912396adbe -->
<!-- inspected disk_management 24 dark 1e0525f6b1d56fa8a7d351ac4323d5ee2dc70ef7844ec2b1d01073e95e6e5941 -->
<!-- inspected dll_default 20 light 4ba949eb2345c1b1f76b6e949853aa502277121e285be2f92ed43c8a4d5299db -->
<!-- inspected dll_default 20 dark 0d6f8692d6e920c178f7a353fb6a6aae88a9af9244d354c4c89c40ad375211ac -->
<!-- inspected dll_default 24 light c97c2ed1856ab7397f4efc457a90be9d11d69d93b33802d1ee0cd73eb6482016 -->
<!-- inspected dll_default 24 dark f40af62f4c7b5a4f9fb68a4d346b5245399cc9d650333f40e2860d22fe0f7f3e -->
<!-- inspected drive_fixed 20 light b77cc52ac5ccab54a17d8414c778bb0e6d6e3ac21dbf7275d8f3e0a621081a2a -->
<!-- inspected drive_fixed 20 dark 49085c0c704aba846ff4fcc04ca09342b65976ec61a3005b76f0f4412ae582e3 -->
<!-- inspected drive_fixed 24 light 62ddd185c44cb3cd4bab15b116f802d3b14042b58d425d02770aafaa2c034909 -->
<!-- inspected drive_fixed 24 dark cbe8fc26275b75de193276d3c5401b25960fb2d3b78a201cb835dda53121ba0f -->
<!-- inspected drive_network 20 light da4bea25436977f2dc481ddb69b32ecf4d46cd790fa728c2b734a45570f27e85 -->
<!-- inspected drive_network 20 dark d73d1a5bbd08784cf9faac588ce0be77c13ba43058376d6db2b19d7be1fce553 -->
<!-- inspected drive_network 24 light 6089ec392050bed4fffba692e509a09747f677f30d1928c2ffdd018827ec5641 -->
<!-- inspected drive_network 24 dark 88c33db904f99ec236f3f77334dc86a1ceb749b9f702f55c9108271723eea0b3 -->
<!-- inspected drive_optical 20 light 99b32f9985e6ff2b1de8be55b1ecab166694048da17632fef0ee2db200fa1989 -->
<!-- inspected drive_optical 20 dark be26aa23ee6c124ebdeeaa71404cd46c67674e0ea217c28fafd5f9edc46f7ec6 -->
<!-- inspected drive_optical 24 light a2164dcc0dd858216fa3384c432d6e4dd3eb9b0dd071327d9b81f67d8e5adc49 -->
<!-- inspected drive_optical 24 dark 2a8c2d8a5c0bc31890ca9620aab71b6c452c714af50b2a59e6603496d611a9af -->
<!-- inspected drive_removable 20 light 8c6d593551a877ef2c0154603bc3c06bff2ee089b268e25b76dbea960b36f5f0 -->
<!-- inspected drive_removable 20 dark 7b4582aa22d832ebdcfc179b65afd2e0c4514b7cf3af6ee04993c76c3862879a -->
<!-- inspected drive_removable 24 light 911b55a4f6ce629fade8282c67fbe6d3439848609450a5a858354b22b3a8777d -->
<!-- inspected drive_removable 24 dark afdef7b71f906038e4c5063a6bd7f4c1f3a7ce4ef38dbf6037438e8455eb9846 -->
<!-- inspected drive_system 20 light bcbdf0dd22f189241546a3c4a62a7c8bedd1e2a8dab60f133bc92e44e8b07306 -->
<!-- inspected drive_system 20 dark d514a20821f02fdb0e2b8242c35c37d78765d28b7f0e3be9060e9a7cacf0db18 -->
<!-- inspected drive_system 24 light 8de39a68e5c5b348cbb2133c78039fc3484f9213697a543473e4fedf7115f912 -->
<!-- inspected drive_system 24 dark 6cb1bee55793352595b0f2589d919d6b0c03f85b66688799d5ecf8c967619103 -->
<!-- inspected event_viewer 20 light 030cdfc23ac35c0642fc864136ed9d8670d62985c5c41d87bec961e4276e1393 -->
<!-- inspected event_viewer 20 dark 66fe05e1d8ec9d2ee220d15e8bad0d095a672858ddbcf75fa4b1ade224343da5 -->
<!-- inspected event_viewer 24 light de72897ed4e9b73058dc0bfe40870e621f0b1f93548a715dbc4598828d285f4b -->
<!-- inspected event_viewer 24 dark 77d8d284c20c6b4b51d96b303c157c5cd9493551ae3844990d6b51be5519187c -->
<!-- inspected exe_default 20 light 564eda2f9c72fbf6b23f6a2b8a74f05506ee2decdceea81dca13ff7cb8a19e42 -->
<!-- inspected exe_default 20 dark 7ba9f1a2e557cd8c278bfbe6ff304d69a7367a8ff5dc91e926a09fc37fc80ec0 -->
<!-- inspected exe_default 24 light 052a7789a0af4b77a1b0a2c90ca9487e877f96708a70b33714a2c01a6616e7fa -->
<!-- inspected exe_default 24 dark 2cfbbfc254d68d8512ec7ee7efa7157c2ab449e92cb2997574d613d802e4af68 -->
<!-- inspected file_archive 20 light 8dd9bada6f68bb04bbb116576009e0547592f6460763fecab9d4a67ba4619fda -->
<!-- inspected file_archive 20 dark fc03f1077153f36d45bb012304a2afd5f20cb2e0a01ca8bec7f148e45281663c -->
<!-- inspected file_archive 24 light fb01af9f2f882d62d14467a2a1758dcde44f3b6e851dff8efe898d41cc59fec4 -->
<!-- inspected file_archive 24 dark 25f468037c13f09c09a11889c9c00737e5d1533e9212d80244317a5e5326d368 -->
<!-- inspected file_audio 20 light f365ffec01849c436a97ae80e2c42446c226fe7e3222522c7e4f0f54321554b0 -->
<!-- inspected file_audio 20 dark e01840c741e0204bb0e49fca2c3daa75526656937291282af8b52fd5fc9e50fb -->
<!-- inspected file_audio 24 light 622fb6d49cfecb70bb6298de57c3e08d1d47e8d7d7827890952bb45a1acc7ead -->
<!-- inspected file_audio 24 dark 7250c77e3b29c2072c452a1fd9a0baddc469725f31b2c265b5516b84c0a3ab79 -->
<!-- inspected file_calendar 20 light dc6e188f46964c6de327d766bca8c6a37425588d2ec1d956cea82ee8571e67fd -->
<!-- inspected file_calendar 20 dark 1e399ce39d6a9f3c899bcc29821b13efde39e78ef31bd9ae43dc66e1c33349f3 -->
<!-- inspected file_calendar 24 light 5dd18185eeda6660fc1cb61505009096a05278e89d94aba86f0eeac47c27c7a4 -->
<!-- inspected file_calendar 24 dark dee5a1f1497a10fcd5a2a1ae0a77b6764aa5ff1f30feeb6bc93a728c0607cb9c -->
<!-- inspected file_code 20 light 3f95fa4b89dfba2baf24953287d638ae2fcf725dae8f1e298663dd832bd9a6d4 -->
<!-- inspected file_code 20 dark d7d0bdf90274e7722a04f6f85c13a2b92190a0f4d93841bf559d05f00d35aebb -->
<!-- inspected file_code 24 light 865dc8b37dceaea9618ae84280717ac513f834b0b8085ee390f71d1d0bba6987 -->
<!-- inspected file_code 24 dark 9ec6cbfa8409c04ac0f829af3da1167e6482b8a195f798edcbf21f564966248b -->
<!-- inspected file_default 20 light 2d5c67d0d68267d698a8bee4fb4ef7ce416f00c5defe589740a1aa79ac1e4aba -->
<!-- inspected file_default 20 dark 1944472691407c698cd886094ed86c80a822acc075b24ab1c46658155a93e56a -->
<!-- inspected file_default 24 light 79da80b83e0ec0b3ebf5064ea36be1a323d519d16ac1a54defef71299c65fb65 -->
<!-- inspected file_default 24 dark 2dec88b989981ca1fe5037d7a2d4971d078d2041bc400ac0a1ffc0e1a36c5956 -->
<!-- inspected file_disk_image 20 light 8e21cc84c98c77da6870f8bb22a4c1694094add9f54d8e837b0fa621d36ff219 -->
<!-- inspected file_disk_image 20 dark 3fac0dc45507b6894d9dd7ea59d0f9c1ad3b95df7f10cb20e044fcd69e99af93 -->
<!-- inspected file_disk_image 24 light 122067fdddef3cfdf24b3590a7b6b16da3a746bcfb174e35f3300c4fb89d4e3d -->
<!-- inspected file_disk_image 24 dark 228c44ee7412b6a0a90f8093c74bf0065e7c740e4a5f119201d2980fe457ea05 -->
<!-- inspected file_document 20 light deccb8ccc94a2a0968956a006087332e2689f7b3d9ae79dd44a3dd3e97551634 -->
<!-- inspected file_document 20 dark 1e401a56940db89e242d86de53d47759136a23c4aaeea3672cccffd1e37e51a0 -->
<!-- inspected file_document 24 light d7b26a48cb0e9b18c21cc0a7d0c73f6afad3c053a8a7fd4846458db928161218 -->
<!-- inspected file_document 24 dark fe4e79574bc8d181dd11f8ef3cab06541958c85544696337afc36f99bfa7823b -->
<!-- inspected file_email 20 light 65d6f0aea3804ff4f78ee8b967116425ad0e2b7e55e11b3df3efa3c6c1fa5068 -->
<!-- inspected file_email 20 dark 864a4bdd1451409ab23e1d87ba2cce5bc4d23fde72100440dce264a9018c6495 -->
<!-- inspected file_email 24 light 60ef1e10b8c089aa458ce32a212dc8b44e54752b2cae94e75b184d8af603a5f4 -->
<!-- inspected file_email 24 dark 0e12b3d8fa9c9415649e775988f8faca2dde99d0db8aec045e11db85727de087 -->
<!-- inspected file_explorer 20 light 4cecca9abb0e286a28b793d7b195172639da4e1b7b106ae096006bc5e442230b -->
<!-- inspected file_explorer 20 dark 265fbcb8bd771a8cc72e4e551b91a73ff304343e369ae1676cbcafca6e5a72ce -->
<!-- inspected file_explorer 24 light dd2a50b2329ce89760d4ab630cf59d371da7e24b463a4127f669344b703e9d6b -->
<!-- inspected file_explorer 24 dark 775cb21a82eb6d838ac6b67ebe0b5d36ea81e9344aaf6ceb853fc6539d084744 -->
<!-- inspected file_font 20 light 566772d63def37283212c8df0542e02dd2fa267c5dfb1c2a6ed8504368e4c6f2 -->
<!-- inspected file_font 20 dark 9917086edfb80645265b3d44d64f01e2cd7e6fa61fcdc457ed8023eea71fb568 -->
<!-- inspected file_font 24 light cd6aabb7a3692b9d245ee9818109a0d42b62e16d20255bbf4f8d6ed96124cdc7 -->
<!-- inspected file_font 24 dark b8b630dbdd91bf0a82716177834a61d47ba85d20d0ff61d3c88f62a1857c0e71 -->
<!-- inspected file_image 20 light 528220a398d33d8de80d93ef6c24a6b2c8a3226c5ef8e2a1aacde4c2e70b5e33 -->
<!-- inspected file_image 20 dark 38a4c73f6e03824d92b432012e8e4f0e99ae22e891fc5d0bc2c9b623d5597228 -->
<!-- inspected file_image 24 light 94fc1390679eccddd8986853d528972f361c2a9c4f33fd25fff1bdc5190eeb28 -->
<!-- inspected file_image 24 dark b868ceffa92b2ae75349c64639cfad44b219b9b162e20690d5a5087bfb9de88a -->
<!-- inspected file_package 20 light 4ada740ab81f477341a0f2e88e03bf67af61946dd6504682980734ac76ad05e2 -->
<!-- inspected file_package 20 dark 5f4b0511ad5abe78a4ed3f5742297314b2fc113ed105ad7918314ae72e030c34 -->
<!-- inspected file_package 24 light a61d81556bde84c4d08d6f59910f9075c7ecac6c266509cdac9c51f0ba2d92de -->
<!-- inspected file_package 24 dark 3eeceb5054ba714e30224fef3fa59b96eb5b6707f9ab57cb74d824b65a23a9ca -->
<!-- inspected file_pdf 20 light 61f313d2155b65b02f4c0aed75451a283338e2b85acafbea45752950ff770d3b -->
<!-- inspected file_pdf 20 dark 9c6bc42882748adc2285233cf17bc38fe240981bc15bbd9a5a5f18cef89ae94a -->
<!-- inspected file_pdf 24 light d0d771c885785b9328c0aa6f754031f1b477ac5e3d9318ec8e188ea52fcef7c2 -->
<!-- inspected file_pdf 24 dark 8883d80bf53d13654f1f1c09c7e46b489a517e85b8d8137006af7051003b9ecd -->
<!-- inspected file_recovery 20 light 148c2ca1dc150542e97d9520fa1799c1592e649a1a90c7add0de723d65a4fb69 -->
<!-- inspected file_recovery 20 dark f5594639f381748fe4aeeaa999645278e054a799b4253eb13680f04231a6c1ec -->
<!-- inspected file_recovery 24 light baf14bc6248929e5bd899119d4359ba7effbfc0720fb761ab10b174abe92f58a -->
<!-- inspected file_recovery 24 dark 97acb24e9abd8192d18e50d79728305525fac1d953b35b84574074b20f2e9080 -->
<!-- inspected file_video 20 light 20e7558005cb71cf6be0c1b2c1836d5fb421058e37b1b21e2050c8e468c5bfaa -->
<!-- inspected file_video 20 dark 8021dda9710710402e49ca737e05bf7f6e0f605896eae990e12325bc16ef73c7 -->
<!-- inspected file_video 24 light d80250c21996815d1510b2a3267bfca24b122d81dcd9e4b8631a65edd8f809ec -->
<!-- inspected file_video 24 dark 0e9bd3494c70abd5f88006d7f4af01b6ea3be10f578332fdee30ade5f5057368 -->
<!-- inspected folder_closed 20 light d92ff35271652fe891bbadca00272d212c04341b766d8da2600dd6ecf7e3ea1d -->
<!-- inspected folder_closed 20 dark de96523e8f4be02496ef2aeb36eec586c9a9be7e2ba83ec0cd1c70ac83304b6a -->
<!-- inspected folder_closed 24 light e32f62ee23b9d29d43f8b7311a3247cd23cddd4dfede3022deb38f72acee2c92 -->
<!-- inspected folder_closed 24 dark c08ccb2d3a11dc812fa1763e50c3b183bd6dae850cd52753579906e107f2a9a9 -->
<!-- inspected folder_desktop 20 light 8e1b1cb078697741d06972ecc4d895545abad8d34db85b5192fc4cfd2ea51c13 -->
<!-- inspected folder_desktop 20 dark 760ab41d91217348ab9d66bfc57e501808f1c58f4275d46ce4fc51899352f13f -->
<!-- inspected folder_desktop 24 light 30c7ba094a6db6a3de718005e0458c32d154625fb1d8a2be26a369838950508d -->
<!-- inspected folder_desktop 24 dark 5d71bd95be61a7396db002e60baf468d2e70d1bdbb6ba393f88288e2e2453c73 -->
<!-- inspected folder_documents 20 light a1456a5e715a7780a691c42fb1bcc4d5a0f9c6d86a655ecc1fbd9f1f69ea26a3 -->
<!-- inspected folder_documents 20 dark 152d7b0d088a8f06f0eb646857045d3e0c3e7815fbadd1924f1c34a4fb88dd71 -->
<!-- inspected folder_documents 24 light 047cdd96f8fe84df7c2145555f608c43330782f58ef478c345a28304a47b37ac -->
<!-- inspected folder_documents 24 dark cd76ac578554ce38c0e900ba5539eb1fb471d46052daafe7d2de4af61c2f3471 -->
<!-- inspected folder_downloads 20 light 6c4971ca2f8cad437d762e2e7135752acbf5f5709633dd7c6b33272397e8f110 -->
<!-- inspected folder_downloads 20 dark ff8a3dc4a063db37a90b79f6aab2c520bf5d3c6ce225258ccdbe196966bab744 -->
<!-- inspected folder_downloads 24 light 0e44cff8681681b250c0c6f76578518c7e8763725398d4d594349d713e7186b1 -->
<!-- inspected folder_downloads 24 dark 93e2287e1b6a77048d9b8dcfe2f4e521f727657b4cb00a82085999659dd24b7e -->
<!-- inspected folder_libraries 20 light 71f1be8a9492a38300820a61efc9465555e621e593f5f13a927daf660c316e98 -->
<!-- inspected folder_libraries 20 dark 93f0974b2e3297702ecf5ce83d777afb22fd7a7b791305e1b87e8009663d82eb -->
<!-- inspected folder_libraries 24 light ad3938e99573c492fb2632e323c16bce7d45ff2274930f392f6a1131c12e208c -->
<!-- inspected folder_libraries 24 dark 5c39f7480371b6c8cd755f7636715bb2d9fee072706488bf1e7b57766cc51a00 -->
<!-- inspected folder_music 20 light 0cebfa3888c6fa942ae63269e780a4a4ddc9af3de8ca19cde2136b90d11abf33 -->
<!-- inspected folder_music 20 dark 4c51d19ff34a2c25e0db901575ec88951254bbb439baaeb766d915b810e1aa07 -->
<!-- inspected folder_music 24 light 51265882908f481d0702f5c54f3104b7b3d869ab056c62b0f31f7a8e9b3458d0 -->
<!-- inspected folder_music 24 dark 1569c076de6070bf5b2df71e53cd54c85827ede2c428640ffcfa37c00fd51d61 -->
<!-- inspected folder_open 20 light e0813afb18eab46607a87981f255317e90eef922f82c3d5ca233e7349dba67ef -->
<!-- inspected folder_open 20 dark d9c868b6836b063418c12341b98ecf2a2480de8738ad3cf37d55f6afeed7e69c -->
<!-- inspected folder_open 24 light cea04061043f2aa8dc04eacb146d1728920430539888661274fa30218f24e052 -->
<!-- inspected folder_open 24 dark 41aca8a0b428b1b747ed631f24e405657d06d9ee02bba2cdff74658e61c70149 -->
<!-- inspected folder_pictures 20 light 60ceee93cd8ea21befcfcdadd9522725713802a758fd2f7e6fbed57fc6a93f01 -->
<!-- inspected folder_pictures 20 dark 5ff52ad7d0ad92f4db8bbed4b08f212e0c52b4afd7fad59553101dec59ed565a -->
<!-- inspected folder_pictures 24 light ae6af5146d59909708d089f7758f7518cae6b19790b01aa053807ed9f1f5bcb2 -->
<!-- inspected folder_pictures 24 dark a098ee11e717a2e4e0609eb521dfc4712b523c9c9a8280997c28afe4176075a1 -->
<!-- inspected folder_screenshots 20 light fdd0a2ad44a68fe425c835c4199c2c7f227c38664eeb52e77fbdc1ab6b375f6b -->
<!-- inspected folder_screenshots 20 dark 3227c3523ab619d23faa1efba2ef8acb1dbf7ef1b0cb8ef8c8d15fe0cb3240a2 -->
<!-- inspected folder_screenshots 24 light f49f247265c42964df4a952d40d3faf8e528d2ce4c675fc14b5e21795ff181e0 -->
<!-- inspected folder_screenshots 24 dark 59b5760f5264eeb7a0150f5c23334c40d7ddbef864cedd479ab41455acc48a24 -->
<!-- inspected folder_videos 20 light 4b15d63bca347fae43eae91cb7c0e6b0e3156aa480d01db886f54565c73b40d1 -->
<!-- inspected folder_videos 20 dark 19f20b0f218b90bd31c9372163b2bb2e27be5745ac13427bd505c5365f80ae28 -->
<!-- inspected folder_videos 24 light 18fa1ebe8db2a94572451994a02a60b381fb9bc7bbe69a70cb5b9645cdf71dda -->
<!-- inspected folder_videos 24 dark 11b560267641fb7b392088e921dbe98928981aa0415b1bf687b1dcda9d618de8 -->
<!-- inspected gallery 20 light cdafd95729c2e35da1cae283e95af072c15317f57b38adc1633862694213e84f -->
<!-- inspected gallery 20 dark 572df544d242cb8b8693633d00470043c17d3f4556ecbc47cad2b3f8977b3a03 -->
<!-- inspected gallery 24 light 1a785dbab7916db7669985ba0c8b8e7e5577ca45c81f0840c05fe9095683ec08 -->
<!-- inspected gallery 24 dark 376e6cde6d6630e3d7c7d7ca11e095447b9e6318e2506a099f6bcd4443391401 -->
<!-- inspected home 20 light eca9c94dd23f0ff91d089ca51413fa184f2826f910cb6841b153fcf5c6465e37 -->
<!-- inspected home 20 dark f8ca290b3972473f2a35d3d40f39ee48b62d497b651bdd79289304ed427bd198 -->
<!-- inspected home 24 light 5883163d26665afb429ac532ba69a0733576338d08463664ec823470515f2154 -->
<!-- inspected home 24 dark eb0ed0a3ed22f67384d4a44f2966b0f3d561134b4da8beb5ba19beee35386099 -->
<!-- inspected installer 20 light 8d6444caa548632a2acf1cb1d2726f82259921812719a14bd7c5865378fe3a71 -->
<!-- inspected installer 20 dark e1cc2976b5c4f22aba46f2df501f942c80701db39c82cda187b1fc9edf7b7ffe -->
<!-- inspected installer 24 light 34be6291ef413bbb34b8a9afb72b261158e9344cc6c4a29454f51dab65963615 -->
<!-- inspected installer 24 dark 591d8a055ed0d5b83157e3cb58d3bb91d49c646522b46dadaa1f49954c943d1a -->
<!-- inspected live_captions 20 light bafd95c1e75f577d194921760c1d0c76fd475b21de8d32db4e2c4c08607c942e -->
<!-- inspected live_captions 20 dark 8a98348a879c5962c9fc6833561abb1e817073ab56519de962f5a2fb4921bd3e -->
<!-- inspected live_captions 24 light 02004c7f9dff749fab8ccdf853dc2a55510bcd4651fab3ad46ae70212593761e -->
<!-- inspected live_captions 24 dark a202c509a647df0f9cab3c2e801268d11f281cf3f4873230e8f8500612c4cb9d -->
<!-- inspected narrator 20 light 0487331e1127b2eeac66f591f1b81d200170496ebad0bbde56d91df570700963 -->
<!-- inspected narrator 20 dark c267f86de5513de35799a6f51d4947cc858223e3d0e2741e9a193ae056461e94 -->
<!-- inspected narrator 24 light 63a881c8a2a680722d0b3feadb2d7aca6b017675b4f95cc650cabea1b43bdc21 -->
<!-- inspected narrator 24 dark ff5ea8aea3cad9ac5cf7791ffc7424618334c4a14d6680efdc6616fb4e97d7a8 -->
<!-- inspected network 20 light bfc77ca3fcad9af14862a661658dfb48fe6dd65011cf1de29d526b5df6fd8e18 -->
<!-- inspected network 20 dark 443fedece470ad4c4439c181b5aead4339a069f4ba8f37003c99a880fa52805f -->
<!-- inspected network 24 light c08c87be0059e2ef639cd3aeff71e29077ebd6348b35b68be9bfb4e09699d92f -->
<!-- inspected network 24 dark 18136461110676fce381098f495584174f845d1af7f49d4f24639ab33649b217 -->
<!-- inspected network_computer 20 light d21da39abc8dad02428833f571adb3c89ec6c1a6a92ad712d85cbbe7b73d215d -->
<!-- inspected network_computer 20 dark bf29298f75f70502238e32e7542062c4af1c52314d58fa40975fed68ae118315 -->
<!-- inspected network_computer 24 light adfaf00e64a7fbf60948fa6500b24f66d537b94a6bc34ed440981a1b61cee809 -->
<!-- inspected network_computer 24 dark 56535d6e29c73f35049e71dedb57056de12d6693fd8256d76774dcde93b33378 -->
<!-- inspected network_share 20 light ccb381773a4ce7c9283538f65cb75c046fedbbb78972791de76acd13fb71b52f -->
<!-- inspected network_share 20 dark 507d2753f3bc03bb1a226cd45116f320eac158c99a844e43261f3a8c5ae0c8fc -->
<!-- inspected network_share 24 light e31f54e816539bbfbb66086d9ade5f75b36132827905d764dd89d5ad565a454a -->
<!-- inspected network_share 24 dark 38069a4b5972392a04db52c7092e1a901884d7347feee64982ab11a74040b0b6 -->
<!-- inspected obbrowse 20 light 292b7c47c07781e29386b511945ae5ec5ede915219e3482506eea2ef93e4ddb2 -->
<!-- inspected obbrowse 20 dark 9cf8b594cde12b9adfdd4186d857029902eb079dfaaacf9cb06d2b7d1779e975 -->
<!-- inspected obbrowse 24 light 24b398152a62ff272ebf9b318342c5c0717785905e525df8bb2ea5ff45988448 -->
<!-- inspected obbrowse 24 dark b3cfe93ea7fedfa8c1a469154e347889da8e769c44e7eb4be19ae7e688e132aa -->
<!-- inspected optimize_drives 20 light 22aed4df9b4ba502888f32d4f551c379e9cac94ca57dcb4d2ab577bb25f0e780 -->
<!-- inspected optimize_drives 20 dark 3dac8f1bfd547ea8b6aa40fe3c9387d9c1401fdd5ea25207ce34c9754bd69920 -->
<!-- inspected optimize_drives 24 light 73da37a196183c78e9b750688e8c92aefeb4ec69e79a919ad1f9fb7a18cdaa22 -->
<!-- inspected optimize_drives 24 dark a498642cad51ecb93ae647efc7b712382f596e5ae54b4ca1fa86d2d80f9ec49f -->
<!-- inspected recycle_bin_empty 20 light dd7d474b27b34b20b8ea388a5978975613d9e7c7e714531626ec1c9487b6eb70 -->
<!-- inspected recycle_bin_empty 20 dark 451b5ed0269e20cd008acd7ab5e325cb125c612b6317d163eb859ae1cd2ce4db -->
<!-- inspected recycle_bin_empty 24 light d67e8e36f84cb2bcb29f9dc03218fda620a570dec120a5a4b3eb010978a44c7b -->
<!-- inspected recycle_bin_empty 24 dark 4ca0828dee3b6686fc8606839631b2335daee23bbac1755e683f56f55bc8c162 -->
<!-- inspected recycle_bin_full 20 light 62c72874d83260c57136261fea8dccce9a44e519d32442b137425991d3bdc59f -->
<!-- inspected recycle_bin_full 20 dark 8c272e5d8b9c7b7163174e4ea1cbd93db0da927c26843a267ff46a01297df595 -->
<!-- inspected recycle_bin_full 24 light c0a1f36922452a53acedf305ce1c37c12724cb427327c416c8315547e705ad14 -->
<!-- inspected recycle_bin_full 24 dark ba03effc76d011909706143b24a7f330120db550bad95339d8853cb2b69c5046 -->
<!-- inspected registry_editor 20 light cde65cf6563fcc9b2057c7d2aac670c17f6f5f7bf64141de64fa325f947c89f8 -->
<!-- inspected registry_editor 20 dark 3628c9c0104cc9aacbe6c87704a443f6a44e8e82fe9a3bb51456d49ab48b3925 -->
<!-- inspected registry_editor 24 light 45c5acec400d1be680e953da1a580425309ea533688f3b1ea490b257705e1232 -->
<!-- inspected registry_editor 24 dark 48a4531369ddc489e119148d3b04fa5e5c29d2844b541a3cb441eca75b892727 -->
<!-- inspected resource_monitor 20 light c99931c0d42a471fbcc7550b39ab859124f3e3694fd7f87e378c5989ead9c056 -->
<!-- inspected resource_monitor 20 dark 6396683cd1a701f4bf24abf9eb7b69139a33760460c33b9941585b257c83c4d8 -->
<!-- inspected resource_monitor 24 light 38a7366797f21372f48e86aee383e63f17917da60fd1784674aaecfa4ca72100 -->
<!-- inspected resource_monitor 24 dark bffbaa960b205af9c650c270731dd4dc73e0f153d4d9c12e361309ed5e25840e -->
<!-- inspected security 20 light 5b23236d1abc352feb75d77759232c08939e0836d535a1850de0c9a419f3a2df -->
<!-- inspected security 20 dark a0ceff58c54b3a07d0b91dbb7724c214693e950e72f5c6c02281a5c6a7f20559 -->
<!-- inspected security 24 light 5ab1716e5c086fe021c78ebf24f7856f6ea120c8212c5103e68c0831c19320f9 -->
<!-- inspected security 24 dark e9bd32e4685d858bc06baa6a40bc43ee574606e86e3fc71c2dcc64838210cd79 -->
<!-- inspected services 20 light 970fb2c2e22410d6a4ebaa20b25402c5f0bdea190156480786923f020e09b423 -->
<!-- inspected services 20 dark f489f44f5c1775a1029ae3da75d8a16378e68a3ae1b846fe2e2ffd799587deb2 -->
<!-- inspected services 24 light e902427edf8547e28d83887c160dd52281c50b63766cecfd9a15e0656f155799 -->
<!-- inspected services 24 dark b4b50c443c4f1b9b5e33e38030d6d41f4183ac5b2c600dab4683d5ad1e9f4365 -->
<!-- inspected settings 20 light fbfda9f249b79f3eaf2949518dd89faa462a16339c51fe17571e5c5327b95836 -->
<!-- inspected settings 20 dark 3ba18b91d30cb1d2228ae1ef325a2a28fd191571ec697db993ced557594aaa03 -->
<!-- inspected settings 24 light fd7adcccb7c9b28875ef2a96c68a42296a49518ea94ca55cc9aa3ee01c91cfb9 -->
<!-- inspected settings 24 dark 81a6683c33d7bd9dca2509e5b77065df9a4ac3f903c447e837f319c0c26b0459 -->
<!-- inspected settings_accessibility 20 light b5f2e619657b8aa1ddaef5191aaa2443a20d35fd66c9a527c9f8d8c014ea5bae -->
<!-- inspected settings_accessibility 20 dark 4f5debe32e5c90412f29066c342fa8edae9fefe31153124e2195a609b695148a -->
<!-- inspected settings_accessibility 24 light 4fb878382ceefec8c30af8e0a6d8c941e9b27d02d25d5b34893d87c7f633963b -->
<!-- inspected settings_accessibility 24 dark e39c9dd06ea253f6987e25908e2670c3e0551d310a1e565b4c23988285bce52d -->
<!-- inspected settings_accounts 20 light 9cea96b7999f8e73f6e6abf827e448528bc17516e15e2c302178204fd5b003de -->
<!-- inspected settings_accounts 20 dark dbd18adbc4aedeaf9d439c99a4ee72feb20d7d4b928c4bf0dfb936ae23592b51 -->
<!-- inspected settings_accounts 24 light 36f55c59ab0191d3647a2a9203b7ba5c563de01cb813aea0f297749e4e1b01ad -->
<!-- inspected settings_accounts 24 dark 8e5035b041e7a93e44ddcbfcf3f1bd4dc2ce4f255aa813e1d786e9370c817edc -->
<!-- inspected settings_apps 20 light fd3904dce82951b7400fa27639e3e944d88f34cb211da71fc2977ec8d8f32908 -->
<!-- inspected settings_apps 20 dark d259aa491644a290fb9aff96e02cb0d25a0b5f6001865ab23dd3533d9159180d -->
<!-- inspected settings_apps 24 light 0d65b1374b3eb6a41369c2988b682bbbcf7f9749e2043ab9d2acbc3f815d3458 -->
<!-- inspected settings_apps 24 dark 1264113c177d4195fe9adb795886a98dc7b1ada4d7602ee71ee604e968da969f -->
<!-- inspected settings_devices 20 light d48ba55e199c4039670f05086e1ccb3d54d36a287d15f13632c5bd66f64e65aa -->
<!-- inspected settings_devices 20 dark 61c86ea214e8f6a92818072567ccdd08a8c648a72c5f66e4d79b0208936e3e8d -->
<!-- inspected settings_devices 24 light ca1215d688a8753be23e345347b7af68f4ccee25b3d587bd1e82651ff9334cb2 -->
<!-- inspected settings_devices 24 dark 96be60e720616ffab458210ede441886e1d60d43d6789cf1b65ab123b500e68b -->
<!-- inspected settings_gaming 20 light 0e0d83e314f6e0e7a9275b25585cbb418d82dafaeffac36bc7464f2703796697 -->
<!-- inspected settings_gaming 20 dark 908ccacba7ba2f8d596d5f21e6dbf79b43cbd80b838daff514a5199224eee6ea -->
<!-- inspected settings_gaming 24 light dc2d96523e2b2c3432463b0a02fd237b32761237a20e25416194c33806852d07 -->
<!-- inspected settings_gaming 24 dark 2ba317bb1ce31022d9cddb94b4564dd15bbc17c2d234066068293b189f17afee -->
<!-- inspected settings_network 20 light 15e8945529004c60f1db1815b6baa997783e51beea2d8c52f55e83601019c40e -->
<!-- inspected settings_network 20 dark 4b644b38c4c111368cbe131e971b302a62cf3b6fdd1f769d79a874546073f848 -->
<!-- inspected settings_network 24 light 3148a8a5936858b0ceebf76081d41f5ee1fb3dc39f10899f887cb1942eb24c2a -->
<!-- inspected settings_network 24 dark 79d07782bf0f451c8aef0af99d28046d9d5db604972a29ce6aa0570384317f39 -->
<!-- inspected settings_personalization 20 light 7190877d9d600e0528a3ce58b7ecd3f7593ac01514305b7f37ba63bf23f385f7 -->
<!-- inspected settings_personalization 20 dark 49e6556ca192bd12d5d5c4c7ad7eb43d4f179d7cbebd19a0c1de97002090b231 -->
<!-- inspected settings_personalization 24 light 5bcf32c9879fc8b501f96eeec4f86ea4048bfc6ba4dab99c2bbc4e0f12508516 -->
<!-- inspected settings_personalization 24 dark 2d4241b4bcac656097d3bf14a0c6dddab33f9ccb3a4af043ec5fbe8ce7115e19 -->
<!-- inspected settings_privacy_security 20 light 002413f5ded25dadb5fa1b5bdd60ca712619140886eb73f14098ea8ccb92d22c -->
<!-- inspected settings_privacy_security 20 dark 86673a52e261669632fe8162e9e8065b8dd638b519959fc9f46b638bb84a65c1 -->
<!-- inspected settings_privacy_security 24 light 3442cc81eaf366aaad8881aefe88892d4f91441b409eac5cf8786ae7b5ec106c -->
<!-- inspected settings_privacy_security 24 dark 19ced9e29fa9a5d1e8a838d0953da4a7d9520fcf62d701dfa19329a45f61ee09 -->
<!-- inspected settings_system 20 light 3d39881c8e25a6e59d08d3f7e706898d9fa635dbd7cf7dfced71eda119b9deab -->
<!-- inspected settings_system 20 dark 1d884f5d9c1600b92e6ff9098c0a121e024e04c02815b37ab37c6b0cad6a3da2 -->
<!-- inspected settings_system 24 light b5e9a3f1e731c52af58a5b4e5f211d25f0c73dd6fa895789ecdedb16629a9ebc -->
<!-- inspected settings_system 24 dark d80f28aa6651bae8e6f21566c63364969a3268b25a8bc66aeec1a250917b3b16 -->
<!-- inspected settings_time_language 20 light 359059b9c5c479e4254fef8a14bafb9f43a01d04cb9ebdd0bce7da3f8850c287 -->
<!-- inspected settings_time_language 20 dark a57969b8164cb49f38b47e8fe1d9952c2ef3cd7671402db4005fc5f31eb77b10 -->
<!-- inspected settings_time_language 24 light 2845aba7253cf57303541e963bc3ff88f4cf36c007d5c402f183421da1a36df9 -->
<!-- inspected settings_time_language 24 dark dba028b40ff4c9337bdf1f04c60e695b4b3ee24de4e9ca7fc63c71e557b3efa4 -->
<!-- inspected settings_update 20 light ea40619bb3a7bfd99fae10bf06023675c1f9bc49396bb9ccca7e8a16d9bd7c2f -->
<!-- inspected settings_update 20 dark 025b2b7a9cf20502b0fc66a85d861ae11654dfdd74e7f0eb5cd6b9e481ec9a09 -->
<!-- inspected settings_update 24 light ee3334942af80ac886ae45e0ca054daa9fd121dc43c5c88ae229f969da28c67e -->
<!-- inspected settings_update 24 dark 48f378d417ab8c47f2183c880a88bd40d43e3a2a7df360ad920fe4e8921619cf -->
<!-- inspected snapshot_manager 20 light fa2521c52456a3f77f7a6614a1025de72638d87e2c29dc01e0ffd41cb0a157af -->
<!-- inspected snapshot_manager 20 dark 6c4a40d9f6c84d026846547b21be4c6120db1bc048eef15dae1f14cb54613662 -->
<!-- inspected snapshot_manager 24 light b3b25e4efcc000627648d9196a71f24c85404a96f761aad11d17d80955e10313 -->
<!-- inspected snapshot_manager 24 dark a09e5986a05960025447536e51f039f860af67d71c90ac39de9ffc0cf7c72e5f -->
<!-- inspected start 20 light 7c4b151778a0281d3d942942562f68064862b867e224e539abea6c635ce450af -->
<!-- inspected start 20 dark e58ec7b499b1ce4049867a83f11531320bee6661cbec3c0f99acd6feab29edf8 -->
<!-- inspected start 24 light 2274417f1b3b4ca9b30a7d7baccb06d0a0956368f3761913c08e81b34f7a7548 -->
<!-- inspected start 24 dark 2ad8f6e6720ad1364b311b3984d8ad0cd2d3fa6e9a27288c16408100d032c80f -->
<!-- inspected store 20 light 4977d6a7cdfd2964a21fbb9cc7599c85537d8e81540790183a72a58b839ad7cf -->
<!-- inspected store 20 dark 7cdf8eb56f2a80a6f05fbff40699306339fcf8f54b07919a94a6e85875a28be6 -->
<!-- inspected store 24 light 7cf6d43f575165a94278e3254030ff2ab7d55b899b2e6851604b0624c678fc27 -->
<!-- inspected store 24 dark 53e0ac270934180535e7ee788b1ed31cdf7b1d34c44c44d4e77f100926920e77 -->
<!-- inspected system_information 20 light f692970995464b05e39d0d8fb22b39327f006db70025602c14dbdf2f777020ad -->
<!-- inspected system_information 20 dark 57fcc53dacc564bf71dbb8f30c21e6bffb4103ed416fc733bf7384b09c7481c6 -->
<!-- inspected system_information 24 light 6e17b3a15e7de0f7c7a010f4ff91937c80c2db2c0355ec1f1ca54d3716334817 -->
<!-- inspected system_information 24 dark c3f6e3248a0e30e7793560d97e62d22e0abd5052d1507d8238864550544c4680 -->
<!-- inspected task_manager 20 light af335bcbe705194a1ca65ad01fe488b1830dad27781ae6f5b4294800a4d58dd3 -->
<!-- inspected task_manager 20 dark 01afad8650893b977e2bf3d91204c7a5c786c59c8bccdc88d6a7f9040d524999 -->
<!-- inspected task_manager 24 light d97683ef381c7298374f2f470f44e8e258afe09f6c47dac1189b4d72b0c32efa -->
<!-- inspected task_manager 24 dark 8346aba93d60e4671f5173692bbb3a2a34f891cca5545c91e7439e67e647752c -->
<!-- inspected task_scheduler 20 light 8d5e44335391918bad70de2158309d7d7ec58bbffcef6cf239c43faaf0487ed7 -->
<!-- inspected task_scheduler 20 dark 1722c81bfd89dd1ec581e05f29d6712e92fba0038211021ec3c6d5aa78bfe8a0 -->
<!-- inspected task_scheduler 24 light 39abcb971bc6b9c9308e031a64ede1106defe1ee77e3fc64d58242dca21f2c00 -->
<!-- inspected task_scheduler 24 dark b13d24bce33c3b85fae647e3499397478610bf1b444984dc413791f7849be1c5 -->
<!-- inspected terminal 20 light cf132c526a773c174b4439d8c1741b508b19758e2589b7ecaefeb4384ca3d65b -->
<!-- inspected terminal 20 dark ad3b599d6805336f94da947a37ca3d7dedb293d9997d3354730d0bdd3715df04 -->
<!-- inspected terminal 24 light 617b600642ed47f1d4227616eaddf059cd8ccb8315eb53b787c766f8e6cee6da -->
<!-- inspected terminal 24 dark 09fc872b58c13aa9eb1a448f06060c473c0524a57716ba8026bbff9db44be78a -->
<!-- inspected text_file 20 light 7e88485ac6fc3a91feb2b9f6f5b3a2a62a758bd120144e0e2bcefe0b265950d8 -->
<!-- inspected text_file 20 dark 15d9647c7e3c6b9b8acabbdf6b443a0c3b5613a0d932dbc25d4e0279448c5a6a -->
<!-- inspected text_file 24 light 088d411ff30a864b9bce1b5a29c1763358ca977b12b8a4bf3c526372ca7789d5 -->
<!-- inspected text_file 24 dark 20fb8ab34a3063ed54cedf03dea3064d3d869e72937a1b9f02df806d15cec0cd -->
<!-- inspected user_avatar_default 20 light e688ffc0350d817ee1af5312c10fd9ed25fab2ff18854ca801e5ff2ee71b9ec5 -->
<!-- inspected user_avatar_default 20 dark 2ba366960fef76b652b4a71f30cde02da8055f5821160799e18dac600ce21ae5 -->
<!-- inspected user_avatar_default 24 light 17a796f027cbda083dfa7be8a4834cadadd97fff002509ab24376e9579cc0639 -->
<!-- inspected user_avatar_default 24 dark ee7716fdb9a204368934906b846efae50487448a730f41bd7c423c3c0974b9e9 -->
<!-- inspected user_folder 20 light a56118084f63ee58c9740fd7090d06ae7693c6b140887d0d59e8be241658f6cb -->
<!-- inspected user_folder 20 dark 8dd3798ed99b51b310d6e6e831e3f873403f65f710980c9c104aac68ce7ac9cd -->
<!-- inspected user_folder 24 light e93fee91dd045248e2e09224056a2a2b3a7976d746dafddde9b23d7d3388a691 -->
<!-- inspected user_folder 24 dark f84855770cfc372b6d1dfbed43ff4859e353dae1cdf5aecfcc7bb00c8f8be37b -->
<!-- inspected voice_access 20 light bf3692c0d2b6f7c26d964052177d0669308784b0972548eb8385f2eb8814a5ec -->
<!-- inspected voice_access 20 dark edecd123d55f5eb30d403b60e25e104baf801e1e723ae176463aceb7c134f240 -->
<!-- inspected voice_access 24 light 078627a122b52684db82b79138045231c230e87eadbba786ebb5d647b1239d2f -->
<!-- inspected voice_access 24 dark d3afcf39e02e40a5ff28261e62d075588b3143a79d4b9594f28aa08612f65bca -->
<!-- inspected widgets 20 light 2bce5e63633be6fc59dcac3043829e403444fce34de417140d40755fc005b10a -->
<!-- inspected widgets 20 dark 1636af0be7c6f69f6d83974af2295d368d3c599a24b18f37de1409bb001ae4b6 -->
<!-- inspected widgets 24 light 10e68be74e899227fe88ffd714672f5ddc989b355d58e3946a5adeb359583471 -->
<!-- inspected widgets 24 dark be67b5382f80cda6897310c4e88712d2a4f7206c3d1865dc2001604e95e09a9f -->
<!-- inspected windows_tools 20 light 7f9ad42c1159ea4ebcfcef90ee02c0646709eebd45b8023f8e53c6e45c741fd9 -->
<!-- inspected windows_tools 20 dark f1ff76bfea34087efd1f3a091b3a9a665bc8ce9854cf2b47aad0db865760b8c2 -->
<!-- inspected windows_tools 24 light 4e7165f0a3a581c432ff5614336d3fa2187e5c31bc31833355331436145bb241 -->
<!-- inspected windows_tools 24 dark 24cb6c3cea0752bbc5bc66563e5a1153913b307fee1109191c16732a497af6b2 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
