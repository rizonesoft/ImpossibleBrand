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

Measurement SHA-256 `3c471b21e50924639128d27de1c9cfc5c2c68b786687f7b84a6f92b19066d730`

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
- file_recovery | 20 px | light pass | Green badge with white arrow overlaps bin foot | dark pass | Pale mouth clear | light soft-readable separate subtle-visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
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

<!-- inspected camera 20 light ecc6d1f4a578c576ff28d145e67093335ddbef7fd9ffe540e346df508e4a57de -->
<!-- inspected camera 20 dark 197bbda4f5042948a6988581809934a6950688ac33627325a3fd691c48b61d71 -->
<!-- inspected camera 24 light 81ac6cb7c98eed06f5d961a604e605a83f54806c9d2ec55b3ff2531fcb78938b -->
<!-- inspected camera 24 dark ebea627da80ac1dfa848367d6c61a1b76a010cc9547e1b9add3101c6bbe14ea1 -->
<!-- inspected cloud_files 20 light fab056e2822f501005425be26e716f82536434a65e3aee05e1c46ffbd2cc4ab1 -->
<!-- inspected cloud_files 20 dark ce59bae43959612daeb574c99c583a8bc9ca29f45edd4f1dab6d0d119f5abc2e -->
<!-- inspected cloud_files 24 light 640e641063ecd40ccaadce26cf2faaeb7f6c422d92086da8989669498cd57f25 -->
<!-- inspected cloud_files 24 dark ec5eb9fbb6e90c7ac8b55157e0f227db4a519f3eb1264a9a08852cf768a7e4a9 -->
<!-- inspected computer 20 light cbdb589b33a3a20f6445165c723408e0d8e7e0413905df914f9c24af8d50d85f -->
<!-- inspected computer 20 dark 1a8a6ad6faaa2e8373152c676e7984954efbcd6ef7265055d9022cf73caa0252 -->
<!-- inspected computer 24 light 7e0df96c9cc4b75eea6b9f4c58e26406a7a6f8dbfee21eee351ae8ff03f8fa79 -->
<!-- inspected computer 24 dark 60f2133e59afd1561da6f7ae19049e18b7d92e192c5ad047b0647f40430d93ff -->
<!-- inspected computer_management 20 light e13973525b91b12ddbe647bbff67642122cb625f50ff37438ac8383d135e06de -->
<!-- inspected computer_management 20 dark b117a2a722b6cde99b5a38b97dd7dcf5e667d82dca8989cddf8d6d2af5d5da69 -->
<!-- inspected computer_management 24 light ec44d6a84bf8fec5c23f1558dfc3e6b8b025410d3c69ab55e2c7961036ff71e3 -->
<!-- inspected computer_management 24 dark 642b570161e60a8089e89d1bb6dda0788c3c18e7e64b1488fad431e0436815fe -->
<!-- inspected control_panel 20 light a2b72e81f97a31e1ffb3436df013071d7353c0aa7fb03dc71dcbaaba216f4746 -->
<!-- inspected control_panel 20 dark 2901b340cc7d5af3b2ccef053805bc2749455812532718bba59016ea39804866 -->
<!-- inspected control_panel 24 light eb246966d9582173d75ea088e0c7e445d1302aa193dd9b984690a68c21955ad7 -->
<!-- inspected control_panel 24 dark e7c0f5a7831277257830b712a63fe9f17bc5d2bab4c8f1bbf59f2dd0fe2e229e -->
<!-- inspected device_camera 20 light ba01634e326ea7902348b33922a4237b859df8cef61128672ef2e5818fd353e8 -->
<!-- inspected device_camera 20 dark 5aed785858c2e0a0b6eb19f1dcf37eaca25552bd07feb03c07d60c1503f86aac -->
<!-- inspected device_camera 24 light 3a4fb17d1ce94ad2f5efb75fa0f9b4f72aa0332b00456655fba7281748e47553 -->
<!-- inspected device_camera 24 dark 705b65bc579509b74a6cc901b6e0c29ff3e5892f8e292068a927d52a5ce0dc5f -->
<!-- inspected device_generic 20 light ef6453e17c3e50ab8e64b5c59fd0fc2cc9fe31b1f2835b2e1aa287499df2c647 -->
<!-- inspected device_generic 20 dark f8d0db1e557be58f60c0bda4c2372c26aa687e293131cbe1d5c17c2561998088 -->
<!-- inspected device_generic 24 light e42e8860debaba593039ce582c00d94a6a1772c32392fe594f24e1708edb03cd -->
<!-- inspected device_generic 24 dark 7fb7178824062203d03f2e6eb8fed34f59169ab36d1bda690bdbc2984d44973f -->
<!-- inspected device_keyboard 20 light cda6df34fc256e0e1bed5658d9bafe6f3171a7a042f411df3871341741cc9004 -->
<!-- inspected device_keyboard 20 dark 535a505863cf651c3112f5ac1f1e3ac7598a863b1dd79e7c4044195da5bf1cfb -->
<!-- inspected device_keyboard 24 light a725a1a7cf289de87fa35420cb9397d298eb01c73a0b45e95dc85300c3593942 -->
<!-- inspected device_keyboard 24 dark e10e0cb8d9fb1f73a628bcdaff89907196acb88e6a276e67c4a9c7c01c493999 -->
<!-- inspected device_manager 20 light a0f4a7df94151bf3d9aff372aa78be54ef1cf35c3659ec355579696594966fbb -->
<!-- inspected device_manager 20 dark 807923ce3a190405c38b96de35dc438192741a14e2bf5c368abb243cd594f667 -->
<!-- inspected device_manager 24 light cab0c1044086e8ebdb66344f4cd28226f0e81f64ffcdc8dae1689bbb466f0aa3 -->
<!-- inspected device_manager 24 dark ce4636970fa22e6ebdcb659a4dfb6933abfa08417580c62416aaf02aa853f282 -->
<!-- inspected device_mouse 20 light c8b7630f96485a5fb6c8bde5a9f8cda2f3a731904bd358aaea9186a23ee53a96 -->
<!-- inspected device_mouse 20 dark e41af7e8f6d5de81181f743f2d0821c75a591aa8fe2fe6f6c2d7e386801a033e -->
<!-- inspected device_mouse 24 light b9ac41ddfa76b849415f7475abcbd5dfae760bbc344a325ce9ac02f5f3c8ad89 -->
<!-- inspected device_mouse 24 dark d643200b01537b15da78c8ae6e2e51bfb69248e97d95eda290ffc76bb460cd11 -->
<!-- inspected device_printer 20 light de9f488d4f45907b0d0b609a140df4403fb0008695143af1453aeb8ad51baf23 -->
<!-- inspected device_printer 20 dark 59e67edb9ef08af82d960d97ba916989db5aef88e2807e0552afe101136a8018 -->
<!-- inspected device_printer 24 light 66650fbd3afb5b11150886ec31a206c0143783fca13c45f3606b98cecb4e546d -->
<!-- inspected device_printer 24 dark 4a74194e0b8e629ca06a304101827df2415fc48cc64a722ce881f333b4c9714d -->
<!-- inspected device_scanner 20 light 2c20c7931b9d2968a0bb482630b9f0017ac87a00f906c9235ea7a200240a1aff -->
<!-- inspected device_scanner 20 dark 76bb59883d646c035498d367deac9e2cbcc0a442575e5169b340d93b3c1d9978 -->
<!-- inspected device_scanner 24 light 664cb4c7550c8d989fdbe5b93e6ea0c518078e9205486ecc08b45a5a7d483ae6 -->
<!-- inspected device_scanner 24 dark 51d7ed69e5f178d389a0ec3045586a97f204728ea778774c3413f46727b1f272 -->
<!-- inspected device_speakers 20 light 7677ee77d0178afe9fc1a3106f4670447648c1e7fa1db5e4e6687c49066793b5 -->
<!-- inspected device_speakers 20 dark 35b50e56d3346deddc664604edd55b1ee5eeee69ada1eb0028b4c93f8bded6ea -->
<!-- inspected device_speakers 24 light 0da14d7ed832b177bad637356d429c550b03e420f7f5bcc81a90bf7c8b5450db -->
<!-- inspected device_speakers 24 dark c00e269afc4f05c7fa60accbf668d1b69534e22a9e8ee6d82391d81097f8deb5 -->
<!-- inspected disk_management 20 light 9682a9159e3a440b5d383b7fde010c41170771f534628d3121932fa0a9640058 -->
<!-- inspected disk_management 20 dark 1e14729dcc612c4e6568cd4cb7c22298549410c1bde5bdda46fc36476e485c71 -->
<!-- inspected disk_management 24 light 4488fb05910ee1d1d6f65a9f77858daf30ea586ed5ae1edbb47bdbc547a1f21f -->
<!-- inspected disk_management 24 dark e14af01f3c4f5c3fb6ae8dd8ea631b1efa36309db845fb9964fb70d5d5fc33fc -->
<!-- inspected dll_default 20 light 9d800ac9966c385147b1064dbab720a873023dd7b85edc30d0bf42132fec5deb -->
<!-- inspected dll_default 20 dark 982aa2b9016d3cbaf03a095b3c22a8e7ce9f64d05aa48be02ad441156095d5a7 -->
<!-- inspected dll_default 24 light 02a424da3b541048614fdf42ff4a12411f2a9dd2cab7e104fb01d74fdc61ee8c -->
<!-- inspected dll_default 24 dark b538b36ab5ebfd1d17392ea0bda68771d290707aa5498c4dd5877a3b09385237 -->
<!-- inspected drive_fixed 20 light 2b52629a4951a66309b9e536cf2881f12ef07719161759950c1e5c36a3405f52 -->
<!-- inspected drive_fixed 20 dark 64594ca5c519616d6c940ee9119f01823360b39c45c3084c259f2010fbc6b939 -->
<!-- inspected drive_fixed 24 light 3265d1037d97b4bfb952ee22029ce41438b95b5807bb8565b45dcc2a431cca66 -->
<!-- inspected drive_fixed 24 dark ac8d502d684bd2a47cdd4b5da5b9029ee7a65feebf36a5fbd615f88bfdb03571 -->
<!-- inspected drive_network 20 light fc29096168ec6ef9dddd42b6808cbba8c043213571b0c6bebb4d63199e5f59fc -->
<!-- inspected drive_network 20 dark ae4dc5f23652c680af1d50df0d53b4d9106270e941b5fbe50a2c809630801624 -->
<!-- inspected drive_network 24 light 0ae42fa28ada8c3d7b1d840e0ff8745ff3ab9ab6da78badac25438a7cc2c4fb3 -->
<!-- inspected drive_network 24 dark f567fdba39f0115c919160fe85e58a616b3dbe2f6a5fd2a005015ee06d80e1e4 -->
<!-- inspected drive_optical 20 light 6206b4eeca0f32b6229aa312e3481b716e49c97e96142127c756ae6ae8981cf7 -->
<!-- inspected drive_optical 20 dark 5d054f6dc3e223703c560f98c61c13904d2ca063f542e93f913cca2bea263126 -->
<!-- inspected drive_optical 24 light cbe9dc8a4a47b12d26436bc596622853b0304e159a63080177de93a31c779f0f -->
<!-- inspected drive_optical 24 dark 25d73c642646b1272346e19941abe50554ceada691560a070ac4623997b525e1 -->
<!-- inspected drive_removable 20 light 6aed13f617c5cf7b02287abf531707675ddf12135c263536e487a69573508ddd -->
<!-- inspected drive_removable 20 dark 4d5a485bf3a3b0257e36b9f83906e1bc94850550ffbd22733fe92fb4fe7e072f -->
<!-- inspected drive_removable 24 light 1b3c892ac2c5f610fb927eafe2b7cedcb62a3ddd87cebd489358aa0001f048e3 -->
<!-- inspected drive_removable 24 dark f7ddac7b8c80476a25265f03e2280a373bdb70be306a96587a840c5060fbd00a -->
<!-- inspected drive_system 20 light a9a9132e1b4e64bf7e7f40ebcecda6866b2b1bf8e1aa97cbced8474bcaf34a45 -->
<!-- inspected drive_system 20 dark c8041806f069f99a4a9e321d28e0e22bea9afcb9535227fbc3af79b667300af3 -->
<!-- inspected drive_system 24 light 502fff492ddad6c94f8887c8f80d7ec41c60190fded5c757186944cb7eefb9b5 -->
<!-- inspected drive_system 24 dark dc85062b5123e333ddd521e12c0ceaeeb11c330f257a152034ef488a238a11ef -->
<!-- inspected event_viewer 20 light e584c717621c6333775879af35bb6f3e29352f9662d9dad1c11e99d933c8e535 -->
<!-- inspected event_viewer 20 dark b39fb966a98e31a6ea2ea7164ffe71e378b4f3290bb025573ae87ae2d8d11dea -->
<!-- inspected event_viewer 24 light 3665fff840bdebbf49a917319a551a311b5d34e503ef58adb165c7eab9a3a99f -->
<!-- inspected event_viewer 24 dark b0e83b1bec19ead407c2c27ee016e72aded173d71b5a96e2912cf283954c8a62 -->
<!-- inspected exe_default 20 light deb4140a0ab99831b3f85c33bacab8399765ac090c09ad5d45419d7f60411347 -->
<!-- inspected exe_default 20 dark 98e2d806a23576aa2f401c49525b353332b6371e21e50100d6ede33561ead052 -->
<!-- inspected exe_default 24 light 1b68eecdc468f657779f03587ab785aca799f87132d220b8f02448ba0f1ae6a6 -->
<!-- inspected exe_default 24 dark 606d73d0c09ebcd829c10bcf662af5740ab6479c05d3ba4a141e11c4297afb1d -->
<!-- inspected file_archive 20 light 39fb4a62e4d41eab69959a3e4ac30b6b2a309045e9e3c1240b938140ad47fd48 -->
<!-- inspected file_archive 20 dark a47fd8b44f0be7d6d0b6c70bc3d7dcdb14f3f6368d67dc89012725a218c6ec2f -->
<!-- inspected file_archive 24 light 4b311b62f65a357bc6fd277f4082cbf5c15332f751460c5c0496ca319d837828 -->
<!-- inspected file_archive 24 dark 63cc3a46de5fb7b4d327dc292d5cd72a4a302486f4a26c6c48a8f36bbb69b839 -->
<!-- inspected file_audio 20 light 85cf8c7feb1d8077298e8543f15135f04857770098badf701e53c1f87fbd6fe6 -->
<!-- inspected file_audio 20 dark 17f51dff067e015a66cf437a72c2f00092223ee3eb4a946f1d2c1c25442c8aaf -->
<!-- inspected file_audio 24 light 94ac877fb0da5bc13f32934b6d357a89d047e7cac66e2c3ef57d0fc6178bd487 -->
<!-- inspected file_audio 24 dark 856b33888d34c658d750fea3f4020eb0454c3f43ba5e975585415444006273d1 -->
<!-- inspected file_calendar 20 light 906ff419b7dde29151d02d827178e7110daa5bdf21bca82ff197a6dbbfc6afad -->
<!-- inspected file_calendar 20 dark 9f27862c56d4c21af02173d67ad49706857c2c3b01a25e2a96f015f8e2d7b9db -->
<!-- inspected file_calendar 24 light 3839989b35c0792d294c61fe038e4aa5d99bd3dde1e350c1dc37dde3421edc27 -->
<!-- inspected file_calendar 24 dark 2a4f4c43c592e1aa592db80a6df88abb0442090a819039caabe03d150f64b68b -->
<!-- inspected file_code 20 light 7de74dd21eb1862d84bc0e40471c41797305924eeb7e3e57bd69c00de79c0013 -->
<!-- inspected file_code 20 dark 368aeb51dea36a6b9f6ba4e5653d578c6417557b1c21e16ae7474e70482eda3e -->
<!-- inspected file_code 24 light 2baf54e382be97b2a5c4b398438bc5e87c19a42425c1b79c73835cbc0f5eadcc -->
<!-- inspected file_code 24 dark 084a29d1105e9c3af55991d7554a62c6caf048f6d7f0f0897977b3b22f80723a -->
<!-- inspected file_default 20 light c7c64a3ff6cd1ec761ff1425af0a74b9851768e96cc57b97293b368a5ad3b571 -->
<!-- inspected file_default 20 dark 74b91ee2259762ea0defab75885c448a69bfb2781901a665d5d2b7efb32aac22 -->
<!-- inspected file_default 24 light 516699aa996890e509e4ab37ffc41113a368811329197c500e9dbf3ed050133a -->
<!-- inspected file_default 24 dark b66c1bff78332f2aed4f8bb4ede038500ffe74872748107eb43a73f1f59321de -->
<!-- inspected file_disk_image 20 light f475e2bbbb35cd0136862cdca25d8c1ce6c77bfcad7d8e417166ebc14aabc3aa -->
<!-- inspected file_disk_image 20 dark 814a4e4cb48d49de702972bb9ff00989fc9c298a0e54b826b99524d4cf3410fb -->
<!-- inspected file_disk_image 24 light 3c0b90877f927352610635e5541ff194cbc49fec09de44d48954e090964a7547 -->
<!-- inspected file_disk_image 24 dark 3f2464f862fe4ae6ce34d180ca77f4e5c3fe6a6f7ce20fd056b5e7d55aa110b6 -->
<!-- inspected file_document 20 light d763440afa92b6a48c95899b045e34cc99a3e8fa4d584f66b44c24b8cd4cc781 -->
<!-- inspected file_document 20 dark e891cbb073894c01b49a807e629876b6b416259e9c4f5ad15a09adb32f76436c -->
<!-- inspected file_document 24 light d433fc078b6a88c25a929b8590fbd062aa3c98b4f2176bb69a02e4777e41659c -->
<!-- inspected file_document 24 dark cf87ab347558f3079278d1ec2752d01c42a4b04bebcbd6e5c795b6481a1d4332 -->
<!-- inspected file_email 20 light 561e414c69e86dd2b694378db57cbbb81abd106fa02c45ccecfced38df79b0ea -->
<!-- inspected file_email 20 dark 5c25872164fe518390abf7d96f63e7962ddd95a68e3b5314fef68d40f30ad295 -->
<!-- inspected file_email 24 light 1d9d37c6c6102a2373f113d3c3caad8e6bad728249653c6d48f521611698a7b4 -->
<!-- inspected file_email 24 dark d71a938e7a64048ef633e4a2d0ea86fd04b5dbb12ae6faf760689914ab2b24c1 -->
<!-- inspected file_explorer 20 light f5dd7ced118bd22bceb28316866e3a5e5a30697d4ebe2a40af8fdb061fa689cc -->
<!-- inspected file_explorer 20 dark c29904cb6c080cfa2111c466c7a970959622e0bded56368bf243c53236f2f907 -->
<!-- inspected file_explorer 24 light 524de6a6f307cb6441d4787219c527466d6d3d329bc3add9e3e8886ee2280ed6 -->
<!-- inspected file_explorer 24 dark 5f34d6596351ed96354c7b5ee375af9eda03aa442927e649f4a31a3afbb0dfc8 -->
<!-- inspected file_font 20 light 3abd210a859a61c4328043b779d2bcf5faadace34beb48ac88464730f59b6e27 -->
<!-- inspected file_font 20 dark 60cfc14f4657e116774a3bf297eb53fabd4211d8bc93fe4c01330e11f145bc1b -->
<!-- inspected file_font 24 light 9c07e3e1498b57fb78fb35c09828731cbf0cf2e5f264d41d432de45a69a1c9fd -->
<!-- inspected file_font 24 dark 03df976f8f6ebf4a4298a36e3ff1db333dac34347eb675007dfcc396d6435470 -->
<!-- inspected file_image 20 light 5378bb66c76e47fde9ce202f364fe72cc8c8780eca61e1ba3ccdef6b994a6df6 -->
<!-- inspected file_image 20 dark 2efbf5199a2819362b5578d3ec41fb58de1967512efc7c9ec768f809f0845146 -->
<!-- inspected file_image 24 light 79b98738eaa7105d0b469eb412dc22ea7cfe977e35983a7440036896d1a9374e -->
<!-- inspected file_image 24 dark 2c5aee748d479ca42b07e4817bc70b8461b926c7fe23dc28e006b51080dcaa50 -->
<!-- inspected file_package 20 light 0a580447fedc15a5fbdb96bd261792dffea81e42aac0b16d3d017679820fcfc2 -->
<!-- inspected file_package 20 dark a9e6edbd1e2d2e8686e0fd4deca0d23f12ee4e6a8472aa8c996fd4330872855f -->
<!-- inspected file_package 24 light a30885e7879878d84f68ce9a563becfb04c87a851550d1b7b2bd1f51519f68d0 -->
<!-- inspected file_package 24 dark 8cdda13d7070fcb82b36791cb7cd9fe82a3e3aa1eb2725caee56bac890971fa1 -->
<!-- inspected file_pdf 20 light fcad5ca6ec98f34cd8ed1bdf98479f982b4cb1f4b4ef9e72ae9f7bdf13db14bf -->
<!-- inspected file_pdf 20 dark f011c4527569027baa308cdd7485e48a9c5d0c79d9ad5f65c43e52e71833592c -->
<!-- inspected file_pdf 24 light afddbee7e63bac8046f10751ec2af3f2b452242fbfd1de4ddd81ecf0eb921c95 -->
<!-- inspected file_pdf 24 dark 5e0afa17ee6fada98d887c662228d7726cb1a1e09a2f98b21da0d206b4067480 -->
<!-- inspected file_recovery 20 light 1d9cb539c1f991f7d96f12d5ffc86bf898b57cd3f85c1b792919d522359868e5 -->
<!-- inspected file_recovery 20 dark 0f8f1e2c638b38a712f81c5a7906d89db75c42f7ccc906e5950e67575a73ed44 -->
<!-- inspected file_recovery 24 light 4ddd248299075826d054d0018ff5da19f51a15ed39007df07eba3ace58b4a672 -->
<!-- inspected file_recovery 24 dark 6bc88c8aa547c6ddc7df74b2556b67c5a5a6d9832bcfb0aa89e61abb23cb08c9 -->
<!-- inspected file_video 20 light 272dc376e272a50eb1e396fc79c9e1861c62a1799c906c6eaca43a55362eead5 -->
<!-- inspected file_video 20 dark 53c04da3abcc0cf061098d9e5c261de6339b5b72adecf5409f5b9f0ecc290fb4 -->
<!-- inspected file_video 24 light a3867729c3832cc77141dd15149591197201375f49e24bf5cf831222597ad0f6 -->
<!-- inspected file_video 24 dark 062517e25dd7985cd8105cf8f5a31b9e67c86615b582440353424e094c0783a6 -->
<!-- inspected folder_closed 20 light 6c856525ff87225a18b24dafc44afd0c660ee02eb7243e9c7757d21494d1be0d -->
<!-- inspected folder_closed 20 dark 6a51a3c16c2fd0de2bf1f272f268945eb9aeb8a9fc5f20330907c999ef0e8d35 -->
<!-- inspected folder_closed 24 light 0cb746c6db3472c0abecf1787f789572e2645bcea3c8647fdd3c198cdb754ef3 -->
<!-- inspected folder_closed 24 dark 2a2b9d9687e0a9ddb03a265712ab827705b44706705f1ef8ef193b62ab1914b7 -->
<!-- inspected folder_desktop 20 light 14216c30b924e1bc3c1bd1a374a9887e02ac8233fbd78d1787b0b16b47ca0a2d -->
<!-- inspected folder_desktop 20 dark 1fe439257a772368c3c302c2872e8e81692432282b70512ff38dae5e9b308220 -->
<!-- inspected folder_desktop 24 light 853653762e48ae6dfcb5d445cb03de86aa9fd586f2882b1d3a122719bee0d554 -->
<!-- inspected folder_desktop 24 dark a327ee49b69541996fa4c1bc84eebbd9ae4f0fb69decf00300b54d3b6fe8f9bd -->
<!-- inspected folder_documents 20 light 9bc2a35f6e356ed910da0eb8071a8ab90e64c91b0e09a472ce23f6a83c558d0b -->
<!-- inspected folder_documents 20 dark 3f0708eefa1341e2254b2630200a9110d41b51e30313afe42b83f9a2ff2b9143 -->
<!-- inspected folder_documents 24 light 7a97f934fcc51a8abc6992fd2dd938d301a5b33a9cbdfc3e616c830b2dc93de1 -->
<!-- inspected folder_documents 24 dark c558544cdbfa560c065a2908c76329971432bbc03b374e8a7ca1b7f6f1710915 -->
<!-- inspected folder_downloads 20 light e203b53e6e6221cab005ac63dee287613e6a14e1c960a5fb449de901e18e010f -->
<!-- inspected folder_downloads 20 dark f7a7e0351995630a6ff7eca25cf71ab9ffdc19b0584141e6444a057edf8800b8 -->
<!-- inspected folder_downloads 24 light 84046aeb486f9b04b0d1c844178b8c9af608bc5b63d47e2a24af73f9d7bc7d60 -->
<!-- inspected folder_downloads 24 dark e8c365d49f6867132ab2d2c0daae014882a1f7e02db28dfc893b4aa3c12e9bde -->
<!-- inspected folder_libraries 20 light 4d93c5217209e5d1db482c53765bf913959a67b15b5a6be56e61fce1603ed00a -->
<!-- inspected folder_libraries 20 dark db9eb5cbd5eeb5845498314dfa2e977420f8cbaf779e3b70c3d217256a35f5cb -->
<!-- inspected folder_libraries 24 light 3ff14deb88b2dea1ddfe491f079424c27c25dbe8e5629fe54e4421013b48d9d0 -->
<!-- inspected folder_libraries 24 dark 3744811a44ac46942814da689c09079628b77e678fa55417fcb1d8988b3d6097 -->
<!-- inspected folder_music 20 light 8b1d3abf917d68ce37bfbb0088721c67f2852bce5bf74de4a7e78669a3ec1f40 -->
<!-- inspected folder_music 20 dark c1e2bf557a2c8acb056be16a986f382db9e6e9636c5673ce66aef1a8ab9d5819 -->
<!-- inspected folder_music 24 light f97b9587c2b0bc5fca9a1fcaa61407744687a5b65f591963bde77b2a48e93ff5 -->
<!-- inspected folder_music 24 dark c5fd048bfca098baf5d8b9d180012c6a8e19f95572c2cd8d2126868621737769 -->
<!-- inspected folder_open 20 light 5c33cb7683b667829d03ca3eb5190f4ec7b7cde215f9f524493872052985295a -->
<!-- inspected folder_open 20 dark f6262354c08484ec5f7afa462f70725aa79a0d2edca987fedd6d416dced6c422 -->
<!-- inspected folder_open 24 light cdd48960c669d204da83837fd9ff8099a98b172c8cb63c63736215aedce68d28 -->
<!-- inspected folder_open 24 dark 38cfdb0d52ce227a9c7282608258f27a9860a9625bd4c5a3d238653ca9a75b4d -->
<!-- inspected folder_pictures 20 light 08d66e3a9574ba40771c5a4f8651ae8467ae9fd10db7e3196a97815b04400d12 -->
<!-- inspected folder_pictures 20 dark af875aed5550ab273f0d0be0f2b9cc85d6500e8df209413e1147eedcd324fcfa -->
<!-- inspected folder_pictures 24 light 5e23ecd38b1c87ba750de70af831c151ce58499da70c194ede3d61170dfd73ed -->
<!-- inspected folder_pictures 24 dark 133070644cd3ed53263185f567dd7f19b21284e435c899200dbca063d170ca86 -->
<!-- inspected folder_screenshots 20 light 92b4e008e65bafa47bcb48e2e6fe2f139bf1d258e14d79ba2385e7949e302b0b -->
<!-- inspected folder_screenshots 20 dark 13548ea792b4b2ef5a9dfd9aac8d6a7a98a1ec20896470ddb6bc575b24141de8 -->
<!-- inspected folder_screenshots 24 light 226f1bea7a36b4f95ed261951a3ce40c7a0a60eaa05c45164f1f3faad3d672e1 -->
<!-- inspected folder_screenshots 24 dark d3e536c51ac178059ea537091ba4f46f0c731b51f4023f62bf9f993fcb6d96d8 -->
<!-- inspected folder_videos 20 light 3847deeb757a5bd8d539717432d406084be6eef8b35eead8beff0a39244538f4 -->
<!-- inspected folder_videos 20 dark b0ad05524b35287a8fe6dc99e5f38bb6abe9c1c2f3f747a8fcc55541e4a798e9 -->
<!-- inspected folder_videos 24 light aa56dce744c46d8314d64f2252881e9be6caf69020abfee5ccacb3c8ead0141b -->
<!-- inspected folder_videos 24 dark e2f92f66f083a5f3b9fab8e2a6c3b11e3666e002a15bc9664f2edb3f303107ea -->
<!-- inspected gallery 20 light 4671f8cc93611400d33101927fa6d22feeaba721f5b2b10ceb1ebe8b3ebb05fb -->
<!-- inspected gallery 20 dark fafe3a95ff223c4139cb7374a3cf68376bc278d90ada2f0eefafc262bf1d4f05 -->
<!-- inspected gallery 24 light 078e04b451e0401542424a6ff816664e3b78c302e9f2ea7986988b08ed2e12eb -->
<!-- inspected gallery 24 dark 3d6e37107a534088eb33f5b021975146ae36246080df07d62fed48412348ad18 -->
<!-- inspected home 20 light c57b1c9a32908002f50fa22b82724cbbc104c49970d232895072b72b6f8eb70c -->
<!-- inspected home 20 dark 11d7b0cbfc0e5b211fa437de5974edea221b7c28cfe6bf2ea469769dd78b5fa1 -->
<!-- inspected home 24 light d62c6ae1c1eb6049814165041a2277ce807226581057e778e2f1f6dae708edad -->
<!-- inspected home 24 dark 547e2fbfcff4f2fb1d6c6143a2bdbbcf29359017d4169d6464f4c7dc0d20b54a -->
<!-- inspected installer 20 light e757a5aa657b312de020fd1a51004f88bc34d97db41d5fe12420fb011ef2aa15 -->
<!-- inspected installer 20 dark 0b52de781a42a17b31ce253f93b37982c0ab2e870d79e2a92a2b6075ee9d1335 -->
<!-- inspected installer 24 light 2f64f8cdbc860ce8a0de1bac98f362c219ed19ea420584568f61c5cf5ebcf46f -->
<!-- inspected installer 24 dark 30ee7e081e3d783b3f477d64b8c4e4be9a8abfe7698f2f9d311ce07076f3e893 -->
<!-- inspected live_captions 20 light 4db67061d0903ad7e5b717a58c652fc5614ecb39931634591ffb16421e418322 -->
<!-- inspected live_captions 20 dark 2a34aa0b7e5d9b5601402ac31a4994437ae2bc88701a7e38aac4e7140ca0272e -->
<!-- inspected live_captions 24 light fb7306aa3cb1755f1b22ff529b13e4ce57d084f5479b019e87d463c84feef357 -->
<!-- inspected live_captions 24 dark 8f4bddb70c191d4432bf82a5ff6d7a317ca11b26dff72b62bc7bcb98da9962ba -->
<!-- inspected narrator 20 light 5d2e56db38c478b04b682cadccfeb950ed83be6fa8316508dc639b515bd42f0b -->
<!-- inspected narrator 20 dark f8d769286699acb78fd917ee455bb1b78f14e695777657f00ff563f1206de339 -->
<!-- inspected narrator 24 light 681512ce26957272553cceb6f3a74c3e5ec2a1708881ca15b9cde4148a0ec17f -->
<!-- inspected narrator 24 dark 192967e5350f7f53d66ced4e85fcc04ef93cad21a796457991254377bfdd2bef -->
<!-- inspected network 20 light c6969d4b487ce857a47d1a576eca3d8fd16e91f395509b1d1130d97d82f9802c -->
<!-- inspected network 20 dark c4fd8501de94a91b88ea9bf8762b8814b7ceaa41a6e0c15653c679a5c9c691a8 -->
<!-- inspected network 24 light dd9eecb94db3a8bad6f5b0dd76f388ca3698b61f94eaa50ed4b28c3c31450d4a -->
<!-- inspected network 24 dark 08aa9bd66c21fdd6ee0fd1a405fbab90237266b9b117bea91b7e29770dcef048 -->
<!-- inspected network_computer 20 light 1c34e2d9270917ad4a63b5ca04a31135c94b0f2a66563998b24bc97c7de5b3e6 -->
<!-- inspected network_computer 20 dark aeb3e3c134081a6374077b27a01b0173bc44466a46306f3071e4c378c747baee -->
<!-- inspected network_computer 24 light b6c2f6cf0bb30d3537351269b873a90ee5b21cbac52b68c0a0124652ef7ad5f8 -->
<!-- inspected network_computer 24 dark 126464e5776778ae462eb1cb4cf8043e729dbbba313d14b9112eba7d3150977f -->
<!-- inspected network_share 20 light 01333c2c276d0852b00724bb1c917006a707aba5e721ea92324f77a90d286c23 -->
<!-- inspected network_share 20 dark aaf6ece43d0fbd481ceeb8e5e6edfafcf0e8fbec0791bc8469a43186028e88ec -->
<!-- inspected network_share 24 light e574c2b8b812eeaefe942d74572ce494f44e330a300702f2018f3599cb73e5c1 -->
<!-- inspected network_share 24 dark db69e3dc9c98d8ed1b280687f33fcb42f30b3764efcc933cc0dbf82574127673 -->
<!-- inspected obbrowse 20 light 12c7cc4bdb94dbaa3c482d9cc3bd00fb6ac6338d3b7c6e645abc2d97aaad01bd -->
<!-- inspected obbrowse 20 dark 5da26b1c80c4460c7016894a51d6d89c15bc60f872a7ab4f20ba66d8bea82f35 -->
<!-- inspected obbrowse 24 light 4f4b13095e6b305a4ef27abf86dcfc3f7f57d27e5bb64c7bbaa049f91e85ecc8 -->
<!-- inspected obbrowse 24 dark 63158310d3a25a9d4456a2a9d6506c0cd0e8b9d91508e1a81648a15e800b279d -->
<!-- inspected optimize_drives 20 light 89949bc6a7d378b256b41440b109ed61832292c91cedaefc854500269e3707c1 -->
<!-- inspected optimize_drives 20 dark 9e37011ed44a5f99b5ca698a82f137da86d46fdefa42a8eb529d1f9e6bf9f664 -->
<!-- inspected optimize_drives 24 light 5a98068642c4c286d91f2034c2e2cbd4c1166d4a373c11a710921199cf941332 -->
<!-- inspected optimize_drives 24 dark 937bf6f7cce354ccf2eaa722262592a54d3fd505e87e2d372a7c3950728e00da -->
<!-- inspected recycle_bin_empty 20 light de6f53283049d6df8970cf8cbb46bc3c9a9107f39224e4505789227ea5401e50 -->
<!-- inspected recycle_bin_empty 20 dark b99f751a0006a604fb0649be7d20d9142c736b2326be0fbd6ea6e1d0b9f3bf93 -->
<!-- inspected recycle_bin_empty 24 light 29a1b23cf208e4115a59d7bc4bb8a2f592ca264376d6ff893d32637c0b0a5127 -->
<!-- inspected recycle_bin_empty 24 dark 0cc200a154821ac31e03b8d9cfa50ebad870d35d84ed576d3a0948dd86aae8d3 -->
<!-- inspected recycle_bin_full 20 light 42a17726f2764fae0a142e6b680d910166c838e76a08a8232b5585265a68a2b5 -->
<!-- inspected recycle_bin_full 20 dark 8b7043632b4db283d2e85846e31c0ac93bcbf702e29c4add56d7aeaa62780acc -->
<!-- inspected recycle_bin_full 24 light 3c0a87d51239fdf727fb36146b12b29c9c553d59ee9b96d6db3ea135d1d8ef9e -->
<!-- inspected recycle_bin_full 24 dark 7b1da50ef256f4a65bfef693f68ec317e6e65302e1ae1f8c200212f5de2e74c4 -->
<!-- inspected registry_editor 20 light ede24072b7b042adefc79c9f61d1d1c9a29795064669e5b1880bbb0503944c70 -->
<!-- inspected registry_editor 20 dark d3bc1d71f1d365ee600e410283d3d4f5370d5f1175d6069c8cb6c5f72ba056cb -->
<!-- inspected registry_editor 24 light 503e5a12d5bddaec2f775e0a6e2c5b432c950230cd18357b1fc12065744ff588 -->
<!-- inspected registry_editor 24 dark 88337083c7b4a9354144d3aad9222edcfae4bbe504dd05b8051c396b6298bcca -->
<!-- inspected resource_monitor 20 light e4c943d0d552a0cb5bf598982868b9bd7e60fc15f4784fc7dd0284b607ac798a -->
<!-- inspected resource_monitor 20 dark b8c8c0b3f57f9554d6e76fabece44e13da2a30dc721c28b496bab893834e0316 -->
<!-- inspected resource_monitor 24 light 55fca10453b606c56b51fa83c0d07afd1d87a06d357679079b320f2f0e39a487 -->
<!-- inspected resource_monitor 24 dark 6dbb8e1af7a0ae74c327635caf1487115a68f7892d63bd7cd269a87b02b87410 -->
<!-- inspected security 20 light 8e0204e6f3e342b822a4ac5db8e585ef4b3a4bfbc922f19251164f9cc7186466 -->
<!-- inspected security 20 dark 8c82cfccceb720619123f03160e85d6d824f924cd0b764304d0510018a1897c0 -->
<!-- inspected security 24 light f9e00b4ac0e687cbad85d461ff64b71b4725dcdd823d465f71d66be403e74caf -->
<!-- inspected security 24 dark f1d2223ed99c6dc686d565c2862a55837b94cbff6f1c9d0e76f10d52dfc8286b -->
<!-- inspected services 20 light e0fa2acd09999d567ac2cdba85ad17e792060d1a6e47165ea71213b0f1a00347 -->
<!-- inspected services 20 dark de5e08da33a4a9cfda91e23f805c2c6de31bd748fac7b22b3a59d93b01fb56d4 -->
<!-- inspected services 24 light d1903d4332cca3eed5da03580ce9551cf90f79460a88710682c6124be4ac0f4c -->
<!-- inspected services 24 dark 61dd487517b6ec629f0c5d5a2fceaf917ef4b8486dfe74b7ae64a2657af81dab -->
<!-- inspected settings 20 light db12c3bb3624b95d71181cf26a2036f7399f5b238739906834c45f9f24dddc55 -->
<!-- inspected settings 20 dark 2ad44683dc66aedf5aaf1dd32aca5ad759627940290f879c695e6c2f3ce10435 -->
<!-- inspected settings 24 light 7cd4eda1d32cc4f2915c06b3c440206bb4e1193052c471e53fc687aaf9d19908 -->
<!-- inspected settings 24 dark 591508eb6d9c5e2685fbafb677b9d884ac323f5b0f3d2d3e02e0c8e96010ad35 -->
<!-- inspected settings_accessibility 20 light eb0f3cead56a65292f6f6c2e2c668594e4819e5180b0277879f84cb2ad91e24b -->
<!-- inspected settings_accessibility 20 dark 696ef281a70b973f49c161e308f7605dc07d819a0fd1e2fa1a701662d9741df8 -->
<!-- inspected settings_accessibility 24 light ef3bd8a00da967be9e374075dd2b8e1186bc6c4551e9b415d35de2dc056aeb31 -->
<!-- inspected settings_accessibility 24 dark 415bab91d8fd06385214c6ab421c962837074c4185f65e9158a09f1c05d3cefd -->
<!-- inspected settings_accounts 20 light 03dfe8b3fb2c26f246cd96e999eba03eb249364e6d3ecb732cf3ce94dfc7afad -->
<!-- inspected settings_accounts 20 dark 7eb5413b3493c0f3d070299185aa0121f07f22de1e3bfd607e152b86fceea6f7 -->
<!-- inspected settings_accounts 24 light b30172f8f9be1e4365a8e58426ec65b2619fa258c7a099987818929f569f4467 -->
<!-- inspected settings_accounts 24 dark 9f96ca748661ab04846364106e59ebcfcd78b3bc080be90ee17d9c583b9fee77 -->
<!-- inspected settings_apps 20 light 54ae868aab3257c14c96c684365e28496038a1fc448f23e3c21e36563979b5a4 -->
<!-- inspected settings_apps 20 dark 609d5b6138655e9ec7186e8fa4f713647a7d18c514c07b47dc59039d15d9e81e -->
<!-- inspected settings_apps 24 light 594e02866fd06bc1badbe745507e1ebe657a971715525cefd4eec6f1a26e3ae4 -->
<!-- inspected settings_apps 24 dark 2d06cd2e2420f1018bd0f3cd327b4c24df716613576a2c696da67ca1f79b78b1 -->
<!-- inspected settings_devices 20 light 581bb5d0d92886ff1e9804c69cdc6ab5f1b561a6e54da2760e32758517089b3e -->
<!-- inspected settings_devices 20 dark c2d00b1e6afa9dc3190cd20f7798bf66f2ba19f59a3b7966b3ac3a7b4d646747 -->
<!-- inspected settings_devices 24 light ab20dc1d07306ca43fa7acc9745e79f07e736495c096d1fe002c2daf11380020 -->
<!-- inspected settings_devices 24 dark fc23dcf539eef54c665df6a9e6ced9ab5d0672afe2a81452c97f00b5691a455a -->
<!-- inspected settings_gaming 20 light 6606cea8545fdf1531c2f11e83cefd39eeef4b4831b67bf65a2aafdf78def5d9 -->
<!-- inspected settings_gaming 20 dark 7df6647f19b5b814f473630675cdd24231f264acaad0056e9a42cec9272e5e91 -->
<!-- inspected settings_gaming 24 light f8ea45eac9d13ef7fc7c8f27f25018e3554be4e6a148d5a872a704981e9e4f81 -->
<!-- inspected settings_gaming 24 dark 4e3d548c0d7e43886dc7f14c8bfbe0b3f28bf84ba21e0e4dbd30a57bd16175e2 -->
<!-- inspected settings_network 20 light 011e4e0b8216bc3f8b51dfc52c46943920ebe8f11daf2d8ad675efa7ea9b8b17 -->
<!-- inspected settings_network 20 dark c7d48a84f9a0b62bd48f4cbfc77ec8ea532641a7db89b1c2dd11c65c73634e1e -->
<!-- inspected settings_network 24 light e9f6bd094a0f91677e8c7259dfb4b34d223b4c2190d39865a5988ed53c047d73 -->
<!-- inspected settings_network 24 dark c759e5f91e1ed2730e76ecc34f3cd7b704578aa3054894b064ffcd9afdc52c90 -->
<!-- inspected settings_personalization 20 light e556b3f9978c076ad405e237104a0505fe9e8c48658b88acfbb04d77c989c746 -->
<!-- inspected settings_personalization 20 dark f9aac3f0b818a385b962aea5e2e825ad3a46ce54992c07a1dbc10ce39eb75e6d -->
<!-- inspected settings_personalization 24 light 0820e1331f8a738459d3b718c32a3bf5e613980fdbb97c22eaa9899307042574 -->
<!-- inspected settings_personalization 24 dark 567d296e1694329f159f1c29996e921b4874ea671ae0dbeedc247dfd515a1aa3 -->
<!-- inspected settings_privacy_security 20 light c1e17cedb8641679e5759bd9720cdaea07288a4a92572646e6c0b3741d4c2298 -->
<!-- inspected settings_privacy_security 20 dark 396bca2bd1680bc38ecf3d711074f476a63b3ec10ac7a7bfcccd9b56013b631f -->
<!-- inspected settings_privacy_security 24 light 9f26e80cdd2e12b23214991330949fd84d208b36ee8021f6ad7ea859922cb9e8 -->
<!-- inspected settings_privacy_security 24 dark a2053b6ed2009208123eba110b7ac7098a662545ab728384f0d6e8143b08cf76 -->
<!-- inspected settings_system 20 light 064fa0b71a491ae5f50adc717639343a0ea5173df30fc87a593f0c4b646acb1c -->
<!-- inspected settings_system 20 dark e639cc3b79f55a50354573bacc3f4c55d9e2ae930f4a8ec2734004280aed08fc -->
<!-- inspected settings_system 24 light a8571af79fad9976fba2c2dde9102c0e347aab663a48d36fbb926b6232566127 -->
<!-- inspected settings_system 24 dark 1f3b0a560a4b1cee570b7e964b455f66a710e9e7d79a870ce770290784fbddde -->
<!-- inspected settings_time_language 20 light b41454205ec9cfdf25b3702ad8740ec2aa5c517f13ff588e16afeb089a6f1ced -->
<!-- inspected settings_time_language 20 dark d0bea66cdb31c59e255c1d6b71e3d8c6d3ee983a22336b15d2336c2a31421869 -->
<!-- inspected settings_time_language 24 light a6d924946bd458cbd09519dfde051db79559a058db846065313c4e440d1f8a49 -->
<!-- inspected settings_time_language 24 dark 0e848cf473e9f4f9c2428289e4af92bf8529f6829a8f34c17b2c3bea92cbbd0b -->
<!-- inspected settings_update 20 light 0f5eceb87e1ed63c30e8dd5124458cf3dc70c0b58ba0c1c8a423f41c7b9ec60f -->
<!-- inspected settings_update 20 dark 2783ae63dde4557f08cc89fc49c255d1c052bd0d1d2d52f4a02cb261615749fe -->
<!-- inspected settings_update 24 light 8fc4f35f0b780508bc6513962eee568e4ce6c2d596b4b6c5252a893e93655a77 -->
<!-- inspected settings_update 24 dark f836d7b9eee34df6bc1fff163e31a6e5054b9b345e14207e993e0c42fb73c691 -->
<!-- inspected snapshot_manager 20 light 372b7c7bec57260a240c1d23da55b61e899c2605edf85616d15608d968aef02f -->
<!-- inspected snapshot_manager 20 dark 369fb03b6f8d23e05adf2bcc01516d59a40ddba964ac36fd41346b38302738e7 -->
<!-- inspected snapshot_manager 24 light bdfbf84b52b8a2b740b095dd734fdd0dd4d6fe20d16c64552aa1f5b5e14ab576 -->
<!-- inspected snapshot_manager 24 dark aef01e69cfb69be41da7bffc055833904e32f53fdd792bcba765d12376f67b3e -->
<!-- inspected start 20 light 66fc29f7faa7c4f494d795ad7cf620271ad4f6f774373a589c943084756b7920 -->
<!-- inspected start 20 dark 0b17b62672a4a5e10ddbfbb0a490f4dc0dcc8c9d07591e492e7cf6eaf861f8ca -->
<!-- inspected start 24 light 8b44fec91d7b5b18d16fae814c92397a563efb0fc7582d6afbb61e5ef50b5999 -->
<!-- inspected start 24 dark 285babd6690f5ff502e4f0ad2cd010e6b1ea6aaad25d65d86ebc07f2b9ca3d6a -->
<!-- inspected store 20 light 9cfb49edda20cfac3d2cdcfd74f9c30732b006c12f2aadeb9a9fe0229367e130 -->
<!-- inspected store 20 dark c60c67c941e6aa08e58af8bfe299e1c7a4f2210ab0202f9a32485299b9806ef2 -->
<!-- inspected store 24 light 75551a6bfccce85217937e96b7f4001f2dffe47b3453ebcbfba1ae49b4176d47 -->
<!-- inspected store 24 dark 73f6b0d6cb078b13f2a4b48eeccef961b755c51fd8123aa3fa58cab548f0649f -->
<!-- inspected system_information 20 light dbb8ceceb676b7e2e3c7b13eb5580f07e7229992ec5b4dbc0aa0479fface8984 -->
<!-- inspected system_information 20 dark 843b993010d7b1ca86e6794c7cb3bcede914d5951b4f6c30d733c0358dd7f3fd -->
<!-- inspected system_information 24 light 1393c8b56f954a74e91ce7f218e86c796471033681e747f33c63698931340e4e -->
<!-- inspected system_information 24 dark 1ab5ab9416251b282a7a6deb56e630439d5e0c29f4120c5ef1759c4cca3ee4e8 -->
<!-- inspected task_manager 20 light dc51af52cd7c0f9aea34485c285c9cd8d79d80badf4ce405f8b4dbb502604f78 -->
<!-- inspected task_manager 20 dark cbc5cd47fa53942e8484c8b75d3ec40f5a49659e5c1dd8b4f5ff38c3396cfb2e -->
<!-- inspected task_manager 24 light 11b0721e42e48632dd5289a3947590560beef85497d9f4ea6d88e7fb5b2e245c -->
<!-- inspected task_manager 24 dark fddbfc15dc6f7d721f1a3eeac03754aa609f1aedfa496a96e6b9cad89aa330bf -->
<!-- inspected task_scheduler 20 light a4f994bd920337b1bf3907bc6cf97df9fd503e588420544ebc0b92d8de71283e -->
<!-- inspected task_scheduler 20 dark 52185fdadb8821c23ec18f62affc7021995df6acae8f2f690ef6761866743312 -->
<!-- inspected task_scheduler 24 light ffc54eb93aa5a7b9eff1f67b13a193bb4528312dc9c08bb59ae4e9791d16ea3e -->
<!-- inspected task_scheduler 24 dark 66353a481a6212efe9b93baa172a067872113dcdced81945bd1be7c061020abe -->
<!-- inspected terminal 20 light e0a2039ba9fb6dcd8b3b7636c1b180ddaf4af45c36a5481238113adb5d996c48 -->
<!-- inspected terminal 20 dark 265ce2d682df8522b48bdd16b8321fbcb7d4c587c5c662856a301c7c4c0ea83b -->
<!-- inspected terminal 24 light 49a060d9d8c651584dad43f1e45d314cb1636dcdc47eb0b9e2a21f8765b1570c -->
<!-- inspected terminal 24 dark f5cac98afc352360071a649c1d561deeb3186d9cda5a0484fc58b392a9ca8d6f -->
<!-- inspected text_file 20 light a209a7d3a7b5a1dd273b152eb1d72095d45c48d3e603e07d3953ca0229ffd697 -->
<!-- inspected text_file 20 dark 5fe028f91f977878d0c2b5d19c00c60bec2f1f13dd068135b6a2e6f0238a89b9 -->
<!-- inspected text_file 24 light 5f8ee8b39bb13375844a6de22375085bf44c41702802064ef037dc9d07f53548 -->
<!-- inspected text_file 24 dark e1643091662104bb2eb3e97bae49a320ee7955b48155a70fbe5ac006c136c0ec -->
<!-- inspected user_avatar_default 20 light 3e8a029d5b5bd1658fce6c41c9749c6b3eb753655509e42369a6308ea64ffc8f -->
<!-- inspected user_avatar_default 20 dark 709c7252a848665b19bb370912e94bff7737ec337fcb33b17b7224c1bb0fe9fa -->
<!-- inspected user_avatar_default 24 light 1695603244b7e63ee1eee002154470da668547d47a9615a3478e66877f79ca06 -->
<!-- inspected user_avatar_default 24 dark ccb2168bcb7ce4f10cca9616d590b5c8b6416f6d87304ae8b986ba25ef66d720 -->
<!-- inspected user_folder 20 light fdab6c106e4b5a4d9c5c3819ead4d0b4fe1f62623b3ff4480f06e469bccdfaed -->
<!-- inspected user_folder 20 dark eadc1991bd760a170b8004f14b78c1754e6e5dc62bc7b4b0eb714785f7d3b932 -->
<!-- inspected user_folder 24 light 9da674c9e722613256109e8e1f2d0fa6dac8dc70dd4b89e22ec8a881e3f6893f -->
<!-- inspected user_folder 24 dark 3f15c5ce1592d6c6aa8400ea4beadd74051c971a2129292fd3e5619e510ec9b0 -->
<!-- inspected voice_access 20 light b76d21f328227bbfbf71e9b97a183217a66cc738c90532b688de36cfd9b1c14e -->
<!-- inspected voice_access 20 dark a233827cae0b26a3f5b4eb71b5e7759a42ba39e089d467ba59b5060e8b56a64c -->
<!-- inspected voice_access 24 light 9f90943315d3b2124b2c00d1cafae9d94fed49a9ae8b0fa507bae819f3b9d541 -->
<!-- inspected voice_access 24 dark 74f5ba6430082ab28fbe4560b9345908d1d132a49f3afd977e92fc9b257fb768 -->
<!-- inspected widgets 20 light 122f127fbd9419aba9a5ed3aaf1417dec86f0e3ee2ff6f0bb0110994dbeb1008 -->
<!-- inspected widgets 20 dark 86e3da559e36b3b4f19c3a43c57ec7f08701be2654d07457278e4a8cd8db5d5b -->
<!-- inspected widgets 24 light 4b3da81f73b5691e311ff3237229060b97dc62d2ee87b51daceea507ab519560 -->
<!-- inspected widgets 24 dark 408eef58e2f98013f1ed05d6818e14e5a8bab501b59e34800af77f59413919ac -->
<!-- inspected windows_tools 20 light b201057a10ed9eabf456514e7d33ee25e119d90ae4a6406d7b3eb63ad41de222 -->
<!-- inspected windows_tools 20 dark 9cd9157299b576db741dcec0131ba836a08113fbe925a0219d7ee62fdda99e6f -->
<!-- inspected windows_tools 24 light 7b7088be0417bb7ff1757a0219af0f6c4585c074e6b2ea3970bfb5c4d087f316 -->
<!-- inspected windows_tools 24 dark e695e3ab5a3151cd93a8e07ef9a5949f8ccd5dbdfee5c28522d4320d848aeed0 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
