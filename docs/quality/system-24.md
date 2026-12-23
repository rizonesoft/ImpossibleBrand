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

Measurement SHA-256 `d3d61c3f380eb69fd2078e477c16cd0fe691d3b71c84d9b439123cf0d0191cc0`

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

<!-- inspected camera 20 light 806bf0dbd3d106e2fa7b5a020ecfeddba296a3e2fe45b752bb1eb342e976eb69 -->
<!-- inspected camera 20 dark 6f08c9776f1dad50f27b61ccf3e738cd23ba6cb9d08dccf47897c29b7685d912 -->
<!-- inspected camera 24 light 7aca85f08d07e694eecc11b3d4ae2067074602bbab06b80d3d6522ebe67dd037 -->
<!-- inspected camera 24 dark 7eef3c8c1294374c096e5e39fa4195cbce7f4a9d65c64d33fe0726b0dbc0f268 -->
<!-- inspected cloud_files 20 light 0ba9c40a92d167a744afc89568fb1aaf74e274c7235d4852b89d73ba30497bb9 -->
<!-- inspected cloud_files 20 dark ab09a684fd830016ca983380847535f26fa8b09c2c209f69534c394f78d2e9bb -->
<!-- inspected cloud_files 24 light 1e49e956a3cd1cb0ee76bb5cc632adfd26e4d4a284cdfb598f94ea324c8c75fd -->
<!-- inspected cloud_files 24 dark cc1fc6a4aca5caf37e5f13096ac693a72abff8e3c800657e24dd4a554fed60a9 -->
<!-- inspected computer 20 light db265fba674a55973163114e17329c8f9a26dffe6a4c0164cc172e6b0f1d26cf -->
<!-- inspected computer 20 dark 2757f998fb761fcdc6ac64ddc75cbda9a649a52e576d66b00bfbc279acbc91aa -->
<!-- inspected computer 24 light d395a4d48c6302b38a68e40be7e249f009908695c0191655170c9be8e129e24a -->
<!-- inspected computer 24 dark 2b2f206a6403770db0aa976ccfed39ad377d9a592907f40dabb7b7d785987255 -->
<!-- inspected computer_management 20 light bb4cff1fd76c16526f0f345c605f5f1a92bfdb875ed5a79057bc4684b8d04bba -->
<!-- inspected computer_management 20 dark 0575ffe3595853df6f18acf6ac3cdbf8d4432b45b6e9960e6fd5121c6b19839d -->
<!-- inspected computer_management 24 light 8f20e33f0ffb72061e909a379bd35755880f3c51aaf5b983e1e4ba7a4289d2f8 -->
<!-- inspected computer_management 24 dark e51f0aa6cce50300122eda09d7e5460d90e04f2cc1f4230c7a9c8acdca29d877 -->
<!-- inspected control_panel 20 light 135090b85e37c0df31d5632f9f5d87f9ab81a317e79722612224a3d653f842b4 -->
<!-- inspected control_panel 20 dark 3fe9884db1a72b29f99a5eb2e561017796d6b5544450c597bc680208f8e3c114 -->
<!-- inspected control_panel 24 light 87ceeabc11bcffabaa41587339ebef72e370a23c6c2b8895fc885fe82e31aff5 -->
<!-- inspected control_panel 24 dark f3fc4f8928e9ab99f2262d68893f478e78030a94099df79aacf80e69e8bf21c5 -->
<!-- inspected device_camera 20 light 2d0f30a2fe1d370cd64ca526432c78a0be2488d647414db8e49f98cdb7d521fa -->
<!-- inspected device_camera 20 dark c77b0d8754a5219ce5d470dff3be0e583e997b3283f61c778402c3384f994ab1 -->
<!-- inspected device_camera 24 light 2abd52ae1c015592eddc51ac1c71571246aacbfbb56bf9529ce38e59b6e508cb -->
<!-- inspected device_camera 24 dark 5cd3b5817fb8578385967123e8b6af5c5450de539e229b064a3b1b50a1562835 -->
<!-- inspected device_generic 20 light 4c5bdd66ff644fe360cbbf97f682ca7279e606abbc9f3a18a5eb7720c403f6d2 -->
<!-- inspected device_generic 20 dark 12ef21e24d86ba57f97002f7bcb4ecdb755e3f2d520dfe2fce7bea12e1387e89 -->
<!-- inspected device_generic 24 light 6441578d26636dc242450143547635b5f212f3155882696add0914ecd66c060a -->
<!-- inspected device_generic 24 dark 500d3dedd9d1cb005b1e0d528c49c7be17fd507e4a42e276cdd6d41c811592f3 -->
<!-- inspected device_keyboard 20 light e9ac638d222a52487acdc8f9437122a2488e1731613a4c927f1ade703d826c7e -->
<!-- inspected device_keyboard 20 dark 5c0b765d25de25cf4247f5688cefd2d3a0d386a4c2d7649b204b856b5d9e267d -->
<!-- inspected device_keyboard 24 light a31fb715a372845f45af06c72ea265c2f8c40c6c7c54a12b6ebccd17bc3e1ba4 -->
<!-- inspected device_keyboard 24 dark a3a5bd0cb2b3fe878c4a374d9f65ad79e53146a8a81f0f447342141724976cf6 -->
<!-- inspected device_manager 20 light d7a188dda3e97a567398d0a9ff4da0ba3d4889ae84717ac02940babbd2a5617a -->
<!-- inspected device_manager 20 dark 4ae4afe3e6ba13c7f673764c9b7e6ce6585b443fb12ee2e858a40f4cbf94d2bd -->
<!-- inspected device_manager 24 light 82e75192d645562949bff5350112938e872ba9ea0792e98da9755689920da2d4 -->
<!-- inspected device_manager 24 dark 417d2b9188eb16b839f2794f07540d4f6827018f40e7ea017ccdd524e523ac46 -->
<!-- inspected device_mouse 20 light 65c7ca5bbdb112081e2acd288b3d3a2e76ea4fe4afe2a512d31e9cc106adef36 -->
<!-- inspected device_mouse 20 dark 46e9b77ddec5fc1e74be65a91d38b1b3e5411315a485b37ed4326a20be144ae8 -->
<!-- inspected device_mouse 24 light 50f36ab42ae3d5cd817600b66636fb8c491fd929507a707e62402bd14a54a00b -->
<!-- inspected device_mouse 24 dark 2ecc2ecae312c13d1a1e3dec50ae178514067e0c04cc335bdc105e8b77332e38 -->
<!-- inspected device_printer 20 light 98bd1e42cbdcc33ee979595165a61f3ac9b2548c4fb39cc1fc367dd16bb9450c -->
<!-- inspected device_printer 20 dark f246861b905d04e62deb7c723d34d6c1890b88fe0efb3dc8272db5b5765b3832 -->
<!-- inspected device_printer 24 light 42b4393b635e4476d50b1e9ca6dd19107f922a33cdfd09eac4acb10e5e8ace3f -->
<!-- inspected device_printer 24 dark 8b0f8ca4acdf29bafd3aadac9d155fa4d019edaab4232d434059194ccf3df3e3 -->
<!-- inspected device_scanner 20 light 970deb03ce40a0316f1917725bb2b1b94dd68e46698194327020141fe6ca0e4e -->
<!-- inspected device_scanner 20 dark 8f0281ccc0022c81644093fe59657e6fdc296637478336ebb9a72382db8abc9a -->
<!-- inspected device_scanner 24 light 1f412d87480fdf55e517efc5f715cf04ca78b8a65603a7b6d5affe5a6b3588fe -->
<!-- inspected device_scanner 24 dark 41e9957b7143118e05321b6d3459853771cc7f80d9233051d65f379036136071 -->
<!-- inspected device_speakers 20 light 490e9562af506181d0e1534df115574deb293a478435555d8d45f30a5a65e0fe -->
<!-- inspected device_speakers 20 dark 49f08316f2ddf68f06cbee49c1b463d32bd19448edb8b2af6ddd2a6659b48a0d -->
<!-- inspected device_speakers 24 light c4cca4e31033601bc6f0a18f4699891be6a566b543aa6f29d99ac5ba269b3b67 -->
<!-- inspected device_speakers 24 dark 57ceb8cee398483ce65634d519b4e993d3d8a2c07423b97ab25f245c04e6069d -->
<!-- inspected disk_management 20 light c44de8e142f012c30eea770d12d147ea14174b738ba3dfec285b0519fc622fda -->
<!-- inspected disk_management 20 dark b652924b139b671137f789749c9aedefd07d4cf34a7569c6690a55a908f4c779 -->
<!-- inspected disk_management 24 light 6d355fa6b82bda8bc11fc8d092336b7584256b90477f79eeaa60a5cff46e1aa2 -->
<!-- inspected disk_management 24 dark 39ca75b27613cdd6c231cc07bcffafc96069ca415763cd5c664411265c3f3de9 -->
<!-- inspected dll_default 20 light a86f038344ce0957eaaa1cfd5b666432427ed489d3394764cd3ec13113400c0c -->
<!-- inspected dll_default 20 dark 37d57cccc59180c2ba087efbb6b62e8e38e80770ae06d7c69e14794725daa287 -->
<!-- inspected dll_default 24 light b9c19bd9cbeeefd30198af825771cd97c7afc7716f7a564afbbf04b1bd6fd1b6 -->
<!-- inspected dll_default 24 dark 2555de94d722f99721735377b62150852959bdad3e9802b1b578362288bb21ed -->
<!-- inspected drive_fixed 20 light 382bd63f9d9ba6f311b38251036c9ef4234989ae5ee5cb7891b904c8bfba5757 -->
<!-- inspected drive_fixed 20 dark 5b51b88f65cb6367a3a21717d3d7512b9f54d7834fc1fc51b758daa8db7ee8c2 -->
<!-- inspected drive_fixed 24 light 1cc897403d1594453ba43ad4565ca01aa6c0c38afc77ac12882acb800582fb86 -->
<!-- inspected drive_fixed 24 dark c0af69534029c4801e3e98928af757fa983f8029e328ecab2fc6854b953129f5 -->
<!-- inspected drive_network 20 light c4d5c361207b2df2c2204085bf7b54233ee5388c4cc88899491bf3487633fe48 -->
<!-- inspected drive_network 20 dark 49bd86276861c872a90fb89c1e53e217f9bfa5e22d357785dd70f2886754d2b4 -->
<!-- inspected drive_network 24 light 4eb2b3435135f71069d7e2db62b757b53b08380900943a602d371bac80adab6e -->
<!-- inspected drive_network 24 dark 78db1f97eed13d947118ebe4ced91e0a51831267f1fe8fe4bfde51506af5c091 -->
<!-- inspected drive_optical 20 light 9c93d4ab0a11e14864510183396f2ae074fa292412e67ed6b8272fbd46be5e1e -->
<!-- inspected drive_optical 20 dark 1770bb1e1a6a300db4346c5583ebc784c22f2acbc671c063c5d2003521f40519 -->
<!-- inspected drive_optical 24 light 384fd716bd19872c086a924a739fcc783bd552719df0ab017a0605973a51e8a0 -->
<!-- inspected drive_optical 24 dark 84ea011d2b368b5ec6180b0ec9ccfb339e546320a91e33a521de2de875729573 -->
<!-- inspected drive_removable 20 light 5c5e7f814889294fbadcdfb2cf375384aeca87333d0100d268bd4bd03cd7d6f4 -->
<!-- inspected drive_removable 20 dark 12db678e35fafddf870895f66c061c57bd4831e319cb6295d0b2c68b14a7f6ae -->
<!-- inspected drive_removable 24 light 857da0f288ae13eb59263c2ab1b5f90fd949de2f317b44363ba1ccbfa8c9678f -->
<!-- inspected drive_removable 24 dark 63d9fe70f1345a9c677bd8163dad51604912483243d23e570efa5597645a63c2 -->
<!-- inspected drive_system 20 light b6d635c1f06d3a18b188224b7e0852660290d5d7f9d94b0ee79eba4867c2ff94 -->
<!-- inspected drive_system 20 dark f9ce8ae2a933debba9dde9129cfbd665961fa1dd583ac05b53cb2f1354b79bc1 -->
<!-- inspected drive_system 24 light 673cf82908a2fe22e4be63b7f901e627287614473342b38ea740547a0c574331 -->
<!-- inspected drive_system 24 dark 1e9ff0796748bf5781583904999f7ba0e110a78a39f1b813f0b4830604729c73 -->
<!-- inspected event_viewer 20 light 00ea17884a8a825d21ea21c04350c767efa7e698401db944337ed899589510f2 -->
<!-- inspected event_viewer 20 dark e2f80e2ce752e91855dae769bf3128e5f6e7f0368a205530cdb56623fce4a8f8 -->
<!-- inspected event_viewer 24 light b35445d81a61621457bca5366e1b20f7164a80a996d98429264db1213aff2d95 -->
<!-- inspected event_viewer 24 dark a3570de73b690ba38b4e87c8ad57d524caccc004af32d09a2a76e416b881c437 -->
<!-- inspected exe_default 20 light c4e73bfee45897759f0d08bfd8e6ff6fb0beef848b08a075b9c31ef73349669e -->
<!-- inspected exe_default 20 dark d9e0994699f39f9f633104574e58c26a4283c677666a465493eda804c82e0bfc -->
<!-- inspected exe_default 24 light 345364c6b648b110d226396f75d0e9171bc62952c8efa4a0448456ea13ad3ba7 -->
<!-- inspected exe_default 24 dark fbde4f4f5210a4005e0a09269940708287ae63410a0b99cd5b18b7c0e14d3b24 -->
<!-- inspected file_archive 20 light 450f6f3e2c7a22937c06babc5eeba920790924a3c96105212216f7d481ae6b45 -->
<!-- inspected file_archive 20 dark db94492f2e265ca24fc1d387827cd29893a15f6a412c1dc5bdd660b08f483fd4 -->
<!-- inspected file_archive 24 light e711028f0da67be4b7edae0e237ef14eeaafcc320e0e682a011eaf29434727ab -->
<!-- inspected file_archive 24 dark 5b706b9d02714b8e6d473f4a8a31dc72c6345c95d3dab604e0a06db8af0f39ab -->
<!-- inspected file_audio 20 light 2d07d996ebe2a63e67782ef97cd99398b68c7785fef54f8943d8617e77ddae39 -->
<!-- inspected file_audio 20 dark 7ca2804cd8c8495a75c498719be59b341e396c42e8e70d7e8778d7859c2afc90 -->
<!-- inspected file_audio 24 light 4f7c2ec5c72a5cf95ea89d1f72bef3862ab60bd2462c2102f1517ca240ab6562 -->
<!-- inspected file_audio 24 dark 8e553a793f8672072a253feddd38ec7c5eb328ff039edb46c9febf5904cacf34 -->
<!-- inspected file_calendar 20 light b39e7c6571d291814202c271a791be3643360a1d77d62c74340e3ca6ebe87578 -->
<!-- inspected file_calendar 20 dark 78e11b57b483200833a33a36ef60aab8129c698252003ad51ad9de1cf3f7dae4 -->
<!-- inspected file_calendar 24 light b9354ed620a4dea7a3c90e6c7bd48a10e040c1a4955fee02daf5880c4f683861 -->
<!-- inspected file_calendar 24 dark 8a88dc87dcdbfdb4c450572507e3310464fa15e56859b79014009e3e75029a37 -->
<!-- inspected file_code 20 light a6803676fbb803c13733402e36c7afb48d31eb6527d6c868a3b3c843431dcee0 -->
<!-- inspected file_code 20 dark a64b8e5cb3a8d688a577afb068dd1feefe30acc7ebc2181eda3f5768184131e1 -->
<!-- inspected file_code 24 light 660cb8f3b24335daad5c97b973ca2d1a982184df2655652e1a07e2f008f51047 -->
<!-- inspected file_code 24 dark 180e857dda369b9b37b3cfc4940da3cbff987f8641c30442e9c091e6fe3d57d4 -->
<!-- inspected file_default 20 light b4c919f7eab48ef4871f72d1fcc5915567f60125978ffe8db0a34a3a6bbf702b -->
<!-- inspected file_default 20 dark cfe119de363ea175248294d46c40eb6197cc297b7e805924a5e1fed481d91840 -->
<!-- inspected file_default 24 light 3da3bb06bff13a2c34f110aa5de87f5421d8383d7aad07e9b1a4a9c266f7a4d7 -->
<!-- inspected file_default 24 dark cce67c270db406e020256dd933bc62949d0890050f0cb63574513b8d7761ceff -->
<!-- inspected file_disk_image 20 light c9715a3aa9fae6200d30c1340544572cec12702c7990aa290c16b02c56d74132 -->
<!-- inspected file_disk_image 20 dark ed6727b979b002d5b96c51bb70040d57e7604689c31a814d129b41e01b282b44 -->
<!-- inspected file_disk_image 24 light ac4e8696df2932dba72beab76c15388d793f93cc93b0e728c787f239b824e5c3 -->
<!-- inspected file_disk_image 24 dark 74ad273a2c1573faa036ab66fa6fa0ecb52773ffc1d439e926c0708da8c7148a -->
<!-- inspected file_document 20 light 8f049d455a30109b65b3f0fc2db1f0f98f05965c2def4c0a7513ae9b3ce9f26a -->
<!-- inspected file_document 20 dark dddf76d09d1aeffec6072d37390689542431d5df82b6f82358e5437081e36963 -->
<!-- inspected file_document 24 light 01c341db7485665f84c4080037e8fbc1dd6eafd5ce2e07ac0e95dce45f547965 -->
<!-- inspected file_document 24 dark 142bd7aa86a5610b197933c320d585e3b2013c483f442fa6958a39fd9a255d16 -->
<!-- inspected file_email 20 light 2588e8d98921c02fa687c33b42b00334daf686d03012b25947b29221c22de469 -->
<!-- inspected file_email 20 dark 204eeacee9c022c01e776347448b1ad7ec011450077f73c203674e67ef7fdb87 -->
<!-- inspected file_email 24 light 53e351b5f401b4e2a13b06703553037a91dff41c6f5f800d590c1dc0401426f0 -->
<!-- inspected file_email 24 dark 62fdcdd434829b3dd1b739d18c3ad375c099c8af1b3f7aa6b90f18bb31857526 -->
<!-- inspected file_explorer 20 light ab9156f835c3c0e342858084cf4a5bfbfcc066e241c6b67243819febea24406a -->
<!-- inspected file_explorer 20 dark c556ac2f7123319c88b462ad4e51f38a45057c8f4052b1605e58430149a1ccf2 -->
<!-- inspected file_explorer 24 light 5205faaaae9980405747a5897253653ad26bd515e84d87aa1384de4f7444116c -->
<!-- inspected file_explorer 24 dark 1ab2aa402ff8c36e5afd3b2ad07b452f35c5f08676d1825abd26b52dfd42e540 -->
<!-- inspected file_font 20 light 2ceede13005fca07b72bb555392f1ba318b254d6c9aafe18ec2093a1d63182c5 -->
<!-- inspected file_font 20 dark cf74f4fbf13ca04dadbe1f14534fb55d1b312bf0a64373268cc9fb1653eaf26c -->
<!-- inspected file_font 24 light 06589adbefc9cc1668bcbfc2e403efc7c57153ad7dcafda680d1efe71eb60bb4 -->
<!-- inspected file_font 24 dark e8e31ed3a737fd38ea515c72ab05d21916dc155ac7da02ea99056adafe89ab7f -->
<!-- inspected file_image 20 light aa6d091f7b78cceb60a73b009a4914845c948628cddab13092aa7a1aa135fa63 -->
<!-- inspected file_image 20 dark c4de8b9967b575d910a2cccdcf80d7620c3b40f380f284d8eb030e8dd3613b00 -->
<!-- inspected file_image 24 light 79cd7bfaf2e5db2057ce8533f3767ef452a19c4f3f6e4d20b4dbc904e14e34a8 -->
<!-- inspected file_image 24 dark 9f22e0908c44bb39841fa7ffe5d20058eb10bca383486b980dc030f6ea25cc03 -->
<!-- inspected file_package 20 light 2514ad81d11534ab78f33f5657ec62467598f674dcd54090844faecc1d14ea7a -->
<!-- inspected file_package 20 dark 499706e0be643291de413d2edf481a36b009ce639f60b6a0e8a39e757db14fca -->
<!-- inspected file_package 24 light 4739a698aee0e849f6306d4c5990dd1b06e5300e8a87bb7f476d3e6c208c1bee -->
<!-- inspected file_package 24 dark d5c85eaad9abe53d3b77d45c887a33c957c9c2d9a9a692ecabfc5233a3d401e2 -->
<!-- inspected file_pdf 20 light 948d9b9594e1f2a1e257a767c28f43c8dc68d07ef8050666877e0d6f8964b95f -->
<!-- inspected file_pdf 20 dark ee48b5604c8edde650dde8e31882e74cc19c5db7a527ad1e4febaca53ce358a9 -->
<!-- inspected file_pdf 24 light 1c193d032f1c5f703c36afbfbd33e1cedeead3ea4f3187703c844ca81e7b1679 -->
<!-- inspected file_pdf 24 dark faffa00b21e656f7ec8988430bd83b81bd755045942de54822a543f841204f07 -->
<!-- inspected file_recovery 20 light 8d399af20ee83b63c67284dde571bb700834f7551f401496daa7b2ff8d2995c1 -->
<!-- inspected file_recovery 20 dark 80b468d78285531908e9f8c2c03f3bf916b5e1e5aab00ad2e10ed0854cc48573 -->
<!-- inspected file_recovery 24 light d1912552add55309919b5f0c8e81b193dde24df4cc2c464642cabf5258faa263 -->
<!-- inspected file_recovery 24 dark 9aa426a44fdce6cb3bb8711951bab9c8980df8b921fe96c9412e6984b9ada23b -->
<!-- inspected file_video 20 light 3a864228084da177eecf350fdd9741f0cd62bf8d1681a1cea79549db5922ed8d -->
<!-- inspected file_video 20 dark d57c97652047c17608efd5b403d86cfb48f84e80c2dd83f312bdf70c28c7b713 -->
<!-- inspected file_video 24 light c6f6bd7f5edfbcf032579c31d83742d2d3a8950f64c2ec78efcc0e929c87e834 -->
<!-- inspected file_video 24 dark 503362df937499576306da96db08b16c65e4594852fb27b89ac89370939768e3 -->
<!-- inspected folder_closed 20 light 6c0ec83c13d9d10f4ee9f1519276f6a159c5c9b57b3310f407e9793cc46b170d -->
<!-- inspected folder_closed 20 dark e8dca7d4e16ced7112266d5b5efd103801dc041a895590c549f332882a003637 -->
<!-- inspected folder_closed 24 light cbf219871bb294b7e2577cd9db5ae3def64a25689598fe5e323a7a85ff976a6e -->
<!-- inspected folder_closed 24 dark d0d3e5ffee137c6defaaf6932367f8e9c86ed203d9074df764e7fe1966486876 -->
<!-- inspected folder_desktop 20 light c4d88a378df1260405cd3e096cf6a023ae9b7ff32cb8d676d92fad7239499258 -->
<!-- inspected folder_desktop 20 dark eaf6b3c58b797789d05651b861c88525172dd03bc6fd0eb71c8a8d11742ea22f -->
<!-- inspected folder_desktop 24 light d8556eb3de4ef5719c236ec371692601a314208273c86e7372d250f4a25781db -->
<!-- inspected folder_desktop 24 dark 84e7e9f96211c8b32ea1c6b6346734cd66f8ee9b4689d1610b5e2523e71484f3 -->
<!-- inspected folder_documents 20 light 9753c75701e3e906e99ab0ebfae48e675f359627de8db9fa25065e4c68a79c4f -->
<!-- inspected folder_documents 20 dark 85fa978bae1d66186768373cdb076ec73fe501aa951d0ebad4c7fa2e1e0cf6dd -->
<!-- inspected folder_documents 24 light dd9c6e5347d8e0f540c3d3332ce3c2b81ec49afd6fc4bea1c8d5c149eb7ed8b8 -->
<!-- inspected folder_documents 24 dark d92b0f7dcd31f5786b5808371a21e6fe9427066209ea0ec1a648ab83b8ec1965 -->
<!-- inspected folder_downloads 20 light d957d1533f377086e186e8264a8032b304ef92ae189b636dba096026bfeefdd3 -->
<!-- inspected folder_downloads 20 dark eeca011a9c8528154fb79297f18dc5972360a70e572b422543ee8e4dd09ebaae -->
<!-- inspected folder_downloads 24 light f9a929f208eff2afa82d0124068bdc4a528d0613a9cf314fd85c15d21d716773 -->
<!-- inspected folder_downloads 24 dark c496165473455fd94a36c21e400c01a4885eafc2c3689a7877b50677a981b9ab -->
<!-- inspected folder_libraries 20 light f80b6880b038bd103c3bb2356e4ed25785cfd7d06f8b8bb17b2cac030e5f5622 -->
<!-- inspected folder_libraries 20 dark 3a59a94f5c6ac5ed73117478848480578ed84d47f3d1b57e2c6187e19a82271e -->
<!-- inspected folder_libraries 24 light fd76a53150f4e1ef9b247fb873ecd5b24cc7bab114246c789d2f70d3d757179f -->
<!-- inspected folder_libraries 24 dark 6234375848e3399cc6b751e33a57534698186245340b00647a43798c25491d11 -->
<!-- inspected folder_music 20 light 8ed07b1d36380bc02c6f33d1a5707bda8ad161e3f556d4f91b9f954deb39931d -->
<!-- inspected folder_music 20 dark 34fa301df47d7c7cf57f41fc0a41d96ddfccc37cee8961788baa84e35955d2af -->
<!-- inspected folder_music 24 light 54e53c05cc2f86aaefe296c2bdd5b31d738185d3de5c16c741bc68e40fc46d59 -->
<!-- inspected folder_music 24 dark 6ada9348f6b55da75d688354bc26c62ee189b6d78ffba4e5401455376675dd92 -->
<!-- inspected folder_open 20 light a956ee834a13c7611112b18ba0d7b85997a5302c109e6128d68a75c79210b144 -->
<!-- inspected folder_open 20 dark 7cc2cbbf61c6b6a77fd2cd59d500978a273d73425fbd2489ffd4d9e2a34c092d -->
<!-- inspected folder_open 24 light 573f75ef43927bb0391ebb575d8ef60fc605ae1eb8f7334ccb2d83edeeab4c8c -->
<!-- inspected folder_open 24 dark 85b8cc98c880039bd76e41b50b9260716717923a8cdd3c66ff7a12401c643d60 -->
<!-- inspected folder_pictures 20 light cfc40faa9672331f25c0d1230f0b63a2e02e441228985cc39bd5793e35451d78 -->
<!-- inspected folder_pictures 20 dark 994d47b757d0048c1eb6a4823ec59e08a714a4f658c4e61206a165d55167cef4 -->
<!-- inspected folder_pictures 24 light 7b7ca738af03b93a0076e3f4f20000c2a37527fc14203771da891e0e3f5dae44 -->
<!-- inspected folder_pictures 24 dark ebad2fbd6a72728b65ba03989d17ecb4f0095ddf8e6af3ab8bafb1c0d8d8917f -->
<!-- inspected folder_screenshots 20 light fcf5278a0cf34fa5596cc056fe52cb548f583d1cd1a1b5936286cadcc037d657 -->
<!-- inspected folder_screenshots 20 dark 81a933fe8a9612dd67b18ce2fff731484c295060b9140592a053c38de242fd29 -->
<!-- inspected folder_screenshots 24 light 2021227d82ea52db2f4309bdf30468fe942bf61cd587076774eb1865a8b8eaf1 -->
<!-- inspected folder_screenshots 24 dark 7e5d3355fad0b841bc4a78e9ad013651149786b8b38b38785dd93ecf8a275bc4 -->
<!-- inspected folder_videos 20 light e104e0095dafc74b5e3db6b219dc89873906aae9fbe7d08bed99791e352f6047 -->
<!-- inspected folder_videos 20 dark c27567854bb46aca2cf8dcf4d1f44b03b11969160232500da51f3cc99bdd8730 -->
<!-- inspected folder_videos 24 light f981768700be8808ed280d4d682d724047b550421b5054f6060abd2aed2fe34e -->
<!-- inspected folder_videos 24 dark 8270cae331b4f4805a0fd51cc879451f02d47ffc1b9a5d3bd41a87a0809f36de -->
<!-- inspected gallery 20 light 25e1de205b632a77126a518041fc748162c41a207e90a5ab20242bc13a9f3067 -->
<!-- inspected gallery 20 dark b10f47441f8eb0351a59b81b12908f4878396c695e5a82869a14bf88fa5cfe4d -->
<!-- inspected gallery 24 light 0f5eed3e26d7c691f67811181dec131bec93264c9452205e992b352cb32918a1 -->
<!-- inspected gallery 24 dark f8b165448a0c5373483ca76a309e63d2e668fc4e74b0b900d849ed4393767e19 -->
<!-- inspected home 20 light 53bfbd0dc72fb4bdf84390f13a14e3c81efb977b0b980b9c3a0ebb3382a7624a -->
<!-- inspected home 20 dark 005a805d241356ae8d87b36d8da3dd5d3b56bd0b1debe239de85f0df59ee73bc -->
<!-- inspected home 24 light 2659859336cff7012652238dc171bffe0f6cb5a026a085edfd8ddc728c93cfac -->
<!-- inspected home 24 dark 98d98efd13a6364d82f15af15a381f982c8e670250f59f7f73bef654ca86e631 -->
<!-- inspected installer 20 light b98676b0efaf1f177554d1995386b2f72497deb29f7425e7863d488ec061baa2 -->
<!-- inspected installer 20 dark cc58e5d9bef9a974db01c58a951e551c57920753642af6a2b985818e41fb9180 -->
<!-- inspected installer 24 light a7d85b35466c34c4850116fd0f13759452b829ba3bc1d6c88df0849a099b5a3e -->
<!-- inspected installer 24 dark 69e5a50f1fbd6f596c18b9cf2201ae1d4b36ee41e4b3a964fe92cdcba21f1961 -->
<!-- inspected live_captions 20 light e62431f48e9cd7f87cc86152333baa1324f467bbe882522fe39cfacbbbf652bc -->
<!-- inspected live_captions 20 dark 2325ea1f207f1e6ec9a06bf3d457139158e31975d5b065e0571110e35a160e92 -->
<!-- inspected live_captions 24 light 968bd4cb6499a77f2a9d86464e6beedde829859f3d332a735342602342262da5 -->
<!-- inspected live_captions 24 dark 86b4b6a83ca0e3647e013ad27e50bd78b375d264e51fe0061a93a42f2321146c -->
<!-- inspected narrator 20 light cee92f1676be57fa9fc40f2ca91e9e4b59fefd46ae86a17f58ec5024fa25bae8 -->
<!-- inspected narrator 20 dark 5156ecbc90bf18a0b202eab23506d487cad66fe57785d698c148cb2b8cac8205 -->
<!-- inspected narrator 24 light 16f0d3c8677eb9068b98243db6de332844a1fe239d08119164b27cbb59c44e53 -->
<!-- inspected narrator 24 dark 43126ac50f29f4e57717d0560db516b16af99a32fb8ad63de6b36249e761ae06 -->
<!-- inspected network 20 light b5ce22926c15e98a850db2f062c8e1cdb74b57a900a2d385c5955eaa875a0140 -->
<!-- inspected network 20 dark 94e831bafe951cea5c284032a1235f977d1df7328bc21c93c159c001ef1e1fb5 -->
<!-- inspected network 24 light c2bcceddf70a6129faba31dc0d5c7b59c8dde32ed47b90b9d2ae1c7c45425a42 -->
<!-- inspected network 24 dark eb82be01808e52924050d473d30aa14ebf384c21879126c59a10e43c7b7295c4 -->
<!-- inspected network_computer 20 light 1389d6302bd4848ee596420e903155af172462aacb5db79639c32cb4626792a4 -->
<!-- inspected network_computer 20 dark e20517aeb2c0f1cd6528b8cfdb8d7ec437fd93bf9a3e62fbdb0c40242d391246 -->
<!-- inspected network_computer 24 light a2a5c353d48a561305573662ce7b27a9d4c49dc5e6e37f67df87563126f6f8db -->
<!-- inspected network_computer 24 dark 0c863db330767664f6204090ccbc705c56157dcceba34680296b2c54eb8b5cc8 -->
<!-- inspected network_share 20 light ff3031301dbe31d2aee13f9d1b1829ba3fb23b9f9396b44aaea4470f77731968 -->
<!-- inspected network_share 20 dark ee78e6361f637fd455b60279982c320849622368c0575018e1c6a2505ea38556 -->
<!-- inspected network_share 24 light 0eee750ddd9085f755c0c18ec65f85d476667bff3e4cedebb0e811e78d5a373d -->
<!-- inspected network_share 24 dark edb5dc323a8133f84719c3180b2cbd082ed66339f7e6c82c99d68607ff70fd83 -->
<!-- inspected obbrowse 20 light eabaa4de2ba7a4dbefe90e6850c69350eeb1d909090d2e9e8ee9f556adc2a335 -->
<!-- inspected obbrowse 20 dark 8edfe29fca24a107e286f4f623f8174c89ef5850766cc941aa47865903462fac -->
<!-- inspected obbrowse 24 light 43f3e545eaecb1cf041a92ed78a0f56766e708b35d5ea3d4c2fc5e2cb0ee5cd2 -->
<!-- inspected obbrowse 24 dark bd739412257f77bdeaa67fb8a3bc256960b54b2af5543bc48c9ab70ea2d304db -->
<!-- inspected optimize_drives 20 light 1717096ef161e258d4aaf7919c8cadaf5eae1ffaa42f67a3ef53e264903b93a5 -->
<!-- inspected optimize_drives 20 dark b8af73833b33f008cfda7dc4bc2d8576b105cc57652b11ddbba44b003115aa1a -->
<!-- inspected optimize_drives 24 light bd7540fb439f3191e853ac8c2de87e6766d3a9347106ed7743bf5b660713306e -->
<!-- inspected optimize_drives 24 dark 27af8ee6de2fe733cd03d492d6c060ae6d49714fd15a792293d348bc21687cd9 -->
<!-- inspected recycle_bin_empty 20 light ff16f160b7348ae383b8d74f2b4517309c75d69bb68dd5d36be705112d424b79 -->
<!-- inspected recycle_bin_empty 20 dark 504aca23ab497d3efbea790f1953612df9a1c4758c528dadb0fea3567edb4bb2 -->
<!-- inspected recycle_bin_empty 24 light efb9319f71efa7c61bcf151443884f737d2f1d65daecb549d031f5f3bd761da7 -->
<!-- inspected recycle_bin_empty 24 dark f80bfe69610e45e40c66974646be27a579ad8303edb8ea9e116123aa8e8594ab -->
<!-- inspected recycle_bin_full 20 light 62b01733e91579577cd84f5319a1cf96558651d65eb05188c3e90372d37b0bac -->
<!-- inspected recycle_bin_full 20 dark 91801c5f5189b3b69393cccb903cc753db66267d88c2192892297d6de4bcbdb9 -->
<!-- inspected recycle_bin_full 24 light 52d0b15810d3db8c6268112f44cb734e3a7177cb340795c3dd091a9cdafc1ba0 -->
<!-- inspected recycle_bin_full 24 dark ad13e575058b752e6e090fc1a9fb30e4390b3863b12624a57c2b30bf864a4965 -->
<!-- inspected registry_editor 20 light a29a278c5b8b8eaa97403fb4aae77670845bf2aac31083c930c93fa3693ca773 -->
<!-- inspected registry_editor 20 dark 08b0192390b2d1609666469b362dd8c050c503b137ba6bd03066214514f4e9a3 -->
<!-- inspected registry_editor 24 light 425ceda94e001d9d96249fbc1c159532428fff2148e7795dd7b9a97be611495c -->
<!-- inspected registry_editor 24 dark e9962822189ffaa6f26896e08922675f75f730e5dc0f020740717209a2aa1b1e -->
<!-- inspected resource_monitor 20 light 922995aa0ffab653d9bb468a6ffa2ab1fe2feb12be0a5b73a0d51537e0f68b00 -->
<!-- inspected resource_monitor 20 dark c203838f327ec2bdfcdde53bfa12a195a258a208f7aa2018dff517fa4f384a45 -->
<!-- inspected resource_monitor 24 light b7075086cb067cc53505c24c45922a2afecfe1198d2d51467221bf494f9b2cac -->
<!-- inspected resource_monitor 24 dark 22bc1d1810e87d532b3276c861b657501709f414af315cec51e3213e841325d4 -->
<!-- inspected security 20 light 1a053839e1fa14081a3d87ecd28a5ba562e6fae4bf6f86151951e2a422a2f27c -->
<!-- inspected security 20 dark 2d8c9f5856f1b129d53c0c04d28f766f71707cb443d33f67d855cd7d3192dce7 -->
<!-- inspected security 24 light 87a740e8a086bda0bb126737ed2c1957dc2245414a5368b69b8d8024075b7d1e -->
<!-- inspected security 24 dark ab27e4ad08321bc4fd6ce284f5b7450df85fc8222ffe5b51c772ff3daa00c9ac -->
<!-- inspected services 20 light e7ab5895354dbd194d46d70152c748a8e2e27443d1bbcc24bdee6648f7fd0799 -->
<!-- inspected services 20 dark e57a4fd738dba45673afa828cdeb55f6ad7b84d7a8803a9306d72747fc66cde9 -->
<!-- inspected services 24 light d5b6bac2aeedbc3fc93adf17e7635c8210ba71b90d37fbd82e1ceef4f764d690 -->
<!-- inspected services 24 dark 6ae21128aa34010d1fc40ed3b2bcba5bae69f741ea4339ab810c066997461100 -->
<!-- inspected settings 20 light e6ed5447c518e7e6161d1b553892705560b17c386a2474356356b2f8cc64e830 -->
<!-- inspected settings 20 dark 5d507be3389556d3e4a31b1990cc946c85919bc2b555a70f942cb172d7385018 -->
<!-- inspected settings 24 light f6d30819ec62437ebd4f57cc1573451dd48f2b8ff199ec8be6e961ff1a5f3325 -->
<!-- inspected settings 24 dark 1b456ae67ba0b54c2e2acf5a0a2bc024fe688f6285ff1783bf4644d0bf0071fb -->
<!-- inspected settings_accessibility 20 light fe983ca11b4b3608ed05f2a973a43b99c0dceb6e9714a36a423823afd4a81f56 -->
<!-- inspected settings_accessibility 20 dark 1e5b4d6b0c22d152ef3423405da543cf01d062a66d5a5e09e0ed4827b534e653 -->
<!-- inspected settings_accessibility 24 light fbbd28ebc31cd7946b401e1ef4bec6a5fb1add1187ac61b5fb40e2918812c0f5 -->
<!-- inspected settings_accessibility 24 dark a60f2b13611a0f23b211998ff4c4f34fbe7d3c8ad9da27d722ead8c1aa337ec9 -->
<!-- inspected settings_accounts 20 light 9a699f467d903c62a4c22e2d58a75f4c0ebb159f89e32d1002aaf6385b82b75e -->
<!-- inspected settings_accounts 20 dark 7a289b4b4b4d072cd404fc1cc0b270451ac0a4687d55127097a619a25f5094f9 -->
<!-- inspected settings_accounts 24 light 678303774d4823212050160c3c4fbb4809270c24968c1b49df9b26fe64d14d8d -->
<!-- inspected settings_accounts 24 dark 8f3d3d33adcd3737178ec9bf4b82aeb8143f6a952087a6245ffb558e8acca790 -->
<!-- inspected settings_apps 20 light 248da20dddbde7cccd2a929a427918a78bb57e4fead361cc0493b9fc84d42a21 -->
<!-- inspected settings_apps 20 dark c54f4c5fe0eae1401c66bdeb9c5a8ed75a01bb3f28f2bc76c4efdd4b7bd47786 -->
<!-- inspected settings_apps 24 light 9f8991a492823712e662bdbd6af15c85374ab7986896658f929fad11d3fc5c96 -->
<!-- inspected settings_apps 24 dark dc4f164d90b2711f2bf713124819191121baf3764eb817d0dc670ed46949e5d6 -->
<!-- inspected settings_devices 20 light 7673f51b6a0ddafe78ee39fab5be3d6d9dbe98f0a2bb3f1a60ffb3789a7c1390 -->
<!-- inspected settings_devices 20 dark 4ca613127de80715101392ef0530edd23b1944d1a3d358e4170d2ee8cb00f5a1 -->
<!-- inspected settings_devices 24 light f226266fd0103ab4a7bd1757f8c1a89c189f022c514e50eb12d975a95739cbce -->
<!-- inspected settings_devices 24 dark 58d44569a708708b5cb81de58199bc034bc63ad7b4f1cd4f5c471be1994d6439 -->
<!-- inspected settings_gaming 20 light 87d93b969d8468d157ce47e1e31d8ab981a801e78650af5e5572cc82c2c5601c -->
<!-- inspected settings_gaming 20 dark 5cc4d32fb34a54011ced0f6e7da27b466c255da1ee4ecca38c6f2beb4c56ee08 -->
<!-- inspected settings_gaming 24 light 2dc46506e41d13d094fd06c965fff5500a58e1eb3784128ded9452fb2f9f3292 -->
<!-- inspected settings_gaming 24 dark cd536068862ee1b422a5d7d820afd60c23b27423fbf7da9e7718c2bac630d2d6 -->
<!-- inspected settings_network 20 light 7247bb9518640623d2d69791fc7b64a2f5d225d60d8acd91e95d22fb9b7e98a4 -->
<!-- inspected settings_network 20 dark ce7a6a73a5acb0b5cf10d72c5787ecaf6eaa27c976c90a517a7bd4afca940505 -->
<!-- inspected settings_network 24 light 9ea922c8496a07fbd4a94ba780d934d17ba80fa8202f5fb195d2a448a697f602 -->
<!-- inspected settings_network 24 dark ab77834147de0af40d2b4d6205692280ce340bd3180a83a25ffe16f6dd7a2b3d -->
<!-- inspected settings_personalization 20 light 406b6ecc001a7dad80e4e71c0a98b6864f50c42c853411f2319c751d0796efde -->
<!-- inspected settings_personalization 20 dark e933660c8bf47d372adf894b1b592cccf725708fc76f8626a7f479e9fae9592f -->
<!-- inspected settings_personalization 24 light be2a92549ca8715d778c37370fc0f9028c1e0ab7a06dd5d2ae0fa6790ffa5ae5 -->
<!-- inspected settings_personalization 24 dark dbd039fb72efadb2c99c3dea6655ae52da8040a13904cb162f2d5c91507752a8 -->
<!-- inspected settings_privacy_security 20 light f97ab91a93d73903b3a37ee5fd1cc930857483838123f30bf0a8b654327f51d3 -->
<!-- inspected settings_privacy_security 20 dark 7aa893aa71a9dc41e3c9ede84691e03b2b1757ba649ae2f9f8e5c4080fcc17c5 -->
<!-- inspected settings_privacy_security 24 light a5a5fb25ef1c41d3e7e043eeded7fcf8e50591c8bfa5ef98b781a23bedc4acb1 -->
<!-- inspected settings_privacy_security 24 dark 99fde5abd222a4d3aef6068b8dd9527dc6d65d3e40cbda5e1b9e39d8d828485b -->
<!-- inspected settings_system 20 light 7084b792fe1cdec77f18e2a5a6a3c4352848f2150a1a8ffb5e0744207f6d458b -->
<!-- inspected settings_system 20 dark 42dbbcd91f62c764188412432525c576f3ce2fb3575d750bbe14c76bfc95c439 -->
<!-- inspected settings_system 24 light c4b64e06a914bd492f0295a3b6d3b0396bddfacc243724139a8fff2333b5305c -->
<!-- inspected settings_system 24 dark a1f6fa101389735a154083b4f8896f644c087cb0db5135e5b0dcee93c8ac630c -->
<!-- inspected settings_time_language 20 light c25ad4400cb372656befcf4d86868037fed099f4236095527574c0cf0bb26d24 -->
<!-- inspected settings_time_language 20 dark 0c85d649ee95c51cb7d906bc8db2eb9ae735928e4e02441d6222c8bc22fe3595 -->
<!-- inspected settings_time_language 24 light 5de498b211076aa3065b029e110a4de7f430390e9ab5214883b37c77f1b9b0d2 -->
<!-- inspected settings_time_language 24 dark 160ac2ee7fb6a5bec4e61e4e2be35e64ae2d0f9280d7243b8a44a3a08769db35 -->
<!-- inspected settings_update 20 light 3f1ecfcff893cfc74b29140bb4ae086c65a9dfa47709a79f3e4f86917a62c91f -->
<!-- inspected settings_update 20 dark a343f1f408cc22890d3501963aefb0412d0992a64da468d8e5fdb32c0054ae19 -->
<!-- inspected settings_update 24 light 88da33218536d9c064b3e30a3b99bb69811def0990c4247e275f775050f9e18c -->
<!-- inspected settings_update 24 dark a823b886c6382aa25b89ebed0b2e13a4d3eb62d2f027436928596bf476f93414 -->
<!-- inspected snapshot_manager 20 light f44d37d055317f1aa9de8603c08e2d1e11f0dc6d2e473d9a3ba12979c629f4d7 -->
<!-- inspected snapshot_manager 20 dark dbf6ad0c782eb3fc7ec2de7150a6e45b62cb62d029f97ca3fced8c205efc03d2 -->
<!-- inspected snapshot_manager 24 light e923640def7a7dc6786f8dc75785374ab63edf0c1d4090555c54f0e44be4118f -->
<!-- inspected snapshot_manager 24 dark 42f472808eb33fcba2a2e94e098fc7d2bdd0b96e67af2cd98a914f465bfc50de -->
<!-- inspected start 20 light 3017339cd958771f90ae22979440ad2b937e1086cd4b3cfdcfc6a158c73f23db -->
<!-- inspected start 20 dark a572df669a008622c67ba71e75e9edcebde92a0dd0bc8e3d8e6738ead95f509d -->
<!-- inspected start 24 light 0cd496ed3ca5b777dd16a1d901557a2b84ffe21322a209e3e348978aef2e3075 -->
<!-- inspected start 24 dark 82f3f967994d1c7d330b902cc5346e61d289fb5f2b76a4f79426941def754560 -->
<!-- inspected store 20 light 2dc194d8da12b3f856e4c987503bae2af34d08977664b94b10e54b14493e6d1d -->
<!-- inspected store 20 dark 01ff8a7a90291861714c10411f84d3ffdb9f4d4436620a1c2e4160b8c1916d5d -->
<!-- inspected store 24 light 13eebb7b995a9ca0ea611756813cdcd639b95d60c67aed90948c10a168cffa43 -->
<!-- inspected store 24 dark 0cbd17c7f30480b684fc6a3246479c7b2d835cfd0fc449c91b0805c9952ecdaf -->
<!-- inspected system_information 20 light d818d49b0856d019dd6fc7be2df87f71163b0a95e6f1c49476bf2a49f9e2456c -->
<!-- inspected system_information 20 dark ae448f3aedf2e61723adda8e5a972041411a0f7ad193b3f01b9e157c2b3f1643 -->
<!-- inspected system_information 24 light 5511c693d61f26fc9a11739893c8c8bd21cd4801d1426d51e8f41bf8add7c849 -->
<!-- inspected system_information 24 dark 5e306f7ee4be56a499683a1ff2ae0a1b2543d5390a183542f67a60bf8b4b96cd -->
<!-- inspected task_manager 20 light e91b7e53e919606cedfda1d457b79dc1d775afd25da8194551d5dc087ec5a1e1 -->
<!-- inspected task_manager 20 dark 3ad691d89b9eda29166ba028fe39c24abdc1428889764b190b7c04b718eb12cd -->
<!-- inspected task_manager 24 light a48a5db9b09b8c757807d9a93539b1dc30bee05afcd6e3d133339604cc01faec -->
<!-- inspected task_manager 24 dark 2797ee594d4faa1902be09d0050335af5639d12603a61facb343cd0a7925f345 -->
<!-- inspected task_scheduler 20 light e1df5515aca839adfed42a69b9c24e27fa5d85bc2eaf81ef17ae99a05108663b -->
<!-- inspected task_scheduler 20 dark 70ec52ca40c16ada682d107862c45839591b4d9555bffa2da4266901fb7705a0 -->
<!-- inspected task_scheduler 24 light 27f8a6d39d46ea0d329eb8d75a52b882133d6735efeb1baaf982bf5a6b0e72fd -->
<!-- inspected task_scheduler 24 dark 5e7ae91c30fff3909cf639ea87c1cd1c15614698ea06eafc2990da96f780b1ca -->
<!-- inspected terminal 20 light 1ee8b0f408b3ff7482b43c0f1a3e0f5c20b8b2b5b6bcc7c01861ba80ffabb23d -->
<!-- inspected terminal 20 dark 12a152f147055bfbc04d9cc0c49704b54fb0c548b2a53159700ae929a143465a -->
<!-- inspected terminal 24 light 2e61b3d7ecdef5661d8e54016a428323f60be159f1dcf6f5b0924a0701863332 -->
<!-- inspected terminal 24 dark abddd8c43e92f2d2619f52883f9a6dcc85b1db1e0d7214940234fd3c176c4b46 -->
<!-- inspected text_file 20 light 6ea81db714ba656c2554d09d42a2f815d2ea049f554375c800b2c438310596df -->
<!-- inspected text_file 20 dark bc1044611a0c26be1cb7d665fb2b3ae15c71eda819ccd72cb5d714971f3db004 -->
<!-- inspected text_file 24 light 53c9e613ddadc5a4518c8d72a7d6552f290a8b41a9ed924c42412864fd05f89c -->
<!-- inspected text_file 24 dark 331f01cb18928321310e8c8bd1d570b940e5a4beb98bed44b153ba1e5b575d0d -->
<!-- inspected user_avatar_default 20 light 26da9892bf6661876ae60f51da153d0b0af82a9c257fdcddef75c6357d0dd261 -->
<!-- inspected user_avatar_default 20 dark fd72b853f891d2453cab58b8741c7a177f11f3a6a08db9e32b26a95a15229d8b -->
<!-- inspected user_avatar_default 24 light 73f51dd5fd18e5264001f46d5a4addd01c924e952a2b592cbe2594a1041c9192 -->
<!-- inspected user_avatar_default 24 dark 8e3247d881e50b174d78932473f25c9ce4aade878ca146c6e83302171d056deb -->
<!-- inspected user_folder 20 light d985c99dd556c68cbc895b2c1e2fb1ff2bb57e70dde98f4570fc30a2c9d52db1 -->
<!-- inspected user_folder 20 dark 6f9b7eb2c6065f24955d1bfffc0a406da0080c6e02505afb0a46ceff597e6ade -->
<!-- inspected user_folder 24 light ac96925fc87b6ac388fdeebcf8ee571c95dbdf6e2adb63cb134bcbc0a5f12d73 -->
<!-- inspected user_folder 24 dark 450fa70bd4720d03a396cd7187f81deb0a53a010c6d39898f9d6df55b45fea90 -->
<!-- inspected voice_access 20 light 920cedb1989830882f8276ec342e0824b729b249b42bd30d40a9562d16c5dde1 -->
<!-- inspected voice_access 20 dark c89de629db4208ef86c5cb70d389c645c49304c1bcc70ecb7e37293e95f82867 -->
<!-- inspected voice_access 24 light f953abdb9fc72313ecbb28d8d4373b3367cf31e23717f0b72a4fab3c1b3367cc -->
<!-- inspected voice_access 24 dark 28252930c738e4f8cc637caed7d6d142ae2753443224a910232a9682ad650ffb -->
<!-- inspected widgets 20 light 886ee0f11dc70bd321267877249cdb4f3fa611a40d0c09af4ada7e8673f36db6 -->
<!-- inspected widgets 20 dark c8ffd351be93268ce076e35871058968be85441b7f28584d4df76e36241d2d9a -->
<!-- inspected widgets 24 light 64ed6860cfb61b6789b8f8cfb4e40cb4a9b8a1d0e1b3231ee4e5bdff2ddca68f -->
<!-- inspected widgets 24 dark f1a37a1b644b1cc33030d4460c616171d3b81c8f2fc9be39f2dbccf331de0d80 -->
<!-- inspected windows_tools 20 light ddf8fca00f1415498d911626fddee59f68c5b45e681c2fccd42498ef2a1deb30 -->
<!-- inspected windows_tools 20 dark b3648361e5ad397927d947861cd58c239a2499c15f012e59431ce62dccd21f17 -->
<!-- inspected windows_tools 24 light e16749e285482bcda76478074a88196463e4ccb9e9a1047c9b49318813482a10 -->
<!-- inspected windows_tools 24 dark 230a8542ca086f0f08931476c4bff7dcab2ac65d5c7a236622d57a929885c5f0 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
