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

Measurement SHA-256 `41cd97a08dc195b2d0f22f985c871da562ff40c4cba92a31e35c023630db7be8`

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

<!-- inspected camera 20 light a24acdfd841227949a5750de59f25648ee2f472c05f8b59c151a794e897ddfdf -->
<!-- inspected camera 20 dark a1f518969f37ad57fe6ba8b1b1c9f22d44ba8126bc909ba7e6c40a8816c1d5c7 -->
<!-- inspected camera 24 light 7389ac119ffc7eda581032fc6b7133cccb3d0c489a986d0c9690ecb13889429d -->
<!-- inspected camera 24 dark a6e10b1dfabf36ecbc3d334eb663db236703c193c14126f3c21db53f919631f2 -->
<!-- inspected cloud_files 20 light 064c164e5e4c4a4282c5da0e3667c2e6e8859e13b593eb9f23b1f7b46b25e5ec -->
<!-- inspected cloud_files 20 dark 3fee541060bf9611b95448cb0d0bc893540f10ae46238614679e8d757590af87 -->
<!-- inspected cloud_files 24 light 31cb26741ef725e5913e066b0d523bc7e36acdf5528e8b4d830ad33b357c9754 -->
<!-- inspected cloud_files 24 dark 2025c958b0a20207360b04b758760aa3a56576d84ce2d97f8b603cf9411f4f42 -->
<!-- inspected computer 20 light 0fffb3d221b24a07ac34643337b911491e000bf406684f73f58b022e32153856 -->
<!-- inspected computer 20 dark 51851fce95a95ec09cde45c048cd49511d3ce4f1633a6c6a067e34ef2cab37bf -->
<!-- inspected computer 24 light a1a321211f3ea886ccc262736016bd32bf06b7533ace13c8b095de431a8c8a6d -->
<!-- inspected computer 24 dark a28e50044f1e59e328d580c3ba2727f88c14f322e3ec9957b5f2446dae144eb3 -->
<!-- inspected computer_management 20 light bdd4342c699dfd9228300722bb144535174a275c63b7d2109df4035d38e6d14e -->
<!-- inspected computer_management 20 dark db1a8a1ceea42101f213ca42ed08a1ed7f05fcb2ac62b87f4992a9329c90ec40 -->
<!-- inspected computer_management 24 light 3c96f414c1ce05eeb9ea12d9943f03e7e398b29d40b70096dc1a01e30554ef82 -->
<!-- inspected computer_management 24 dark 4380ffc79dea4fec2ab4fa2c49b18ca27a673497f3fb6c9a3e63bbdb7ed350c8 -->
<!-- inspected control_panel 20 light 65be8ed58f642b2b3033a3a2247f28e5711bc981ded94a04aa1660b1766ab98f -->
<!-- inspected control_panel 20 dark c47e7ab3489fb72fd746f07a4ac8a6541f81a1235d76b2462dc09dee552d7f63 -->
<!-- inspected control_panel 24 light a52b9522cd2a2dc4de6b385604db9ab5cc8c3cfe614b641e5659a0b8d17e1e85 -->
<!-- inspected control_panel 24 dark 4d53b87e1869ac640b8f56b4c40ab98eb4560323a0377d8053fed13426da80c1 -->
<!-- inspected device_camera 20 light 052b752fdb7f905f5d1ab6018d896e0d19b0e4bb1e8c4f4e5dde9b295239a636 -->
<!-- inspected device_camera 20 dark 2301fcd1489e78da414a1ce5f06c7ef281b3bd44350da3f6800c3e9bd73faa15 -->
<!-- inspected device_camera 24 light 1178e7012285183020917fc1a83fdd68ffb2ea6f264caca5e47d33df62de33fc -->
<!-- inspected device_camera 24 dark 8102dbe7ff115974ecd16fba1b808837a8ccf2644b523673770e80154417ad99 -->
<!-- inspected device_generic 20 light 5cd1830ca60cb3148517273a7dcb7b74cdaf1e5e79edc959e553cf33abd145cf -->
<!-- inspected device_generic 20 dark 8af22970f2b5ccc82e90f9059f796922c657ff50b7cd727ed4ea0e8d4763b9ae -->
<!-- inspected device_generic 24 light 3b4becf7475714ba5d21b21c1ce42fc5f8430f5e475fe34369cb21c613b6de2d -->
<!-- inspected device_generic 24 dark 728ac5e14374d2330aa9cea51b1e28c816477367127be95e2172e2535fefccb3 -->
<!-- inspected device_keyboard 20 light 590dc0296356598df9b376ad06a96a5f23b5bad3edd5b208c1dcdb3fb7100c52 -->
<!-- inspected device_keyboard 20 dark a7183207a5cc21dad44f2bc06ca6604bacee4f5ff59dfd43c44908ba4c1b1a94 -->
<!-- inspected device_keyboard 24 light e852ff8e05077424cb27aa2cceab35845081caf63e8cc66f4c47ee02336c5a7e -->
<!-- inspected device_keyboard 24 dark 43773c89dfd105c85f07df22698ab65bcd4dc4b30b914de3b93d09113a25e276 -->
<!-- inspected device_manager 20 light 1e11da1203d26d1bc9545285abff23bf0c27b4f3664cbf23307173a74cda874b -->
<!-- inspected device_manager 20 dark b12ea0516ad4d8558aca18ca11051fc4e43e1cf83d05df5a9c024f5b10562ec5 -->
<!-- inspected device_manager 24 light 111fa97c261bf9ab9423f98109872d39737cc53b5912d03009c63d06cea82272 -->
<!-- inspected device_manager 24 dark d9942ff81afbad806a820e99af850266aa0099884987a26c2a178f29ca3a9f04 -->
<!-- inspected device_mouse 20 light 9c26fb529217d92b22fb588617b3d835b576bccdf74004ef400e8888e327b976 -->
<!-- inspected device_mouse 20 dark a8babc10c9926eae99b2cdeb5791b5177f76bf5b0f5e4c9b0abeedd8bc384897 -->
<!-- inspected device_mouse 24 light caf5fc6a72a18d858c40ad0296d4e9ce5d08f862d8a9014811b5c62d056b1ea5 -->
<!-- inspected device_mouse 24 dark e693147bb8a501c3bacebaaec452b9c49ee53414b8567e0d08643344935fb7bf -->
<!-- inspected device_printer 20 light 88c560d21bf1daeda66f0bea8a4c14d0f1f0f4d0e7474703642c3f6a8714ea3b -->
<!-- inspected device_printer 20 dark 335d22594893870d2c3c85cd4c05c98d14e2363476031196b23c6acccc3a5305 -->
<!-- inspected device_printer 24 light 82c5837e7abf246b46ed15b0005d3c5fe0defa624780441709633585afbf30d3 -->
<!-- inspected device_printer 24 dark 9656cd155fe9da0c24052e6ff91d05b7f51bd106a80723ad9c66f50174d6b020 -->
<!-- inspected device_scanner 20 light 58dcb7bf294d38bcd6acf2690e9edb13f3fbaeedc217454596f72ec075b52d3d -->
<!-- inspected device_scanner 20 dark b3f32fd58b95bf6426cdf234808096882a612ad3085d6975fee7320ab1202c12 -->
<!-- inspected device_scanner 24 light 3c6013a81fef40fce8e5843e5bb2ebf91dfda3871c38612a7b64dd6782e1b9a6 -->
<!-- inspected device_scanner 24 dark 1f6322f169ee33f314ce8f2e2acf56673cc28def176f00155df13bb5d315ca27 -->
<!-- inspected device_speakers 20 light 60afaed121acdef390ab236b4260bd126c6f05e1f5fc7c97694b75546b7e2e10 -->
<!-- inspected device_speakers 20 dark 794b9a062c28ea40ceb6c38b3ba5b967108fa27f1663292d1d904c722abf5bda -->
<!-- inspected device_speakers 24 light ecb59a161667f2cc7c53e6a55a122d5339a8d63bc6346853a7febec2c5d1b35d -->
<!-- inspected device_speakers 24 dark 71cb787b1bca44c1418b4ec014d39c23667d7800087188030cc547eecdb7b46e -->
<!-- inspected disk_management 20 light 1a45d59600eb5008291881e7b2d1dd62b38e12fe454732de6f49c252fed274c6 -->
<!-- inspected disk_management 20 dark 0f39e56b149c169df185763a6605bd33a945b65612bde81025635f97137ea7d1 -->
<!-- inspected disk_management 24 light b5df83caf57fbdf0b32c012587c2d74a6ba5db4083176aa8260df8f2ce19b008 -->
<!-- inspected disk_management 24 dark 30c9877dab9e00739b0d0ae16bf2329ae1f5d7efb88d27043d0a832d0ef3316c -->
<!-- inspected dll_default 20 light 3fb7807eb45341bd0a5c52ef50aca8571009e8204b01305e6aa743a37b0e7041 -->
<!-- inspected dll_default 20 dark d2da6a54412353d3c425005a751f4e118792546bc6810d01ed42ab123d24f91b -->
<!-- inspected dll_default 24 light 7ef18c7555ec99a4c686f0d853c96066be03e2d3496e3fd57eb5e8181b3c8545 -->
<!-- inspected dll_default 24 dark 6e4267b815ada2ac734ebd23da0d899041e86694bbf6d3dbda8361ff32f98d80 -->
<!-- inspected drive_fixed 20 light 1f2a9652c5fddef915d09ec7597eeb5d3e7f033c13f82de58f9931750ceeaf62 -->
<!-- inspected drive_fixed 20 dark dc0c5e06d9cf61a858a9eec5c6fd5a980c3e41b8c36996e6266d0daf9775d1de -->
<!-- inspected drive_fixed 24 light b8439e789fc8f345427f35549346354e1f444fafd0c7357660b8dccfd87beb0a -->
<!-- inspected drive_fixed 24 dark 5cab917ffe8f97256d72d2c847a7eb2e8c6662522d661ccb5e754f187c988549 -->
<!-- inspected drive_network 20 light 33dcc2c48f7a8c42e5ecfcdaababcc2fe1882d6e8988d84a634f4cbca2f5cba2 -->
<!-- inspected drive_network 20 dark be14afe660efff63bf1e8fd9d575de36171f1bbb363bec88b476dd47f58da243 -->
<!-- inspected drive_network 24 light 0d0e1644d76b7e91ca2f69328820d39bea66177e7c76ccbc2ddcfef481109339 -->
<!-- inspected drive_network 24 dark 73f5afba751bba1aabd5f131e663bc3bf1ed7a916a8321703a7e2480fdd30b63 -->
<!-- inspected drive_optical 20 light d8d5dc1af195db2e45315beeca66e50ea5c4de2f5d19091a7aeb04ec1689227a -->
<!-- inspected drive_optical 20 dark c597c24e2122554d2081547695a3e5978abc892ca43db1fd14193b3e5a7e8bc1 -->
<!-- inspected drive_optical 24 light a837962111ad883d9a3a34a6da6e32076e7ae01f9c6e40ae4e8caf8256f58f4c -->
<!-- inspected drive_optical 24 dark 99dba906f5006021bfd522bb58d464da6720dd0d8855132d3a78aa27d54cc416 -->
<!-- inspected drive_removable 20 light 3af0bcdb7ebc201eec2cbe268d374cc527e586e61f48d85f1799e04c9ded9a13 -->
<!-- inspected drive_removable 20 dark c6cd1e23bf30a9d7560466f8b4fdc053e160c82822990e8d38ddf93ef958af96 -->
<!-- inspected drive_removable 24 light b811d20a44ee1b4de061aca56e88b357a8fc30e059f5a2727147304bce98e820 -->
<!-- inspected drive_removable 24 dark c9b38be4eb50dd040db7668a59709d2619b23d0daeefb6c28162717389f953a4 -->
<!-- inspected drive_system 20 light 88576c277854b9e8f3b4779c55a525bd9510b8bea4fbe8490d3420d9d1626f91 -->
<!-- inspected drive_system 20 dark d2a617608c1685aff556b0ceddef8f10bffd9f02d00793a415312ae111b9dd98 -->
<!-- inspected drive_system 24 light 107612e2ba6585b9ee7ed5da595e6afcfe173ad7d65f12bd95e94d29e3316c72 -->
<!-- inspected drive_system 24 dark ed442a17f9311d131784355cded55c3190d46f96be0f0699828482948b6634b7 -->
<!-- inspected event_viewer 20 light 621a804da1f59d4b9417631f13688810e1aec30d0d965025e15ae023a102270f -->
<!-- inspected event_viewer 20 dark 294b35618c2add78786b26320eb5b4ce541cb12312fc4db93a037b7513e6f991 -->
<!-- inspected event_viewer 24 light 06f8eb3ad170a1e6d72b8caa996b5bac5d099a5bc9f6d5c36b7a43754b0e82f7 -->
<!-- inspected event_viewer 24 dark d5fd5083b54ad86995a9652db0f0cf99c4f2141ec8cffbdf12da61247de0eadd -->
<!-- inspected exe_default 20 light 25f4fc9fe506bf9f72f226ed7914b765351d1360d1b32fb2515e774167387258 -->
<!-- inspected exe_default 20 dark 84474dcbc3253587c709d67219ea785b6fcb2bb607a9372a5a995b253cc7bd08 -->
<!-- inspected exe_default 24 light cd49474372ab4324af8e8f56ce3b270825ab4c32bc3884a9fd43e982db1dfd7a -->
<!-- inspected exe_default 24 dark d7fa409bca9961e9fae70052c94e00674621f724b15483c1c7e2c6ebefbbb565 -->
<!-- inspected file_archive 20 light ed8ee28e738146b7a19b8696e1b1713319aab4fe7424564b280f823254113ab4 -->
<!-- inspected file_archive 20 dark af00129ac823161f7e09a76308afcef62e9e401aa8039e2ebeeec8ecc0899266 -->
<!-- inspected file_archive 24 light 6ca28d04b46d64452e513ed39e5d11cd2f08f0ff3740b76ee5fb109e2f569b62 -->
<!-- inspected file_archive 24 dark d113b1f7804e9d2abc8be393653b59ddf8e46394ec8154b7e87ef71467afd7b6 -->
<!-- inspected file_audio 20 light 712a8667e95d8ed38db6b668c9726964e37a736b28b420e3f8c3fee8867e7128 -->
<!-- inspected file_audio 20 dark 0982cf51562cda0051e16221a54759cb1b895fc2bd53a926926d920fbe5f0e1e -->
<!-- inspected file_audio 24 light 889b63812768f4360970132d1cfca201d2c83bd2f01d89b7fe7bcc4342bd630c -->
<!-- inspected file_audio 24 dark 5225a156a7be6e98f41ec26f9b58109011d762f0eb63eb8cf0f36d336f1f9bcd -->
<!-- inspected file_calendar 20 light 75d3bea1ba7c285b17c96cb95e513d4ef1b31b6a7aeba1f2a92a818d4efcc8e0 -->
<!-- inspected file_calendar 20 dark 7990714a6bd4c3aa390c05d2a2d02b9804cf68a33996eb220b8797e38d336f6a -->
<!-- inspected file_calendar 24 light ee02dd3ec5858606a3425fe2fe26896eb7c39324262f1e18b53dae4cb0842d7b -->
<!-- inspected file_calendar 24 dark 81db8e60090463356853b760783c40ec8daa8985a220d261a462a6f7d6f51a07 -->
<!-- inspected file_code 20 light bbc99ff079695a93ec2da8b6e19afdde955ae061c6b1044f380406dc0bcae951 -->
<!-- inspected file_code 20 dark daa41914704f5cd266408e8bc35d48b785a52f1b1fc63bc12c6747b3c895b2a5 -->
<!-- inspected file_code 24 light e7b30a0b2c8ccf1def8eeb966868bddb8b51d84b4b76e09384fc07474e58a218 -->
<!-- inspected file_code 24 dark 3a00498500f7d6cf1f1579dc9916f7e41eb97239828d14d05b5e85c9f16aa961 -->
<!-- inspected file_default 20 light 2a95c551b0e31f71791e7f5ac4965e243810895b2a1c4b9b708480a6384ccd48 -->
<!-- inspected file_default 20 dark 86078bb4f78d8816abe0d6ad7bdc48721e050007a8afdc29a3015b85a29d1b49 -->
<!-- inspected file_default 24 light c1fbaec7843c00be80399d956df6a730a1f5393ce1965d5c63d64e188be053a6 -->
<!-- inspected file_default 24 dark ddb49538876dc9cba932b723e40e3d05e1e396ef304e9a47c2ff6e7184efc7d3 -->
<!-- inspected file_disk_image 20 light 3b3c615c3fd997b45cc8c30fd8e9eff7f9a446f200a4073ed45cb1f68d8244eb -->
<!-- inspected file_disk_image 20 dark 7bd9e455cfbe13536db52966f407e9f2a6ab61029dbca7ad7f2e10ecb04f6e76 -->
<!-- inspected file_disk_image 24 light a10bdd21005355604654c41575ef1e6724ab30885db7c7ec3fc605252c6026dd -->
<!-- inspected file_disk_image 24 dark b8144fe8457f1c247e2017808f31ffa5ed6fca5894ecb60104574c1cfee8f699 -->
<!-- inspected file_document 20 light 19c01209f64401b645105227d2fb7e449580fc2f2d5b9e28914f330f1c1c60a9 -->
<!-- inspected file_document 20 dark dbcb9aee1294f576c6b7b517a417c9cb8286a5d805c273c5df640a267dc7676b -->
<!-- inspected file_document 24 light 033748eab28ae7e2aaeea1d81a5dec2258c738c666420a4545602f90450cf3d6 -->
<!-- inspected file_document 24 dark 339e0c52fca5bb7325495fdaeaa1276db3c5615954cc363070dc0df9b3f065e1 -->
<!-- inspected file_email 20 light e391aea27f5cfdc9540425a201c905c9db350cea59007d4f5f6dea690d187a4c -->
<!-- inspected file_email 20 dark 65bceffd8c2dd65bdc5ea1e1f19c59a13f94ad2b65d83715ec067a28786e2626 -->
<!-- inspected file_email 24 light 0700cc883b7e9862851a173a123f634c81868e29cc56cd7ca841b1777e55aba2 -->
<!-- inspected file_email 24 dark 5c78eb36b93099bca103c989c86188865a1863fc581b2f429350a5107afcc33d -->
<!-- inspected file_explorer 20 light 4694c0752ec423199101d13e50ba0a6542e400fe4ef4a993334b1d19fe6c6354 -->
<!-- inspected file_explorer 20 dark 0bc0e435452a280fe5972a7f642ef2313ea96703b5bfb24390dffe9656e980b8 -->
<!-- inspected file_explorer 24 light fde739dee2b61ac3a890615119f7fc241f6c1ebf87fae5fa1e7be684a78d9049 -->
<!-- inspected file_explorer 24 dark 11ad070aaec71825e5eb25490cd0a72243d916d358c5bb617f59348016ef4744 -->
<!-- inspected file_font 20 light 79b9de7a36637a2d88047689b795ae1696678fc7669e749ce11324bdd480bd44 -->
<!-- inspected file_font 20 dark 9c2aaf6b8d959109f2df3d635ddb500503d41c9aa58aa7ec06c473e5d479bb73 -->
<!-- inspected file_font 24 light 3dcb5204a960cb8f2866ea7567b85b6c21348d33191b0104c304dc5ff9a42ead -->
<!-- inspected file_font 24 dark 748be3a45967c3d3de5b1f5849ca15a320adb0153497b153a81c97bc0068ad63 -->
<!-- inspected file_image 20 light 228179514277b99245aacdc0f18f13e3791fe9c8fceb672be864b2d6cadba9b1 -->
<!-- inspected file_image 20 dark 3511658744359571d167b40e846120f9594e894a6710b27ec6e4b6211e8a7e9d -->
<!-- inspected file_image 24 light 06421853bba4a595d42ba0291b099338738107204639dc7e82d24927f705581c -->
<!-- inspected file_image 24 dark 795fa8d10bb4b030c9ae7ec8ca75dea6bee8e6d6b62c53cdcb40ce32c969f707 -->
<!-- inspected file_package 20 light 4b4703b8c0ea12c9ee28f50aacb39261afe3a4dfabadad4d9b40bd85c2703dcc -->
<!-- inspected file_package 20 dark 78f3958d6f47750ed14c91485e4dab73e297f98da8737964443daf37d45a928f -->
<!-- inspected file_package 24 light a95ab8d6f426f9c1ff26d03ce0cb79ceea1aa791ad65fc2cc8fbd30de6f79076 -->
<!-- inspected file_package 24 dark 7bd3fdabbb421da0e25db2ca6aaf2f92ea3b527f473021c3ab45c4bee87d76eb -->
<!-- inspected file_pdf 20 light 35c05d9ba7b5d2b476896d32fe252f5c0b81f7b0fa8a477d9a162d580392179e -->
<!-- inspected file_pdf 20 dark 7a212f18a191dd8703c7e56b76e6129b272fff5cfee7edb6bb75053bf28bc126 -->
<!-- inspected file_pdf 24 light 9280935d5026e7075e5be22aef14aae0733ae41a9dc04bc260d395c700f5c9b1 -->
<!-- inspected file_pdf 24 dark 7a73c37c6d5b820a6595f179f09766c4e386fec2ec22066bb9959db1ffb22e53 -->
<!-- inspected file_recovery 20 light 76c36790cc1b9f6477a93ebc638893c824efa502316d32e97637d53ccdea6a62 -->
<!-- inspected file_recovery 20 dark e548da125bb92daa999f938c508ab4a62c34e04eb44938e0cd60cb889c4d602a -->
<!-- inspected file_recovery 24 light cb09dfee61c065dfd2359a361567d54afd94f94ad4f7d0de1dbdb8751584b7b6 -->
<!-- inspected file_recovery 24 dark 3891de0ee7a277cb5574f1f8d4073f29d1feda19702003f1e4b10a8c7d2c7fb1 -->
<!-- inspected file_video 20 light 1b7b0d5b604f577b4b763655c81a0c129c79f086a9609e916726b2aa4ac3b6f3 -->
<!-- inspected file_video 20 dark e4e63b5fbd691427f31742e6726473971d32e1ccf5df32e0bbe3c33caa463e9a -->
<!-- inspected file_video 24 light 82418c0ce36147d39bb853fc3338250589b11a68af409d0d79aec6f783dd4753 -->
<!-- inspected file_video 24 dark 3666489064e10ebb81908a2864708557704684ea2d548b19c0eb1212f5a826e6 -->
<!-- inspected folder_closed 20 light 78383260f63af8ccadcaeb31a3ca67326a273225e82595e6a7ac0855dc83771a -->
<!-- inspected folder_closed 20 dark dcb146877433b0b39a6d1b5059aeec736daa2eee39d683be45019c32a58b6b42 -->
<!-- inspected folder_closed 24 light fe1b744fd2f57967a29bf239498e2a148fb9aacad3e03051201cc1b7f072ad74 -->
<!-- inspected folder_closed 24 dark 0a64631f210e7d146c64bbc7d6d382e7f34613821de30fb1d77e02d1ecf344f7 -->
<!-- inspected folder_desktop 20 light d0a1156da2cc8c6a54f2a975b3e1068ac469552b63d8bc5170187e35d6ffb856 -->
<!-- inspected folder_desktop 20 dark 4d533a346401fe4778a9d02dfd820f13d841ee68a907dce042bd7027e1538bbf -->
<!-- inspected folder_desktop 24 light f99d13538d25465cb4407a800f1d82f61400dad8962a705931a69cf0ab310907 -->
<!-- inspected folder_desktop 24 dark f86c8ab1746550becc83000cae1be8bef3e8fb13c0344ae93113337eab89f785 -->
<!-- inspected folder_documents 20 light b7dd254cbe8d281363ae44a3256c2ec176fb6858e3938425ac84bb8bf0a6737a -->
<!-- inspected folder_documents 20 dark 140926c34a1b9ab9cb68efa72cc85ecc2c4ecdb4f5dc8f2e2fe8a790c6bfc6a4 -->
<!-- inspected folder_documents 24 light e61985103f30f8d844868287e21938b22d438e214b130b0c805017d07ce156f1 -->
<!-- inspected folder_documents 24 dark 7cbdc50bffe2c68dbaaedcd4558f70f469df05a4d77812c218fc2ce8eb73b426 -->
<!-- inspected folder_downloads 20 light b458949b3d472dbdc9da598019ec0160aef93602688b0f6baa643839288b5a23 -->
<!-- inspected folder_downloads 20 dark 4c96dda5b0acba93af9e8d8a1d63f6ce92362851f0dd0aa42e240d3a11316c97 -->
<!-- inspected folder_downloads 24 light f71195ce8c1b15a07ce717f989d0484e7d7d30f6e47c107cb89126af8784d156 -->
<!-- inspected folder_downloads 24 dark 52df5c584a03558d0d2e0ad1fbaeb8d2b4dd8d3fdf46a233e3024155428cdb17 -->
<!-- inspected folder_libraries 20 light 52ec7b5d7b550f00c1ae8b50af1fe904c7af12f393501f966deec6311290f433 -->
<!-- inspected folder_libraries 20 dark 3d409fe40a225dc2d0cf8b5d15f8648f0ed057c235abc185cb3fbfa179f8b7ab -->
<!-- inspected folder_libraries 24 light a7c8c0fe1dc150507d8c0eba804c29529ce1d825b440318f62029a2be8848d78 -->
<!-- inspected folder_libraries 24 dark ffd124c67496d294175fab02f0a927c5fa33eba763b0732079c339160b574a92 -->
<!-- inspected folder_music 20 light ebd4d00c4fd93b161fcaac49a86f4ac2666bb876f848a843da788cf8117b28fb -->
<!-- inspected folder_music 20 dark c636442e16d18f3a6d83d0db3d2727840f985f9fbce8e5631db0bfb04289de91 -->
<!-- inspected folder_music 24 light 4755031a28c64d3226f44746f40485a64341a85f15d9430cc8a38f3e40607558 -->
<!-- inspected folder_music 24 dark 41fe6d98c82613c2c07da74e0d6b3508cd734aa5d7902b1eab6c25955b8c7911 -->
<!-- inspected folder_open 20 light 9d7f75bade108b67e96a62394cd90435ac874bf19ff41d20ba19a21cdb92ab32 -->
<!-- inspected folder_open 20 dark 7c8edbc387ec07cdb516934fe27f8881f4f87036ecd008b27b192a57f615d973 -->
<!-- inspected folder_open 24 light 91da11ceaf7d71cdbcd42a74e191746c2ea00696d7cb45675fe493c42c81e918 -->
<!-- inspected folder_open 24 dark 886a622aa3bf73f651c774980fb748656d5094f1138d02de25d19b27007ef5f4 -->
<!-- inspected folder_pictures 20 light ef5f6299cafa23118b367a278906f4225dc50f88aa05ac1ecb8b814155bcf849 -->
<!-- inspected folder_pictures 20 dark 54c9bda90329481bab154e1cb39c757da0397e94195024aae0b25345a1d1a270 -->
<!-- inspected folder_pictures 24 light 3d36c07a99fe81e1a243ad8a26df611509dce22889a71aab3193063e9185ba9a -->
<!-- inspected folder_pictures 24 dark f6013599fac788771bc2ce212d4516e68aa3b69784c9175f5e3c4245a8923c89 -->
<!-- inspected folder_screenshots 20 light 29acf14247fd91b8defe02dccf4009abbfb15b68f6372f65da96eb2b0ad10c94 -->
<!-- inspected folder_screenshots 20 dark e0b662914d05e61ba6f440bcbf143cc5e413a9a99073d236349b3b8e2b3aecfd -->
<!-- inspected folder_screenshots 24 light 86552d905e93640e0a7e81807712cb3b7b75510525d8f70dae484ae873065c7b -->
<!-- inspected folder_screenshots 24 dark 4c19e373917b90860769e343ebecef77c5e49555bb5e7119313d940546684b9a -->
<!-- inspected folder_videos 20 light 91840703ec37da1ce67d7a72f7225edad609d667a7f52dcf03174c49aea23422 -->
<!-- inspected folder_videos 20 dark 9a291bf5b35fad7afcc17c61f9de6a368541a729a7758d4cb06e84f254812fea -->
<!-- inspected folder_videos 24 light d7316b2f46448dde330b9809272dfa3084dcef7edfc9e9af187467587a52154b -->
<!-- inspected folder_videos 24 dark ce9f3296c2f633a567464d2d88149f45598e71de73d0962a73ef300fd12d8740 -->
<!-- inspected gallery 20 light 3c079a0587ee1089f18d554cb1de9010812590edd72116f4827f27e07fba9bc5 -->
<!-- inspected gallery 20 dark 564e651c26327c32709a2f991cdad2a32cf279d91ee8712c02b6edb6770912d9 -->
<!-- inspected gallery 24 light 21e41119682f6f56f0c0ba846df75c49780a60eeabb07783ca10226a784587f2 -->
<!-- inspected gallery 24 dark e140369c4b00492fc485ce11da726f7ee5eb5b8b739470b46b0563a90f9f599f -->
<!-- inspected home 20 light 88a4d452456a7e9a2c6235e0eae1f82f28884ceaf54150b086b2379c10fe6854 -->
<!-- inspected home 20 dark 92a5e80599d42d0aa37fb8e174521f22ef6d60eff61ef12ba63a623ee32ad343 -->
<!-- inspected home 24 light 908706b22c69168751a94e7aee88d43e055e1d3834480e344f62dae588f82e61 -->
<!-- inspected home 24 dark eeb38466f52645cac92eb9e4c95a7a5b0f14c039bf3d519f9666a3b246b3b5ed -->
<!-- inspected installer 20 light 149e7849f1cba52698cfcc36f55e3be17c15cc0dd3c571c91f1d5bc5cda33b8c -->
<!-- inspected installer 20 dark e6efe085abc71fb15f4db8609a502a539199d12a6ca01a2622894f42b5a27c35 -->
<!-- inspected installer 24 light 3c3b9f7c18dd60fe6698d9ed56c22e958f6d850871204badbb9d5489a09707e9 -->
<!-- inspected installer 24 dark 992a606bde2fa957f1c0d54f0835fe1a297bc4304c86959ff4f5fd723a33af3c -->
<!-- inspected live_captions 20 light d09fd1952e64e5369191bda90011eedc3b08f94acfe714c6382ab38c6f62c936 -->
<!-- inspected live_captions 20 dark e0acf0e4b8dc9987c1ec92baeaf39b84af70459320353bad71b5cfa58eb5051c -->
<!-- inspected live_captions 24 light 6ef8fabc7143e8d12e5a7161e0afb4c10dac301fd57a16276c501ddb31ca10e4 -->
<!-- inspected live_captions 24 dark d052e0e71dae221a89cea21a00b4d7b4dfda1eeb8d20135f635157f4d08d6fb6 -->
<!-- inspected narrator 20 light 3fa5184468af0219fcd1a6c7476a934352b2e26b3be7bf572a21038a583bfc77 -->
<!-- inspected narrator 20 dark 423e2d5c862d37564e0d7b252c19c9771720fab86b3f2b8423c347bc7d4dfee2 -->
<!-- inspected narrator 24 light f17f1fc7baf37f9d4377f4de918719164294a9fa243b57f8e97860ddd9a62182 -->
<!-- inspected narrator 24 dark bcc1031dd032daa692f43b42c43e94167dcea9bcc6e4f67f4da29bddec67641c -->
<!-- inspected network 20 light 6f8c6037ce1d87ac377cde598444090d4d13df0e5101d706944850fa78cad1ed -->
<!-- inspected network 20 dark b9d174b21312808c4caeb2f6b0da8b3b2cb59e2e028892a3b30287d18eac6b41 -->
<!-- inspected network 24 light 4065b12a2deeb97002d716ef6bb3ef69da91d59809b4ab737c981a34294dc0cc -->
<!-- inspected network 24 dark 45bc58b778fec44257bdc4686dd382a27d1d5ea9e567de43aa87b474ee346994 -->
<!-- inspected network_computer 20 light e4cc260ab4aed7bc9e1873ee3d31185cbda2286f5b3f77d5fe07c8919fc6a104 -->
<!-- inspected network_computer 20 dark 901fd8b48b17aefec3633dfdfe5e55a50479aa8b0f36903c1250f115550e8a3e -->
<!-- inspected network_computer 24 light d07991d858f60c0f9c57012d2d1b87b44522be8e85038257156f3bd5549f4368 -->
<!-- inspected network_computer 24 dark c0580490213f72e34d73e8adeb948074744831b44349a7541498cbb76cd57aaa -->
<!-- inspected network_share 20 light 5397425f7a9474aa88b0d96842ccc52bb3930e98e2366f963fd2786c7efc9446 -->
<!-- inspected network_share 20 dark 3f0eb7c2ab2dd8f2a5bd6f0d5911f68741c69ec1172469e46ebb7578d3ef4ac8 -->
<!-- inspected network_share 24 light 4a352b151c04f10b7dd0d48ad681392e3c930d537cff3bf8d86fabdfaf8b3516 -->
<!-- inspected network_share 24 dark e0889cb33c50b44b8490b1a9260efb10b561c93043394411eb1f3a5bba0de9f3 -->
<!-- inspected obbrowse 20 light de9ce958ef3ae6079ad1cea4eb2f1dfe07a768cc22e7dee98ead6d699c01734b -->
<!-- inspected obbrowse 20 dark 03d6900cb13d1a57e76fbd2d50347d978548d0252f8ed60122f2e34b5d2fa355 -->
<!-- inspected obbrowse 24 light 24faf6747809079df6345160393238990e4d19754e05d2eabf68b9aac82f75bf -->
<!-- inspected obbrowse 24 dark 4ef6ef9a5a31b006f5167f5dbed264220d09ea10aa93200b78b8b1111ffd99dd -->
<!-- inspected optimize_drives 20 light 1b89cf640874817414759b712f79d2f9be47f741c03452aff42f3f8aeda4fb1c -->
<!-- inspected optimize_drives 20 dark c121aade685233dc58184509365a57c4f7711ecda988f34c15c374e4680ba167 -->
<!-- inspected optimize_drives 24 light e950dc3d6e0f354a98a4a4cd6dff7654a4e126028aabffec59a20123b82621b3 -->
<!-- inspected optimize_drives 24 dark 23c7ed5c6a52e9c905459cb9e4abf935e91480071041442405517ccc96358406 -->
<!-- inspected recycle_bin_empty 20 light 345142fe22f12236c7aa92dcfbd6dcce6eaaaf74e2c19eb9c1a8449b60aba36a -->
<!-- inspected recycle_bin_empty 20 dark 3ac6f022021833a442ddedb36eaf72d3d739e0acce0c03e02ce9c238e3b4d613 -->
<!-- inspected recycle_bin_empty 24 light b66a5100238782d51134e65541aa15b4d2fa48cc678a5e05902d8810b92dd416 -->
<!-- inspected recycle_bin_empty 24 dark 8306d63ffd090b82667b91c3e651eedf9b0503a41c8e4a36bb89152d19991220 -->
<!-- inspected recycle_bin_full 20 light d0512fb8833f085c13fcc1aee06498f1e4c860b4c80501fc826069a97beff98b -->
<!-- inspected recycle_bin_full 20 dark f010712189c63bd8de67890ec4cc37e8f02d45a60438cedee873135d44e7404f -->
<!-- inspected recycle_bin_full 24 light 4a00b706616b509d17ba40ba9b9134aaa01d68b418cc5cc140dc0dfca7e1de88 -->
<!-- inspected recycle_bin_full 24 dark f3f88596e6db6ad318da1bfb6a53ccbaa94bc542b7c85947859bc3259588e94c -->
<!-- inspected registry_editor 20 light 2daf2201bee4dbd4ab38e839cab2483ed401c879631d6332c61b4e997cc2a321 -->
<!-- inspected registry_editor 20 dark 97a0d9c3448ca856f2fd1a2770158af1a65fbccf1c163eb9649869b3f3ed0451 -->
<!-- inspected registry_editor 24 light 6555dd5aeded77a2dd087fb9925b3dbd935d4115df63cae20ab99798d410216a -->
<!-- inspected registry_editor 24 dark ca4617525b0d8aa96b6786f71de35eb774d43c39ea44028648d57d604c619de1 -->
<!-- inspected resource_monitor 20 light 73c6612a68cc026e17abb3bc7c042c3afa99fdc66c6fa56809190031dd87bcc3 -->
<!-- inspected resource_monitor 20 dark 8cc0fab63397109fc984eb209fbabfec7cdd62980125c06347d8a63a5de4da90 -->
<!-- inspected resource_monitor 24 light 0a2bd16b55f5da8d07f830d6e47a406e35f97aba8b1ed6d232c880df0d4a03c7 -->
<!-- inspected resource_monitor 24 dark 25c03fe706b5a5d5f1616886f2ea944647e9f4435e35a14ab995c70a334a14d1 -->
<!-- inspected security 20 light 6d948f99f9909a86fd4448a774006eff79229d8b2610bd4f394d68383452bb52 -->
<!-- inspected security 20 dark ba2814478e1020477d12552f7ff65e66ade447242f7b4cc4e170725b5981c4f3 -->
<!-- inspected security 24 light d9b5e5baa5990eda9f236ebb85d0461f2d302914499bd2fe6fee0e98e7a973f6 -->
<!-- inspected security 24 dark 292c9de36e192aac131e1c0a4d50b9c27e59adcfd8bf04f32843c078f9159e6a -->
<!-- inspected services 20 light 9f6c8e00da68e978b3e9785cf7c2b1a6821f7a8f308438afd0658c5a5d7126b8 -->
<!-- inspected services 20 dark 98d63ae168ba784ef86378b73bfc9d09bbb2ea076069758d0bf6a0027e3528ce -->
<!-- inspected services 24 light 3b4ba4d1a998e98443acc2099447be0494382830f0dbf06e3ff3f53f3a7f09ee -->
<!-- inspected services 24 dark 2ac755f3b779470066df8e9c7fe24b1d762301b62ccc7899086c371a2da7f0ad -->
<!-- inspected settings 20 light 7f51eea67aa812dc8eb33e157ae52845a6e2db082ab9d040ee15360cd81d9800 -->
<!-- inspected settings 20 dark 0eb9b90b3a64554a0fd1306964f794d7a97fcba8def62f2deb6731c8dd05665f -->
<!-- inspected settings 24 light 7bf682263114fce8ee96a93c3455b9b382db939a2df482a1c8bbdf7b52ed3348 -->
<!-- inspected settings 24 dark 272a58af061bcbd760f37dd2a081fb19377fe3c464d2de11537f821d4b41a155 -->
<!-- inspected settings_accessibility 20 light beef4659d104994bb149a04e9448c6098ef470bc159a221688c416639f7bc639 -->
<!-- inspected settings_accessibility 20 dark 1de89fb378dad99a3fbef8b7b4c6db16ef8c16130173a9c3563b0d10cd3656b9 -->
<!-- inspected settings_accessibility 24 light b987061c1266b2dff19f93581f1d4861a4ba553670083b0421997c2d1b7a777a -->
<!-- inspected settings_accessibility 24 dark e5bbfd86d15ba93f70e8d2dbcd1e88034018e466960768e63094cb0f2d7739a8 -->
<!-- inspected settings_accounts 20 light 1b5c95a144c7d44f794e6d5f97ae9ebc1c1b09c7d5e0358de24fca7e16827f35 -->
<!-- inspected settings_accounts 20 dark 8d667bc225051d492019d2b29911350d4e1d3ddb227b2c7aebf3989dfffc8e57 -->
<!-- inspected settings_accounts 24 light 9edc9f92d2a954146a16e89a8779e250d4b2277f1e06111d4340958f118c5177 -->
<!-- inspected settings_accounts 24 dark dee0e8068166698d49d142d979997f6cf1ce19e25cbc6ffcf8684953041deea4 -->
<!-- inspected settings_apps 20 light adae7be3c86a77f19770dfac81069e18b08e90c0c5835338ead42a7013ed4e5f -->
<!-- inspected settings_apps 20 dark da8234325f2a58252c17d9ba0d835d73efac9628d54e4700d9577bb0fc105ce5 -->
<!-- inspected settings_apps 24 light 36311768fb1b45118aff0667c2f106937a341a212a6150f3e6eb4a9b7ad96118 -->
<!-- inspected settings_apps 24 dark 0cb8da67e3153d010b0d045d3186c3bd859522e887826b00cb34e5f56205879d -->
<!-- inspected settings_devices 20 light e2c9d76b9247142b7b2e615c0a7473fd970aa51063821c4163f0d90edc54e804 -->
<!-- inspected settings_devices 20 dark cef558da1e550fc1fc03125d1b9f1d15da7423943c4dc24d0c6479182f485f5e -->
<!-- inspected settings_devices 24 light e879b47f60101e8c7f6068bd36604a638730c283549225b62ff101614c76f7c7 -->
<!-- inspected settings_devices 24 dark b43746347386dd435f509ba73566d0f31ba84282b0e3f1ad6a24d0fe6cba4037 -->
<!-- inspected settings_gaming 20 light 2cb4dfeac30116aaca0f92ceecc4b4c2f8e54861b7ecb4e8aaabde46689520a6 -->
<!-- inspected settings_gaming 20 dark b025918e17de1de7aa92f52d07c57bf9d06e2acd5c33f4e8ce87fc51fe1cd622 -->
<!-- inspected settings_gaming 24 light 05f4ca3fa9efa7f42afe76586e00a524ff13cbddbaa3729b469fd12bd45ef400 -->
<!-- inspected settings_gaming 24 dark 08ebcd69c7664820917bc27305fa71b5a05c6df9f33fbfad95a926a8162b0c00 -->
<!-- inspected settings_network 20 light f711f1303aea14417f5f3786f9450b81226f84c7b7d2cc5cefb13d93648853df -->
<!-- inspected settings_network 20 dark fa66adab47ab099d737e253b2f4d08a4660d4114bbc0cf4b14bbd258b4b7f650 -->
<!-- inspected settings_network 24 light d80e91af08fddeaddd8ab458b50d8e0c80d5cfcba51005014051b6dc3352d9ff -->
<!-- inspected settings_network 24 dark 1fd5e3879992012e96eb4d6141145dbfe3f1f680114520fcce68410890a9bae4 -->
<!-- inspected settings_personalization 20 light 370e4afbd1b8496796694829f74392631756d3addb13efc9a328626dd74eed92 -->
<!-- inspected settings_personalization 20 dark e291a22ad63a7a9893be1d54f87e30487c9d054f218f3149e7720dee4c123d17 -->
<!-- inspected settings_personalization 24 light 2df630500e4930cc559aa8c63d13ca63fe6ffc5327d12d2d8ceb519d1aa868f9 -->
<!-- inspected settings_personalization 24 dark ab73466167307f8e812f7def451c47bd7a62dd8512bdcc2ee0ea5f4008f4636f -->
<!-- inspected settings_privacy_security 20 light 49cad144ca282858fe2908a26c8d0d554b9acbfc9cb3dcb506286e83a5dcea2c -->
<!-- inspected settings_privacy_security 20 dark 271441f165473e4c00aad63ecf1b5b8a7cbe50516d0683dd7f0284280c36f055 -->
<!-- inspected settings_privacy_security 24 light ba5f4c9d4aeddd2c91829dca6adfb0dd1c3fcb3b6bb88a71a3970d26e736a4a0 -->
<!-- inspected settings_privacy_security 24 dark df626407d2b8c62a2f2d55b02a70308faefec816b47433abd82cd20e3ef3f263 -->
<!-- inspected settings_system 20 light 9bbf5fec4ae1b3a54e6744337111646a66f0480031af4faad700dfe71fe62165 -->
<!-- inspected settings_system 20 dark 8ec440ea5f8a173b44c2681469874babc521e910b983e1d9bfa7d3e650162281 -->
<!-- inspected settings_system 24 light daf993a53332fa9b3bb230c305b8e65d6006dfbe04014736088abaf1beeb754f -->
<!-- inspected settings_system 24 dark 1f8d2380477fe4895c2f9d92f14c925ca8d9fe39acd719b3526d674829e83cd7 -->
<!-- inspected settings_time_language 20 light d0a006d7d7a6a97c9a1a0733b41f0cb1ecdd2d7bcdcec44d0dd2507012892ce2 -->
<!-- inspected settings_time_language 20 dark 00c551df3a1c9087a987dd19b3c2ab090b3f95481fb7e2ad9e6e34844662108e -->
<!-- inspected settings_time_language 24 light d45806b65473a1d35c671478403fb89061646e678d6dc6b7b0c851f7edab8592 -->
<!-- inspected settings_time_language 24 dark fac2c63d5e5caac3a87dec7845d4903cac08f98bf1fdb948cf9d37abd6e38bcf -->
<!-- inspected settings_update 20 light 9e651e06fedec868925f9ef57c0dd8c11cd84d800b4f1d983c35ddca381048bf -->
<!-- inspected settings_update 20 dark 4947bd3dde3b47a45a7e5e6009febfa3173c1cebba450245df9429b5269d4794 -->
<!-- inspected settings_update 24 light 24567f610c37cc13e00582db3d4ae39b45280d86887fdc7c7161f27f4a326ac0 -->
<!-- inspected settings_update 24 dark 9d1f0bdf2f3d57fb74cca00dd1f700dfbe818161c2a737334389f87f05fd882d -->
<!-- inspected snapshot_manager 20 light db9973b12efb2461040483b75e508e10ff4c459cd73e33551477b0eaaf46989b -->
<!-- inspected snapshot_manager 20 dark 69f2333dadbc727a4feb5a806d5e003799d6e06e1bd4054538feb5fd27904c03 -->
<!-- inspected snapshot_manager 24 light c0d909995440cc8da897348520063533306f87095ee1f5b84565d26823aef320 -->
<!-- inspected snapshot_manager 24 dark f22027cb311608a89116ad4e93c369811ff67c741b7e80f652f8be986fbf8d96 -->
<!-- inspected start 20 light a843a628ca63ff9e7af46e69af0a19961dd47256172e6743b3dc1e8d1223b2e8 -->
<!-- inspected start 20 dark 244066c9e0b44f12bc1d2ec3750d0311f7f8242615e690cca0e723d2e19ccf2f -->
<!-- inspected start 24 light f0b491442e911cd330a399fb2a3cce1d88a823d0a3dbf303373ff5bc3d0a33bd -->
<!-- inspected start 24 dark 21991a267c2e6a271b29e9da0bfeada808d0a6368e12da6c18d47f47acb6b0b5 -->
<!-- inspected store 20 light 7da0ca749cef6c65e5f152f6fcf04dfe326b28dd7dab560d925aae8efc5c23b8 -->
<!-- inspected store 20 dark 392a90398b7ee29168a5b7b260feb67b06d2eedca4903707aaf79a623da9b4f4 -->
<!-- inspected store 24 light fa9ac90f46fba564d6ec6f6a4aa737384dbf03cf2d0d739272ea32a09f2d090e -->
<!-- inspected store 24 dark 42ae094430cb56007dc0614fff3e3df12bc9170e67441e05c8eb29cc32cfcb08 -->
<!-- inspected system_information 20 light 05df36caffb673fcee0a77f251df33b9c4ed90f31a1d3ac4dafb5ea683f14e6b -->
<!-- inspected system_information 20 dark c707a50c66523c70a311690e9fd59e477d3198a3b8c9f908722310bad07606be -->
<!-- inspected system_information 24 light 58140bc95c2b8702b2d71427e3166cb39b5c2f7244f11182146eba1e4327abac -->
<!-- inspected system_information 24 dark ca91050c947e6e6cddc89a946995284fd86ef04d03fad51b53d24a19f91645d3 -->
<!-- inspected task_manager 20 light c55d379571570bc3402e4c3051dc420aa83d6d2368f519636fb8344208981548 -->
<!-- inspected task_manager 20 dark 92b3575875d24cda31ce0e4c4beecddb260806d658fe2b6726ddcc935426c436 -->
<!-- inspected task_manager 24 light 7990f03ed21d5509cbeed1e1ccc355c230dc7f52ef1f76ab5188525ad60a89d0 -->
<!-- inspected task_manager 24 dark cf609e68ca5f32455079d4e2a8a501b48206a29d8cf64e0654c75abd38295327 -->
<!-- inspected task_scheduler 20 light 791adba6bf2724fdc054916fbb68ea7600c87027c653030172678fc15a67dac3 -->
<!-- inspected task_scheduler 20 dark 1bbe8bd8fb52ab29d27e9c24a2b60740c9c2bb2ad8b0c136f0885fc06042709e -->
<!-- inspected task_scheduler 24 light 197e40bf0b77ca8781c60bb250539dd340e6d62db473d943d8089177568c161e -->
<!-- inspected task_scheduler 24 dark 579cc95a40300bd7c1717d57fa64c00eebdae4d7a0aaca1494582fe15ae38cdc -->
<!-- inspected terminal 20 light 616f28e8e6c838db4a4815aa8bd8a1fd01cc5eae702595d7b1803227efe7099e -->
<!-- inspected terminal 20 dark 384799abce8269ddcfbd105841254fd3c42ea23eb6e1f987663f94e4d8a03382 -->
<!-- inspected terminal 24 light d08ca80ee2c6303400558f7fbfe80049c3c1c85ece771a5e2f95971d88b0d2e2 -->
<!-- inspected terminal 24 dark 975159b07643a0b1184a04c8939ec7bad2c6480e9e315bcc8d33ccecb862397b -->
<!-- inspected text_file 20 light 29af2ade0919ec640a87c1db48b28e6335651c9ad78da4ebb3a27c3503756448 -->
<!-- inspected text_file 20 dark 99bab4d6fcfeabd84986ae7273861f249cef55e7f85e993abf04f5b8ba5fae4d -->
<!-- inspected text_file 24 light 98ea31ed7f73ef07437185d22640cee8351fb2f41ed901b16cd2c232b5be6358 -->
<!-- inspected text_file 24 dark ba9b3e480e0001fbbaaa22c7a6b34a08b34c5c0e8327346845b22a9a3b6ccdd9 -->
<!-- inspected user_avatar_default 20 light 5d1682337f8588e9b55a9926ead17ab60b5ae0711e227fd600e6d6484779d016 -->
<!-- inspected user_avatar_default 20 dark 487939a585719d15969967ab26ac4fc655f0b5623d23a1db0eb69f5e1f33008c -->
<!-- inspected user_avatar_default 24 light 8c2cb637091b7a9362ea8c57cb7265c8f3be3710dfcd034b52831a71bc5be296 -->
<!-- inspected user_avatar_default 24 dark a8f0082bd943da30db4d4364b96b33e9514fe4163f42fd901bc4417bb1b94d02 -->
<!-- inspected user_folder 20 light 51cd2f2ca68ed072371dfad5cdbf66687dc8575b121cba7f7b359bbc3584059a -->
<!-- inspected user_folder 20 dark 838f52c72a525c525a7615f89ba71f665982cbccf6a2878a90ec73e02015fd1a -->
<!-- inspected user_folder 24 light a71a35d567ae340b42eeab1b817ad70b43baa33d04ab1f04023756838a4d1a56 -->
<!-- inspected user_folder 24 dark f21f31f723c62d76ff2fe0539c0aa87e3d023dab337eaff275a1cdbb16ea0341 -->
<!-- inspected voice_access 20 light f23f5e4567dc00b8a92ebd5b8279c5e1fdd7da3ff12c5329beced59bce6568bc -->
<!-- inspected voice_access 20 dark 85392758a92051a826da8ccbd6feb0c24ed6869e5c6e80bb270a11a5358013e6 -->
<!-- inspected voice_access 24 light 7209187ac9cac61f7b7d8544d9b9d0bc2d6979d1d9e725b0b760c2f18f519bc9 -->
<!-- inspected voice_access 24 dark 3f885c53d8fcabde8b1c875bd6ad9be2cb024e00c7168bf7ff6c284216b7a091 -->
<!-- inspected widgets 20 light 3856d122dc9b780a911656b76b4019d1843f06ff590900092dfcc269346ab5c8 -->
<!-- inspected widgets 20 dark f4e311eeb385b659e046bb7476f5a40b3bdc24efcc596d358e118a6b38a1ff6d -->
<!-- inspected widgets 24 light 99c267b4dca2312b868260af689cd048e56d425e027c813150703d1732686b49 -->
<!-- inspected widgets 24 dark 428b69eab689b122a709f618142fe2208da4d335c29e81662deb89a092201663 -->
<!-- inspected windows_tools 20 light b508aa6a6a80864851fe66610b3906b6393ea5a49045f2387571ad09e00fd42b -->
<!-- inspected windows_tools 20 dark d48422b8a1f2858d05563fbe162619e0761ec41809173dea0b1a5c012fb68b2f -->
<!-- inspected windows_tools 24 light 2c2f4187bf55d8141ad84d474c52aa49942518a9eb18af0a3b47b882686072e0 -->
<!-- inspected windows_tools 24 dark e633d23c7c828a129657e2910d83d26d323fe12040500266350e25a79df9d2b0 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
