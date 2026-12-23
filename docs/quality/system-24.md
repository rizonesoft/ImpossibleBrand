# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests. The downloads arrow head was redrawn smooth on 2026-12-22.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer, network, network_computer, resource_monitor, settings_personalization, system_information.

23 December 2026 inspection (D06 T03 §3). One drawing of the drive for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_fixed, drive_network, drive_optical, drive_system.

Measurement SHA-256 `d0be10b9148e9182b62964696c7715064f26e9e9294e512f77a46a339c056e55`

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
- drive_removable | 24 px | light pass | Blue body clears metal tip | dark pass | Fine line along plug visible | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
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

<!-- inspected camera 20 light e5e2e067e7f2dbb5d3f38e8c820043a8bc01ee5abcb83f9db311e8a37f7d68a1 -->
<!-- inspected camera 20 dark 0549e6cc0fa887861e883f597c672fdc0673162db28b60b9d014c79743707748 -->
<!-- inspected camera 24 light ba19a06780f6783202e283dec705c97c5aeba3a135c6df3b10f5af28b90f1e58 -->
<!-- inspected camera 24 dark 33cb5ccb100e61bc738663c2a6729907de1e2aee6d47231fc5ed96f8272519d6 -->
<!-- inspected cloud_files 20 light 8251ff2ae3644a454931cc7d21339c2353a392630139b398583888cd96b80847 -->
<!-- inspected cloud_files 20 dark fc57d0e9da3deaa9c49bfcbabdb0bbdba4d1c320fdd4b29bb42ce7ff21f1f4ff -->
<!-- inspected cloud_files 24 light 1895fe3b70b6147e48c869f7cfa6816e78a40f600dfbd669fb4c75b55229a353 -->
<!-- inspected cloud_files 24 dark 07d14271b68110972d328fb77a0a23dc3bc6a73abc0d02a4809b72d097784d2a -->
<!-- inspected computer 20 light dad492187b3d45f122027d3774d7ed59e72305dd149691f3d7985d84e77bcbe1 -->
<!-- inspected computer 20 dark 196286085ee32356fa46942b7f2225d565f5a0de807e33c8b345269140f27dca -->
<!-- inspected computer 24 light d0063fadd1e411d18a16b9a782b7802d5243f08efa2966d837efc15e1c10ee7c -->
<!-- inspected computer 24 dark f15f86ba978218e5c3ce6b51c4e41f2f10ff5ed3bea86b94e9b407966b5fa157 -->
<!-- inspected computer_management 20 light 67bec805f266248f1d69f378a23fd4052404ceb4c3778276b0b571cfd8be5aca -->
<!-- inspected computer_management 20 dark f19655a0d8fbb3679df7caf863681e43726fa20649dda0a5e01bd696b2b9f008 -->
<!-- inspected computer_management 24 light 8f8f4c1b3e6b5515ac129587b1054264697ae404196a6d23f70c98da35e4fc5e -->
<!-- inspected computer_management 24 dark 557d959e9905d3410dde42b9b1a01a56470b99f54fcf5b34db9a4b6a801bb6d0 -->
<!-- inspected control_panel 20 light fed92181f469e5d8bed3e5d54cd9be84044f9e4ebb29aa1c5c94dd6818d0faf3 -->
<!-- inspected control_panel 20 dark 3c3392bafa031860ce2a9f2caf05d2292e299d2bc4d9770d6b5485b3eac8d74c -->
<!-- inspected control_panel 24 light 670903ab40093eda603866f6235536e7105a03184235c3ae1fca103a67e3ffee -->
<!-- inspected control_panel 24 dark 600d9cd229218b91b9f22310b0cea6dc5fac768abe7c3bda47523d185f9ee2c8 -->
<!-- inspected device_camera 20 light 6128eb3004dc116d55aa5005c82d496d1c39f463db165f433138acacc0474b53 -->
<!-- inspected device_camera 20 dark a9d79c1c2cda1463deefda989e9f4ae4df4adc1e5dd824854fb04ddb254a1604 -->
<!-- inspected device_camera 24 light 7c8a43545d1a8960fc04e29bf4d538663c84b63a39c5277ee1bcf7f3f5f83eac -->
<!-- inspected device_camera 24 dark f627a2d8ac4c51c06247fe718854c25dd425c02c1a1ea0280952ce0fa0b9ff2e -->
<!-- inspected device_generic 20 light 24b945fe75de8017a5713ac2e0ab189e34b17b1c2f0828b3170ae6ad928ec7f3 -->
<!-- inspected device_generic 20 dark de3a086aa0fb9ab950b3d748528c1272aaa18ee9509370fd20492352ed80de2f -->
<!-- inspected device_generic 24 light 54c20a591b5a68cda35ad765646ae1c2b9fc48df7538c5296eb099487923955b -->
<!-- inspected device_generic 24 dark d30f29089299d6bb7018fef0e731a064e1294628fceafa395e6fb6889418441d -->
<!-- inspected device_keyboard 20 light d49e03ad7abb6c059c90f2cb259eb1c1aa10bf2e76a6c526d4b8ebf182af435b -->
<!-- inspected device_keyboard 20 dark ad50432e236e66e428e4e7b096c6b666ac8798a52be592e9dba57cb2fe60c18b -->
<!-- inspected device_keyboard 24 light c8e6288298c76ab259c4e347f9b5af880c4beb799411a41a548e37e4a9511ddf -->
<!-- inspected device_keyboard 24 dark f8097f535f488a151df2f4ced78c1597fe574554c52b0e5a4f62433c159d2d63 -->
<!-- inspected device_manager 20 light abad260fffde2a982e4266fa84250ade3d19ca8ea2f5bc004d72bc48900827be -->
<!-- inspected device_manager 20 dark 655b0c28ff3ff3151964eac1794fc833f0ac7a7843e0a249d2349f949d5896e5 -->
<!-- inspected device_manager 24 light c158bc9b478dc64b908f0352f2ffd114b268ccf0adc9664f0bfb48b71d229086 -->
<!-- inspected device_manager 24 dark d252839a9c793f65932d0acb8dfbca935486e7fb6d657e22b442c3932483527f -->
<!-- inspected device_mouse 20 light 771fceb6235a156044098b920e244a4d4f0367a845f2c863d6ab2bdd240d0697 -->
<!-- inspected device_mouse 20 dark 90250e99aca0f920c55f60573bffb5d001115774c6978f5776e4de87c85ac0e0 -->
<!-- inspected device_mouse 24 light 487eecb24171fa4b495bae242636d828741daabc24b662080271201404b6b2dc -->
<!-- inspected device_mouse 24 dark bc9bf8a4f4fad118c5c868128533ae334be857c702ec95ff4069f73f2fc3f5eb -->
<!-- inspected device_printer 20 light 97630080ca8b596281c4be5426b167d3f69d52ae850973dec4e59200b1943898 -->
<!-- inspected device_printer 20 dark 44715c7bf5ef5ce9bb685316a83ec8e1e9b2eb01088278b87057648874ecbf15 -->
<!-- inspected device_printer 24 light 01dbbf5df2c70c25ba28759e8289a9bd16640c46089d977dca1656c34518894d -->
<!-- inspected device_printer 24 dark 2963992913641c1a2be9e0d7737bdd199d4a3af9940b4efbb328266c031dd940 -->
<!-- inspected device_scanner 20 light 4fbb5cd12d8eb166df828fd13c839f96e84b95bdb6cf72a83b945e56326b2781 -->
<!-- inspected device_scanner 20 dark 59f7731cf1c675186ab10c565eb9493b908893aa02bea5acc2b3bd89f029b0f7 -->
<!-- inspected device_scanner 24 light 95f0e02188e8a49102ead89b8766b9509b7024fba6d7c7a0e21900d6982187ce -->
<!-- inspected device_scanner 24 dark ef29714a2602df5aa1b7b8062856924578ebaf77b879f3709f7ca25f9fcb0e20 -->
<!-- inspected device_speakers 20 light 68794660b534158d9c999121eebad1ad62a9e93a3433f8db264e1923bf6e1094 -->
<!-- inspected device_speakers 20 dark 595f9396e7a9dda4527983a174814b842fa4e259468f6fc225c3852bc479fcc5 -->
<!-- inspected device_speakers 24 light 8256d90bd8d7d8745ebc98fc09e3d752dea74909bdcdfbf013081ed6cad9d991 -->
<!-- inspected device_speakers 24 dark 5aa0015fea22ad6d9755c18cbf2564fc8cf01e058e5aabb537a041ff60d6c613 -->
<!-- inspected disk_management 20 light ac38fa8c1ec104a709fd372aea6166969cca04554146f20764af4546cdc305b2 -->
<!-- inspected disk_management 20 dark be711b237a50bed8e57dcca2ff45f70789b2d968c67a98e7b7b7061f95c58091 -->
<!-- inspected disk_management 24 light 13669abe689cd2b183c42cb1566646f423d28b9344917ce81577b6d073ef2a0b -->
<!-- inspected disk_management 24 dark 0286c802f3c134e182060ec12acb034ef549998838812f5236497ab80782110a -->
<!-- inspected dll_default 20 light 84581a8abcce8ba7a798fcfbb0919482b4f10d6e6b395fcb774ec6f0486e662b -->
<!-- inspected dll_default 20 dark cb7079e97d93318efe55b50237c7dca9775228519f8273a53e81f82fb15d55b6 -->
<!-- inspected dll_default 24 light 1d018e6fa8e7985225260d756cc552ba2384449dcb1704b6e7f599b2ae45447b -->
<!-- inspected dll_default 24 dark 82da0d1fa468035ec99f61045b4d8844210cfaa22be06d38c9a22e6294781bb8 -->
<!-- inspected drive_fixed 20 light 49b7d82886174f6c85264ab52949ce372197775f1044eed40990e618e954fb5f -->
<!-- inspected drive_fixed 20 dark f569910f990804c0f8dafdd34b6fb29f5518bee7ec2826b14f6c93ca358e4fa1 -->
<!-- inspected drive_fixed 24 light 17bf071b927fc99274fbe2aaea10ef2533fa54a890c7f88dd629dda879a9b9b2 -->
<!-- inspected drive_fixed 24 dark 20ca71a89923b19db5352f0bacda3ea92d2ec8db6eb13835edccce14d0730f6c -->
<!-- inspected drive_network 20 light 4e1d3577269be9339fc360c18dfb053c72d494c4db59e93d4f3a4037135e113a -->
<!-- inspected drive_network 20 dark 4a6a15741292e0fdd2b76758c6532032505578bfcf1e600e27992afb6b0bfbd3 -->
<!-- inspected drive_network 24 light 00de46f5028232ba503f83b1579e2bdcf42112c3d8dbe7cf88695fcf911b5529 -->
<!-- inspected drive_network 24 dark 6de350ef85be8137d6ef7657e5f80c8ec9c30333f2fb437c209c2c058da0c9af -->
<!-- inspected drive_optical 20 light a3c7d9e1a6a6e8f49340d4742b17e42b282d786cd4981578a9d4dcab766a8a36 -->
<!-- inspected drive_optical 20 dark e9a76f7c80672613676e310fc2716d2f028f0fbb5359708e1965a1e2cdf9f01b -->
<!-- inspected drive_optical 24 light 25d98b88056ce82bb8d03a9c00ea4de8c0e6e1654d641234466b8358db19b925 -->
<!-- inspected drive_optical 24 dark c4ad8b5ecb4c337f973b93a6a4043d4658f484c49b3baf34491c2a4e76b75829 -->
<!-- inspected drive_removable 20 light 27176fa43e2b2165963704c2f3e6235d3d8a2b15e0688f29dbbfa778f717a187 -->
<!-- inspected drive_removable 20 dark 545784aead4b1395078e277bfdde09da51a73d72594e9372006f55f706db35be -->
<!-- inspected drive_removable 24 light e20bb185b2fde388a1d726a0b9117dcff51c52fa7b05b714c4e8a51ea4982c00 -->
<!-- inspected drive_removable 24 dark c90e6f52d81c7cacb6c01cec5095e0e8b51f4ca50439cbe28b32b435c43bfc84 -->
<!-- inspected drive_system 20 light a28942ea35855f3b5a7502f104be4edf47ae58ef9f212dce6d00cb469f54ef8a -->
<!-- inspected drive_system 20 dark e4079b9196bcbb09b8b3113462613403a3dc7286cb6099739facf8710fdf9b5f -->
<!-- inspected drive_system 24 light ea37b4b94aa125059fdea3736f395b18427897f528647b85eb90ac5772b4f1a1 -->
<!-- inspected drive_system 24 dark d08ce9c9829e5681c713317f57c5e40b2a626ee16d91bb986a76c85f5a498a79 -->
<!-- inspected event_viewer 20 light 4e829acd39e2e0f21e5f603ef790730c4ba5df99e28d295437b86e8b2f4c2d39 -->
<!-- inspected event_viewer 20 dark 7e53dd6ca9f51e25bbca0614da61843a9c5bc542f2d865827f84ca3a7a9d05f4 -->
<!-- inspected event_viewer 24 light b9187c20e2d4cd7ee2861bc37e1ad2dc30271578b6f35368d711a4104c7f77ca -->
<!-- inspected event_viewer 24 dark c07f281b575fb61617dba622ebc4841c04b3ad131686741947a3aa0c50d42352 -->
<!-- inspected exe_default 20 light bddd60e7dd9a21de736ce1439c5b0cf668ddba62765ee5d7d8a93b5bced0363a -->
<!-- inspected exe_default 20 dark 0589c973a02d3784a095742ae1e15db04283b91685e65cbff98ae2ae7e884f9a -->
<!-- inspected exe_default 24 light 4a1966e506c8aa43dec1acba7a0fe603c4264df961af261dbd77c5beb895d7ad -->
<!-- inspected exe_default 24 dark ae0db1969b1158aef1aa421f7a30a114455eaf87000542a0c6439a83ac0e296c -->
<!-- inspected file_archive 20 light 32c2aaac545fc1529627197a92778bf7a108a2e2bcd9efe4479f58e1cebf1d5b -->
<!-- inspected file_archive 20 dark 1cd09446e6ca73af95f1d9c72d3d9caa3e7bdb26047f188bfe9ad13081580155 -->
<!-- inspected file_archive 24 light aeec553f049eb938dffcab0e86bbd52c06646dd592d0f6bf400f5ee29f9aa366 -->
<!-- inspected file_archive 24 dark 24ee0a9656860b469e65a8383390acbd6a5cd30e1109e79d99d4e9b279732935 -->
<!-- inspected file_audio 20 light edd673de8e4c80bafd460bef0f8693b2de8f0933c6af2a6e0ac1a9ae1831c8f3 -->
<!-- inspected file_audio 20 dark a06df4425f8901bf244152b7258b5af89d3646f916375c533697627e632194c2 -->
<!-- inspected file_audio 24 light 401d24a1448a12b65d25cf9f0f5a31b147ae375176ee7c0c83ec1e0f06442184 -->
<!-- inspected file_audio 24 dark 1210e8b320390321645f20fb260e0a63bf67ba2b942e9b91fdef9aac13b23b16 -->
<!-- inspected file_calendar 20 light ecba8f4fc36bc634c170ba87dc8ec5a12596b5985804107b0fcbc2efad28df10 -->
<!-- inspected file_calendar 20 dark 2f254fa4303d24172f385ef848197609d20252be31192577db88d866f66130d9 -->
<!-- inspected file_calendar 24 light c978dabaa5d8a560da0423bcbc6a25fa4fc907e0cc6a3307d58331e59d317000 -->
<!-- inspected file_calendar 24 dark 4049fb3647caaf67a4dc15ae774b8a59202676136558093875075db7786b7f5c -->
<!-- inspected file_code 20 light 42b160ef17352d4e2215d290e31bc3b24e710fa3caa07d6578e3cd465946b670 -->
<!-- inspected file_code 20 dark 92ae6eebd6ec4c463d0caf522560bc2ab3b896031143370ce9faf28f2d9e3677 -->
<!-- inspected file_code 24 light 29c59a5a7ffd03a163c2994af8ac4e06eef2dce527243dcfd018e6a26dacaca6 -->
<!-- inspected file_code 24 dark 58b3adf4e15868020bbc231673d17ffcff35f0242e800395328330597d065539 -->
<!-- inspected file_default 20 light a19ee8bc0530919b468efcc810b541e7487d41cb7f9d0b9f2b35bae01b1f21c5 -->
<!-- inspected file_default 20 dark 00d39b44f15af8564997f3977ca983fcd2a03fe3d7d7bb0260b8f6c4c9093c20 -->
<!-- inspected file_default 24 light fcf3850da485554376ebf66087b583bc5a250b03d4b463c82096677d07b5cc23 -->
<!-- inspected file_default 24 dark d3a965bd848bcef900547b9c60e238adf3135ce0156374eb9b064a092d0769fe -->
<!-- inspected file_disk_image 20 light 8f021d6c8e097976ae90341b71b6bd9c8c76f139a6c21eb3c3975a41dcd3a2de -->
<!-- inspected file_disk_image 20 dark 78e5832ec5d9803dd6ccb64bef9a3561ca4e734c6a0f2392df48aa536bac9c32 -->
<!-- inspected file_disk_image 24 light 597c9c5521f7a6b0b9b744fa78178e2ba74ee37803d9f9a7c64ad57fb5a1f0dd -->
<!-- inspected file_disk_image 24 dark a64ab277aa6e626e5fa742ad32e8640687c3912e02cd41947c878e7fdbd9263a -->
<!-- inspected file_document 20 light 00942dfc3e1bd09df0428857a359110494aeb8f6cf09a9da81ba246782fa8b62 -->
<!-- inspected file_document 20 dark 1b44808855d7f2fefb37303879f6c03fe120023e9825299c382db776c23c06b3 -->
<!-- inspected file_document 24 light 31f55e7f8ab80a3fc409012356241769a572e85e1cc3a4f221233fa149a8d624 -->
<!-- inspected file_document 24 dark 743a44b3dfe835b45d2d4239524bb8105092b052ad4020bddb478bac7bf10301 -->
<!-- inspected file_email 20 light 96de7d7210941d581d9e0ed713b5f41cc160e198b57268954ad061b8ecf8f53e -->
<!-- inspected file_email 20 dark d61ff54c30b295cda101c680973b8f4e78b6035b1f6c097e7eb10500fd5720df -->
<!-- inspected file_email 24 light f3bdd25e5efe71204340be86107aee1921bbadeac7da73972882b494cfd5b37e -->
<!-- inspected file_email 24 dark 8db7793a0d078675095e92d5ab023ffb501b9ead8dcdbe31f0c396205012dc73 -->
<!-- inspected file_explorer 20 light 5073a4ef4b320ee4f91b99b045f7fab781b53051ef7416e1a2571426b1f4eccd -->
<!-- inspected file_explorer 20 dark 097ae6cadbefcb9ee29348f5e6ed76a1a7471b8b9f3f50882885f3466d765bae -->
<!-- inspected file_explorer 24 light 8fa77c360c63f450a74103990555a4fbff717ecb56b3f23846fbeaf9d039d0a2 -->
<!-- inspected file_explorer 24 dark 5b37a053300b3a8aa49aa7bf753cad6b3ac18806153267a2e74e0ad4adc2cdda -->
<!-- inspected file_font 20 light dbe3b6854cc46f3fb5b768f9b9b0b6d10178f428a4f9a47ebc269e5fc8aa5098 -->
<!-- inspected file_font 20 dark 0c67ad645193b359a4d4b18d01029c5fca9543bfccd48a0356a6bae8c1c6080d -->
<!-- inspected file_font 24 light 276aa9695a909a0d6eb0ed9779ffe4d8228f73ebd7adcbae8935cff68db9cc00 -->
<!-- inspected file_font 24 dark 693d9cd3bc6abac15d70cf373bd94b4ce854d76287ecf3c6f420cb2d1df37a24 -->
<!-- inspected file_image 20 light cb3ab6eab258efe8d62d6bd66b04d7d26aaac9d50741c63577868207c98ae281 -->
<!-- inspected file_image 20 dark bb0a8a2d57fcb7a057a7cf762916d612f97c773992c0d176810e11db67935cc1 -->
<!-- inspected file_image 24 light 410c5fbdd61dafa288447e193f4b2a90f9fc1bf455025ac1af53a5936284b760 -->
<!-- inspected file_image 24 dark 403fe953a4f800ce137786859bbd08b948e76e2f26e0159d31566a7ab9ff2004 -->
<!-- inspected file_package 20 light f139338832406bf444f206054e5882125f57e8ee757c75d36a73b4a16584c322 -->
<!-- inspected file_package 20 dark 1cdb469ab3ef8d34ec82a2a90ebd218db5aed19d6e932ab4f99775e4208ed2cc -->
<!-- inspected file_package 24 light 36dcc53d58cdd0f487c18feb565e07ffd32f763220787e1280c621e77d8b6e68 -->
<!-- inspected file_package 24 dark 290884da517138647717520042db2dc82fd8ec941b8ffa62b6afe7658f3df7e1 -->
<!-- inspected file_pdf 20 light b492b49c3d52d0b44ae1a602ff54cc133968dc7c1c27b431f6e602d19bd3dd82 -->
<!-- inspected file_pdf 20 dark 72ce2e40e039abcee3f0f083a405219e32c5da0d115d9426a6de5952be67be19 -->
<!-- inspected file_pdf 24 light 14e2b4e774b5469c78930e56fec48127d589c49a22f91ba8f4bf839ec6e18df8 -->
<!-- inspected file_pdf 24 dark 45c93f5e73b598f3eca2956a833a8ca1a1b5d6f5e5b88163d67db35b50a7bcad -->
<!-- inspected file_recovery 20 light 4f275b5cd35b11f92a8a8a6f9f897f64134f29ea2d20e0cb0536bfe233cc6a62 -->
<!-- inspected file_recovery 20 dark 1c9767e8d527599f7ac3d86fbe06c0ecbdad5597caae67ab1cab3317c4cb4c8b -->
<!-- inspected file_recovery 24 light 2d33eaa71cc5e263d8e0758ac9d8f071ef2ae5aad9347d017106bbbe6cf9f510 -->
<!-- inspected file_recovery 24 dark 21958ace5ca553b99a9fd64cef0367d2a138979b13d7ef6a2ae3baee2d438c90 -->
<!-- inspected file_video 20 light 47f557ebd66f4e48e81c76a552eac90447e0d11a4f30916ea764627a8e31d7d9 -->
<!-- inspected file_video 20 dark 6335ffdcaf33422c9f68e27590587b0cc1147fb6ec92bceb99b2df6dac76c3ef -->
<!-- inspected file_video 24 light 91072c97e3eb60eaba2c5d317f61a2cca8f3f893f362e2b9aee07bdedac3bef6 -->
<!-- inspected file_video 24 dark 734861b667c63539caba6c7e8b1ea95188b27b1127c5018bdb50f962b20e4014 -->
<!-- inspected folder_closed 20 light 2e54a92654521b51bb7250afa3c8b6a6e5a859f313537534d23da5d89b0a3bea -->
<!-- inspected folder_closed 20 dark b953f9c5e18409b0f22a1cb3b0e797f3ac6f2d478cd9938e28883c9394c94246 -->
<!-- inspected folder_closed 24 light 6ae4b50d6f7a334963b34f2c1aa4ac649d3be7887a948451fe4fa00bfc43faca -->
<!-- inspected folder_closed 24 dark 22abd9b75ee4f3f0f3dd71460676ba79001a9138884811bea60bbe7daf5ac4ed -->
<!-- inspected folder_desktop 20 light ece1b078b368df6fd0d4d2280f4fd632526228e0e6c4bfb951645db06b350e02 -->
<!-- inspected folder_desktop 20 dark 16653eacc5922623839d90c91cdd8b6485e6fca4c4a72e86d062f79ad0c8b381 -->
<!-- inspected folder_desktop 24 light a9db7bb68253b7629df111eefc9a823b6c91755a24951394cdf04579f92d6141 -->
<!-- inspected folder_desktop 24 dark dca34b5912664c1c854cd47517f68f85b186a5f524ddccf9032957f0c44ff83f -->
<!-- inspected folder_documents 20 light ec780b96926de8b51f695d87e9edf45ae4b2d50f5ee05310db89d185ad33c232 -->
<!-- inspected folder_documents 20 dark 326242c87030816c4e0ce133f2e7390149ad68b410ea2cc81bb46d87962ff735 -->
<!-- inspected folder_documents 24 light 8f54228b02357bcb2d8203a94be1e67fbdff70e93a0fb83f08a54cac857f5e76 -->
<!-- inspected folder_documents 24 dark 6c91d5abd1a8c5a99a3f459be17fbd4674f97cc370806cf3ac1e66d99945dcc7 -->
<!-- inspected folder_downloads 20 light 8a474bab56e105af8b7490d7a9add00e26854ab1874b0cb9400348663738125f -->
<!-- inspected folder_downloads 20 dark e2e9b9be5d5a7c880b68ab0997ebaedc64e86d00c21a1161b70c7b9b3ba9cc3e -->
<!-- inspected folder_downloads 24 light 1c08fabf95783056137b2f89984dbc30ef6f7b8e519126a8dfbe8c96e32693b8 -->
<!-- inspected folder_downloads 24 dark 01f619a1c96429bc069e3752cdbaf2a7e8bafef1acc520356c6ec961600cd6d0 -->
<!-- inspected folder_libraries 20 light c69b81ad2f56fbc2f46782c5098a5b5db9ddd94ed71e2385cc3a3a5bcbeb0d95 -->
<!-- inspected folder_libraries 20 dark a4ac728abe7cfaae52819f1b2b256646b6faea7c350f47954f195a3df27d9604 -->
<!-- inspected folder_libraries 24 light fe6bcc482178c6cd57815fa80a7d350abbef26c7c0eca3f995c0a0c6f16b6adc -->
<!-- inspected folder_libraries 24 dark 1dddf16c3efc053fb3952f7e12f9feb286570a098cf726a1dbd7e768f61fac9c -->
<!-- inspected folder_music 20 light 5251a5a26969a3c9248106ee92a862057b48436b9534f7782f2cb290276a8ea1 -->
<!-- inspected folder_music 20 dark f8b28e49e3ba7182b7abb56e0c3ba7c6c261f82db3fea90993d84f4a5cdeacb4 -->
<!-- inspected folder_music 24 light 9eedc101b15d9443a32dc460fecd22766b563aef4737c50332c22d048414bea7 -->
<!-- inspected folder_music 24 dark 238f330429947875bc07b5f22e08f9b0372209241a7eb4b58ce821d77499249e -->
<!-- inspected folder_open 20 light b6c21ededb54f84df2679d288e45147298f85044c834626f1f97a4fa961f3cdd -->
<!-- inspected folder_open 20 dark c8574c9f8ccf45ebe60f263dcd3bdb3593e0e8768202a672834f02b66254415f -->
<!-- inspected folder_open 24 light ccf1e02bb876a36db633184202f0faee926a76448b9fa959f28512f8ba710fa5 -->
<!-- inspected folder_open 24 dark d6e046f63e61ac5ae012973e3d97599fb6b7fcca36cbba787f6c986758efd0d4 -->
<!-- inspected folder_pictures 20 light 24951c5ac93095115d915609d730f1d63f08fa7699b4e5395ba967f763930c3b -->
<!-- inspected folder_pictures 20 dark 1c50158ced9b6f66a8b00f6e692c56823dd98a486ff5ab3661deceb85911c28b -->
<!-- inspected folder_pictures 24 light 4316fd54cb410544f171e3abade75c9483873b14c8a0f9a1b454f7b343dde7c4 -->
<!-- inspected folder_pictures 24 dark 004ca9327c26c48a0f38b1ff02a1e4abbde9f8e30815b8804d804a2282d326b5 -->
<!-- inspected folder_screenshots 20 light e2b7960aeda40d078871e0b6647876f49ff208897d8da7f9f75058d611a658fa -->
<!-- inspected folder_screenshots 20 dark 9e23e0a398c9dc2af9e9df64a8e37b64c0bd3f86e8205663da768b5d6cea6ce0 -->
<!-- inspected folder_screenshots 24 light b7eb896363d91c306bdad0a44d82021cceff02b333076241c8c0d66418212a29 -->
<!-- inspected folder_screenshots 24 dark 4e87548d2e2c769e231d7d13153f65e4d7e40c73a7603c992f18d826a1062843 -->
<!-- inspected folder_videos 20 light 72f175bf6782362122d69644f209996c479393ce434eff3a968d73287d98489d -->
<!-- inspected folder_videos 20 dark 1b7022d23ac2ab9b3b2f8621c881ec2749ca76e7b667c2fa5e61a5680cf19047 -->
<!-- inspected folder_videos 24 light 1c91a6468b9460f65d93e858d3777196040150b3898c8f8c0555176e12c70269 -->
<!-- inspected folder_videos 24 dark 6b8505c3b8cea9fdb353a3cbe96b78be491032dc45dfbe4e51ae70171bb621dc -->
<!-- inspected gallery 20 light 8df3c1252ad45e50a3982cf56176d9afc2da7cb4daadcf6b68cfa163788de4c5 -->
<!-- inspected gallery 20 dark 3df24aae544be0213e1d6c15d56ccd4c043db6ccd35b10ba3e64b2c0a66721ee -->
<!-- inspected gallery 24 light d1e654d0fc46b07559f22703168d2396ba0489ed0c7bc0da90b6261b6ec4072a -->
<!-- inspected gallery 24 dark 8d598bda52bb0c0b4b1f5a47b3a90f2305909fbc616b29667acc0b94b9ae9d2e -->
<!-- inspected home 20 light f83bb0d06f4f0da3d45733db6623f2192b32a2be3293acd913813b274aa95b20 -->
<!-- inspected home 20 dark 9bd894d489620bfa88973f44ec51bea770a0b3a929b8f7263e3d35c1b8ca5670 -->
<!-- inspected home 24 light cdc5bef0f518fb9584c9e8725b8d7af8f2e1f96e24716c149d16afe6e34b8c1a -->
<!-- inspected home 24 dark c980e56286b50d13fddf4b699e20b09853abeb5768c1dae4107196acc934f269 -->
<!-- inspected installer 20 light 2210730e0afd3fcefc669a25ec46309f51336c9f470d70a04fe46d1ddb31a067 -->
<!-- inspected installer 20 dark 0dd76bd536092ed0deaf8c57bb4ba3650549d43f5e9cfa8abe83dbd33ed87553 -->
<!-- inspected installer 24 light 46488333c72231e23adbb858385431a4ed6a1d861ed23e7cc7a6e4770adb2e80 -->
<!-- inspected installer 24 dark 4cef7a002e6fffdbdf90cf3ff68b201c4936a43f4f8c3ba9a8e3f3b315f568f2 -->
<!-- inspected live_captions 20 light f5b6f21936cf7dba2875645832fa6787b5a96ad931928900f3436719a9386337 -->
<!-- inspected live_captions 20 dark e002998c779d3f5bf8e0546239e924946052cb04141d75bce70af784eda88556 -->
<!-- inspected live_captions 24 light 02c9eef065811cd0297fbaccdeb6045ec4423449543805204ceab2c8dbf15d34 -->
<!-- inspected live_captions 24 dark 5ea821a9676dc2df0bf0ea841ca6c4860f14c0fa758eaf250ae0d5ca5738bf61 -->
<!-- inspected narrator 20 light cce4ea6d7cbe0108e3e9255fe02de1f8006f48d1ce47a6675b41298fab6ed605 -->
<!-- inspected narrator 20 dark fcefca40e17e386247ad42611372cfd752f49ff20e73058cfa0c6b50bafbcb4b -->
<!-- inspected narrator 24 light 6af1c210f4e99c682a8fe12840ecf3101fd2a4ab32ac59226c69fcf671314832 -->
<!-- inspected narrator 24 dark 0c7990c5a049297b5c266bc376f0fc03cfca4f20966705e9ae3dd092f00f645c -->
<!-- inspected network 20 light c3e8f67c33301adb16a1ba240826a569f4590d8efde632e1ae411071fcecfe89 -->
<!-- inspected network 20 dark 557129efcb2882da3224827b1270552f83987621a329f93bf6562bf3748ae643 -->
<!-- inspected network 24 light 2231a07f939985efde0813b0062840878386e0e8a0cacf23de2f22d20de22ba8 -->
<!-- inspected network 24 dark a3bef15417b041b806cbd326930b91ff54fd64daf94cf21da94ddc53b6072674 -->
<!-- inspected network_computer 20 light 736646f5f08fbf7eea1e32143f6a38c2e883296a7c2c3f8464a3c9dbde951993 -->
<!-- inspected network_computer 20 dark 169d383f8e40c3473b59ddbb5360a97903d868a978930765596345461abd9391 -->
<!-- inspected network_computer 24 light 08838718aba8f0ed86a6faac28ea9f148bfffc6ff926d75cad1025444bba7c07 -->
<!-- inspected network_computer 24 dark b5f165ea25198abf57855f0f37940becb2268bae9844e3da490bc2592b14df13 -->
<!-- inspected network_share 20 light f9c2e66062a17e1adccd875df03343e6a7db1007387403e96042aa017954b90c -->
<!-- inspected network_share 20 dark 6eef6cb6eae069f470e851d0bf9b92a5282bdbd005d5782b4e315913c92e7af0 -->
<!-- inspected network_share 24 light 3ad5a1201236daf182aabb1df29c5fbb33361dd154b33a31fe3fad1629322f7a -->
<!-- inspected network_share 24 dark 92d3e4aeb4ea0523b6cf750eb98090a330a72ae0914f5c60361869c5daf16ca7 -->
<!-- inspected obbrowse 20 light 3ec9b164868b02878b67f539bf38a1425eca486a2d24cb3da60736cf1fcae694 -->
<!-- inspected obbrowse 20 dark 8e2651c3286b0642255857dd5bd682b3ed7ace97af5e88bfd99b7e31b17d101d -->
<!-- inspected obbrowse 24 light b16336b16a6c2414b1151c0d5cab6850358c90def18db7a900aae99cfb277cf4 -->
<!-- inspected obbrowse 24 dark 7d79830275bbc0d2c6447c550a8ac83a11567d9ac04bc5dd36b5dc59c5204a9a -->
<!-- inspected optimize_drives 20 light a8a73f94754e60251b89260a60fa1b54dc1c8a8bc17be777d832a63c7f9a65ac -->
<!-- inspected optimize_drives 20 dark bc32269d273072d52ef59f19fa04d72114be7f229d99dfbf84371a1b7b7054dc -->
<!-- inspected optimize_drives 24 light 01476e64c3517458c324fea0ac1da682f798bb5c31d1d862f8a55ae36fe07006 -->
<!-- inspected optimize_drives 24 dark d1f57070e419de34e28f40e48aebde68ddb600ba4a60700921fe237b0f7b2788 -->
<!-- inspected recycle_bin_empty 20 light 9c1776d389e32f13d14da407b15b46c5ffc38dc701999d86307db10848fc34b1 -->
<!-- inspected recycle_bin_empty 20 dark 353f908605afbceaff36829d04ed81715b3c5ee10158db7405be2a80e3bcbff5 -->
<!-- inspected recycle_bin_empty 24 light 4ce5a1c25aecab9c0547564961b6a8d2be6ecdebc8939247bca6a8624216c1d7 -->
<!-- inspected recycle_bin_empty 24 dark b7b04df03c4a99958770ceef167807f2d74b1c7b9421d6033cfbabc4b169e16a -->
<!-- inspected recycle_bin_full 20 light 04bed885dc805e1c270d0e8ff18f2217cafdb85f0adc80b11a5384e26fab04ba -->
<!-- inspected recycle_bin_full 20 dark 088789d3cc2034b7681855b5e2c028c0a7cbd55dd55a54f96ea963079a5447e4 -->
<!-- inspected recycle_bin_full 24 light 0393a78e48e466f5fcbb71105ecab784337ab2037dfa49ec9c018b27b1e3621e -->
<!-- inspected recycle_bin_full 24 dark 206a292b355e5d0c3befb56737813f4bbd0367cc2ee795afea066129305aa4c9 -->
<!-- inspected registry_editor 20 light 6b4980a5c8f155f2948f20e423046fbb7899036bdb6b9e2ea4eb192df9435d4b -->
<!-- inspected registry_editor 20 dark 7ea709a797edcd6c8980c4432fcb26d52ca6e877ea5f9d030f0d9ee7550c09bf -->
<!-- inspected registry_editor 24 light aba37de3c96a75e31811ad7a6db37075dbfa8133a6d2012bb70ea6a79b38df46 -->
<!-- inspected registry_editor 24 dark 24c5db3628fdb070763bec3e0779f55997349e890d24561193cf296d84a005d1 -->
<!-- inspected resource_monitor 20 light c63c3bc4b80c745fde3fcf6a4b42d959f4dcc927dea2738068a267816dd65376 -->
<!-- inspected resource_monitor 20 dark 8b7bd1bd50e99fefba0fb112f6a2b7242df4dddd50329a3cf900e810fb38901a -->
<!-- inspected resource_monitor 24 light 0122869269c2d12016dddaa916bccb6b0be6ab21aadc4fe78088d31720733573 -->
<!-- inspected resource_monitor 24 dark 00db52f5d1477823621692159c0f9146b42e3645e74dd83eac62a574e1a96b2b -->
<!-- inspected security 20 light 913b126a4b12cdb98b3763617f2243c50427569b311d612ffa045fd7f410aa0c -->
<!-- inspected security 20 dark 2b93e68589b5486411f08a4305a25418dc2a6b31ba9d8453deb6925dfe538e7d -->
<!-- inspected security 24 light 7e16e9859530e3e299be49e6b2c7111e2042c89a14b9121b8ff5c95b7180795d -->
<!-- inspected security 24 dark ba7ef9bb2952f18dab8ac9537610c940c5be5f442485be1e310a546d0d3c833f -->
<!-- inspected services 20 light b31f90c72e78f7c90df232f66c13206d4083def0606185def346c5e77f515901 -->
<!-- inspected services 20 dark fded96d8bfc59a28e9df47ea5137c9b724db79d7227bb65333dd7499e4500506 -->
<!-- inspected services 24 light d87f8a4b1bc6a6066f13a64d406481d6a7e3137bd96fe8a814f1a9c06a456849 -->
<!-- inspected services 24 dark 11afe29bebe6a53e7e9e4fec2b3119ba13f7408467df347e81bf09e9432c79a6 -->
<!-- inspected settings 20 light 6e676ffcfa4470c648c2d9a522b610b6ec951e6f82fad3cd09974cc6b7ab9309 -->
<!-- inspected settings 20 dark 2bf6e68313bc2fcc74254faac3ceb160f026d109b65ebd320a26950a0a6a6bdc -->
<!-- inspected settings 24 light ff9020479a658f59f6eb11f8063c5c353730f32ecbfbb13bba9f4bd8caa2a345 -->
<!-- inspected settings 24 dark 28ddec7fe7c14184fd926a81e8a9e8855f02bc7e2974d61a24eaa889cb4ac450 -->
<!-- inspected settings_accessibility 20 light 5d38594a5541d8971e4f0305b8455cc22e33e56f772db8d5efc2da1a4d17afac -->
<!-- inspected settings_accessibility 20 dark 195386e60b670bf9d481ed7e38b9e75bfc310afb96f43daa2b4932e143fa5931 -->
<!-- inspected settings_accessibility 24 light 201e93f6fb9fed28c4441e48a7161e5213a9605b1e33e3a9397243487345bc16 -->
<!-- inspected settings_accessibility 24 dark 4cee9b05d996ae5e1d0fdbc614d6ad73dfd71eac0af19889e8f09adbaa337895 -->
<!-- inspected settings_accounts 20 light 5a3c8c9397ffc7a77bb046bcafdc9beeba1a7e5c8f68700f67f5623f2acc315b -->
<!-- inspected settings_accounts 20 dark 6b7aa42f2166ae773332377137f4ea00b9ca70302d89cd5bb25da96f60ea564e -->
<!-- inspected settings_accounts 24 light 3d86e63ac891ba8fe664a3d56ac6d3395419c9cd22b35475264c56d5263593de -->
<!-- inspected settings_accounts 24 dark 977d58b4971c531be519aa63ded9e79723fb18259f5865d76134642c39593abe -->
<!-- inspected settings_apps 20 light b0f94cecd5ca3b1a6758205716bf26c4b49ba107407ddd85b20a246ae5af947f -->
<!-- inspected settings_apps 20 dark 5a6cdc300c7bb17fe9b75215462cf69205057242ca363280fba14cf807009319 -->
<!-- inspected settings_apps 24 light 2125a8274280e4a97cf5666eb9ec74d98fba76fd5202a43854aadc411f10fc6e -->
<!-- inspected settings_apps 24 dark cfa0f210cf1f41db213e5643b730578cd7bc6e5c5cadd8f3f54d2d12ed38914d -->
<!-- inspected settings_devices 20 light b125cbe654052b4ba747c81bedeae14ca63c3c93819944f0e43f57648a98398e -->
<!-- inspected settings_devices 20 dark ba2c5e0aadfeadc722f283679e765d7d50c34f20892012e2bc0eb7c9302946db -->
<!-- inspected settings_devices 24 light 474e579e89b934327004ce757c96556e66b3b1e32c67d6867a698fd1bb2a6b3d -->
<!-- inspected settings_devices 24 dark 0419cdfba05023a992415c316308de2ab3023c7cecba771d0889279f7a079625 -->
<!-- inspected settings_gaming 20 light aded1f5d61a594851a17c81d953d00a67e21a40b85634f1fbbd1bda97e5b3b09 -->
<!-- inspected settings_gaming 20 dark 61093f167bd6a6b914bbdb1775857583c6b029302dd7929fd9182b7685c5f5be -->
<!-- inspected settings_gaming 24 light 53884e59cdda4cf112353e2cc99690159f02be9fdb45106c9015a56e9b556f95 -->
<!-- inspected settings_gaming 24 dark dc56d465707dde16bb3024ee8b074452ee321e91da0f489a1b01070add0d1978 -->
<!-- inspected settings_network 20 light ee3bf5c0305ae3e8ebd340678c8bfc979ad7b4d0fe7f6e032e6f0742dbd194af -->
<!-- inspected settings_network 20 dark 67c71a8798c1e784b16347955587dde20bda5b568a79f76bf392d060757a74fe -->
<!-- inspected settings_network 24 light 6c38ac57401890746cb40e254fcdae473b84478a46b9d513cb5b29fd78dc64bb -->
<!-- inspected settings_network 24 dark 50089ac35db37c7eb7073fb7ef9d2ee89b30ccca1f23753f8d35061f0a6bcbb0 -->
<!-- inspected settings_personalization 20 light fdba8a3c2857ba6d4cb01aecaade598afea45ebb5130e55310a95718bc29865b -->
<!-- inspected settings_personalization 20 dark 1d45ce1c2b79692c109ab05a8c2f90e96f5e08886e61667ba851b92d598f6c46 -->
<!-- inspected settings_personalization 24 light 12c09f06416bbfe4625d96177c2017d91740936d378332946b84e1429b8e84f7 -->
<!-- inspected settings_personalization 24 dark 90c7cec596909dcfd6ab7f9f0ae34bcb7cb5b24849aaf2c90854ecca846d4b23 -->
<!-- inspected settings_privacy_security 20 light c89cd671772d259ce9800a0a1681b5caf63aa6bf7216a742bd6b00ede155feb4 -->
<!-- inspected settings_privacy_security 20 dark c3b1509d46aec96ae6f5b4b9d9159afc4dcf6f7912919ff0da633ee555c423df -->
<!-- inspected settings_privacy_security 24 light 1a788d669e5bb94882b65c800669ec1d0ae6bdc0e183d1e480c29f050f6224e1 -->
<!-- inspected settings_privacy_security 24 dark 29b6e5e82963245cff42fc91ffbd38bf2a2b631617cdb28bc45fabd48feb3e49 -->
<!-- inspected settings_system 20 light 133eb850c345d38f5fb5244fe3c014a5cad91b72deb96f8dd5aa5555577a44e4 -->
<!-- inspected settings_system 20 dark bdb3ba9c850496898041c79c4e3dbcb434ca88275374066df8bc577a5915927e -->
<!-- inspected settings_system 24 light 20f1cd8717059c2556025c26e10ce03b523b61df9f2b35183b31dc92b66c6cd4 -->
<!-- inspected settings_system 24 dark dd74a1b23e67a655f39790540c57e25b148cb87d41f4d61c9671f4db0d8df8b6 -->
<!-- inspected settings_time_language 20 light 039c5b01505f7f3c198ae778bfa703d7e1e21797934a81da3618f76c41c3be15 -->
<!-- inspected settings_time_language 20 dark 4828e9468d3898b8ed5423ea83cdddf7434bbe6cf2dd3e096cdc570da88dd7e7 -->
<!-- inspected settings_time_language 24 light 792525d1e713938851e4bb3c45a146ea1af7e78d82ac8cf8ae98ba6116ffeef3 -->
<!-- inspected settings_time_language 24 dark 87808e720aa006204458275ec99d3a85dbdb07496a6c41859da45b1a0e71c5f1 -->
<!-- inspected settings_update 20 light f642e964269dc5b0da0c2d4e5749dd6997d3e22091b607725b0d1347e06611a5 -->
<!-- inspected settings_update 20 dark 87536ad71d01f134c8cfd2f2b8de8215fdd585bbf5fa0bb7ef99fb535faae6bd -->
<!-- inspected settings_update 24 light 500e9b243f2f8eaefc7c28ca830ee852100698af0cb329e06fcfcaecc18b15d4 -->
<!-- inspected settings_update 24 dark 144a5befa1e95b0c26de8aa087eaf15914d06f1d7a89f6ef8c2d0db3fe2d61a1 -->
<!-- inspected snapshot_manager 20 light 6f4b67a330750d1bf344db0b105c1aacd5da8c6888352276e3ad3e66324aaab2 -->
<!-- inspected snapshot_manager 20 dark 964490ff35f516893c63802cff053f5b2b3ccc8f2f665a4918e8900373189759 -->
<!-- inspected snapshot_manager 24 light c8896b80c989ea2fa93aec730d56170f006057c152d7fb834c1bfafa14455222 -->
<!-- inspected snapshot_manager 24 dark c338fa56272416c5afba0b17402726f97855e62f6ce1efecdf8cb8b07e78916e -->
<!-- inspected start 20 light e95ff656a65335c24b2cc4138f7a0025a47c982f29ea71d2a20e4a6790a1dcab -->
<!-- inspected start 20 dark 64ae7606fdc489cd42108f19574b591280ebecb8388b0d04d30c15dfec457d87 -->
<!-- inspected start 24 light 4c8828cd08d71ff37288cc13ae16f082c7938c46b8967e6733551d6752a26495 -->
<!-- inspected start 24 dark 23198834b45217a301e74234a2d40e55a408d057cbf99f9d6fba9ecf98bd7308 -->
<!-- inspected store 20 light 10fb45c6e540c15b60a04eb766fcde0001790e1ac506d2e93a7dadcd8e4e0264 -->
<!-- inspected store 20 dark 58428efc5982317e145cc15d999d78ff18ecf88e4181cfe8e871a05b781db177 -->
<!-- inspected store 24 light 3a13923bd59c81d2a258c43d049be64b65948b7cef7d9ef24616a321a959cda2 -->
<!-- inspected store 24 dark e71c3b781ae3466478f96d3775fa29e4693bb25597e76c554c03cbf9671fe1c0 -->
<!-- inspected system_information 20 light b6032efc7e72a1926230fad64b3f503aa88420fe204790ae85abb8cecbd01cf2 -->
<!-- inspected system_information 20 dark f9abfd54a2b8ad12f80f56b52da9f3b397c73cae95ece90eb0e1eb1247117c41 -->
<!-- inspected system_information 24 light ab72e33f730d8ab8644e8450499c17e7058e708e839aba25ceaa2a670f700edb -->
<!-- inspected system_information 24 dark 6709a6798fe136be56e1dad48bbfed774a9a8aa31b1996f6b16cc9045fc7c62a -->
<!-- inspected task_manager 20 light c62163ebf3741538cdf6345f19cd226d67a75de7ae4c64c897560bd60bedb70e -->
<!-- inspected task_manager 20 dark b88ea3685ac42abb7b922e4cdf4e4a8361894213317fc47dd15b9727a01ba836 -->
<!-- inspected task_manager 24 light 358b498e1e6a67cc7ff83df2e5efa01caee49178125ab1e77889e1b774750561 -->
<!-- inspected task_manager 24 dark 20b46089f702e90614e25957752ef507d69c29832822990d67017330fd61bd63 -->
<!-- inspected task_scheduler 20 light f5fa03164ddab159e6ad9a6cccfa95a2873ebe42db968d751955b591b3e8f43f -->
<!-- inspected task_scheduler 20 dark c94a74879792154d3a0b788091484972030983a77f981fb058ce98ee9803cbfb -->
<!-- inspected task_scheduler 24 light 9994bbcfec6977444b0a3e4e64159c8234323a2747b307810d6d4f2c2fbf9af1 -->
<!-- inspected task_scheduler 24 dark e637b40c93bd57fb70ebd661fa398248e028bb135f7ee8a8f9c97f7fd5a7fe59 -->
<!-- inspected terminal 20 light 17ddb1d739baaaa873089bdee25ceecbbb1aed38a372b2a11dde95db094449da -->
<!-- inspected terminal 20 dark 5fb36369ca5c800cbe2cfe6ab6a8fbf69cff7054030cd24da93a14a6841fc7be -->
<!-- inspected terminal 24 light df70f68f6514414867f1c489ebafbac64fdf995fe0f7e7880912a2649df9e76f -->
<!-- inspected terminal 24 dark e0aea111e36619bc04b207c8c87d2bfec813c0926503a68c60c3239391799775 -->
<!-- inspected text_file 20 light 210b7535343ca5e47b0eb00e720a20af5b57b8e5fcfb9a51ee6052ac4c44620e -->
<!-- inspected text_file 20 dark 5d0b426a50e18b2ab5344663941ee2bc7be13e8f5ba0e9a3bb3648293103a075 -->
<!-- inspected text_file 24 light 6a9d96ffb81dda040d7f18172e10ad50ffbfbb2641945063629d109dc06a91e4 -->
<!-- inspected text_file 24 dark 99cc8cd1a25a2ff91a41a47e1e6d8319b43bca126df02534c06cdb16de7a03c6 -->
<!-- inspected user_avatar_default 20 light bae3a16041030589bffc17e8ce33f31ff0598853b6e636b5cac22b6759abe1a6 -->
<!-- inspected user_avatar_default 20 dark 1ffe19150e8a2aa6f7b828bf6f7a3f8585cb41829d71ac37bdcd07498831ecae -->
<!-- inspected user_avatar_default 24 light 9e1c5e109f4400c9c587bb67608ec82ba823d5a67ed5eb388c50e280cea1f504 -->
<!-- inspected user_avatar_default 24 dark 17a187b0b6ae7a25977c2ccda5fe7317c545197ccd2d2c57ff64fe8134a7abdc -->
<!-- inspected user_folder 20 light 44ec6ceb7de61ed8d51675eab2720ab1ec0a010a1005611f43a6c206ec7f3172 -->
<!-- inspected user_folder 20 dark 5a89d9a443ec7d36ad3f8543e7f542928484b1f145bd4a62b81b9c3e0dd9e2f7 -->
<!-- inspected user_folder 24 light 36172251060c7776a250d683a2942cb6b2ed16b3e88f494d62f7881ab2375498 -->
<!-- inspected user_folder 24 dark f473dcf8fda38e207038561c85188ab66788b73a8c3516d4dd109f658435396b -->
<!-- inspected voice_access 20 light a54d301c7b16c81975afc2495d932fef58fc6bd47da978c2d60745b0650f417d -->
<!-- inspected voice_access 20 dark b3bd90bec79ef6e256308df341cf79bb669c032940168fc3fe9dcf1efc46609e -->
<!-- inspected voice_access 24 light 3cc754700a0db0c1df5eed9808db86226316e082f4153590d8076701394b76e2 -->
<!-- inspected voice_access 24 dark 685bf0ab710d86897a7834b8a625f43f3383ce9f2f9c123dfe24b54c769da8af -->
<!-- inspected widgets 20 light 2cddb747f24e47655a45585a568b7762ab3a46f74fb717a0c6fa8178fa30fc46 -->
<!-- inspected widgets 20 dark 64e27ebfc88de0df9424a3d672da70ac1ae8d230bece9c202dab2454c2300404 -->
<!-- inspected widgets 24 light c568dd6902aa25c3cec63f1dd3dad6ef16d0b0b2e959ad636677c3935b3ca920 -->
<!-- inspected widgets 24 dark 18db2f1dd9dcaad684acf12d9e2b60492645cc53d35f0235b7a85576aeefa956 -->
<!-- inspected windows_tools 20 light 982112f8c1209d8135ba78689e1e549ed4e78f9e825ed886a71743bbdbc11330 -->
<!-- inspected windows_tools 20 dark b3245351c012a0a21518386a9a0af1f5bfe34bfb3399f97976a058b8cc0ec86f -->
<!-- inspected windows_tools 24 light de2f1c566d339e9cce484184c6964f1b19014548cc88d4cb890249134585c46c -->
<!-- inspected windows_tools 24 dark 29f735c29689ea78f4a88be8fbbb4fde5df7b88dc515f0186e2c6824da0c9f31 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
