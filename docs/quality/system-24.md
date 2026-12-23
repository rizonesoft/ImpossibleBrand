# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests. The downloads arrow head was redrawn smooth on 2026-12-22.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

Measurement SHA-256 `0cacfddb02357980eabf71000891a481f06a33e8fc26d2c8ddaf9a291255ffb1`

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
- network_computer | 20 px | light pass | Single node offset right | dark pass | Stepped link under stand | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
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
- settings_personalization | 24 px | light pass | Brush tip meets screen | dark pass | Stand clear beneath blue frame | light clear separate visible matches normal offset edge-contained | dark clear separate visible matches normal offset edge-contained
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
- system_information | 24 px | light pass | Badge clears stand | dark pass | Light dot above stem | light clear separate visible matches normal offset edge-contained | dark clear separate visible matches normal offset edge-contained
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

<!-- inspected camera 20 light fb7da3f17815ff72d7a07322795f3879f0b9d763613cbb4de695f01d8591c72d -->
<!-- inspected camera 20 dark c30a9f8000ba7beca87f27b3050b97112be5e4b37543b356391f9b3d6b89093e -->
<!-- inspected camera 24 light 2a1de9d843cf89686663ed6c37b1dcaea7ceec4334413fcdc0e372e0c9c93fcb -->
<!-- inspected camera 24 dark 5a9bce46748f61eb953dbf933626feacf41f1f874bb13e114482fd1839ad3c08 -->
<!-- inspected cloud_files 20 light b9ea5fec6d65ce0327df35d11acce3797f12a49f4de7ecdde884b6dc786f1407 -->
<!-- inspected cloud_files 20 dark f17e41facb608625efa8bd15f0dce0db97cf637f587ddd36cff5b1456d9e9805 -->
<!-- inspected cloud_files 24 light f000702b55ea4d5b02f104be27aece19a949d2d44c2ae50376b01c69686dad0f -->
<!-- inspected cloud_files 24 dark fd2b2c818abe0f3d7d67ae45b85015573442aeb3bd5c29a6da37d244cd98b678 -->
<!-- inspected computer 20 light 4975e22b1f671f3538657c3dec9d77267fcb5f479065e33c8ce090ab80c0c38e -->
<!-- inspected computer 20 dark 06494b86f405c497767939e400cb98f4e6a3a9d461416365dd946cdd86867fd2 -->
<!-- inspected computer 24 light 4c47b2bb50110a6448d45bb610782ace6c4dc315a64e0a46f7e6587d4d72eda7 -->
<!-- inspected computer 24 dark ca0c7431c2c027463ab7f9c46d27e5518b615872b3c36921f860586c7fc59554 -->
<!-- inspected computer_management 20 light b6a29f72cb2af18b69b77e3cd226c55aa553ff832f180416486ddce9985f6763 -->
<!-- inspected computer_management 20 dark f0963c3dfbaa21d1cd4aebeeefbd9bdf37f7a297ae42db0c5970bead0c44d5e2 -->
<!-- inspected computer_management 24 light 6a95b65ae08ee864f457d6d700c66a8d1b2c12ded20787f5a64116332a86fbba -->
<!-- inspected computer_management 24 dark 39b4b2b6f58f9c293287bd14e9f8a86a5355087fcbd7c34486bfabc39391f41f -->
<!-- inspected control_panel 20 light 88ce790ad872982750aaf5152a1bcf5b19070a018f15f5e7e24795806e41c54b -->
<!-- inspected control_panel 20 dark 3096a7392c31ad4615eba682dae73e238df2a547d23ad91c0db70c999b21cf45 -->
<!-- inspected control_panel 24 light 92d7e681f85dda217e0643e2365f7d62f973655a8af17a8160b9f64f3348e1c8 -->
<!-- inspected control_panel 24 dark 1d30de9afa48a963e457e074ddf2058324388b6f4617194ee25db70075c25f2f -->
<!-- inspected device_camera 20 light dbb9de3c8ca53b69ff83b5ac379136c937de94758017599cf9336d7e0b0482eb -->
<!-- inspected device_camera 20 dark 34a421dd99857afbd05208c9032fac86215db0ae5cb972bb1b3c3181ff04bdfa -->
<!-- inspected device_camera 24 light 8dd937312f81a3a8aa459f788134c692b8648a1342c54994da35ed3f7f5d7cd9 -->
<!-- inspected device_camera 24 dark 51222d34aa8efb55887ba3a61e49cd8ade5457e495c805b1424914df7319616a -->
<!-- inspected device_generic 20 light adf45438eb4bf8cbcb4cad940f1d4ce604bf1c572e297693d61d4200cc748d95 -->
<!-- inspected device_generic 20 dark d3c6df3e3e148356e1c3a314a18af10784e7847a4dbd0ea0af143ef4db6db3ad -->
<!-- inspected device_generic 24 light a23dcc56f936d73c2b0112aac948b7e8101d97927652d5c61a19a65b4c93d6e0 -->
<!-- inspected device_generic 24 dark 818abd2f26f72f368cc421eb19edff168e5e9a27c3b6d44eb21ae06b20ce8a1c -->
<!-- inspected device_keyboard 20 light b49597d8f3474bc39015c0aea7afa7c1d79a4d135a725c405aa8d87ac77a4f15 -->
<!-- inspected device_keyboard 20 dark a2ccb70ffbf100ffb15bf16902083d878f1396bffeb0c09d72e61d73373052bb -->
<!-- inspected device_keyboard 24 light 3c6ab281c6b7451027e69ce2f81106dc0f50bfd243714e9d69fde08dd441b696 -->
<!-- inspected device_keyboard 24 dark dac02111e7eacdf515f2db1fa81ee4ca82bfa65f346d4ee65536f9067a5e247b -->
<!-- inspected device_manager 20 light bb74b5d1277601e621ba0d24ce4f421ca7447065520b9943658e93573dd48d1a -->
<!-- inspected device_manager 20 dark 85ecb753f51e7f8dd8e987831e3b6c92faedc0443c4c8b91e713eca780836a87 -->
<!-- inspected device_manager 24 light 032dad440eef53e15fd9696af0e9491bff29d58415594cb453384ef454969fa2 -->
<!-- inspected device_manager 24 dark 86d337c17ff8989e62d8623c3a7d2269326241572339c54a41631daa7845fde8 -->
<!-- inspected device_mouse 20 light 80c11529df0884734c943a5d277846741186d4dd549a3c629c03080a17b1ca3c -->
<!-- inspected device_mouse 20 dark 46ba83841559793a96d59b1e388df68df78ef404263cf25c218f70ade2eba7ba -->
<!-- inspected device_mouse 24 light 66844a38d23d48f6496045ca586ae716341d3b103e350f8cdce43d8bda65237e -->
<!-- inspected device_mouse 24 dark 789381d0b97edf625ae09fbc5e29a0643a7088063a3bd82aae74feeb41108e1f -->
<!-- inspected device_printer 20 light 0212ea09c7cf8b07956164fd50b18b2c2dc1644a0af18b4af62c547eabd78361 -->
<!-- inspected device_printer 20 dark 029a7efaf961814f71834a717f7879640a0e960f72feff41de1fc814005980a3 -->
<!-- inspected device_printer 24 light 2e4f935001fccfd3cfaa5442a1e9c02a79b3c2d67bae54a6d84852051260752c -->
<!-- inspected device_printer 24 dark ee2a757f7048e5f978be5cc2ed40e5109e58872ece228609366af006157143bd -->
<!-- inspected device_scanner 20 light 4264118d0e58e413342ccec513722cf5c9745bdfd50cacc3d6ae6e7833f9f008 -->
<!-- inspected device_scanner 20 dark ff7fb76fddef3814d5c56d79466ae0fa21391fba96afb79604ae308f3dde1612 -->
<!-- inspected device_scanner 24 light 55e619d0bf832b33350205f8f5633997d90ec1dea082a9887bf76f36b85f580b -->
<!-- inspected device_scanner 24 dark 121d3d5b44a47df16a5a77406a9adcb0471fed8a844bcdc7b990aa3cf9865b50 -->
<!-- inspected device_speakers 20 light 54a3376d200279bbc82e7ea6110662a7510d1e606c9de38cef83c93ac40f80b9 -->
<!-- inspected device_speakers 20 dark fd9b915c1ff2afa18d93513b40cb05810dd4cc83f051dbdd34115403b6fe61ef -->
<!-- inspected device_speakers 24 light ad8238e7523b38c7799ee654c735b6bb3a29aeae9f253b27266652d665a040f5 -->
<!-- inspected device_speakers 24 dark 7777915d3ad9e0becab4a855eadba2e5aad083c67e54b8d482d1294804bfe363 -->
<!-- inspected disk_management 20 light c86a07a5a830ba0f1ed32c1870c8749bc9f0641da81f142ecefd4b65ad77a1f5 -->
<!-- inspected disk_management 20 dark cc1d0dd2e38d73b045b9023fccfce5ccc266928702cfac8e5a6784f9241fbbf1 -->
<!-- inspected disk_management 24 light 1f9316d289e76a4b3857093ad1db84ced94ef3c5ccb9824c86681be4aa35925d -->
<!-- inspected disk_management 24 dark 360058970e4e8f5cad8c59ee352159ac094201945b5c224be1471e80acee89f8 -->
<!-- inspected dll_default 20 light 8f0c95b74eaa9df96d76fa498a66e4be1b8350d85475248ac265d637c0cbbf85 -->
<!-- inspected dll_default 20 dark 3ecc948d3944dd3bfa3b17bd4cd9753fbd7002853a59dfa7858ee4bd630aaa40 -->
<!-- inspected dll_default 24 light 2510ad89690dbd7fd175e2c524b5cef0ea1b02b303e49f31c63b15bca95e01fe -->
<!-- inspected dll_default 24 dark 58d03974c87f8343b262af6e752c167179532968db24cfa889539da334dce120 -->
<!-- inspected drive_fixed 20 light e2268860fb4e2fdf864bee397d3210fa10b81c5f97563851f6084cd06f2e40e9 -->
<!-- inspected drive_fixed 20 dark cfb2046356964641e817f063d5f7ca44c6eec03af609f2d003917b507fe80b7f -->
<!-- inspected drive_fixed 24 light b0914410b62306c2d0bce2a441323c056abd9115fa2cc4ae59a2a0a4442500a7 -->
<!-- inspected drive_fixed 24 dark 8245f5cd2e37db33959047973a79f9c5124fddab64420954b436888da9fe7e6d -->
<!-- inspected drive_network 20 light 6f37dcb301425c7375a70425a23b24821fc7114cdadff7d9116fb3b2b6d05606 -->
<!-- inspected drive_network 20 dark 08e262c2c333f5cb54957c2d5b7baf416973499b4b4049823a8a7ec9b02b2dd1 -->
<!-- inspected drive_network 24 light 6ee5f0251df546f9336633b948a22285275ededc755ae70661da6045437d4fb4 -->
<!-- inspected drive_network 24 dark 01fdc7ad5c26010d90328ce271c6be113da201aa7ae9b0a1cb13961f0065eeee -->
<!-- inspected drive_optical 20 light bc51538a2a0004523cc50f533de83587751c7dce3488f683a6ba8b98766a1523 -->
<!-- inspected drive_optical 20 dark 52255900987d56a6930d7fc5bf2ab73ff51a6155a75e8ea7266546a3c8dea10a -->
<!-- inspected drive_optical 24 light 063817b52761dfe71577d7c3029d6921dca850cad114f541637adc3b52b61cf4 -->
<!-- inspected drive_optical 24 dark 20365906a98f7354fcab64421ace972a7330062f6daa5e104691b9030ebe3fd9 -->
<!-- inspected drive_removable 20 light bc9ff08e4dd1bf1f1dca50ba6395f7294a13ef8cef36ffe00918453e037d87dd -->
<!-- inspected drive_removable 20 dark bcfc08a21ef04a6a43898c90a5a8eb4e6d2d0a4d4d989bec296950ba2f0510de -->
<!-- inspected drive_removable 24 light c39f547e42700dedf3c8036f796f07ccd597ea00822a126a96f61011db732244 -->
<!-- inspected drive_removable 24 dark 4ddb7b4d844253638a70b38ae5de2cd105dc2acf3717b9f679a58e13feb09deb -->
<!-- inspected drive_system 20 light 1ada899fe842c4dfad52aeca09502e11324d164e5f90b18bcb1b89a748e375aa -->
<!-- inspected drive_system 20 dark 39980c87d1144873c41e4ee0f8c27de6f42258c017d2731e8b96729b9b4a87c8 -->
<!-- inspected drive_system 24 light c5b35dec4cdb5e4b563e9acc7d87592b21e8920d6fd0c61f24bd8f61ff69e5e2 -->
<!-- inspected drive_system 24 dark f37cdfac30a731c2418021bd121af038b96178e8f718f4b08b41c6dd85f0132d -->
<!-- inspected event_viewer 20 light 86eeb723e68fea727be970f1343172f4df820d4b2d0cf85e3eb26a65248b5133 -->
<!-- inspected event_viewer 20 dark 23dacdfc7409854f13f46a623c92bbf9dab1a54514019dee22131e5cbbf6e2e1 -->
<!-- inspected event_viewer 24 light 73d903b63b47263c91716b9d6de61bd6cb05c66ce5d303cda1f1eb3eb28c589e -->
<!-- inspected event_viewer 24 dark 5c7551bc3f6101141e58d5e33d2b23ad657deae5c9922f2c117f48bb6fb91eb9 -->
<!-- inspected exe_default 20 light 4460fdc479b8e87080a4d93e6496c2c7e628a10c4213025afe288f15bde5a419 -->
<!-- inspected exe_default 20 dark 355372314b7ca9204a84b0232c7b56cddc02703c04e9ecb3f1242df95ed2c5a0 -->
<!-- inspected exe_default 24 light 51a1348909b780a672878ae5dcd999d2935c62d5c6a51335ea9e751742935b42 -->
<!-- inspected exe_default 24 dark 17cd73c9a254cf2849cbafefa69183feb183764311f5bd745631f6ca52b4ab34 -->
<!-- inspected file_archive 20 light 04a137cc84c8e624bf3a62a676ddf62b246b5367e2d2c0239b96852fd51716fb -->
<!-- inspected file_archive 20 dark 463d040640ee0249027c8418d56b661f2e3e595856045070d822947c1d8cecb1 -->
<!-- inspected file_archive 24 light de590a16ab483a00e3efc106af0eb888265c7d29cb7878e3d4a1ab994dbdffef -->
<!-- inspected file_archive 24 dark ffbb282d51fb9645fedab6c9064ce92e992c1473a9cf2d591ba74961f5c7ac95 -->
<!-- inspected file_audio 20 light 84738366f82387739010556d8024c8e26722867dcac9e148de09240af0677497 -->
<!-- inspected file_audio 20 dark 77f9f420ab3e51d50f481509e02c6a080836dc4e7ee403527c32a81174d6c71f -->
<!-- inspected file_audio 24 light 20e1c2ea6bbc20a1f3e37bf804febefd602c5a23092c14728f716e32629c3b1d -->
<!-- inspected file_audio 24 dark 4203928d2a101012af159613c398a71e28d5732b467b671a0f66abc81c1266bb -->
<!-- inspected file_calendar 20 light 70c44eca24a73fc1312b95eb448bd31d3ac00e902f38fa092e9eb17b15ceaba1 -->
<!-- inspected file_calendar 20 dark 89c19fa6e414cc0268daee3e0666204404b399c8bc07ac2b9407f076576ea504 -->
<!-- inspected file_calendar 24 light 6d3d95ea4bb14814431573f13fe57bbb34a518c09742afa3928960e35b59d93f -->
<!-- inspected file_calendar 24 dark c38d78dbb13404277c5d06e433f728b9971a6b501125ddfe53a1ee135b01b7d9 -->
<!-- inspected file_code 20 light df618b49f3d67e089cbffbed167312b72d594cff6f0db23d9ed22ff5b20f2962 -->
<!-- inspected file_code 20 dark e3ce64e63a0d2c65458d3b873edd88e4f64ef26c5664860709c09fc741777188 -->
<!-- inspected file_code 24 light fedcba109861e952526a8cae33a786422d703b8298593c49479fae7f60d9794b -->
<!-- inspected file_code 24 dark 727810747f354d159169d0bd5f9121d8844528882636e7e39efe7114a47d6fb3 -->
<!-- inspected file_default 20 light 93ca9711c6ddeb2db4638fdef732b11d6e61a233f34a2e3a09a13bce87286cd5 -->
<!-- inspected file_default 20 dark c57a10f8c11edd550cdc0ad777abe8a335477ff12de30d074870eca962ce865b -->
<!-- inspected file_default 24 light 10439745b70e95d2ab8f886098451c68d32e551776e2992c30176ffe0eb85c3b -->
<!-- inspected file_default 24 dark b6e62ee69f38ca25eb7ae4d5b843e5f3a555c1995f7223edcb3191de5a63fc2a -->
<!-- inspected file_disk_image 20 light 294c8bc03411a24b8788dc48b8805a469d63422a604afcaaf3db5647c2d0c0f3 -->
<!-- inspected file_disk_image 20 dark 2de969e0a5b9b8e5eab578ca981fa35366f3b5bc0d2f485306cccb65ffb7d4c7 -->
<!-- inspected file_disk_image 24 light 7f9021e74802503867b337bf1a6f394e17d0347416fee0aacddc760eab8ffc2f -->
<!-- inspected file_disk_image 24 dark 05af2bc6ab75e3c4bea1ea91d2cb8e72dac3618599693ff10ef0992f991b7b6e -->
<!-- inspected file_document 20 light 6381a4f00b93fbb85d435c2bb6272137592d767b8fdd572d3ecbfa4fd198f57b -->
<!-- inspected file_document 20 dark f2721bd75a4abfc357b727af2026ccc37efc85c33d25196ef83afdd38651b489 -->
<!-- inspected file_document 24 light 6de3eb30fce7aa716c70079282f0c7aee300d9c141c3b1f1f02d9dfcf53642ac -->
<!-- inspected file_document 24 dark 7618e1f96e1976cab473941bf0408c348cc56bd7249255a3150c7b27bcbb5046 -->
<!-- inspected file_email 20 light 3ad329dcab1a35939483cc3054dccca2b0f147635ae0613ad2c1e3a97a61103d -->
<!-- inspected file_email 20 dark 36fddc119078ef77216066dd1830de38970a544d83e2097c3ec228af0b4cb835 -->
<!-- inspected file_email 24 light b2bef484c713c2494719a598ad69ac47ad3f4ec1bbafe738be6d8807e9e247f1 -->
<!-- inspected file_email 24 dark fe6b173d35287fa77ee9d275e63fcddc4a80d636c2a6a13bbcb92937e63122bc -->
<!-- inspected file_explorer 20 light 2933df9295cad0a0ea5e0d61c60a01595b7c4b4001b8ddaf87451810a182a986 -->
<!-- inspected file_explorer 20 dark ad2a3d68ddf6d85373015e47834ce3b357e919a72d4016cee5d5fd81414632cc -->
<!-- inspected file_explorer 24 light 5116a3972b8ce6a8e6d4c3972b3afdc833b465fc94bcfc4eb62abd03f32990d3 -->
<!-- inspected file_explorer 24 dark ab5fd660b251848dc6ee3feb27fa1a164321b70a795c9f0cf74b3cb2182947c2 -->
<!-- inspected file_font 20 light 8fb7f5b6613f4495f1c6f5d47c63ce2b5a8abc1cb12f149e3b2895dc7ec9e5ef -->
<!-- inspected file_font 20 dark 4b595fb0c36b186c5ca774463b583663104892b11f7117272c55075672f36201 -->
<!-- inspected file_font 24 light 6d18b9caa8bdbf6045edfd6aa8edf744f54378513e11a96fcf8762830d2c8001 -->
<!-- inspected file_font 24 dark 472743ce720afd8e7b5cec3722b8b830a1b91905e6c2a80f3ce9f6291ff874de -->
<!-- inspected file_image 20 light 6458e3215ebb23c0523fde45fc3b04816d086f9f1df341324fd20af9973cc7b9 -->
<!-- inspected file_image 20 dark 5f44730a9158980beeb8fe7e1785ef1d78f007d07ffe4c8a4ddaf83b8aa9b8d9 -->
<!-- inspected file_image 24 light d450905e289a2d71e9e7e639a97c021ee180cf1a323d7f348600bc7411c5c01d -->
<!-- inspected file_image 24 dark 7a3610f86011f63f6957f9494c4b0684e6b155a9dc75d92dded5cfcdbdb892e5 -->
<!-- inspected file_package 20 light dc55b2d7d5fdb99e78f27a57aa5c76d76d00c556f2e6acc072be709d41a965a5 -->
<!-- inspected file_package 20 dark c32d536810e2c919407a73db87cc21ddfe938d4ced37d45df12daafbeaf443bb -->
<!-- inspected file_package 24 light 86d8c22f0f34496fad16a4616a762d42c715c34f3656bc64cbb8763f52400cc2 -->
<!-- inspected file_package 24 dark 2ffa7d608493a5f43ec6b91ece088c21a0c864d4ae75b87555809b85fef21fd8 -->
<!-- inspected file_pdf 20 light 7f8522cef4f2279d0f254758631fd345e6dc9b30782e486f7c60fa87395d916d -->
<!-- inspected file_pdf 20 dark d363f4838ccf394636b8c20e28bf0a117cbe7c39c97a251df8bc5d93753f8013 -->
<!-- inspected file_pdf 24 light 289caf95850879a958d766baeebf9f06dd783a26e4b5dd5cffaa9058a87111ec -->
<!-- inspected file_pdf 24 dark 1089fdb3234382f06e6a219b72bcf1b8420dd44f431b16735588a24d8502c7f4 -->
<!-- inspected file_recovery 20 light 6e45bbf3b3a67afab43dc55d118286d26ec5d6430b93fbfa86b99949dfbe9467 -->
<!-- inspected file_recovery 20 dark 44b39d8539670f53455025d3a01911708cc0334fb48c4c4b4bfe04a7c71f7e94 -->
<!-- inspected file_recovery 24 light ae363dd9cfcfab0832af4034d6a66ad70f5cae5a833cb477bd65b09ad032fd41 -->
<!-- inspected file_recovery 24 dark 7ea7cf0cb51546f9976d4913bfebc9284ea0f5b86f3c8e9328e6fa059716eed0 -->
<!-- inspected file_video 20 light ae87ab37b1e58181657bf5d5185a46e6b9206811af6d732e4764ca5446506c9b -->
<!-- inspected file_video 20 dark 36bc2c00048bea75019562c12b5fd398ac812c99fcdbfe0776f1c7d94e715768 -->
<!-- inspected file_video 24 light ec938592f0202c8feaf684d340b33c08bfae60cf2516ca80d9fd8f9813a141d9 -->
<!-- inspected file_video 24 dark 10fb4083a1dc5a39eda123088e07ea74d1adcf8ffabc8e929e0f52f6f2eb7bb2 -->
<!-- inspected folder_closed 20 light 3068ac0c303eb03f7eabba98d9fe67020812cb7e92c24c5776c419a0a89cb972 -->
<!-- inspected folder_closed 20 dark 017435d1520180c84af8ac1a9aebea9c5b5c15d9e4268b8d093b2160234d7115 -->
<!-- inspected folder_closed 24 light 58328c3b4356703d6b04cf0d6123e8c9138baa64b7b5c6750a971a68acd6dfe1 -->
<!-- inspected folder_closed 24 dark 69e084289825e17fb88d203176ee634476ef64dd569730fc2ba2fb317e5777c8 -->
<!-- inspected folder_desktop 20 light edcada4c65d76fff1c9ae8160de8ac9f2904e1cb91bdad4f890bdec6faf7b8d4 -->
<!-- inspected folder_desktop 20 dark 11be6f8bf0634c2909173bb301f2c87dcc9d06acb5a73025135b7ba912f017b2 -->
<!-- inspected folder_desktop 24 light bfce86f9761f478ab641baa8fa1a4af8016f8a9a4763aa77472915e592152e4c -->
<!-- inspected folder_desktop 24 dark 20f865c1fcab2828a44770c1789e365f44ca3263f7c2a8519be588d693af9b1b -->
<!-- inspected folder_documents 20 light 5ac5b344a787483cf6927fcfef394c6c18754f5f9245eb99ac464287759e2e32 -->
<!-- inspected folder_documents 20 dark 1c0398e3e41aff4f3f9f4075d9b85ca968e9253421059d55bcdf9e836fc32588 -->
<!-- inspected folder_documents 24 light e918b732fc06d16221e6ba1fe97ad085392edaa6c867d77187802cb663c852ad -->
<!-- inspected folder_documents 24 dark 5b89278c0a177c75d332589dd0a694f490c16b4c77c13113f2ebfc8a93017f9d -->
<!-- inspected folder_downloads 20 light 9c02c83773d0a0bcf6e0ef7a8364a7e43ffb10238ce339b89a832611b4e36482 -->
<!-- inspected folder_downloads 20 dark c1136038fb7b73e952aadb2b77627138aa530f846288bafd901dedb6ec657de5 -->
<!-- inspected folder_downloads 24 light 6a242f6608a1783ca0275534bc4ba76f7abfd83f65363f49df55e8b981c7be86 -->
<!-- inspected folder_downloads 24 dark 60ac433c420eb6b0fb07884b0dd133f527ed4d740761d69f3a0006342c040ac1 -->
<!-- inspected folder_libraries 20 light c89ea7db97198143318f30d7f77c04b462c5f07f3a5a1e8afac9eacf389ca32b -->
<!-- inspected folder_libraries 20 dark 811ffa93d0621e1c4bf516d669b2f0b47a6b4a4bdb85023a763888c3253354e5 -->
<!-- inspected folder_libraries 24 light 7777b769fce50789e282e142cbbcba41235b099feedcb5e9e16256d9e558988c -->
<!-- inspected folder_libraries 24 dark ceebe9bc200a23212cfe7e307987034dfe98392e69831deb1fb01b809a55b324 -->
<!-- inspected folder_music 20 light 52ca59b293b5e1559a43447e0a7eb295bac0632872d500795335090a82bcf448 -->
<!-- inspected folder_music 20 dark b27e1537c931241bd1869aed1f3b46ccc4afa4b578814f931e111685c2cf5e4d -->
<!-- inspected folder_music 24 light c3a8c7b3d04f05f52b69257ddd29e961a875cdbd5cc91d0aeb5e24ff3cc03078 -->
<!-- inspected folder_music 24 dark cf031343fd0d7c4567e8dc9a6b722be9df1f4da8a85fafa1ad93a6ac665af4c2 -->
<!-- inspected folder_open 20 light 0c0c1534325ecfb1f1df0b824996d071d1a6e74da2b3c7ccdd6f18feebf62e95 -->
<!-- inspected folder_open 20 dark 631bc6b1b9513db3d23f7225fa956c95997ae806c1d28638da128b6767f3e1ff -->
<!-- inspected folder_open 24 light 19f2cf05d1f2cabae0fb17cb93104d2abb58941a193e0f5c7d7ba6844619cfa4 -->
<!-- inspected folder_open 24 dark ee5bc03cf1757e0f7309099637b9aa84758bf4ce82b18b7ccfc6ca1b412d6abf -->
<!-- inspected folder_pictures 20 light 71f73d4c48349c0084e81ccaa5cc7b00890f0ce6e6811356fb7df0b5f91e1e1a -->
<!-- inspected folder_pictures 20 dark 13d3f4063fdcdb65493a2bec19fb813d1031b8abdec7e4cddda92906101fea2e -->
<!-- inspected folder_pictures 24 light 86923ba0f0e037fe54d1b5814b2ac14eab1ed3ed44a56262976f7ae9f1ebe992 -->
<!-- inspected folder_pictures 24 dark e2ecd9819662598111fbef83b1c508474214eb57f76c5bf51b5e6f8d13567f2b -->
<!-- inspected folder_screenshots 20 light 5607c9c4095f49a4edeb1d17de52af8c26c2e780c414c97abedce688afea1bad -->
<!-- inspected folder_screenshots 20 dark ae3f0f6996cf11e375a59c4963fb7cc3f958d90afdd0dc34e930bd302a925a48 -->
<!-- inspected folder_screenshots 24 light 5374ac69d9f0fff11160c56a5f393f2bf141adf4d8a7d91abab80046bdea8139 -->
<!-- inspected folder_screenshots 24 dark a3899d6f0245b65676ccc03633ebfb3a8410501da2b27c5774fa7b1209de3b21 -->
<!-- inspected folder_videos 20 light dc3be2aea1d9e48388f70ee7df9c77bce98062cd107bb82542880fad7a94051b -->
<!-- inspected folder_videos 20 dark 56e1682e296a539f498aad8f1fd675e0fd965ceea7b53de4c10b8a68bdd9fc10 -->
<!-- inspected folder_videos 24 light f5ccef892bd198beefe8fd4ea2060d564ac779b10e4442b66b3dcb386572912e -->
<!-- inspected folder_videos 24 dark 2b82fc7a911b67e87c492c2479f409a775a38d8432501de65f126a822cd04f2a -->
<!-- inspected gallery 20 light 792a42b609c0964089db52a3c0b7c1481b9fd26f0139ff3353fb07ebbe42f3ff -->
<!-- inspected gallery 20 dark 77809b6c976c13f6232c447abc56c62882beac490634eed74b3da819cb8aabe5 -->
<!-- inspected gallery 24 light 22e8efd72a94f4f9aaa3b0f24c1df79b3af27cee1840c11ca723a53a84ab4033 -->
<!-- inspected gallery 24 dark 1868568edb0742dc49cadf9ad3faf7752b6c144dac063cbb7ef7a7c367f258f2 -->
<!-- inspected home 20 light 74b418abcd1f8ec91d754e360244d15955fe5135405cb3acf2284cb33097079b -->
<!-- inspected home 20 dark 715ac1ee2b252293e9bf66cc7981edca4bcb4513fb298a1b96a66b1629fb53e7 -->
<!-- inspected home 24 light b19a337964a93a193c733b9899c4c901acc6238f1f59f7074b2335cb89d9c98b -->
<!-- inspected home 24 dark 8a016d0ab27b2a5e68a0406f218933d50833cd062af84d488e27f628e4f9f9b1 -->
<!-- inspected installer 20 light 6197c5aac70f860b11c2dcfda38947c2283e4c25b3d6236bfa2a0ed0389c4745 -->
<!-- inspected installer 20 dark efc6672c37a333742026099f93142aebdd383c51a0981ceae5cb65413e6ae5c8 -->
<!-- inspected installer 24 light e8641412929697f8226be967c470a9f9cc4a657f6c96191120bdf5d4b43af2a1 -->
<!-- inspected installer 24 dark ab1c0e8c89db21478eca6a65ddf85451f1c74997455719912f88ba6fa678f51d -->
<!-- inspected live_captions 20 light 4e85a88f937ecaa31209b9655ea0b9c1347139443389a048fc43139f2c1183b2 -->
<!-- inspected live_captions 20 dark eb5cfae5913a3d32a2062a83beaaaaa287e71df5a5a5cf40959c0d4433d1335e -->
<!-- inspected live_captions 24 light 405bec678a43eec74aad15d3648cca473da351b2136537458482502977136975 -->
<!-- inspected live_captions 24 dark 060a049f2fe2cd329f5b4df2fc69f1bc4a530a39bfae532eb0f0ee8f85146238 -->
<!-- inspected narrator 20 light 4e7a00629ab7e408a23f2b6e1c2c0ca17dba445bafee9309d8522a26b86229d8 -->
<!-- inspected narrator 20 dark 52272dcc5d77264478fdae9ce2c9626613c4ee93d0e1b33d6d808182f5249bb8 -->
<!-- inspected narrator 24 light 221b1aaceb6127f4d443da06f5a87e1597bc069c5bcc0dd215602b30d6d85e5e -->
<!-- inspected narrator 24 dark 51fe49a04a19d13ae1b9b65645baf495c50b7bb3b94baf8490a22a12e8a5681b -->
<!-- inspected network 20 light 42bc211f5c3cc0a82f3c1152411b72a945f5224d89294911e4f9b835cb5f9124 -->
<!-- inspected network 20 dark 73d5466a666dd7a060766c639ca6ca24cbed07f60b4c943c869d69d0578ab844 -->
<!-- inspected network 24 light 33e435f0b0374745a11f4b0ee4482146856d3c9f275b5cce19063e0acbbee383 -->
<!-- inspected network 24 dark 81be3b330044a2a83728ed199cf8ecab48bb3d2780374362f58b11ac7f315888 -->
<!-- inspected network_computer 20 light 23756c36e219a260fc935834034c4fba95802f0366d8db95bcae90d3c820dbce -->
<!-- inspected network_computer 20 dark 3d64ebb447ee6e4869b69a92cfa19b235be36bf6c14a6f31174b113bca8c487d -->
<!-- inspected network_computer 24 light e8d8e9c505cd056d9df8634ab098dd68f531b50542a56e4b358326057eecf761 -->
<!-- inspected network_computer 24 dark 89b7ec3a5bbc0abd9158e07904768a9c90667b0bbc6b2b9fd9814118efcd13d0 -->
<!-- inspected network_share 20 light c6103dd11df572f0d2fb3b4c25b9c360cf70852fa2530e282abb78e6bbc833ba -->
<!-- inspected network_share 20 dark 757d42c3cbd22e65aa20e111e830e2eaba2a6bf45c9792614a1eb0f8f0f9d7d6 -->
<!-- inspected network_share 24 light c03a38b8af972efa109b8ac7300850fb10ed8fb42f5402078198672eb57ec09d -->
<!-- inspected network_share 24 dark 730444eda3a4e7b9c63fc1fbc4bbdf2d73bef5335a05d706249b0a8b2a5e0279 -->
<!-- inspected obbrowse 20 light 8032456ed92feee1fc4ccd1f6e9b3786b8bf096297c81f068d5b29e62e8118d7 -->
<!-- inspected obbrowse 20 dark 1215466c84341ca8d97cd84d38811ddd24a9ef7a10a0d2b4f06e2ca4e31aee8b -->
<!-- inspected obbrowse 24 light 3f7338c5cd29c59de025880f534f46f1e927b4085f7cbd84af156b1be892fbfb -->
<!-- inspected obbrowse 24 dark 2ffbf042e045bb6ce860abc75fba35019bc0e7c9b1db185ff529480d09a0e129 -->
<!-- inspected optimize_drives 20 light 1feb6e5c9db0b752644171593debea8ebf0039d99f557ad2378931092403057a -->
<!-- inspected optimize_drives 20 dark fe2b3305648c66baf664275de87eab477c1efc27d936df0b84583d59a51a737d -->
<!-- inspected optimize_drives 24 light 0ef62592e0eb06ec3bc7d4a8ed9538d4d6fd77a41fe7bf0d6c8eb1cff261dcaf -->
<!-- inspected optimize_drives 24 dark 2e75215a1ad0d0ae631e520fa734a8cf9655aaf4678dbfb471404fcb9464e218 -->
<!-- inspected recycle_bin_empty 20 light 20205178f80b81ce9a30687aa7b6433d691f6125a69348372b492366ac244869 -->
<!-- inspected recycle_bin_empty 20 dark 8561a6781e4b4f141cef5a27f0c76f1f3476ac60b6d5764ff53687070bcf3688 -->
<!-- inspected recycle_bin_empty 24 light 88ea513836775b2835c6418a6f7cd74125d5babeefccab3fd156c117c407dddf -->
<!-- inspected recycle_bin_empty 24 dark fd5374ae4b107f2ac520ea72053e339c3a748c2ab6f8d719f895e1b9e117a55a -->
<!-- inspected recycle_bin_full 20 light c7cca8917825a131ae87a128fe07e15c5eba1a479a87565e5e83f771e695ddea -->
<!-- inspected recycle_bin_full 20 dark 528fee1da57b7cd8769006243a51b0a380825c5f9bb03b3f9ffb522f515bba18 -->
<!-- inspected recycle_bin_full 24 light 313e0fbc25095820783cddd9ec1510c803baf965801d34aef5c2611bca04466b -->
<!-- inspected recycle_bin_full 24 dark c49aaa62f3decaadc3c2f309777556d9cdb027b160fd027700d69109936d81f4 -->
<!-- inspected registry_editor 20 light cb09923cdd749168920627abf4cf74c80ebd4affd6212261597fadc672c8fece -->
<!-- inspected registry_editor 20 dark 73f0950cf036512560c6576193554708854c9be5569aaaf9235c921d60709c91 -->
<!-- inspected registry_editor 24 light aab14323b7a573b2e030cd2d7531915913db5b5642366bce289ee50667e4e2f7 -->
<!-- inspected registry_editor 24 dark 7d80e03a19ad64dfd06239e86c0058c2c5b40e805b5a3377ad2cd09268549db1 -->
<!-- inspected resource_monitor 20 light 462794ece3eacc5839f072c8f7d32c48cef09e5576e1b7c5691bef25c0596341 -->
<!-- inspected resource_monitor 20 dark 8357fc89b973b12a89c23f557c33fcc2642cee14b26e912b83ae713681756a57 -->
<!-- inspected resource_monitor 24 light 6d5ff46a405f1634f13ea1894fd212e983b325e7ee6883ec3539c62ef16c03d5 -->
<!-- inspected resource_monitor 24 dark a80d915d85b092978f0c350c8eb4eb7b5e0bd989ce2964274b649285456cd49d -->
<!-- inspected security 20 light e540dab8370e9c182006db0b08399b0c105907e2fb0692dded014b3487036d0f -->
<!-- inspected security 20 dark 2e126a9ba1589772a8e3a117fa35a5185216a2a1910149de6b7ac3b21f75cf40 -->
<!-- inspected security 24 light 78a9cf88eca231a89b57100247c1901d81274368fd1513ca6a0d3d64c05fdefb -->
<!-- inspected security 24 dark b8a9b431341381e1dac25ad1ba1288bd14cf71a61111dd63f62a3eb5c71bd30b -->
<!-- inspected services 20 light e1704ac2285cbdd5458d4eb651106b4e7cdc84b4f2218e1673a9b77721ee136e -->
<!-- inspected services 20 dark e5d77115da987eebd02c721ba953a24c8102d1860e9e0b00dac98d8a8d31a75c -->
<!-- inspected services 24 light f4e0505160064d4b7f0a275e084af28ff0ad50bac80a890c1c5a6fd0d2a14009 -->
<!-- inspected services 24 dark 857f3fdbf077b6f7ea9424afdcb2678440d37fd85233816487706c0451c5e299 -->
<!-- inspected settings 20 light 7fb6328d8acf8230ed42b149412ca874db886dcd53e1f8a7b8159e7fedfab6fd -->
<!-- inspected settings 20 dark c90bcb2120f52fb38a87e7e8ae8df3eaeda5fa093e05371cde90c8b3585f9e85 -->
<!-- inspected settings 24 light 9bc221d3b4e2feb38872e0fb5daa7ee082dca5e3fd3f461dda12729d401ecbe0 -->
<!-- inspected settings 24 dark 8768da220d824b0913610f7dcbc6c96f867e9a2d4ded8607a587d5b518a11302 -->
<!-- inspected settings_accessibility 20 light 4206d406549a28c5e53d9bfea1109558435f32117027a021c7af1d19447e1555 -->
<!-- inspected settings_accessibility 20 dark a26133e74f460b95855ece155063e1e3f44713ff8703a0994925e79a1fbb4e7d -->
<!-- inspected settings_accessibility 24 light 747ff74acee331525458c64f12260f178f80b6cd7c66286ec508f11ac213a1c3 -->
<!-- inspected settings_accessibility 24 dark cba1ccc2a842a1a3af7ae8b1b04c5e8da2761c2a2d4cd4c4d66704ed382e4f8d -->
<!-- inspected settings_accounts 20 light b13263f9cb121377912b7aa864376796f3bbf0ddb31dd7ebc46a43e98447729b -->
<!-- inspected settings_accounts 20 dark 6b866d8a9a4b42e4e872d0fd63c00cb1ff5a43878de94bcdb114c3008c0bb06f -->
<!-- inspected settings_accounts 24 light 60b49aae5560bc65ff798837663f5cdc50af6f75e5c9e46a9620e9a8979120b8 -->
<!-- inspected settings_accounts 24 dark 6a7a31ab45c241d05f52acf73054634ee64010665e7f94e906d6980f13c935d9 -->
<!-- inspected settings_apps 20 light 9e6505ed33d81121cad49ddd0894d5f182497a67688dc7db1f365919ed0d6f9b -->
<!-- inspected settings_apps 20 dark b59687790a26670560a4411811930769bb02668a50ff40a930a479d83d082f46 -->
<!-- inspected settings_apps 24 light 7c97b5df8501dc820d62ba88c0e5fdc68623c9e8fb985a69367d32c210878aa5 -->
<!-- inspected settings_apps 24 dark d7840cee0cb1a8c5816d032d9dada40ff29a94b5980f4377c5a4a77a5b6d4b5e -->
<!-- inspected settings_devices 20 light dd706efe56190abc6d31fda5e37848036a8a5bc2b8746405cbf8967938ce1145 -->
<!-- inspected settings_devices 20 dark d5de5e14237148c0186621d94d4786e7bbbcab6ed36ab40a2a2833e3cba935df -->
<!-- inspected settings_devices 24 light d6d60ba2d21bb6accdab97c8d22436b6da9fb6ab7b1434ee82d4afc147bc2cd3 -->
<!-- inspected settings_devices 24 dark 5389d7e0ed26116083d4c26906cfeccba36ab597f57ab3c8d7bf4135efadb8ae -->
<!-- inspected settings_gaming 20 light ff4f87e170e046cf0f27979da630254f1dbc702b85d154ebc392de6cba67526f -->
<!-- inspected settings_gaming 20 dark c31ddbe7f37dfb7f7bd442af57bcd74d0e1b4d3fb783e4bb29a31f39cda6997b -->
<!-- inspected settings_gaming 24 light 6c3c95265383293224951636b32f8ed4a47c2db70c737a2023722da77ce587cf -->
<!-- inspected settings_gaming 24 dark 9cb0314b3564181cd60ab38ec84456fdc26055a0b0a1b90bd42523e2f5c0dc64 -->
<!-- inspected settings_network 20 light 18bb9a1bc0933e455ad2ab09bbc72c80776d1ce42092335fe1454fbc6cd2e2b5 -->
<!-- inspected settings_network 20 dark 998d273545861e0de532135a487520941a4ac183dc9132965c56c093a4499bea -->
<!-- inspected settings_network 24 light 9f5a975f8942a7b55910180c02c18b0b0543304259a68d22d1cb2d8069d7de9a -->
<!-- inspected settings_network 24 dark 1e10171810078a6ea6e022f7c9c8a97d30675f1fd235d745d60363dd326c89df -->
<!-- inspected settings_personalization 20 light 43e1d4cabd67c8eb3df6a7b9f18eab82558754297cf934a1cf202511651af005 -->
<!-- inspected settings_personalization 20 dark 9e6d93a6be1678a20349d60076d5c13e9b94d291dbec8b2f5f446ac1893ea801 -->
<!-- inspected settings_personalization 24 light ebb8467b1607033989d047ba6cb4520fcf462e1a9916252fda8facd1d77af23e -->
<!-- inspected settings_personalization 24 dark 860b3793894956a9f577f69457bc3bbbd4737c8e3727680349537f69eb92ee17 -->
<!-- inspected settings_privacy_security 20 light 6e843e04f37269563abb1088aadc03b342b21f87ea8879e5f82d4f1561a1beb0 -->
<!-- inspected settings_privacy_security 20 dark 3f67e148a833750c1bf3f6f23e64033e0c0e67884ae66cd1e9ceb22cfc356e7c -->
<!-- inspected settings_privacy_security 24 light 6406a7384869e4c2df608a568a4f79a40bdb49086e0961b0814b7eb545caabe9 -->
<!-- inspected settings_privacy_security 24 dark 2c77d40c2df7901c5127e4118c9dfde52e505aacd292b9f358b704fff0ede634 -->
<!-- inspected settings_system 20 light acf080f9ec587f8a2d982f62efe6f5dce5444449a8d2059ea4f024015bf3a28e -->
<!-- inspected settings_system 20 dark ae9780dea8da065f8cc230d4e1ba6b755a55ff73772d9bf3051b27268224a5d6 -->
<!-- inspected settings_system 24 light 010d573e8ab53986ae26d863341d9539b297f2fdd837dfa4d27f9b47f0b3f7ad -->
<!-- inspected settings_system 24 dark 274e9c83513d88caff6092de03c34e9bf7893d7fc64cfcdca54ecf3ecc153faf -->
<!-- inspected settings_time_language 20 light 726a5ec4eceb9582e99755551fb41bc8ed579302ebd592da99a270330cec85f8 -->
<!-- inspected settings_time_language 20 dark 9c42eb704698895278315fcbf1d16210793c2e5e8982aa38e5f3a503cb96b03a -->
<!-- inspected settings_time_language 24 light be1c380f3b75ca2f5bef1586a1aff04ba5cd8d6eb88ef148e1d15278346ec9b2 -->
<!-- inspected settings_time_language 24 dark 9868b6bde18a83e54fea8808012fb026be30aee6f05a7ca630d00a3abb394373 -->
<!-- inspected settings_update 20 light fe6d8b6ebf130e2e0b83013e16043c81ca557f5950449a8e4f779fbca76c75f1 -->
<!-- inspected settings_update 20 dark b68faa4c6a07937bb49053def54be6e7451a77da48c9f6e209d333f36a013eca -->
<!-- inspected settings_update 24 light 8fd415a3085c6949d3a20112747f6e33afaa80b69b7d64656baaea2817d94c67 -->
<!-- inspected settings_update 24 dark 0a23a3fcb87a19d0effa4e228ab45d852c904a9b452b9addbbccc58ce2268782 -->
<!-- inspected snapshot_manager 20 light de17bd4a72f26f8ccc3224ecf98a30efdecaace79eccd8ad3a59dba70d6cb054 -->
<!-- inspected snapshot_manager 20 dark 8821d8a5c1f9b4ad9a4fccf1815e9147e0e8ee61c06022786a1bd5689be970f4 -->
<!-- inspected snapshot_manager 24 light 7939d56c16afc19b6f60150e770a481511e85a7207b16f0633a55c60a0181c17 -->
<!-- inspected snapshot_manager 24 dark 1cfed99addd1ce6bc7f3eebac8f52dbf223c3c921f137d0038bb19df63de146a -->
<!-- inspected start 20 light afa87d9beb7758022a9fc03132d3f35c4d7f107fdcc81af70d5be4faf8eaa2b9 -->
<!-- inspected start 20 dark d47425c195c90c63d61032bc528d39bf77ee89ef2e302009db7c5236f5b1223d -->
<!-- inspected start 24 light e26fa443431b7b3fcfe8a9cc63339743998441f1bb3e1fab440a8880e04f3d7c -->
<!-- inspected start 24 dark 17e9af087aef9280dfb5424280e1661636dc726338786d966b9e0cbf45bee112 -->
<!-- inspected store 20 light 8786bc780c0bdf68c6687845322bc9970199ab694f693fa4919d84c783f2960d -->
<!-- inspected store 20 dark d9d771df8632a4b928442c2d6e27401627d6cfc24a49c99060e7e3b3a12709d7 -->
<!-- inspected store 24 light 3a65481f6c4b0c068ca410cd6ec62c546a74068d8ad21348e597e43f970add52 -->
<!-- inspected store 24 dark 4eda5b559749457b3b8168d1a1413c25d0a783544fd3bf0b3d2d57943fdca33f -->
<!-- inspected system_information 20 light 2c894aa471ed3410c150fb67862de647cbe312550e977c6d837dc2c8beb96f7c -->
<!-- inspected system_information 20 dark 17e1ee8502661cdd0f7b6f7929d6c49112d8deb728bd310574ad585b8c36a7ec -->
<!-- inspected system_information 24 light a14de0f79d14baa8a7e23c02f36e4faf41fe78027b595f7476d5240cce1ed242 -->
<!-- inspected system_information 24 dark a286fc772d61a4a8be040cae9c9460825cf43715911444628f8da41dd1b19efe -->
<!-- inspected task_manager 20 light 44bc3d94638786fbb4802d0d660d5bd28b0ffa99b17297858cd3b7ece90451c9 -->
<!-- inspected task_manager 20 dark 9124ea1eb8c037c850c2f46ef30b35fbe869eded5370716c33f209719544a191 -->
<!-- inspected task_manager 24 light 9b8d611aefa12d1ca88f0bdf632ef4d65e59f6f3f49c3347554c47c5f548d0e3 -->
<!-- inspected task_manager 24 dark f9e49e0ea500c0cfb775f043e17d5f89045e66090da6b54d51d8d8d0a202f4cf -->
<!-- inspected task_scheduler 20 light f319423794e07ec66b62cc94baa75f91c063b614a21375e6446a67c03f099c23 -->
<!-- inspected task_scheduler 20 dark 3cd4f6daf3b34c989ce71ec13cc70cfb9ce39fc1f6b0315092a7868a9417573a -->
<!-- inspected task_scheduler 24 light 2eaa498d52d937516eff4eb43a6970ccb9db21d0a86e08a591bf4209857080c0 -->
<!-- inspected task_scheduler 24 dark 7f2eeaa99375ff1ccd0419bc5a7b97911594bead2f064ef54dd47cad80e7609c -->
<!-- inspected terminal 20 light ed30fce8edbf7fd0381241ddae3414c714b7cd12aa3d883b98e395c44150616f -->
<!-- inspected terminal 20 dark 42b97d05108fbc90980cbce01e83703516d94e7203f8e6a6fc9213ce483d5d3f -->
<!-- inspected terminal 24 light a469920298e1c3f4060b437ea05789e7558c66d8c5224a4627fb08a1a4037d04 -->
<!-- inspected terminal 24 dark 7bea5d05d1d0b7ba9949e822923512920a53178f3829d987ed4c4b0b39b8ec32 -->
<!-- inspected text_file 20 light dfad5a0df877e31e3c29c97f070e1990d1eadf2f8526c175e764b07bfcac3094 -->
<!-- inspected text_file 20 dark 0b4fcc8cfa4f028ad53c3347454f469a0fe4ae0ca4c78c96c588671a07cd25a1 -->
<!-- inspected text_file 24 light 513f20e86e74562ceb02765a55b1b10eacc335f667089c21ea189b026ed45ac2 -->
<!-- inspected text_file 24 dark feaabca69dfb6c404932ed5d2cc229ff722e1b598c116da239b08e110e0fe499 -->
<!-- inspected user_avatar_default 20 light 9c8d26782696c550cd0bb22cd3743d418971004b799dd0c1a5c347be52245a8b -->
<!-- inspected user_avatar_default 20 dark 6ffed0f7ae302191088a2814e5b5491994181cfae5f6bba5cbff5093003322c5 -->
<!-- inspected user_avatar_default 24 light cade5440f21bc02fca03ab20f5e73790a4173874ba89979cef1d16e499b54fae -->
<!-- inspected user_avatar_default 24 dark b73f0cb4ab2122f5bb98f6de83f151e9e99d1ab09446b040ea516f6e4b68a390 -->
<!-- inspected user_folder 20 light d48c0e906beec8015e80136360dd8251418832b1b45d8b0478891b054aed541c -->
<!-- inspected user_folder 20 dark cc7436ad46c6b80f9d3d610797eb5ae46cf2f458884a3f5636b9a049353a0766 -->
<!-- inspected user_folder 24 light 45e4e16f9e6c360235e73e576c1dc3b18ffb7d12d4b7e3e2f23cc139c586f989 -->
<!-- inspected user_folder 24 dark fee7f53dc97710aab3a67f30c58686f67eb052a8e4c783ee71b146ac2f0a46a9 -->
<!-- inspected voice_access 20 light 8bc7ec418993cb66fa7b0a6c5396e06a989bfce9c2c9634734fccf8dbcab7378 -->
<!-- inspected voice_access 20 dark 314647c26fb9491a3e1c8d71a32a2c90de778db7274af00014815ff4c943a6de -->
<!-- inspected voice_access 24 light 73475eea0722224dd327f1258232d381661e1435ccf46e1aae565a8c5a11143a -->
<!-- inspected voice_access 24 dark 459b099057da8f28898337e90fc91fe0363ab577272ba392162828a176407bcc -->
<!-- inspected widgets 20 light 1a686c98ed9d3654299b65dcc2372ff88fbef467c24f032818aebcc614ee4305 -->
<!-- inspected widgets 20 dark 08e02d15447174fea9fcbf873b542b0832285ccac4e9b50f53f980310d9ef0a7 -->
<!-- inspected widgets 24 light c2c206f15ef663dfd05b385d18e82aa1651bb2ecaa7269f6ccf2f4f23c5d2b7f -->
<!-- inspected widgets 24 dark 95bcceb2a0d5c9ca6492f7eb6669bfb9567802e98c65ff7f485afdeaaa5455af -->
<!-- inspected windows_tools 20 light 895a0d84cac87b93f3e384b9f7f39c9b16c6b3c9193c641914953e469ee46f04 -->
<!-- inspected windows_tools 20 dark 73d1ad9244c60f2a12536943605d1b8fa4d5f96f6b4d8954628838466b90761c -->
<!-- inspected windows_tools 24 light 4a0f882cfcfb9a7d29c3612cebe7aaa665df3651e6c455128f93b44e1f72c46f -->
<!-- inspected windows_tools 24 dark ccddc1fb538ce4d64e8b2f6fd79083baeb7db50c50c0060fd013ee7d599cc547 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
