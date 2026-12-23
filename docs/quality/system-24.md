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

Measurement SHA-256 `d85a08f18c99cc896ee649e3bb1af54c99acbba78541b1512a837cb3d17332ee`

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

<!-- inspected camera 20 light 0c592c504176250f7676528dbceebb1f322819437b0b7b80594a0e02b4ee9319 -->
<!-- inspected camera 20 dark 8c617fe9391a968e7b742963d74e3de97551b3f1a6b05a74d6868339f5dd75c5 -->
<!-- inspected camera 24 light 1b1cd30baf575e3aeb6b684a3f60d8bfc8345d574775e11ee0bbb996bb737a88 -->
<!-- inspected camera 24 dark 8941a7b99845c519deeb8df180531688048d0647135eff36d19503a9ca37c3c6 -->
<!-- inspected cloud_files 20 light 1a2f61b3854235ec6d0c25ecbdfe4338da378a7602b997cfb55dacb23bdcda4d -->
<!-- inspected cloud_files 20 dark 73960253eed4055f7dd3e3725a60ca4c12629fd1bbe0c1d3ae2d772f5b24317e -->
<!-- inspected cloud_files 24 light f62261f6e6124585cf0d1ee53c14826b39d6a2022e8eec5577a89ff269aa2805 -->
<!-- inspected cloud_files 24 dark 9aeb5aa2c5d33be7e8dcfe9f229d294231a43bf29fda07d95fe7349caa1c61f8 -->
<!-- inspected computer 20 light a61b42d86f7c36daf0e9c384ae223552bac70344e37aa0fb5dfff51e49b34ef9 -->
<!-- inspected computer 20 dark aedd49231c45e7011aff66e8ce3a8a6531852951b3c20548e0196696524a5f3c -->
<!-- inspected computer 24 light e9b0b12b21510c0acc828c9cefe70becdfb09df4dc54253a3dc12e434429f181 -->
<!-- inspected computer 24 dark 342135f925b09360aa9cd1a181b53fb3b7203e52fef2356424c14c0c24b71a4f -->
<!-- inspected computer_management 20 light 6e11ed5fa48c1ebc0634d0743ad3e52e98608ec54157aab3bc6a9ade7ea35ff4 -->
<!-- inspected computer_management 20 dark 92c6fa51627f29f5345a987f28c434ae99022fb2152910072a064686d4f76c2c -->
<!-- inspected computer_management 24 light 12ec57ba1547e7796c8cb13a5da22ae43dd2daaf107732f82742a93579980fad -->
<!-- inspected computer_management 24 dark 3b25343ef73d02be3ded33bdabcf5c891943ae7b4dbcb51a52683979492090b6 -->
<!-- inspected control_panel 20 light 4d3361fcc656fb6c363571ff94e7981023f07e748f1d3e34e2d1bc5167a1fed2 -->
<!-- inspected control_panel 20 dark 1d51fca1dd7c66ec4aa8605240200e91cdda8c5220d0a88c44f9738922fdb582 -->
<!-- inspected control_panel 24 light 2046658c1ab0aadf0f4da109abd52fa1084afe250f788f2c140e08f2fc8eb100 -->
<!-- inspected control_panel 24 dark dd245a8ab5bcd6c52a102b18cee9a28c827204364cd2053fcc2634d5e155b752 -->
<!-- inspected device_camera 20 light bc0d6eeacb0b56e1363c599f94f1d86c44c969cca6ed383f3800a49549bee7cf -->
<!-- inspected device_camera 20 dark fad7abc8ba687e722494129c48d9f119ef193926b53048c96de419af3574894a -->
<!-- inspected device_camera 24 light 7b88372eeb331a0ac087b0f7e37f879597f4c4e3b36c8b7e587a65be473723ac -->
<!-- inspected device_camera 24 dark db618c23bc7b6ab85ef691bcf2150432cf39d592582dd2210134f61813bae853 -->
<!-- inspected device_generic 20 light 1f4274dc254b87a17208a08f1cc388c09173d782782638d27d206dcc1bce412b -->
<!-- inspected device_generic 20 dark a5c0775e16d89a6f275701abe1c15b18d31eaa39b3c6654cce8333a6c1eeadf7 -->
<!-- inspected device_generic 24 light 3f7fe885bb6a30061a3d84504147027bd70c5ca0be7c3b7d4ce4064eba9b5e1c -->
<!-- inspected device_generic 24 dark 51b37601581cfc3e40269e987125d7e1c93009dadbae5f6d683a880d1c57a462 -->
<!-- inspected device_keyboard 20 light 5bff9bd15189ac7c39fb8473bea8994e2654389ebe2d2ca37ced9745ebf25227 -->
<!-- inspected device_keyboard 20 dark 89295908d531bf0f999b2098f40812f31f5e3ca4633b46d1fafbe576aab4e151 -->
<!-- inspected device_keyboard 24 light 76187a38566791ce8cab4935f232573bc6df81bb32d6b5cdd2d80dae1d12ed87 -->
<!-- inspected device_keyboard 24 dark 65ced22d799d6e981a377dccf9c592e829e14668c1309b3c8a1e984ede7cffbb -->
<!-- inspected device_manager 20 light 409302b66bca7e3b786546df18885aab989d41513294e97ad68f37d10e273c05 -->
<!-- inspected device_manager 20 dark d7ba811ee1135a61cf601b76d7732a55d05a036b31699d64636718e4bb795058 -->
<!-- inspected device_manager 24 light 8772cf750a932dfc09a7bc9908ce46c313643a241ddc739a304616751a81a5f2 -->
<!-- inspected device_manager 24 dark 4625f6c999b01baad23b38d477081ab22b60e101fb03107a0c657e75fcca8b89 -->
<!-- inspected device_mouse 20 light 1a239501967e7231ae814f7ea8b7c1ada3e4c0e7606086384cc4fdd5aa056613 -->
<!-- inspected device_mouse 20 dark 349943a5357ee384442196b18c5d35224feb1611caf8d6801aa6bd9053e288ae -->
<!-- inspected device_mouse 24 light 3db665473cde455672fbc0e94f8ad25e98d83f50f5007b1a847e9efbc636c1bd -->
<!-- inspected device_mouse 24 dark 55267db69c651e4a5ea643f70030386de3924f9eaaa9baa405f8fe216f55cbdd -->
<!-- inspected device_printer 20 light fe21a9027cbb9ee7a26f3762b68fc0c4bbfd78c7ff52d473f26ca392f0deb977 -->
<!-- inspected device_printer 20 dark 7086ae67f4f811985de48f19893a6786303abb53872bde3adbf1ba3bee937ea7 -->
<!-- inspected device_printer 24 light 7e864a2b7ba983ead6b866726319d85664d1a5d3cd34e414df1d03f329583620 -->
<!-- inspected device_printer 24 dark edad8f704dc90bd2e24fc7440179fd7babfeb3146b627ee84d39b1ef6b9c7d2b -->
<!-- inspected device_scanner 20 light 7fdbf75f0efa557c4c098db9982d795d39d1dc35b431dbca324d2f02b8e625b4 -->
<!-- inspected device_scanner 20 dark efd17cd35da73b51a77e67764c01bdcd9e7b4348f982a13bb3d563e56ac513d0 -->
<!-- inspected device_scanner 24 light cbbc191d9779ebcc9e59eca01a505cc544ceae3c9d028278d8403b5130f863fe -->
<!-- inspected device_scanner 24 dark 39f1d654eb04664b42710fa39823845f567b9087fee9fcb54d0378282d1045eb -->
<!-- inspected device_speakers 20 light cc3281dafd6c7e425f4833e7d93cb196bd1f936d8a9b94179788c3461523bddc -->
<!-- inspected device_speakers 20 dark b3a0bc484d189d4eb60835d42b8f72379f4968fd24a2d7ebea5e28df6b0df243 -->
<!-- inspected device_speakers 24 light ce7788394edd4f69f6381fbdcf83287137e8edfb4a5d9e6ec0188036be035175 -->
<!-- inspected device_speakers 24 dark b58a492d207e1bee04c4d790b6a352316d99bfb291fe9dee0a36b811971db99b -->
<!-- inspected disk_management 20 light 7004e3e0e94207b833f4be07921b5d056a15565094b029736a79b31ae8fcc25e -->
<!-- inspected disk_management 20 dark 208b84de93a3be5635b9a00675e51d3f27a480d5fb86beed9f150907bbf76d98 -->
<!-- inspected disk_management 24 light 71778b35e6f9b49e9a0accd6329a45612f8a9b8110599a6fa143776deef77e9a -->
<!-- inspected disk_management 24 dark a76e25a45c0f66aef552b3baefd9e79bc3fb58c5092e8d1d062b88ff984e9656 -->
<!-- inspected dll_default 20 light da26832eddd478be2ce3887effd94b45337c979546caa2717888d5a51ab3903e -->
<!-- inspected dll_default 20 dark 27898761662d1c37a3eb2b33d282094429c29d35b24f96f3e7e527b0c4aee47f -->
<!-- inspected dll_default 24 light c3060fe7536ca65f176e7ffb2d25b77ed601b6e3ddfedb2b1a1a08cdde2fccb8 -->
<!-- inspected dll_default 24 dark da421cda2b0d5f8ce1e303b8ffc21bb29bca64ed057165158fb9d9c520ce3fd1 -->
<!-- inspected drive_fixed 20 light d5524532320a85fdd1c78241c4f11efbb589ffa2a7c2c3c5ec96a30b9c81b45f -->
<!-- inspected drive_fixed 20 dark b6a99d0aea4e6af7b59e118c5ddad0cdb352d897abe37dbae21afacef90865d5 -->
<!-- inspected drive_fixed 24 light 43e3cd1dde2a0690d6527bfbae324fade72dffe4c2c750dde2a21a7c8d9a5f40 -->
<!-- inspected drive_fixed 24 dark f5680037c300c741e2c870de9755ec36dc6a3dfe1460cd2be87c5fb3077f9821 -->
<!-- inspected drive_network 20 light dbb8ba49f169ff33540a848f00eb2e5193ecdabd89c7609750d0bf385458cfa4 -->
<!-- inspected drive_network 20 dark b345a7a0a8c9a07801c7e2c0a776bd9fa32695b839624f60342edb186c54c40f -->
<!-- inspected drive_network 24 light 136026b76c4c04aab019759e69c3490cd4d68d616883c0dc3e2541e8d0284a15 -->
<!-- inspected drive_network 24 dark 5a519bfcaa21d47ef99dae9498c7a04002b478ee85e107b8ce6291450ec526d7 -->
<!-- inspected drive_optical 20 light 6feaab9eb9d026beb95047cedb0ef5374fe7bbc6ebf73c87969e4ecfbb94c5b2 -->
<!-- inspected drive_optical 20 dark 053bb51ff8eb69f255b0a01d83ea1714d29481991f922ef38947f0aefbadb9a8 -->
<!-- inspected drive_optical 24 light 4ba75b2002d2f897522bbc95143593bafe0a5c4d664404d152a88d76bc13385d -->
<!-- inspected drive_optical 24 dark 9c99fb4e95c1c4036b9ad3de373a7780fa3634cb16efc877c6f703dd97e6b62a -->
<!-- inspected drive_removable 20 light 983493c2909f63097650a3ec38e1022f6e3aeee63d5680790c6a45ebc85f5100 -->
<!-- inspected drive_removable 20 dark 1d5761279d710d37494a7f2fb608b0ae90cdb6e7a49f6ade2285dc6956589fd4 -->
<!-- inspected drive_removable 24 light 94bb78f8bc1217a45dcf62b14837d561d1c669f0281505901d9fed80095623e7 -->
<!-- inspected drive_removable 24 dark db9bdba93eefde3316d36cc4786ea7b1411054dc22f374628dbf135c5e1783e7 -->
<!-- inspected drive_system 20 light cb79d4a29cc868391bf39d3d390538a16bddba5d47eb73e0db378ab615e4229e -->
<!-- inspected drive_system 20 dark b37c9136b57a28056b6505f874a9d4841d06e270358e6a606d74d1c91a464568 -->
<!-- inspected drive_system 24 light cb3059c421ff09fd1a978da5395b9c654beb7b1043f56138796717f041b08f2f -->
<!-- inspected drive_system 24 dark 1ae95d1ef41d069edc3d0ae01e0a47ebb543346deecc6a5857b911a6b1beb170 -->
<!-- inspected event_viewer 20 light 5501c3e0b6f16de0cc0095dd7f5359295bb0f1b5f4681ec8c27d060aebad2c70 -->
<!-- inspected event_viewer 20 dark a6e7af5211a0c278a775ed60f26c20ac2e7fddaa946b26ddd9c1bedf30b0a10e -->
<!-- inspected event_viewer 24 light 969206dc036ffe617b92d00fac7089c9c7513662ed22a861c236c179fc43196b -->
<!-- inspected event_viewer 24 dark e7a4a8763447a3efbf7b072c7b152742b7945f95a59fb52bbad1c75f1c3ff8e5 -->
<!-- inspected exe_default 20 light 7141658170bc4d0b692b8b32ab475a0f60ad26b0802a72795a700503b7007504 -->
<!-- inspected exe_default 20 dark 7425568045ac49f4fe306f658db3f007f28fd61064b0c39fb5af5a9d72f43d5f -->
<!-- inspected exe_default 24 light 73034c59bb121be91c7b35f85f2c26dfea7e3293fb3287e9c952a2cef0ced28c -->
<!-- inspected exe_default 24 dark 898b209b5e888383788325183df1d1f0bdc0a096c98a4471b9f2f5141d972a5c -->
<!-- inspected file_archive 20 light 228e77bf7dd8cca4f18ad68da84e769546410a448fd33c30974a88f270967229 -->
<!-- inspected file_archive 20 dark 829aaac5ad5176f4d6058ba29852f501ce677bbd74ae8511c5ab1027784257f0 -->
<!-- inspected file_archive 24 light 90dc0cd11d56b681116a3ad59578690781530f9d2ce5743d9c1caa9b967ac685 -->
<!-- inspected file_archive 24 dark 8d4a17a1b01c886f1a13aaebd47e219515219015158a1fa82b682388748b885a -->
<!-- inspected file_audio 20 light f0e9618f87c50266bcf0ccc3db5e09a5b62a8984077822369ecc5820adbc585b -->
<!-- inspected file_audio 20 dark 9eea4f39833f08dcb7d2b8dfe42e3ba1e862bc6d472aa60b5db09b0d287a3639 -->
<!-- inspected file_audio 24 light e2a081929e7cf646b885228e4a905296deb5e1411b4ec9639840a5a697f85613 -->
<!-- inspected file_audio 24 dark 68a0e23e85c7f308f6fbaef33508926e29763f811772885b465ffd8590a29c06 -->
<!-- inspected file_calendar 20 light 5d6ccf5b7ef74b06d3a2a9836f22dc268fffe42752c3505183709bcfcd088966 -->
<!-- inspected file_calendar 20 dark 3e0e620105265a80b1bc30b28a55dac14c465e42a84889f24b7328ca9bf3a220 -->
<!-- inspected file_calendar 24 light ce118eb73aa2d5310089af95e3ec4b763ec7823b46bac041b4e2caf92a624edd -->
<!-- inspected file_calendar 24 dark e8abc7408cb7c5adb0d458b3c701722cf43283256077a59b4728977eaec9d9cf -->
<!-- inspected file_code 20 light ee915713d5a0c9a8f5c5a4d8c7665db9c0364d103f0c7a96d1556ef540528cbf -->
<!-- inspected file_code 20 dark 71d3dacfa7d161835cde4316a877137144057d04f1acb6ea4cf9095c7fdaebfc -->
<!-- inspected file_code 24 light ee75f02fc08202758537047c38527b7de85f33d3f992739acdb753b2dd0113ae -->
<!-- inspected file_code 24 dark 52d48ab6f0e70833b4179bb4fcc190c740af03526d8ab1b7c6d9a2eb7cb305e1 -->
<!-- inspected file_default 20 light 5aa1f151b3417ab6ad04ec2d37eed0bf24b028250f3c409f73270cf21101cd03 -->
<!-- inspected file_default 20 dark 8b14e790ef99e19c45494167a39c2e29a72f11f27382125523e2c993d42f06ce -->
<!-- inspected file_default 24 light a87498c7b5543f77dfc95679f8175d419184909e2469f97acc283a1a4b96a94f -->
<!-- inspected file_default 24 dark e1426fae36fb086f9459afa9fb4347e9e0c53330979c31be9c0d96f96ff6cf66 -->
<!-- inspected file_disk_image 20 light a728113dbd3647413471b668d2efa4b6d1454d8010985d523d71affaf0bbce4a -->
<!-- inspected file_disk_image 20 dark 19180f10cf7ac7282985bfda60c49e7b0397fb4795427a6d1492340ee3e1c170 -->
<!-- inspected file_disk_image 24 light 4ed925af47db05ef6868db254cccb4f150fa89d841feafeb2c2df3aac7512523 -->
<!-- inspected file_disk_image 24 dark 2770739c883ade0fe3d1dd8e04d5a828fcf76233bb168366b343a3d527489890 -->
<!-- inspected file_document 20 light 85e1fa4021d117b155a096963af76657a770e6ee4c2156da64b1e49294310d86 -->
<!-- inspected file_document 20 dark 496f7388244f8fa14a71cd7282ea377d70c28a3662f2ed374a4b5d1a5253b188 -->
<!-- inspected file_document 24 light 0b379d7c8ec115218844da71670495546013dc86311488be394892a6e5a7482a -->
<!-- inspected file_document 24 dark 984a397bb8855ebd38716f2c7ae1d049b30a56e21b59ea0aaf037678b29e2d56 -->
<!-- inspected file_email 20 light 030785d61135498c4287c573a724a26de7b7efd1e3b79aa0f4a0c404f4f5bc46 -->
<!-- inspected file_email 20 dark 25d4b4c9e559091ab9e35c75a25cb27be720cc947bbc4ac809d5216203f3098f -->
<!-- inspected file_email 24 light af6d90148e6e8ca3047a7e3657234e716c1156a78f3545d2f67c3a76d32fe783 -->
<!-- inspected file_email 24 dark 0c733f17ad2567c9e3d9c84c11dfb1e3e1868ffa930c6232e809a6ceafa858e0 -->
<!-- inspected file_explorer 20 light feca8a0e9be05fb1a6c32e1ae13ba3d6a9c36d80265b43d07c0bd1a1e39a3afe -->
<!-- inspected file_explorer 20 dark c0b4ba79fa0367f2993c8ed040bea5056428c10ed9300a879fbc5964f2d4ea8a -->
<!-- inspected file_explorer 24 light 2dba5f89b8547b71c9b056ec00c49af20e19ecce406fbefa3dd81e48a7cba091 -->
<!-- inspected file_explorer 24 dark 34dbec5cba31a19fb21655c13db06c560b41be9d3483734945bd07b831713fc5 -->
<!-- inspected file_font 20 light 8cbd2b20dcbf76c0d890b67c11db6e534767be31af46ab59287efde3ce94e00a -->
<!-- inspected file_font 20 dark 6461378dccb8dc4ec4890cdd7e8a37aa845b16eee6797b6044a79bf2b6cef7f6 -->
<!-- inspected file_font 24 light 12c2b275eaa1e500efaec0287330e1496cab63deac5c1f73d1453c132fee0594 -->
<!-- inspected file_font 24 dark 43bed95c0e6e5143e2d1e261ce2bc8d8c61d5e18fc67128bcac210917b98f5d5 -->
<!-- inspected file_image 20 light 32d2ca557e67bb71df4efabdce2be18d8b3b558c06b1759e07eb319cb84657bc -->
<!-- inspected file_image 20 dark bb8048d2fd0c2696445f08bb873354b7fe3d60891df2675c0a0092e0ab9cafda -->
<!-- inspected file_image 24 light 7139bb01c155c40c7268f68a8763a13e75a7de9787c112ffe37176e032bc220b -->
<!-- inspected file_image 24 dark 0b039057e3ca0db351b131aa371e7ea51a164771ee837c8721614fe619c127bf -->
<!-- inspected file_package 20 light 76f5a6b4838aac872d4f0fe34303a3eda39244d3940a7ac0f4bf470c4d1fe22f -->
<!-- inspected file_package 20 dark 8552bd3f26b54aab908cbc45df46afa38ba31d52fd1ce25442ee097aaba61637 -->
<!-- inspected file_package 24 light dcc4d43213412f02dca9d6e1976cbe22b1fb085e81f23bc8d64758b57131ddf4 -->
<!-- inspected file_package 24 dark 2f0867853203bc74ab9018a6e624711bf8c1fb791c5b6591874e20bab0b93ba8 -->
<!-- inspected file_pdf 20 light b947fa2159533d84212f3e156806c3078fdd0b07b611fdd65091175a4cfb4246 -->
<!-- inspected file_pdf 20 dark 3d2287a39a7127ee5c2a094001b32e12e578badc6a6ea8d14cd06aebade7fde5 -->
<!-- inspected file_pdf 24 light 2a848370998bbeddc7cb4acb44f0a7e888ba3bf0faf659cc86b2eb7b9389b6d1 -->
<!-- inspected file_pdf 24 dark 24b5b4047a5e8bcdc3d490cf1eedffec976a2a2a47c8433419a2d124b6e858f9 -->
<!-- inspected file_recovery 20 light 4df81727283bea5f561c3a656feed12663b367593bc5b7e2c13aa72efa201e5e -->
<!-- inspected file_recovery 20 dark 1cd99c6a05897e387fbdb15693ef02011d32460c7cd546fa81247d6662773efe -->
<!-- inspected file_recovery 24 light fbdd381fd2fcc5d5893fba71118ce5eda886bcd5c2985ce9d84c98e522a2281e -->
<!-- inspected file_recovery 24 dark 5eb76c28e390ccda85c2972338c91e1bdf929c913b0c793712112e53af274900 -->
<!-- inspected file_video 20 light 01ecf938a7106584fa7f5fb560ec7bb5149e9b1ff69f486bedf163e0f4dd52cb -->
<!-- inspected file_video 20 dark a3d4d893b20c7588d084b8c843a435de4eb4fcb6d5897784e7241ebb703bd870 -->
<!-- inspected file_video 24 light 4597a0fbc506227e1aef06ac5d19f071dc0ef5367f770305812c7d3ec895350b -->
<!-- inspected file_video 24 dark 0ce94a2d43787738757495f74e7f1258ddde27f9064bd926f1339d26fbe50101 -->
<!-- inspected folder_closed 20 light bb49cc54392eab2a8663a45762746896ea6bcb2c7424968ce73c112f2c667a05 -->
<!-- inspected folder_closed 20 dark 0e43a05f966587fbbfb568fa354fccf6ca624f04c93777db5eecfacbc0b01c48 -->
<!-- inspected folder_closed 24 light 147cea11287ce54e5828cef213ced2d55bc8d1c1ab775a2c8bb2257b693877dc -->
<!-- inspected folder_closed 24 dark de6b2ed7f9c184f2507bd58f6571c6711e41498eb4f9cbd1c87bc28ce17d427c -->
<!-- inspected folder_desktop 20 light 3c23cba73a8d32d58de707baca36110a5709d3887e421342aeb94607572ed302 -->
<!-- inspected folder_desktop 20 dark 2d2f377c952aa11a9c2b4588e1b91c13565fb49ae644b07e17323ea1eb413c42 -->
<!-- inspected folder_desktop 24 light 09f94d40bdc876ad05bc1cfbac3e7c941ccebf32d7740e3d276cec4dd176413b -->
<!-- inspected folder_desktop 24 dark 0cc0ea9a46adb3fa2dd20d21c832ea91e7d4f7649172f3ee0e236a6b199515c9 -->
<!-- inspected folder_documents 20 light 570ac8c4cda995001fe9a3c85c914e1ffb99c4b117d6fbeea8331d6b9036d55d -->
<!-- inspected folder_documents 20 dark d1f5e85aa5bc1ad9d8ecc9bf7529ba2020154613776031197265ef8832acfaae -->
<!-- inspected folder_documents 24 light 270b6d1f6507db97fcbc17575d0cba82eb5b3e2fbc130c35f4ce37f882387282 -->
<!-- inspected folder_documents 24 dark 3255a0a4e6ec48a73feee7c4c9ae6251a4eb6796efa7e408318bd72d6efa501a -->
<!-- inspected folder_downloads 20 light 7e52a895b1c62a70fa35261121594d08e1e6ab17c66ccb13fbe6c1b701d567f6 -->
<!-- inspected folder_downloads 20 dark 34412a118e0539f7ec8a791ad465518c6313af40a94d807a8008949a612acb26 -->
<!-- inspected folder_downloads 24 light c94327329438a953742d0be59032a279ad45b494b8fb7f01c33069a5397c4a7f -->
<!-- inspected folder_downloads 24 dark 34c0b92ae3c6dfa3d99af249f0043b42126ce531f18a527185022d601e7b2570 -->
<!-- inspected folder_libraries 20 light 0cc9dbeaeda8da720f651caa8b22c334af6b492f3e5ffebc52fabb3110f01e70 -->
<!-- inspected folder_libraries 20 dark 433fe8fd1b513abf2cc8526beaf1e824b90c4375f21ad446bdaec6533c4b1b2d -->
<!-- inspected folder_libraries 24 light a426a2627ccf1485c43987a8e4bac9d128f49646fd288ffa2741fe84c9395d0d -->
<!-- inspected folder_libraries 24 dark 77dc205b9b087ad8c0de49b7695ab1b45f54929f1f3b8757413766bbbb66213d -->
<!-- inspected folder_music 20 light f2bef978a8c77c4b6761c2dfe5e3c13fefd34d9dd34d4a2407c7fcf024897b84 -->
<!-- inspected folder_music 20 dark 2aa7f9bd79887f3b5f11ec319b113560645dd9ae38a79760685f29aec362b0e3 -->
<!-- inspected folder_music 24 light f5f2b4891384c9c73d38537c049cfdfe63eca74aeaae5c75ea00cdf66fe80c96 -->
<!-- inspected folder_music 24 dark 328763ee99e926843f5446d9534698513fe6717f2b858da4e4e27987ba95b540 -->
<!-- inspected folder_open 20 light c1464f4ca5af386823421a7d8741eeaa5d5fcdd81ef35a0740817e7cf8cd700f -->
<!-- inspected folder_open 20 dark 2283aae8968ac8594b79624a8e054991d1822d2f246c2fa321fb43a44eb3afb2 -->
<!-- inspected folder_open 24 light 9c58007ba3772ade807e21ed2449175c7db037aad68e55fec8db96dc9af88930 -->
<!-- inspected folder_open 24 dark 9a358eeb86f71e107b52a8509c422ffdf7e74caf3ebd2d9389e7c76f90c5cd7d -->
<!-- inspected folder_pictures 20 light 6cfec96d92f53565affd4a8fb64727c91b47a035d138dc49bb5b67b8c59da40c -->
<!-- inspected folder_pictures 20 dark abb9feea7462869d3c9cbe30f675e1133fb10a7465f636c0cb207f1338ed9ae5 -->
<!-- inspected folder_pictures 24 light 7e2698e7f90778e7c1cc61cb63662cd705e325133c7682c9c4af8caf729ca484 -->
<!-- inspected folder_pictures 24 dark 7443527a5d8e821634de931ceee9b62db8315023df3cfd2c2d3f955e95d0ac5b -->
<!-- inspected folder_screenshots 20 light 5cb575e8800459aa1ea2d37d516526a0c9631eab940639363e2ad51c4d0d040f -->
<!-- inspected folder_screenshots 20 dark 910dd58388a2b807d33d84c88e736afc5d343997d1865ab3fd6f0451f23cd8b6 -->
<!-- inspected folder_screenshots 24 light 02ab7bcb866b6913f4ea358915ae8fc0d237ead439a7adf74a577c190283e5db -->
<!-- inspected folder_screenshots 24 dark 873cd29228f928c5fdeabd6057fc6800c6b9bf6e1e644f1515ffbd8e27e7c4c3 -->
<!-- inspected folder_videos 20 light a4cbd86459882618befd46f6a0a8435dd4c871cd92c4bf61d678dbaff7891836 -->
<!-- inspected folder_videos 20 dark 19b89272f69b56c17de0f73501d5dd9e8785a492a8f3618fd3e47bf2294d0771 -->
<!-- inspected folder_videos 24 light d7976809854dc9a903355e4194224b2efebdb2714e4765901e281a4120e187a2 -->
<!-- inspected folder_videos 24 dark e81fb2671fe2fcb865beb696dd9e17c327569ee0900e736061c0222caf405f45 -->
<!-- inspected gallery 20 light 5c1e98fcba90ea7846ac13f9835a4d97b99db17649e3a0c13cd1cdf322d00cb9 -->
<!-- inspected gallery 20 dark a31c9ae023949ee4234f1e8aecd277d77141f2af89d59a295f2170d0f76fd522 -->
<!-- inspected gallery 24 light 538ce7dcd7443e3d3e995f996f38558d69ac71b6edad8a1be0715f27f4e5d6bb -->
<!-- inspected gallery 24 dark eccdbdba39c6609702d5a90570cb81e4786ed8f9fab56e663f48499e0edc393c -->
<!-- inspected home 20 light 13d88d925f54ffc5f409c9243d54d2f0dc16d58ae8effd84563aac6bef12a50d -->
<!-- inspected home 20 dark f0b4d5f5a5bc250c7c3fda441d21626f47467d9b01add1e9336dffe471f31d3c -->
<!-- inspected home 24 light 0648ea353759bf45986726c68b8340b3ba36dad9cc9a676492e529de7611403d -->
<!-- inspected home 24 dark d25185e5e11cd38e9473519128dbb9358157bc28dc23847b8f3cc953f8b4c922 -->
<!-- inspected installer 20 light 3631325d82a80ee9e2ffc7be5d057bd0b0c6cf086e1463727c5cb9cb5401bc9f -->
<!-- inspected installer 20 dark dba9a4fbadbb405babbcc7ac4175baef4a49c84c5b6cfdbd4cf71ad1f6ddc82d -->
<!-- inspected installer 24 light 20ec462288e087e354e15c3140ad2acb05e3fbc574ede2cda4dfb3dc9c2e1299 -->
<!-- inspected installer 24 dark 9e55176518fe0faa76d98f3160efcf8e5d5b070eb20326c1f8232f927e69f4a1 -->
<!-- inspected live_captions 20 light 7f6cbff3db1262427a997dcf3daac2844b5d6374f6f2b145992242fe0a3ed389 -->
<!-- inspected live_captions 20 dark 2a3598cfabaaefdda8b9dd8211eab5c5a7547b5a66457be12be880f48c62df8c -->
<!-- inspected live_captions 24 light 4bbc67802e880f7e2b7590c18a14bd98633271a3a4443ff584f8cb03ad2cbb40 -->
<!-- inspected live_captions 24 dark b785ae27a53ecfb437d8c63a4fb4247f9c7feb3fd27380cf928138671af446ed -->
<!-- inspected narrator 20 light 5539160494e94a08e9cb9195302d570793431469ea8a611f33581ba9efcec8de -->
<!-- inspected narrator 20 dark c645432a1f66c7148a093237c796aeddd254aae6f5284b3eebf0e0fcae1ed9f2 -->
<!-- inspected narrator 24 light 672115decb10e5e3ce971a2539f4c12b3efa9d4b554ddee020dc0229f1e4740a -->
<!-- inspected narrator 24 dark 9dd65327f59b4efd784bf922df6eced120e4b5a3981995629f61d5399462aa21 -->
<!-- inspected network 20 light c3b7f3c9744328cbb17cf3b7c0def15d32d0e2faf0b45bb83a10a27d7519e722 -->
<!-- inspected network 20 dark 07d8a89933cd964da98b0135062984ffe93919022df3bf0526ea0a9311c04607 -->
<!-- inspected network 24 light 8a30ec91105ab0bed65df8b0fb8346334225942bbe8d2af556f0153b6ff7a95d -->
<!-- inspected network 24 dark 063777cfdefc33fcbaabd715e8ee9ad01c34406c7f79ed128969a077b4dcb76b -->
<!-- inspected network_computer 20 light d286a7b93650ce996ba4628b00b32ace297e40cdebfe51628bc8d17f899555de -->
<!-- inspected network_computer 20 dark 23b43db733430039e8fe92376678b2aabf61b62643da2300238b63db19053370 -->
<!-- inspected network_computer 24 light 54acba934cca2b258842b898c86fd7d7f2db91ba79be3c339a51037c70f2a98b -->
<!-- inspected network_computer 24 dark 1c45e1c8157d99be593e561e943764a2cd7a9031ed6a6e34108e79d075f0b947 -->
<!-- inspected network_share 20 light 35d43a7d71619d416f66ab320a6b722153ed46a174724edca1b5d2aa9aefd973 -->
<!-- inspected network_share 20 dark 2e02e3e04af8af5c558024fda6eb7ace185470b55b9115e033df4af4b8100761 -->
<!-- inspected network_share 24 light 0c4c2c4042b63925044542371739cc15c6e5af496dc98ed778f1763e8517342b -->
<!-- inspected network_share 24 dark b72730bfd2851e01210e9b71c10a492a006abe814e3efd04207976d044ec171e -->
<!-- inspected obbrowse 20 light 7d51754fde59532952f851f4cf1a53ce94d34802cdc66b96b1b0e803b6fac39a -->
<!-- inspected obbrowse 20 dark 4e44e1dfde0544063a31896b20d14074d9b5e307ff1cdcbc8a43eade62b6280c -->
<!-- inspected obbrowse 24 light f8a2885a1297fd8be8cd90720e959b447b37b4caec4885b29a1f9139fa94e32e -->
<!-- inspected obbrowse 24 dark 4d6551a27240eb4e4d78bb2cd615a97e5e1709527031c0b833685f8c685d0a2e -->
<!-- inspected optimize_drives 20 light 3c899eeb533b34454abf02928733c4cc96e58ab3be49131f31e60be574d88a73 -->
<!-- inspected optimize_drives 20 dark c0f876766d864c8b18a2115f79ac8403c09798377e6b723aad66f6b3d657156b -->
<!-- inspected optimize_drives 24 light 863edb4aa575b8af7e1fb6eee138e69881f073cd9f52c77ce40799104e0a37d6 -->
<!-- inspected optimize_drives 24 dark d1b27ad3536a119de3caab2acf4587a8d25d5e549b953ca81d0aee716648104a -->
<!-- inspected recycle_bin_empty 20 light 7886444c2bfb2ec2f0aa3bcca04782c35fccbae8cee4ef9aa9d8b2c6ae14f816 -->
<!-- inspected recycle_bin_empty 20 dark d365e24e35bdc5d266ebb6e57b22c108ea978753891f0aa49526b70b8161bbc8 -->
<!-- inspected recycle_bin_empty 24 light 8f6923d9780bc87cb7194a8a372cb55706ed134dde862bb17ae235086c2b737b -->
<!-- inspected recycle_bin_empty 24 dark 607a7ee0aa70f78f72eae0497f1ae793dd09ac6bbf4ab2167fe2c9e9d5dc9850 -->
<!-- inspected recycle_bin_full 20 light 074135a5c1928f66ac32fc4a9703609cec2b16f1fe1b19e0c24b698421ab9ae5 -->
<!-- inspected recycle_bin_full 20 dark aa6654a567b5e94011cbf5300c721062fb4f47484ab457cb8b624d512009a963 -->
<!-- inspected recycle_bin_full 24 light 863dc109e4d65fe96ae4f75efda815d2347eacb3d103d053f6ed79b8dd9162f9 -->
<!-- inspected recycle_bin_full 24 dark c881afba38bc11d3ba2789ef5845b9008ee46c99eaf7a5c7580d1ad0dac63464 -->
<!-- inspected registry_editor 20 light c03faf6c69180dc04a83c99056efa1da39adeec25d57a7e3bdd9a7fabd847212 -->
<!-- inspected registry_editor 20 dark d446a1de6f9d326f52c58477a9b904f4fd3ed1fd189b3b4fcc7e7772cbb1804d -->
<!-- inspected registry_editor 24 light 913a4f79e319be861a8bba623ed12134fd2b70287516e346d45d92d865f7716e -->
<!-- inspected registry_editor 24 dark b1ed19fbef0b9e3df45a844268696ee4707d08d1548038bd09cefb9f58eeb5bd -->
<!-- inspected resource_monitor 20 light e169a7dcb6a810fa1994322c54d6049935d31c28e747a288ee59498889fd01b7 -->
<!-- inspected resource_monitor 20 dark 5e8a9bdfc0d88e249e71bb82e5823a10405c2589bf746de8ad0b7d730f15205c -->
<!-- inspected resource_monitor 24 light b0d1c208d5c85b4b52fa50e5a1edff0b69f3181d2a7ca011cd249007b91bd473 -->
<!-- inspected resource_monitor 24 dark d785c63538e51ed14ba91c18188697a157681f006653df1848fa27c234020bb9 -->
<!-- inspected security 20 light 249829f58b3ea2a792fddd735d456a6f2b444ae559b3465f617d9c68dacf6a21 -->
<!-- inspected security 20 dark ee873e48f3b8312b43efb4b77080126e43da8a404e3139d37434d583e6686784 -->
<!-- inspected security 24 light 64ad7531dc681549f016c00279bb774be73557ba5a02491cb96955c6dad4717a -->
<!-- inspected security 24 dark 4a1a96619ca8170d372962e4d0718b4604bd54733850fe2a05d5c84da49983e9 -->
<!-- inspected services 20 light 84618c22d0ccabf33c620179a3ccd808254f77dba1022f1f9d9d29f651e7f57d -->
<!-- inspected services 20 dark e19769fbff8016fdd22959a3a30df83310f4ff5bf16a7c74cba21b5618aee43f -->
<!-- inspected services 24 light 0380cf1d1db98bb31b2983dae384ea358eeb729b598c744bb4550080a08bfd30 -->
<!-- inspected services 24 dark 770b4d31d21d52c39aeeeafaae84d5d7d5db71e5e0e72d6f535901e369c39b99 -->
<!-- inspected settings 20 light 1474f1dfdc8fb636f0bfd8b0882b3247c2ae3309fcadbf4692df81e92f4370b1 -->
<!-- inspected settings 20 dark 2503c91bf1db5df211e3ff7822958cfa70def60768d57e270cc094b1d79ea6d3 -->
<!-- inspected settings 24 light d9f98a34a54fa25809f84ee6cd36f0df243ea5a343430afd79eea30133109554 -->
<!-- inspected settings 24 dark a5b98604b97d2b9b6e4c11d744aabde76a97da3d37abc7f0e823a5b49d0580d3 -->
<!-- inspected settings_accessibility 20 light ae31ee720bd9a9914b820d4d211bfe3d3e9d0af1cbbf9612b981b617b3772ca8 -->
<!-- inspected settings_accessibility 20 dark 831719dde48c11d8206269a3d0501e83b9644f405df5e4992037c12f9ff7359c -->
<!-- inspected settings_accessibility 24 light 076162881856008cbc20f408debe96baa0791ecc0fe5bf536fee2a02c2d6641e -->
<!-- inspected settings_accessibility 24 dark ab6804c94d78de8666174f37450640ecba53d3cfaf834cd53d7086c8d5241086 -->
<!-- inspected settings_accounts 20 light b76c92358d42fc398438614fdd6e5d363b2623611ab9110ac1f98623be5c39d5 -->
<!-- inspected settings_accounts 20 dark f9d058159fe0870e741cd9ce6ad071fd770e8dabc5521530a72d5b0acbc8c6f8 -->
<!-- inspected settings_accounts 24 light fd8eb237948cfb75623207ddcd030fd951bca1668cf9973a5a95c3d0115bc85a -->
<!-- inspected settings_accounts 24 dark 3a3988c0b2bf25b156b9fa1965cad99964f4dbea525b4cbf0a8007b9843d1fa8 -->
<!-- inspected settings_apps 20 light a0b8a9615f88665405fcfb5aa5b6d7392bf274b39dd7e752c98c11eb1c2ef42b -->
<!-- inspected settings_apps 20 dark 3059a87f3a84c6dcd00c44f2ab7844cb53e77018b1707af05d9ab5388b63e182 -->
<!-- inspected settings_apps 24 light 3bcf79ef61c5859746829ed562e650aa56ae7e17354320c262a9ffaf078fac22 -->
<!-- inspected settings_apps 24 dark 3e607df0e6a73df78b781b441c7a085bf4885a8d2d1393b7974fb2e021389be2 -->
<!-- inspected settings_devices 20 light 50f88f7cc1e243c57358a922df5a774dbc737763df51f4b5a41280b30e3ba010 -->
<!-- inspected settings_devices 20 dark f21856a4bebe5ca7b93d68259b1ff9aedfaf924f439778cd5396a4a19fbd7b2b -->
<!-- inspected settings_devices 24 light b6e4ced84d1d397e4a09c6e7dc2bfdb635580ec9621cf70921a6ea58f4085bda -->
<!-- inspected settings_devices 24 dark 40e9cb80894523336ae6b12399a5984511c54a461ec68927534e5445cc13ce7b -->
<!-- inspected settings_gaming 20 light 9d59ee839a1784a7f08d0090372f01f08e8038cbc78a1734eede6983dd9134fc -->
<!-- inspected settings_gaming 20 dark c0fd06773a497240904cfb5a9f50c5b6a976f62c187d0de92cc0daca80e1f025 -->
<!-- inspected settings_gaming 24 light 7771fbe6cb9cca24d408f5692ff0a111246d9afaa10806db499e96b9cbd8af8c -->
<!-- inspected settings_gaming 24 dark 7cab56eddc1f189b9ed9644c2d36665ae75e2977739831aaa5d06fe74281d1c8 -->
<!-- inspected settings_network 20 light fb4c511e4bdd008670b261c199b0bbfce7129f25f3833e66f09fe8746561ee16 -->
<!-- inspected settings_network 20 dark 02e480f20fd6d294380ddc2aa1e128a4a6704d4a20749ee8867f37f373498398 -->
<!-- inspected settings_network 24 light b376af385eb3e14878845fc7d37ad2fe28863e61c15b065a316fed503b85dff3 -->
<!-- inspected settings_network 24 dark 402a27492e55d6a85e89c5f034fcc2e5a6ce2f6301753305ea74b9e3d94945e2 -->
<!-- inspected settings_personalization 20 light e1c289bf8a69872507f0309309d24c0f281eedf7f8014ac38a7df50c330ace97 -->
<!-- inspected settings_personalization 20 dark b164479dcfd824ca386733c600c3021670e1e7fe4600e7dc4025036e8b908d6f -->
<!-- inspected settings_personalization 24 light 6951e6deec37c7c7ba766a2763f467272cf864c0c6de26fb723ec0deecec92a2 -->
<!-- inspected settings_personalization 24 dark c97d94a387727eda16c505fb36f6ff070e8308bf21718b7509a4c93d10739560 -->
<!-- inspected settings_privacy_security 20 light 4c9d599d1315e3c43bb9ea978f4fb46928d618bf15c2689b68bb5052f46f0dc0 -->
<!-- inspected settings_privacy_security 20 dark bc0e102312aea0e0a4bae6378430a84e4e153e31263663ca626e38494fa614a4 -->
<!-- inspected settings_privacy_security 24 light 6fc54b21b67e82b8d7a4fa59323445f3c5d0a2a2ec4ac5eeb5952acf68d7efa5 -->
<!-- inspected settings_privacy_security 24 dark 544bfbe31701e7ec3c8b5433a3a62e02316f56b3724eb4934d4189dd0bfcb2e2 -->
<!-- inspected settings_system 20 light 549152d45d5ddc38ba2275cdf3bfde4e8e4a583ec3ef76e24a691bc1bfb936b0 -->
<!-- inspected settings_system 20 dark 5627ed882f33eb2694494967ebd3e06a729c714bcc51e2790fd65cc33ca5d505 -->
<!-- inspected settings_system 24 light 9cc5289139a0c285d508d75c33527a3abf0ac70fb9eb7265fadce084b62ef521 -->
<!-- inspected settings_system 24 dark 4dc390d411c6f9943c0e4fec1107a29002e581bf7481ec0f0a3ee57276157c9c -->
<!-- inspected settings_time_language 20 light aca5ef975568d4b09b54d181f388a2b401e6455e1630f736149d81fb7ccc3b55 -->
<!-- inspected settings_time_language 20 dark d63a650be8820248335a4078804985e02a2c92432c3248d02c727340fa703340 -->
<!-- inspected settings_time_language 24 light 47b3210651e7dfa173c478c46f2dd1da50e4f87b79c3eb62711ceb379923fb37 -->
<!-- inspected settings_time_language 24 dark 1e96d8ba86b50065c9d2e44d58fefb28fe43364d4a5552955c9f795f3adcc8b2 -->
<!-- inspected settings_update 20 light 7df8dc6a56373ea4e96c1e19cd680310f81a383075365e614cde605e93329fb0 -->
<!-- inspected settings_update 20 dark ba580ce656ff1ad6d7f5b1486a540517dd4cbfc1f5d0414741aeb5db342ef572 -->
<!-- inspected settings_update 24 light 715b5728917caede4c5bda2767c5f8eeebd0e2de5319ff9a9fd2894ee9dc888e -->
<!-- inspected settings_update 24 dark 2655c3ef760aef5661afd2455d46273cf28571fc2df5d9abd95ce492d49c60a4 -->
<!-- inspected snapshot_manager 20 light 4f1022f691d4417dd026aa6d3661f80b840d8014b9f65e4c7fc409d0bd5d6c05 -->
<!-- inspected snapshot_manager 20 dark 75334e85f440cf135a635496150666a2f945bace60415fffa3508b2fb50802d3 -->
<!-- inspected snapshot_manager 24 light 2d0d597c86f5ec59707b1a44be3fd21fdd96da7f0ab9d7912f3807ce10f04de7 -->
<!-- inspected snapshot_manager 24 dark 2c4ca8ff4fa191c811d9c797c3ec15282fee36efcf27a36311abf41a0dab126b -->
<!-- inspected start 20 light 8c22d3db44d820db35dbb744a78b83e1523fee65fc486a99a3bf321948eb6114 -->
<!-- inspected start 20 dark f6c62b4a25d998112603861a44377eecbf50a3d5f818f9ad7abef14fa0648383 -->
<!-- inspected start 24 light 7fa9cd0708cbcf71289a59b63894e8d78039ca21932065bfee8919b9565b28de -->
<!-- inspected start 24 dark 9273b617e08df8ccd07f8fe9785b45cca26d2f1b1bf192e67316aa438f8f999c -->
<!-- inspected store 20 light ffaa4d23a0deac3880a3fe273ba7f686e6c17fc89f0a6e4dac7b7e2618e0725d -->
<!-- inspected store 20 dark d4885a753a63e8fd0c1b86b6811b5651b765521dd0d2bbfd9c7d04e211832ec1 -->
<!-- inspected store 24 light b4b9d0693a0151f0efac95195086cbb03c8cc4503af8ea398800bec012cbc7b0 -->
<!-- inspected store 24 dark cab8611c4ed17c75c2e3c29eb4ac3df13c06684bb78610516b11627f2034ac08 -->
<!-- inspected system_information 20 light 0cc2798bf24f76210266b9b7be802332df7faa63703599a0a3c37fc59aa8eebe -->
<!-- inspected system_information 20 dark ebe2fbcf6bef63dbcc712f0fa52d8454cd730ea05a997022166552db8ac1e91c -->
<!-- inspected system_information 24 light bdf232720cfaff673ccd034cfeded1d93fe0b2bd8ea6fcb099b9c4dd36f3fd95 -->
<!-- inspected system_information 24 dark a80ce35855630992d0bdf789ff1b78dfbcf8c216a548c699ea00657f915c7a59 -->
<!-- inspected task_manager 20 light 765ccd1fb74abae3752d1829f8a23e379e5e89b079fc2f626760348e3e34001c -->
<!-- inspected task_manager 20 dark 61db601986d02e0429f53ec7c29328bec783640c061b5d4c1855416077911c43 -->
<!-- inspected task_manager 24 light 12fd62366656bba30a53ad620ca27acf0330f83fd2a0475fb9c0167308e52fb7 -->
<!-- inspected task_manager 24 dark 22dea20aa6b8a26db2ad5642bffcb250f6db750abe2effc06c9ef767b4c0fd6f -->
<!-- inspected task_scheduler 20 light 010107881213ee20fc76ad7a0646fa91d6e14c9601b19d034bbc6270e6604709 -->
<!-- inspected task_scheduler 20 dark af401720100ff58921f100d53163550eb53603d146f0f8e132fcbb801328007c -->
<!-- inspected task_scheduler 24 light dd597809cfa128693fcc680e2c3efa7fa896bf5dd235e7c09635a3bde4a44773 -->
<!-- inspected task_scheduler 24 dark f769265d70142133b65e650e6af0d3e3f046ea5774b8594885cc1c9250cac19d -->
<!-- inspected terminal 20 light 8a7898069de027d6dfa044ce5f17011250554b1497c56a64e7d4bd2eaaf1d0cc -->
<!-- inspected terminal 20 dark ab3f24eca7c9cfffa130cd826ceb7f54c933ac4d69b0b6844403967e882a4a2d -->
<!-- inspected terminal 24 light 240a8b7b1a285371e6bca9c70a6fae6661d132cc33adfa34ad35ca698c454eac -->
<!-- inspected terminal 24 dark c30747783d719eb5b4d8eaf1edfec1f708c6b98a866900cfa6afca7cfa566950 -->
<!-- inspected text_file 20 light 5903e920cc5da5db1f8449c6b054371c48d51eda21c8fca5cb980ebdfcfabf10 -->
<!-- inspected text_file 20 dark 89bb4975ac790ffe1206457909a6a2e0afabee0dbb4d1e5964e0996b27ea73e7 -->
<!-- inspected text_file 24 light e02e2c0a53f4b42cde0525f05099d98cfa767250e991fb6e806c43027487f999 -->
<!-- inspected text_file 24 dark 69dc01c67345d882b2b263e67fd80b3278a3153311dc3612dfc42659efa1b639 -->
<!-- inspected user_avatar_default 20 light 72bc048be6469c46ab966085e61dffbb3dd9af62bf44627ef5742bb062734cc3 -->
<!-- inspected user_avatar_default 20 dark 0096286d7c057bf74cc7200a70a0ad28824872663aa64e0816c47dda00f52dd5 -->
<!-- inspected user_avatar_default 24 light 4bb75836ff2bf02a8ec29aaa98cbdbcc67e5d07424de87b2388f7bc9abcc6c00 -->
<!-- inspected user_avatar_default 24 dark f0b6d8bda73c75964c145f26866e21dd8269cf5ce6db5147b3ce6c730db3ee33 -->
<!-- inspected user_folder 20 light 8481ed8cce482ed22da535c4aa0a9657daf02d76c547f80906c66fd208c97d22 -->
<!-- inspected user_folder 20 dark da12ed88044667643e1e4869eb590817e642280dfac35a395cd20ebf1f6ff2e2 -->
<!-- inspected user_folder 24 light b70a2b1c14af878e3b571dfb0553f2441e70bada7aa1c21d1001758af0cc9814 -->
<!-- inspected user_folder 24 dark 3003d0695399d043f3bb35c189bacb065528d9cab428ace6e4fd27dff2036b66 -->
<!-- inspected voice_access 20 light 21f873e5f44b1272a0b4924546a0ecb80d55c339d1d1c2fed452cfdc9abaa256 -->
<!-- inspected voice_access 20 dark e75d7f48b6fb7c09e8821105534a3a0935d9e477abf8fae93567873bbffda007 -->
<!-- inspected voice_access 24 light f1d4244a494ab5c94242cc4a2387993d1ba10a428022f4f0ea3f76ef5b261d29 -->
<!-- inspected voice_access 24 dark 6c008973fc7c04fb483e500fa55861d09bacc923fdd5925000f2a993c3269543 -->
<!-- inspected widgets 20 light 76b357bc898f14d53a928d75b1bf30155c67b59863214c977f7e66401677caba -->
<!-- inspected widgets 20 dark 72bb18c8433b69f251a6651bcd73044f8300b0578f1991e8f44b569c6bc28144 -->
<!-- inspected widgets 24 light 3b7857ab05241501098cd3f8b59d1c115af87e7b3e241186f1f2cbdf688db8d9 -->
<!-- inspected widgets 24 dark 5cfafa8cc35762dd16423a5602f2c69ee6189c28540eaccbe52e1791cf95a26d -->
<!-- inspected windows_tools 20 light 92d8eb0ac6ea24f2f92f5a7a6546d86746964a6328464db4416d6d5e68cdb752 -->
<!-- inspected windows_tools 20 dark d433419e73a40e92fa960ec78b229ba40e35158c530f69531458249e3a16df96 -->
<!-- inspected windows_tools 24 light 0910f5e912d5ef3b5266e96046dc94935e69e5f067b2ee0ffe40fffcc33fae71 -->
<!-- inspected windows_tools 24 dark 4d7c0d2ed16795112b60ed0651494c4bf458057fa35442e3c76478f09a048609 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
