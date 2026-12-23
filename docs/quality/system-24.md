# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests. The downloads arrow head was redrawn smooth on 2026-12-22.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer, network, network_computer, resource_monitor, settings_personalization, system_information.

Measurement SHA-256 `ebdce5f09827412ab588f8bf66324501e0f12a07b2d46a693791884952cd6701`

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
- drive_fixed | 20 px | light pass | Slot follows lower edge | dark pass | Grey case separate from ground | light soft-readable separate subtle-visible matches light centred edge-contained | dark soft-readable separate visible matches light centred edge-contained
- drive_fixed | 24 px | light pass | Green lamp sits apart | dark pass | Dark slot spans pale face | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- drive_network | 20 px | light pass | Three blue nodes below drive | dark pass | Nodes stay separate | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- drive_network | 24 px | light pass | Stem meets rail centrally | dark pass | Blue dots visible below slot | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- drive_optical | 20 px | light pass | Stronger arc above case | dark pass | Hub shows ground through ring | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- drive_optical | 24 px | light pass | One-pixel rim clear on white | dark pass | Open centre contrasts with silver | light clear separate visible matches normal centred edge-contained | dark clear separate visible matches normal centred edge-contained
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

<!-- inspected camera 20 light 2c5a12dadc27fcbcc5cb11c5685f416f6f9dcc48de050563990d879c592716a4 -->
<!-- inspected camera 20 dark ce5367db372b10bcfdba3695244a7106dd2e0e6004d4404ab987b14d8b24c877 -->
<!-- inspected camera 24 light 384e8b11e8fb174324c30c2369e36023c12a278e7ffd692ac6342d165f0c9360 -->
<!-- inspected camera 24 dark 35197bd895665e0c218108765070e4e9f78cec8d22409675240174f3a72540d8 -->
<!-- inspected cloud_files 20 light 4b855881d4677223813d64f037f250e08c5a528ce9f4bee7266c789555229d29 -->
<!-- inspected cloud_files 20 dark 377a77d36b36e2bd38f0e499cf1d2edff883286dcee13af0ef9dcc53bab25280 -->
<!-- inspected cloud_files 24 light 7229b285fc60f74cc04175e933789899cf41e1a31d8c274558690522e21ccfd9 -->
<!-- inspected cloud_files 24 dark 9e4aea7aae95bd7adef936857fe6cbf197afd4ef89f25aa935b96f87fd0f73f1 -->
<!-- inspected computer 20 light eda73412dffd24e7c3deeee16e6489c879371798991c6d4adf343581ae277393 -->
<!-- inspected computer 20 dark 1ad48e0fa9ef85b0d6f71ecdcbc1011cd39ee611c4c5926016bcf165adb7dadb -->
<!-- inspected computer 24 light 68f24d28831421be1522de14c5f9144f7cb2859af5ad461cfd225541561fb9eb -->
<!-- inspected computer 24 dark 404762af2a2786104d0fa53fd21d49382d5add495bf6bb2ace50c3aa85ad1dd3 -->
<!-- inspected computer_management 20 light b11436ab2ad5e6cf70652a30c41c7967cd8a436f47c4859fee2b2ff4f4ceaf43 -->
<!-- inspected computer_management 20 dark f04dd12120212efed668eb25b1e890262bc1843760a5e4130fc91c0286e5149e -->
<!-- inspected computer_management 24 light 0047dbecfed8b7b791554cb4bbc8d638947cbec910cfd3dd873575df7d316ac8 -->
<!-- inspected computer_management 24 dark a22bbf073089cbf1bcc59e6aea5d5bd3c585b425312438084c6a4f6f8a6ce1ee -->
<!-- inspected control_panel 20 light 54a2f68d7d009dc029663473be76f9d9cb5a6d451cbc26aeb9cc0098b1ce53cd -->
<!-- inspected control_panel 20 dark e339c4c78e554673b2f9d4ce60a2bbac6113935b2ef05100546f18729a19d34c -->
<!-- inspected control_panel 24 light 9940d07f55c5e79139742aab72a4924362078e58fe62ccacab5f8066fab762ca -->
<!-- inspected control_panel 24 dark 16b3da095afbfb6ba77f2641fd9a879b7bf7e434dce0a28f04f5d71ae52246de -->
<!-- inspected device_camera 20 light f7b0046c01b7fddf0610f8e3eecd8bb1de966d400ff22e3442100ded023a36ad -->
<!-- inspected device_camera 20 dark a1b4582fd43c723b55dc97da4556ac737d99288c761fd8bb4907da821a87d9c8 -->
<!-- inspected device_camera 24 light 415b38e388e92a7f87ac3742e0d0d46b14cb3ae59ddda7d0cb77b70a6385f872 -->
<!-- inspected device_camera 24 dark 009fbf21d7ab17ea549c7d440d79cc0fd6b92cee9e58050667dbb57a650ad191 -->
<!-- inspected device_generic 20 light e505d973cb1efe36555f9d68b2fcff05f11eb46816b474e4c4459170cb1f9b61 -->
<!-- inspected device_generic 20 dark 1c159ac19e44f86ac238c83dd15c5f15fad5363e5a5abbd940eb4e8293855362 -->
<!-- inspected device_generic 24 light 270f115ca1b5cbeff12007dc1f46de4af3485bf088338d6abce7d5bf7270658a -->
<!-- inspected device_generic 24 dark 954c4a675f640d691380d739296f62e6bf4c37aca7bcaa3fa9624260aed2c9fe -->
<!-- inspected device_keyboard 20 light 43b11ada77c8797eb4c206674293cb0383cf6ea7cfb843f1d28278f3b7284754 -->
<!-- inspected device_keyboard 20 dark 07a867d1755d08e8f67a0b6b5bba909dd092a62f3a0a832ef13568f7fb2cf5b3 -->
<!-- inspected device_keyboard 24 light 6ecd941a07f4d2514a646820bc01e7d9c7896b911cb3afd7b496c88a0fad3128 -->
<!-- inspected device_keyboard 24 dark d47a51e4a3fb196294e84fb33d875215f4106b07e94f70f89b4bffa0a612059c -->
<!-- inspected device_manager 20 light 6ee614051e781f99906d58c3aaef3e96b24bb835ac7982ef6f347ef260cb443c -->
<!-- inspected device_manager 20 dark 30f03ba7a1b402a8fb88c99c94186b1761834eb1aa83a5c1d7f3ac2e08e1423b -->
<!-- inspected device_manager 24 light d3d7260b3ff07960846ae88a586de8cdf5647992936ad2c2b1acb16a3c883ec0 -->
<!-- inspected device_manager 24 dark c2b0828cc1296b8d40b5a4e1938d4e76b82ed6569167562efaabfaf69c9ff641 -->
<!-- inspected device_mouse 20 light 14db7bbb15f3aa51ce7d9751c715a1c2e2834cd1adfdbb1afc7f2424d0b7e8c4 -->
<!-- inspected device_mouse 20 dark 9e1024f1c6da1b813d65cb9f60459b2e4b6dcbd0bfd37503e536092ac86385e8 -->
<!-- inspected device_mouse 24 light ca7d8c599f68f1678c9a7f290cd8f7e8f0c4629ada6ecc36c0eb448be247e003 -->
<!-- inspected device_mouse 24 dark a97b90af92c6496a840c026bf24f7785a8fc4453543eb0762c4bc2a509de24b8 -->
<!-- inspected device_printer 20 light 9b8dc49b558b7687a02e0639097e1db687395435d5fa611e7d457162d6622cbd -->
<!-- inspected device_printer 20 dark d93f065b55c0e99d16f1e79e8cca70c0fd44ec4768a4d5dee40e3b5bb055ca6e -->
<!-- inspected device_printer 24 light 3f51089ee1df81793e9d127c01e1629e16b0256095b6b744a929afcf0ee22130 -->
<!-- inspected device_printer 24 dark 418f7129b408b871d943f0968a5d9b7d7991d9edfd933b0a542bab2f96b9be17 -->
<!-- inspected device_scanner 20 light fae8a50c307ced37d6fc3310f2360a75e2d4df28bfddede8a4f1bce809f4b0da -->
<!-- inspected device_scanner 20 dark c54baad459801230f94894c4b4fddb945df0f94957e10c26e6fdfe1ff5b222c1 -->
<!-- inspected device_scanner 24 light 404d71f4794eaaaccd8a572b794737478125e135983bb000814efd258712a1a6 -->
<!-- inspected device_scanner 24 dark 37b6e0b40c9a019e70888dc8d98a9f7d79413023e38a463880fb0701b595ac20 -->
<!-- inspected device_speakers 20 light 783f26832c8f5321b77132497c6b46ec4fdc1a88becb2aa29b15a9a9cf376e76 -->
<!-- inspected device_speakers 20 dark 04c9d1f404f68bbe345f577dad9a4d725cfe4cda5bb78e6c692d9608819c3c36 -->
<!-- inspected device_speakers 24 light 770e1396bf5adeb9858c5c78eaecf32eef1e05c89036bee764f466ebb9774408 -->
<!-- inspected device_speakers 24 dark a85e2ec1be11a1cbc52ab86c642e6037fb6cce2aac109c1c5696bea5838d0893 -->
<!-- inspected disk_management 20 light 2c8bccf949b299e411f5478895b6a4867ad383e8acbeeaedfbdc9fc302f2b2c3 -->
<!-- inspected disk_management 20 dark d2b1388fff85b8cdb19ccd32bc32843f1d7fe64f5a0af51386724bdf60638973 -->
<!-- inspected disk_management 24 light 42402e93ced8b885a2f83b4f9ebca947efa3edd7f2345c876070b2d63aa2a133 -->
<!-- inspected disk_management 24 dark 48def587a1e3f923f49063db77f552a2c84034e25c8fc8b3a6d48b0f3a52d170 -->
<!-- inspected dll_default 20 light 23aec9afce743b159d48cc4833c0d0fc1bc0e2148f440b1d58692f4dae9046d2 -->
<!-- inspected dll_default 20 dark ebb2239efcbc1c20baf4dacdb259768ed2b3eded792760e4f1eeb2054eafad78 -->
<!-- inspected dll_default 24 light b17ebc578a84f86a4fa8251fc3879b4632b42e641b68ed505210ae7bccb41fe7 -->
<!-- inspected dll_default 24 dark f167486b6bbdb174a9c7a0f4f72d85d58592e96b59b02f827d1b3bcef68cb42d -->
<!-- inspected drive_fixed 20 light b3f67c59634a05dc8bd37b89c25aa92fe236a0d1d2b3aefb649be295f6ae6285 -->
<!-- inspected drive_fixed 20 dark 4b0cec2a8b6faf6ddc5dfa0d798a1b0aa36b0a998f594bf03d989680db76c2f3 -->
<!-- inspected drive_fixed 24 light 47b30d21df5de9a38fbbbea476a3c9f1fa771a4e3d823c8ba1b7e878e02d3364 -->
<!-- inspected drive_fixed 24 dark 4bdf08364d8463f0f3d5cd6bd229adbffb6adcdf0a9db3415bca1e2bf2c56c15 -->
<!-- inspected drive_network 20 light f548345c55fbd6aa001c64f0898d58cb21c395b88e8073179e3757629212ebf8 -->
<!-- inspected drive_network 20 dark a87117e85de2b7cf2edc0aacaae4edabdd18ac4812182dced60f75dd1e87f22e -->
<!-- inspected drive_network 24 light 1e5516ae6bd43a4ed046391aab9ee18e61c7aa3afced8b2460545f60fae7e989 -->
<!-- inspected drive_network 24 dark 48eaf4863ddaaeabd3fab0fd93408745b5d9a83bce5b97863bfaef22bc11ffa4 -->
<!-- inspected drive_optical 20 light 44c47d0f4ea93a223c6c1c930083cfba44fc1314003fc7eb4d95f2dec75fd0d1 -->
<!-- inspected drive_optical 20 dark 4470aed078df435255b35e6da60bc76554a4f1044689297cbc170d41f5a41cef -->
<!-- inspected drive_optical 24 light 7e4183881a07884eb83fb6da8195a996857cdae91d46b6e8d7ff4b790abcb577 -->
<!-- inspected drive_optical 24 dark 6c3e2f46725f98e7136770061400c510fe98b9c58a59eb0da8eefff13c1984f8 -->
<!-- inspected drive_removable 20 light 3c936fa518ef760ae36bb529ccf717b192bc70d94e0db5fdd28bcabfe8d36796 -->
<!-- inspected drive_removable 20 dark 514e9496804351c3d38718f57217e8a3e49c77716692983dc6a6388cfe2bd1d1 -->
<!-- inspected drive_removable 24 light fa00260c4a3dd8b553c97ce1776979f8052570c28c2a5713c959b43f8302fc5f -->
<!-- inspected drive_removable 24 dark 2c653246d6570e5769a63b82d7b345dae6c971f2c035423e4663047dae1da1be -->
<!-- inspected drive_system 20 light 4550769d48e6e4d8ccd9d15d901f389691fe8247a682000c4c6df1cbba24d42a -->
<!-- inspected drive_system 20 dark 049cd2ce7cdbb09d67bb985c8d948e9e95d20954f09c4d371e5ea8efbd69d5d2 -->
<!-- inspected drive_system 24 light 3f3c109ff0711d7550437c1ee77a7b013dabf5f7f3d4da31acb6b08b95e7f61c -->
<!-- inspected drive_system 24 dark ffc0f148f4f4da26d7dd1b8b89901b8f638ec5c75958d85f0a5926952523c3b7 -->
<!-- inspected event_viewer 20 light 1c15cb656a905518f7ce1450abc60c690db87d61cb5c1b8d5df0f91fab6b58c2 -->
<!-- inspected event_viewer 20 dark 637b12efe81d6979ef200e07f9e49d30eb4cfc702b16a499fb3af7a2a9dc9a50 -->
<!-- inspected event_viewer 24 light a6a71e7904717753586ed900f40e212e0d3e067bc3cd345f57e62573cd1c0409 -->
<!-- inspected event_viewer 24 dark e97db9f169abfc09840d9fdf5f38f32af7033bd1815ae2ecdb27fa7f1f02ef8d -->
<!-- inspected exe_default 20 light 48fddcf8f5fe1a0ac1e85add77a3bd3d1e126ad774ed61dc12a94b5c6c8f43df -->
<!-- inspected exe_default 20 dark c647bdaaf7b9a54c1e45a23487c1b1ecce23a8bc2839e0b8b044bf12a0f850fa -->
<!-- inspected exe_default 24 light 530f957abb8f7623119efb869627333db3f5ad6e6b124cfb2f455adaa6457a9e -->
<!-- inspected exe_default 24 dark 15f06fb75f3542bd4971828ed0bc239f12bb5e1f3906b57378d498dcbbf254bc -->
<!-- inspected file_archive 20 light bd8778eb171e2287fab4f6844b6be92b3345a68aec957602b5f7a75cf7447e78 -->
<!-- inspected file_archive 20 dark 2a320d4bcae3108bcf7f92f5411c3d3ed54a9dad07d55f29f72d1ac2907fb704 -->
<!-- inspected file_archive 24 light 19ff1a663498cb50536ab906e8511388e81955ecd6b9a4bcd685283a2f6e4768 -->
<!-- inspected file_archive 24 dark c9555f1e85eeeb7e878f39ee7f2b00e853ac6c3605cee876356f907061605f24 -->
<!-- inspected file_audio 20 light 9f328b2c28f8842b5a75868a514a452bbb91917cda558418d5e7e8b088a4dd12 -->
<!-- inspected file_audio 20 dark 8c3758c2bdd2dcf9884cdcde8bb6ea2e06467990edcb1a8558cc5d2e5e0debdb -->
<!-- inspected file_audio 24 light e251e9f6fa97f7a273f3df57797357c60ddaa3133f6e4eb5542bc1ac7f7e485f -->
<!-- inspected file_audio 24 dark 127bd325f096dba1824361a71c89cb4de5a010136663c9a4904c29e92710c9ad -->
<!-- inspected file_calendar 20 light abda093482f31f1f0c1ab0d347390e0b4119b73e76e6e41c68c6bde00da9e4bc -->
<!-- inspected file_calendar 20 dark 73226e4f61903014b9ff24617ebb55425799859b54ba56e5d4213f7097156a37 -->
<!-- inspected file_calendar 24 light e2f801b76a58c8020db3353986c753ac9edaceeb70c0ff49f214ecf2e2f8ef6f -->
<!-- inspected file_calendar 24 dark 53ac8b192ffef15a54dd099de11a1fb9bbd63a58a48c64532c8159914d20d084 -->
<!-- inspected file_code 20 light 3bd6164a5135d020e126917cc28fd29ff87c5c26e0d87484c03e9254bd8fd1ef -->
<!-- inspected file_code 20 dark 528bc1ad58cece76417a6c4708d25c0475d34b471359d778763a03582d541de1 -->
<!-- inspected file_code 24 light a44f739b72a1e26302cd641796c7b692dcdb5ac41d21aaf2249aa7eae6218b83 -->
<!-- inspected file_code 24 dark ab1de5cb260a57cec4446ac06a51cb3c123632e60df828f14b677ce63cf4f75f -->
<!-- inspected file_default 20 light d788b27a211d3976ecbdae6df2446db10c7353a48cd811b4fd6f0d91b20278fb -->
<!-- inspected file_default 20 dark 0386d0bc90cc219305f7a6a94710465986ab7bb1fff00948b85565f8f5fe073e -->
<!-- inspected file_default 24 light c31968858c3a34287ab82c4662bd3269ab186faca33c1ece5b11a93ab17c7d63 -->
<!-- inspected file_default 24 dark 0ad0b079ecc6be34300d5b3a613de9e7201d5e0af12d9eeaa542302a8144c944 -->
<!-- inspected file_disk_image 20 light 6cf1dacd4d0f44bfc36fa18bdb3333e170828597f92b84acceece084f26a0437 -->
<!-- inspected file_disk_image 20 dark 208e6156ecdad7d8eb5c83fb2e115869065e8c8d591be4a7d7518b2eb3c2e589 -->
<!-- inspected file_disk_image 24 light 9dba06b115bc7b0c64ca9205f73da1475c719d3c78ce32be1b16b687e227f5a9 -->
<!-- inspected file_disk_image 24 dark 53743a10310c6fab7f2987f0208768edd059f89ff3c27ad433cd5bbdc1abcd2a -->
<!-- inspected file_document 20 light 0bc745dac6b9a595a51a099bfcedfeb223847852d1f1e64a6fcbf0ef28392ed1 -->
<!-- inspected file_document 20 dark ba3328dca0259b1f5fe82d69206386af7029561b8d0819d2600dd31053335618 -->
<!-- inspected file_document 24 light 7efd712b3117bf57f0ccdd05d4cb63f3416329777e705d12d539bfc251702883 -->
<!-- inspected file_document 24 dark 1fcb40ce705b9ce27240bf8fe6d2d5c29083c887f68400f9909a2fc79620c286 -->
<!-- inspected file_email 20 light 6d11de55686ce63cab9897d62e78a0b2619464d56caeb27ce59242c20494746b -->
<!-- inspected file_email 20 dark b79a6e7915018d83cc9bd121461330c1c57f3764c18fbec4ab57dcd36a35b1c4 -->
<!-- inspected file_email 24 light 2af1d7c871e21d529bca0f167ea2d8e07639767142db72915ceb5d5bae823de4 -->
<!-- inspected file_email 24 dark 294e0aa30557a068b3e928a2958df6fbcdb9ecc1412d257e3f4e074e1f1b78fe -->
<!-- inspected file_explorer 20 light 80d4efa90cf0e8cd6afb54e28cc34ea72e8998b4d7bc8f7c9b59d07e550d7b5d -->
<!-- inspected file_explorer 20 dark 3d9a10718cf564e7630865da5a47998cbe40210e780c062f7e2e961bc02d764c -->
<!-- inspected file_explorer 24 light 673ffc5b811db32c887ba2bee2412b2985c2b9e7686b528d5e1f989898bd3455 -->
<!-- inspected file_explorer 24 dark 00b1179d5fcf5f2afcd6b0e22175b462425f74702ab0df0dac37c448030f8ef0 -->
<!-- inspected file_font 20 light 39e4e3890beb7d9892215cb050e57c5425c48d44fc8bed9d8f840be78504d0a0 -->
<!-- inspected file_font 20 dark 93e93f1e12116fc5c7cb6dbc53e99ae80e27658a257820f71a570148715aae87 -->
<!-- inspected file_font 24 light 0c7a773679ba27e6ab96935bfde5d1f7230b4180d8e8a141f9f838af595162b1 -->
<!-- inspected file_font 24 dark 338c8954705034678d100d36c02d0c85d0cfe40cf0990cd0e10fc96ab81c87ac -->
<!-- inspected file_image 20 light 906ebbad54a593f699fa42c61c7cf8eeb69ca6a7001c268053c9fa8ae689c836 -->
<!-- inspected file_image 20 dark c1a645b5981b1bf67833e69728dff1eae46977561ff623b8b392162a0239dd92 -->
<!-- inspected file_image 24 light dba522a88a1c185da5effe35154fa0ce6723be41984c4ebde6b3443a5e2d9303 -->
<!-- inspected file_image 24 dark 510125d34849f3e4cd9d94f6556f673f60c203752448aeae0cc6b8523fc9fd8d -->
<!-- inspected file_package 20 light 73f80294c6e4d71061995ced18fdb4fe164d68db9974d07a9f5dd377797e2a5f -->
<!-- inspected file_package 20 dark e12ffdc9b6fa3cba69cea09e5a7dfcffa6df24495e12dfe0a1f9a4d95baf24cb -->
<!-- inspected file_package 24 light 12993e98fad461c7d07af54145e0c45d5a02132363a25b7e2aedb83f6ebc700a -->
<!-- inspected file_package 24 dark 96493eedf11ef9c89abff1cd2d88bfe2a3be08505b144001a02cff2ca71355cb -->
<!-- inspected file_pdf 20 light 6de72ba4ec5a156fdc68dc6582ad5e2d6c84ec5eb7681c8661dd019066329570 -->
<!-- inspected file_pdf 20 dark aae64693bae0e2b66166f7c365e47d893229d56182d07ce6818ca73af6126f03 -->
<!-- inspected file_pdf 24 light 4c32fe28af4c6ca0ec2aad85b5570579a1b518ff1d1edf7af63bb046ca41f27e -->
<!-- inspected file_pdf 24 dark aa5d91de85f3e037c18e10dbff7f0959172db658132933fb6cd9020715db123a -->
<!-- inspected file_recovery 20 light 817c94682b1c13b050c4707f24568a0e5b8d63d788b00e4ed2b0333ca221b724 -->
<!-- inspected file_recovery 20 dark 1529421ede634b5ce8ae205d796473b4315c210bdb298d8d3f3a674f8b9c6f9f -->
<!-- inspected file_recovery 24 light d947504283be714010b4610b021fa53dcd4bca88a8420d3b6f29e7d5fd8d4891 -->
<!-- inspected file_recovery 24 dark cd9dc8962f098de7aac727db1d0d09c3e8c1ee9ce3b11067459b9248b53d98e9 -->
<!-- inspected file_video 20 light 203bf249d14c970056ba69dbabb765fea0ef9881694b6ef668f9c5213c54775e -->
<!-- inspected file_video 20 dark 985a5ef38ef4a74640da3bedcbe1f93f47590d9a7afbf14ccd6584eb37ea45fc -->
<!-- inspected file_video 24 light 919fc8607bfc74c3007ee0367e1a423b92cc3630f4591c83377b3a16d197057f -->
<!-- inspected file_video 24 dark 493e727009cae285c0562e1140d04d4570ea6c6ad1a579d593afc14e9c2fc1fb -->
<!-- inspected folder_closed 20 light d391e6d39affef37c2d9e3ad6ce25d84a619d7be246d95acc3c3da1d69ed6c88 -->
<!-- inspected folder_closed 20 dark adb7b2dbf99444ef5b44d2e88a517724e4f40bba790cddd1cce60c42846cdb38 -->
<!-- inspected folder_closed 24 light ea8ef2c0feddde53eac5b4c567ff7c6da4cdcdc69934a3fe2c9900fe0f0f6f1f -->
<!-- inspected folder_closed 24 dark 2538822e33e8f91573800a87823c991142f9bc1438505d7483a6552ad610eb8f -->
<!-- inspected folder_desktop 20 light abba13dfe1f8170d056330d9d3c83b57a3337b6100a54f4340f25404f0742704 -->
<!-- inspected folder_desktop 20 dark b88b6f6179182cf1adf91412ffbc4fc20f1c7640f4ac7ea893fe8d0d4eea75e9 -->
<!-- inspected folder_desktop 24 light efd5a1066cbe2ef14804284eecd9597b41ee86fb8cfa1c104b38fcf2b0a92e25 -->
<!-- inspected folder_desktop 24 dark d6134e60fbe7a00bf208b34d1cf859e71b3fc0164ca41c04d1fb5db1592708c5 -->
<!-- inspected folder_documents 20 light db879f2310f95256c907fa30304ed034139341a5d8bc2c90d6aab491b8b1fe80 -->
<!-- inspected folder_documents 20 dark 3140dba2df582b30cb6676e3f5c3b1052d2a438be2181ef4ac1ffd96354e0b42 -->
<!-- inspected folder_documents 24 light c63d4431e18e18d47fc01e7eba966f9b1441bd2ff2ff3b01e89db220e8599a3b -->
<!-- inspected folder_documents 24 dark 40ea23c9e5bd7f95df8a7ff88e4c56e7731bfa901d09417d2aaf0883626b6079 -->
<!-- inspected folder_downloads 20 light 468a2ba1649e7f7983ec7a35f7e1713411f801e616a6bc50c1cb47d07040486a -->
<!-- inspected folder_downloads 20 dark 9cb6a2de944623ce9c173c209d099366529b7da68ef26799a1ce746662cd735d -->
<!-- inspected folder_downloads 24 light 5003d97f7f76677de4094eba511beaff31dbaa3150b2acc1ed39e1dab0bfbe6b -->
<!-- inspected folder_downloads 24 dark fc3a08e924df4d7b5ad6d3e2643cbf962dbb97e393d5a087f7af2a7edbca1366 -->
<!-- inspected folder_libraries 20 light 36e393db5bfaf64130fea21f3b8785b804f2035d4e1bac9ecdc486b0ee22aebf -->
<!-- inspected folder_libraries 20 dark 17590470b64eaa78236797f7875561f59acdeb9ef604dc42792cfb462e90f5cf -->
<!-- inspected folder_libraries 24 light b1b67e91d2e7dce8cc1d4c11a993afa9d6f462ead7b21ef3a8e6194bfa7b9d27 -->
<!-- inspected folder_libraries 24 dark 823ea40ef3150968c3366468627910dab18fcecae29949b82e58afe120f1e129 -->
<!-- inspected folder_music 20 light 660f97e3cc5abe36a150e16830a9e88149d35d9232982afc8bd9535da9ebe011 -->
<!-- inspected folder_music 20 dark d37c85cfabe96ea710e3195251c6dcc801613ba73cc6cbda1f4dfee92bd0eaed -->
<!-- inspected folder_music 24 light 97081c843011f6aefb61b918514794f4e1acbcca9660d4edb6e71f55808f48d3 -->
<!-- inspected folder_music 24 dark 023cfe343ea655bb0cf92bf350a2c3a1b1c542ccc9ec1e5bd82332ef7cea95b0 -->
<!-- inspected folder_open 20 light 29f1f889d13b62c247c9b86b0e2fd69140bcfbdc7f19aaaf9b7ea7b8f8c5f8c6 -->
<!-- inspected folder_open 20 dark 1053f7ccbdef754dccae37c85b487db25f25ea142967f00f8badc0f6742e1edc -->
<!-- inspected folder_open 24 light cba31b17d5978185984167ae73ee3cdc7d75916548c1516a0eeb9e6216f711d4 -->
<!-- inspected folder_open 24 dark 4feb083ed5925c0615ad9bf08841b8b28d860b2d383eaaefeb19b0b42ea00af6 -->
<!-- inspected folder_pictures 20 light 142a3ee9032dbb58851d77439c7063ec2e39e859a2b9e9d41b4ddd43a9650bcf -->
<!-- inspected folder_pictures 20 dark 61c140641d0836c540e0285efdac510eb958c32713d03fd2a1f18ca3a72addbb -->
<!-- inspected folder_pictures 24 light 7040d2250b5d02c0f04cd308173cbeed4a6d4bd3b26278236273a3c6d8c734b4 -->
<!-- inspected folder_pictures 24 dark 6f5841e2a0e5dfb3bd8d1ea8249652c272498f8cc7a448cdb4cbfcee2da4b45f -->
<!-- inspected folder_screenshots 20 light c88479b40b28cf238032109543178f3468c295fd15ce758ee46f7f6e399e7282 -->
<!-- inspected folder_screenshots 20 dark 1a2647a379e8d38b9da6e4d144755050b888d93918fd28ca411c1dadbc9ab879 -->
<!-- inspected folder_screenshots 24 light 306b45c68045bc32a8a157fed58f350b7de35b9506b52db947b6b1b8710d6e9e -->
<!-- inspected folder_screenshots 24 dark 1beee69e9e23728827fa9a6e16ae40c7f29990780285879515410186d3a4a984 -->
<!-- inspected folder_videos 20 light c6fb2d9c159458a8d891b0825ad988110132b7589ae43382558fdf2d5d98b987 -->
<!-- inspected folder_videos 20 dark 3458a39bd3659bb8b54054879e3c716c79adb8ac9a2f10721953c138467b04ba -->
<!-- inspected folder_videos 24 light 164cfb8075e5e6b19e89634c2e41f187deddc228d011b05474363ef58afebe00 -->
<!-- inspected folder_videos 24 dark 0823014d54affa47604a739307fd77952fe098dffd3a57851cd18c994ef22045 -->
<!-- inspected gallery 20 light c605917cf2e08b5a86911ee371580b9b65f88604c6db34ab36ac631eae587072 -->
<!-- inspected gallery 20 dark a9d0e6bec9ab8299377c43b2b834312aa705c506844df208225e87dc7fdcedae -->
<!-- inspected gallery 24 light c170166f26d131d7454ca98576b6abd702423e105ff417e89393ede3e9a0b1a4 -->
<!-- inspected gallery 24 dark 2c3e37b4fcbfc4cbb5d821292641b0657a12ff56395bc711b18810dba9371573 -->
<!-- inspected home 20 light 69cb8f0e916831f14de8b01df4c70c419ef43a16769fed6dcbdaa933050fc757 -->
<!-- inspected home 20 dark 5e3f355349a64adefb73973525faf86655d12129aca53882e54108d0e6ee9ac8 -->
<!-- inspected home 24 light 915665abee0fc3d238c3cbbe0f261a1644e9f64e3e3dca43ee3d1eabb30dddea -->
<!-- inspected home 24 dark 1fb26bb15556a87e66ab185b4e5217f77252de25ebeea70702d89952422a8e9b -->
<!-- inspected installer 20 light 62ea7dac930ffda4e3b00740991ed1fba26c662fe5628049bdbe907814f7c604 -->
<!-- inspected installer 20 dark 430ed2d55118502b1cc01558a2cae3a09a7e1eafe288133655a90b67990a0486 -->
<!-- inspected installer 24 light e2ff5123ac69aed64ddb539a1ac91acf403698a20d21213e3dbe5b1f2f302da5 -->
<!-- inspected installer 24 dark 6b1a8bac0e7e8f9de6c0300872ed235d840a36c698e55746bea4ed92f90ecde6 -->
<!-- inspected live_captions 20 light 9f939cb9c4d2d08c332add24cb24d44e981ea313f87fda3bca327bf224360e63 -->
<!-- inspected live_captions 20 dark cc941c0d3fe7c5e66a3c687a59bd0d0ca21bedb7f10f0d6b30ab1b6817060ab2 -->
<!-- inspected live_captions 24 light 70f9737d7c02da86eb076e9f8409221cd70aa2f499a559506fa9ffd24a4630b6 -->
<!-- inspected live_captions 24 dark 5dab329e7dafccdbca558555d031d561f685799259af01e77d633a3c6b09f613 -->
<!-- inspected narrator 20 light 8d286d0f46e2dc7cc9665de42fb14c1c41f87f9e6cbc59b80e585814aedeecf4 -->
<!-- inspected narrator 20 dark e404d3c4f23fde6fb1efb9b443d5eaf3990a0c394e34901451f7346b8138342a -->
<!-- inspected narrator 24 light 2a4f40746640c2f28c1e6e3acf64da1aa51ef8710470630f41a01476e4871f80 -->
<!-- inspected narrator 24 dark 2cefafad309cdc6abc4c3fd61dbabd33904eb31d4646a559015bc3c22d80e01d -->
<!-- inspected network 20 light f5f8fe6c2d90181252910c868905d158150f7b27447be17f75f54f2dae73f9f1 -->
<!-- inspected network 20 dark 28dd727096703cc3c063ddf9ee281306baab3d662ff42a0a7ab46e841da09922 -->
<!-- inspected network 24 light 444d5847467b9b8cf3e096a1bde8cfcb5e2667c662231b5542ec6cb2a580c29d -->
<!-- inspected network 24 dark 1a8d99117ce564e1e699445aebd78d1d8393ac599dffce681d6c6d4ce1d18e61 -->
<!-- inspected network_computer 20 light 8c0c19620ce3495d048912a659a78cfbc61223159ee944120bad44d2332240a6 -->
<!-- inspected network_computer 20 dark 1ca69a98b5181b8965f12e9384aeb3e99ec0531b4653bc651346a0a8b1300baa -->
<!-- inspected network_computer 24 light c5bfd85c5de93f6651b83af27423ce527fc2dde37301bb98d1b81549625814fe -->
<!-- inspected network_computer 24 dark b06376e45f8ba72ada7218256c27f186be3e86308c8f84a45ad7a4da70f88a50 -->
<!-- inspected network_share 20 light f416d7948affb37b273299f42693970d02588545db5a89f0cb29be4eb4e4abc6 -->
<!-- inspected network_share 20 dark 0e876988d88278c59ade7f0b01594dd116c48dd2de1cc0e9fc6969ab75ef0b09 -->
<!-- inspected network_share 24 light 4c8cfeea58473a962e5da0e5f20ec2bd4117c945d9eb933d3ea4996266844a9b -->
<!-- inspected network_share 24 dark 01a2d33bc35b591ea2274e1c267145d1da32dca0daf2f820699bc00e70afc1bf -->
<!-- inspected obbrowse 20 light c1486ab51fe4840486d5481fee257bb8b70cd8bb59e51df7dddefd5462051134 -->
<!-- inspected obbrowse 20 dark 49fc2862410bc44771bb667044d76161c655c880c33570205f42e09d7aa36c2b -->
<!-- inspected obbrowse 24 light 2484607b3e2ed6fff5ad7a732f3dab304e6c9f2a7642ff1b64951870a1f0b047 -->
<!-- inspected obbrowse 24 dark 6e498ad9e1148e487b16b526c69706ae8e2c5a3b195c154b99075add7fe92448 -->
<!-- inspected optimize_drives 20 light 9558fa05f9b9406ce57ffc63c24ecb545d5628ff9731e50f84261a770ae6f9e0 -->
<!-- inspected optimize_drives 20 dark 434956d3c202096ff737fdd25f5872aa171400b39f1bd6867d8dd677817ad5d3 -->
<!-- inspected optimize_drives 24 light 70966caf3b5e8bedf6144c1858931d4ad7cca2106ccf532c9c099e8e467b8093 -->
<!-- inspected optimize_drives 24 dark 2f8e69bfdd76273a8776cadc4bd2845d742f066440bd208da2380a5252593d09 -->
<!-- inspected recycle_bin_empty 20 light 31e990c8c9370b37310163964dca4ac1d6b2d0b47a392bef8400a59e480ae202 -->
<!-- inspected recycle_bin_empty 20 dark b8f8ab42ed5883ee88d2e682da01e27ca408ee7e02869826dc6a37bb59deb158 -->
<!-- inspected recycle_bin_empty 24 light 8e8575987004caef735b074cb65634d7488cfc4f0cad90360ea1791cda1612cb -->
<!-- inspected recycle_bin_empty 24 dark 9123da4e77ce5422e08b7c8d5e8cd5c162c92223c26f8e4d9bd714731e7cbb13 -->
<!-- inspected recycle_bin_full 20 light a4c950514c5ea459ba8a455d36d0a75252e1dfdc11890879c9c674c87c34e0f1 -->
<!-- inspected recycle_bin_full 20 dark fdd643003cd20909e724225516a4cd80a5c624a3b39fb2ba92a116ab02f5f92b -->
<!-- inspected recycle_bin_full 24 light 8fabe2fc8e1208d77877fc3596e7fc409c28cc45730b1d73a87116a6713f3f94 -->
<!-- inspected recycle_bin_full 24 dark 02a15f0f41abe8521482587f5d90eba3bcb5c06cdf026e89156ace8dd5ed71cb -->
<!-- inspected registry_editor 20 light 5cf70464bd253acb4298235445f9cf1af11b58afed462ea96598f88fc3962c7f -->
<!-- inspected registry_editor 20 dark 092fb9f7d92ce79d88271d8160895e8ba178d2b83a7dd2cb8bf38b6be9deb7e5 -->
<!-- inspected registry_editor 24 light dcbdf1708d61612fd36ac5904cb6f73fde2a40735380f26331be728c3ebba5db -->
<!-- inspected registry_editor 24 dark 8ccd346de618ea051258ea2392fb81cc22718fde107a2683bcc907056f8d2c02 -->
<!-- inspected resource_monitor 20 light 0f74585c62b7c1f6b956164f428f45bb72d84c8658b64ba45a44ffdac00ef5a0 -->
<!-- inspected resource_monitor 20 dark 583d574b7c9cbad4e74cec05149c894a63546d6fdf3e77268e0cb3bda8de7496 -->
<!-- inspected resource_monitor 24 light e0031bfd10788a8cc5fa4761a9760599015eca4a34f4eb4cd7b3c70a3005157d -->
<!-- inspected resource_monitor 24 dark e336f2be8c8e26de5e9b8c79e5dec0c0ab2357f1aae93c393aa72835569ebba6 -->
<!-- inspected security 20 light 230da5cb70cd7ab325944803975b115763415a3ab2c4a0fc02cd23e953b409ae -->
<!-- inspected security 20 dark 4659db73001600a71aae4930f37d21b7dc0d0506b8e8f5061ff4db08d185aa65 -->
<!-- inspected security 24 light 7fdbcba87c9b3be4936183146ef099211757a19cb4a8f95f2ee53691efe86372 -->
<!-- inspected security 24 dark a0500dc84c41923d37c610631b8bd18910edd922850d43376219ab0f668de75d -->
<!-- inspected services 20 light 2b71424c6e69579f8e2ba87cf3e8ef9f4345294f3a2359690a90c03939e4174e -->
<!-- inspected services 20 dark 78ee155c396d0536ff7bcd5bd5b4c7597b56a1eb90d35958deadbb6a63e12b53 -->
<!-- inspected services 24 light bef1ab0a17a5bfbcfb32d52dc9d8ea47e6bdaa65c8e704fd7b006b18722326d7 -->
<!-- inspected services 24 dark 3cf32ef8c99cbbe7d230a4c886702a6f5f0864b0ed2fc2dc992f19e55552b393 -->
<!-- inspected settings 20 light 85e2eef758acbf1f0065e936a4f8909a2247fa8f918b8dcb6181c77e0df9b757 -->
<!-- inspected settings 20 dark abfece7cc3547fe84c60f69367d92e01ec4f93cc4d521cb097faedbdea6ac689 -->
<!-- inspected settings 24 light 82ab25dedd5660a8647147191092b3d98a514c99007f6cfe051cf852e3a67815 -->
<!-- inspected settings 24 dark 1432f1ff4772e63ef8749e7a8fe492addddecddc65511e3471092cb2a2e635c8 -->
<!-- inspected settings_accessibility 20 light a5211ed76bed4f779775f01ef36e58767e6cc5dad6f9514c3d49989ef39ba896 -->
<!-- inspected settings_accessibility 20 dark 51a41ee9980d59823acfff0a65e41b0edb6d5478ad281f84ea3590e762588b30 -->
<!-- inspected settings_accessibility 24 light a85dc9110bc3f2c152abb10c9f062e11a161f46237ccf0569a58664e16dc5f40 -->
<!-- inspected settings_accessibility 24 dark 4d464854ce4949aeb34b3aed853e9fc15f21e564dc240fcb19e2dde13059b604 -->
<!-- inspected settings_accounts 20 light 9a57281f338146e7c903f411fbd1fc5283552b64dca4a94287bd921fee9e79f6 -->
<!-- inspected settings_accounts 20 dark 15a577fd4dd4066dcd54c533215f1cd3b6307b386c2eaea91ad7b8f5d51bc1ff -->
<!-- inspected settings_accounts 24 light ad439210d92c6ad7b42b8e565ad9ea70c3edd09579d4f9aac41934f80f6a4627 -->
<!-- inspected settings_accounts 24 dark 440327ef29acdcbe7a3101e0f8475c5e4ab59cd591e7fe0c0e302f3f68bf850a -->
<!-- inspected settings_apps 20 light 48d596c7e898a2c0e3e96d1cb24975f3970fee2b2175766e843961c2ae4f2849 -->
<!-- inspected settings_apps 20 dark ebb576727f0cc84e801c9b9a982b2994c6f90cfd7f1de02f2b6e33e3fcadc72e -->
<!-- inspected settings_apps 24 light f9adbc1b3053423faec3fe9e3241e1569db4cb665f8d3579de4695eb01547db9 -->
<!-- inspected settings_apps 24 dark 04ee82ce5d496dea393224eb91c7cbcda4cb7a491ae73f5fe437d3ad087e830d -->
<!-- inspected settings_devices 20 light 260353a833b83bda7c0e05d1687ab03608f0dc1bff41c64f341f7ff888740b05 -->
<!-- inspected settings_devices 20 dark 0e1444e298cf9a81af30470fa24d7687f4898c8219488dcc76f50c98b0cc3def -->
<!-- inspected settings_devices 24 light 403cc5368f4e38ee55a51ec25b68c15bf1e8bbebbb56829627cd97cfe2cba3bc -->
<!-- inspected settings_devices 24 dark de2e96e9992cadca38a5e2b6506e4f3152739b9a8cb2f891e589c26e9c45b689 -->
<!-- inspected settings_gaming 20 light 0c6a99f45c523410d14ff25096533c7f176d805b682e7b8b0511adcfe96e3129 -->
<!-- inspected settings_gaming 20 dark 67d53a1842bb2f3b6fd92f235ed0af5639a2bb938ac2d090681227c51f9acc12 -->
<!-- inspected settings_gaming 24 light 8e52d868149fb031bc855881b22a5d6438e7a69e1b1b079ca2cd9e04172bd17c -->
<!-- inspected settings_gaming 24 dark 829ca03489ce5a17773c6b42324195d42347cab5c229ad8776e6077e69528b3b -->
<!-- inspected settings_network 20 light d94d5a2b16871999e0a227bc7a2c5968f134e1f87daab86a3eaab4bdad9648bf -->
<!-- inspected settings_network 20 dark a592aba5b0a35496faad5e2dddbc75ce59306b1cfb0035d6021cb9a0c2f93696 -->
<!-- inspected settings_network 24 light 81820373d45b48787e6e067a810006ee959d14db7b768e5bb548c45dab7bbabf -->
<!-- inspected settings_network 24 dark 1df7b15895e4d72b2e685c5d111a6f79a324a32a3b5c58624662a8e569ab1450 -->
<!-- inspected settings_personalization 20 light 1850a196638b2db6d22b8bb1e370e2be149bebffdb24b24c9192433ac860f04d -->
<!-- inspected settings_personalization 20 dark 6633e6d66ca64c3da7e152b2fdef0adad4caed606e74fdb1ba42c8d06e8690f8 -->
<!-- inspected settings_personalization 24 light e6d3917b70c396a9fed3fb998343bb31d804a2abd718ce2c92ec460895b7fecb -->
<!-- inspected settings_personalization 24 dark 655f3a4fb2ec310df3ff984afb3f08f487b2e5a16f1f969ccb2796a17db9f91f -->
<!-- inspected settings_privacy_security 20 light 849b186347d4e8b8ccdbc9e303514fd2ac3e80bb57748b256a9a5455bb8d6e2b -->
<!-- inspected settings_privacy_security 20 dark 30ac97ab8d181f2cc7477bbf9ef72279be1e3290c5a08e03e8c0d5630141646c -->
<!-- inspected settings_privacy_security 24 light de66ee9ee04a85afef2f60708c7513367f7d14471484777cff2d82bfa1b52eb6 -->
<!-- inspected settings_privacy_security 24 dark f646e6681174cf27d787a42e32b55dfe8193b39124e3c4b99022163bd64d03b8 -->
<!-- inspected settings_system 20 light d069c3b6d1d6493d006429cace865cd00660e9eba712a2a2aa4aa22f6493edf2 -->
<!-- inspected settings_system 20 dark acb25ecacfad9654d8ae3724f0a4a834f09d866ef55f30d176073282ac0c0ddf -->
<!-- inspected settings_system 24 light 3ac5fbd13a32c9d19dfa172086e8d739ccba40dc2fe29f54e746d0bef01963e2 -->
<!-- inspected settings_system 24 dark 44e7481b3f39ade7ac7183201508077c9bc9dec296d4250cba71b4870b298da2 -->
<!-- inspected settings_time_language 20 light ace3bb3ece57be21a7f75f213422b9dea90a703de043194a35251783e0ce3583 -->
<!-- inspected settings_time_language 20 dark d27c7d9618c2ca3c030b41af0d6234e578994440014b1d39e13ce5703345af66 -->
<!-- inspected settings_time_language 24 light 0bbee09eb7333a44c14891c89bf8df6099e501d9ff4f909dae557193f22b16af -->
<!-- inspected settings_time_language 24 dark 40cfc2509571207cbfad86e84d8edefc8c121d0a00842db8d16c62865d4f67d7 -->
<!-- inspected settings_update 20 light 4e255de10584bef0089b14e8a96f85cbd63ae88605308f72a5392c53fdde2e43 -->
<!-- inspected settings_update 20 dark 861e1273d26d1461393c24222959c9fe5805213344af3d5bac9905a97b8652fc -->
<!-- inspected settings_update 24 light 7e2302175660e498f3a5c77b75f781d37943304e0d4c52e466a4f333a1387620 -->
<!-- inspected settings_update 24 dark 5586940388d563a8a4fdd9ba1b27857b7d8cf301957e63f408170cbd015e6873 -->
<!-- inspected snapshot_manager 20 light 346c502bcb470a4d13f1e1b03d09ab4b92d495df3011f666f6c677eabb322d23 -->
<!-- inspected snapshot_manager 20 dark 1d406dbc710b2f19e98a1937ed706c2b53b4dc238658972f99ae42bb2591dab5 -->
<!-- inspected snapshot_manager 24 light 5938024570d013623d3c70633d34e23576ab7229b93298bc4c4b086b4818d77c -->
<!-- inspected snapshot_manager 24 dark cb0a8acba5412643b1e2967076ac3195c266bcae8847d957faca4246f3888aee -->
<!-- inspected start 20 light 35f3477a7b921f4774c47a67f032bdcd0475f6a4f6e75ce0e1f69635c04011a7 -->
<!-- inspected start 20 dark 366b8e7315cd04f6ae8244882528ac53f77ce5c435f0481b494f240c13cdfc79 -->
<!-- inspected start 24 light 7d13c1ad955e76120fbd0b6afcdee8fc341b347f09902d979318f87766a6388f -->
<!-- inspected start 24 dark 04ab80794f4cfce9d5b6ac918f3422bc0a2ce18446a82dc4d069e9e4c29460ab -->
<!-- inspected store 20 light 80fcc245890d229382b1a400841af3baac10bdda970939daa9e80557ef8661dc -->
<!-- inspected store 20 dark d529b4993e03110cb834cfab3c46e9ec56df0fe6f68345532d04176c25cbadf2 -->
<!-- inspected store 24 light 46784bb060c73ebadd84d132d7f89026e9294c6c7ab44a040379c572c7f79fc2 -->
<!-- inspected store 24 dark 42149eb06ac52db1c5b32dbbcf67c8cb620b7f0b263b445571ad994401d6b3c0 -->
<!-- inspected system_information 20 light 7e9ca1cb9a6c24fac94b4ae155eb5406bafafe4e7346abbce7aea962d57a0f5e -->
<!-- inspected system_information 20 dark 43e726554813f74472f068a02d59f0a9f748ce5c0c6183a29a1f389e055ba1f3 -->
<!-- inspected system_information 24 light da3ee5bd1f4f2b7c86e716cfbaea31cee93bbb395cbf55354181799ef514cf89 -->
<!-- inspected system_information 24 dark 6b94bfb1a4c150a79a2ea12e797c7e2cd8cef3c7c256921cb5449e9099aee85d -->
<!-- inspected task_manager 20 light 22589e9eccadd3359a4fb652c1ad8c745ba93eeedb6ce49a42b513eb76f3be1a -->
<!-- inspected task_manager 20 dark 9f813aa1b8b004521b1e1b0a892dfe6df4b7ed9a9153ed4fd0fc4ae0b302f7da -->
<!-- inspected task_manager 24 light 2987b12d4aef40578aea47daef0beee188026047c70980d080238d4f4a52f1fb -->
<!-- inspected task_manager 24 dark 6a26a0b9593b9011782a08d14234b68b2997c85ea379b16c0bd65ae0525df587 -->
<!-- inspected task_scheduler 20 light d2fc8ab11bec44c95c43f0c83379a149f67803906346677e3ef2b414c2a71ad9 -->
<!-- inspected task_scheduler 20 dark 2a95564c9361443b6ff6cc55ca1527652f8450637fefc46b2da8bcb349a8722a -->
<!-- inspected task_scheduler 24 light 218293892f976b7296af09a3f9d61c2d0aa4592aed76b3baf2d535c8ea8b4d40 -->
<!-- inspected task_scheduler 24 dark 3fe244b12fbdff9b9d1eb86b5b3589c718739b46f9f4349ac58e6641523e296a -->
<!-- inspected terminal 20 light 05fe94b5135e13c70ec7c21012362abbc272e18c1804f055ae4c044dc00bf99f -->
<!-- inspected terminal 20 dark 77571af8e834456da9de7734b842376d12c1abbe5671273a24c756a24b531dd5 -->
<!-- inspected terminal 24 light 53617bb7ee5f019c4077674e3fe516a2775342da7738c56f868cf0eb4f6dc6e0 -->
<!-- inspected terminal 24 dark 0c3e3c2e82b848c07f4397754257b78abcdf3d6e363ca627e50a380b2cb2efd9 -->
<!-- inspected text_file 20 light 5169ba189a4bba817500b9f9575f775ef563f8c2db23c5f910fd71157ae36d18 -->
<!-- inspected text_file 20 dark 27be6506dbdb682e61ada7c683d0e2d49df05f1924e1359f374c89e896aa2bac -->
<!-- inspected text_file 24 light 16a06bea0a1e304bd37cfae385fd459ac29091bc47a7fba50cbe95652d3440e2 -->
<!-- inspected text_file 24 dark d75651ff4e598ea45448de3a40d95034dc515df7a241e7f3fb95675008267095 -->
<!-- inspected user_avatar_default 20 light ff3a88156e240555fec6dc5ba90bf08ad62638b87602e5eef95f19414b3456af -->
<!-- inspected user_avatar_default 20 dark 135c1f01a39e9b5f30760adbb9067ffa039b9d9233c53d1be5cbb74846705123 -->
<!-- inspected user_avatar_default 24 light e19e09b3997b94ce8523476353520ec76fc32d11d531b024c856a8a6e2984449 -->
<!-- inspected user_avatar_default 24 dark 772dd93cd4817cbbcdbcd2ddaa0daff8e2a96f4a09b85f4f40da6cd4258e58ee -->
<!-- inspected user_folder 20 light d74f30d7a48762ed406c8169163a3d62761f20fbc646bcdb2ddd9d735b6ddf00 -->
<!-- inspected user_folder 20 dark a0215a2cb508200df2084a6607899bc036f59a45117a1cdc10c9703d5784213b -->
<!-- inspected user_folder 24 light 276330a92e879b78a93fb7bb636f77763ab8b38ca03d1be68daca326afa1cbfb -->
<!-- inspected user_folder 24 dark 2eb4cf3b2183c8a10de5bed7e35111c034db45ec19a487bd966bbab385433463 -->
<!-- inspected voice_access 20 light 18e0c05a60ceddd729024bc09cf7037afcf44e972f1c06960ed5bbb8a9726e62 -->
<!-- inspected voice_access 20 dark 22ecf07e1c61cba43890f7e585ebc59ef24fe79bd6b584374347686bcf28184f -->
<!-- inspected voice_access 24 light 8d87df5eadd0dd3d92004495671e28c0eb0839ecdce921cc314103c82c03d296 -->
<!-- inspected voice_access 24 dark 861afcc8ab2234c10bab9645dfd07bf7948601fc29189c48eb01594664c6ddb2 -->
<!-- inspected widgets 20 light 4275b671addc2694ee3c71ceddd65ef9a2281b2fc5a721c87d78d10762781a63 -->
<!-- inspected widgets 20 dark af9a28cd5193a1380b4c82cd273bb1a94f56b5c7abdf9eb4181b12d1b1bc9317 -->
<!-- inspected widgets 24 light cf012474525eef0716c816195f03d251590d0bc4afbdf2d1358d1e6f310b3d02 -->
<!-- inspected widgets 24 dark 4ff194ba7d1aa9fa883a615a90aa01f7a32fd39b25982690e274a16ce3887102 -->
<!-- inspected windows_tools 20 light 4e5fe4a86ce4f00398c59de7cb3ce145372f0a77b8e12ef34413accd28e565c7 -->
<!-- inspected windows_tools 20 dark 2a34073e6e7a7bbbaada560aeeef3314c12a947730d9aac2afd540720ef0fad1 -->
<!-- inspected windows_tools 24 light b88d7532ce6c7c52c1dffc6bae11281911b4a63d4a4edef8a55dfb6dfec956ff -->
<!-- inspected windows_tools 24 dark e3d3d05ce5e3445d4bc93b3e0b13ce703077696a288cdfcf740a43f3626a4429 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
