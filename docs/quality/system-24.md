# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests. The downloads arrow head was redrawn smooth on 2026-12-22.

Measurement SHA-256 `8d72987aed5c50e2dd47f196fe79d6279c1ce4f586f66958c847e8398af0e5cf`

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
- folder_open | 20 px | light pass | Raised front shows paper | dark pass | Sloping edge clear on right | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- folder_open | 24 px | light pass | Fold leaves tab visible | dark pass | Pale sheet above angled flap | light clear separate visible matches normal centred edge-contained | dark clear separate visible matches normal centred edge-contained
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
- network_share | 20 px | light pass | Yellow tab above rail | dark pass | Blue endpoints stay distinct | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- network_share | 24 px | light pass | Three nodes aligned | dark pass | Grey stem joins gold folder to grey rail with blue endpoints | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- obbrowse | 20 px | light pass | Fork contrasts with gold | dark pass | Branch visible below tab | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- obbrowse | 24 px | light pass | Connected blue nodes stay apart | dark pass | Separate endpoints sit inside front | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- optimize_drives | 20 px | light pass | Blue stripes above drive slot | dark pass | Pale margin frames row | light soft-readable separate subtle-visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- optimize_drives | 24 px | light pass | Fine vertical gaps remain | dark pass | Green lamp apart from bars | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- recycle_bin_empty | 20 px | light pass | Clean pale interior | dark pass | Dark oval rim above taper | light clear separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- recycle_bin_empty | 24 px | light pass | Smooth front without scraps | dark pass | Pale side walls separate from ground | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- recycle_bin_full | 20 px | light pass | White scraps interrupt blue | dark pass | Paper shows below rim | light soft-readable separate subtle-visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- recycle_bin_full | 24 px | light pass | Faceted scraps fill middle | dark pass | Bright contents distinguish full state | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- registry_editor | 20 px | light pass | Block and loose cube separate | dark pass | Top faces visible | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate subtle-visible matches normal offset edge-contained
- registry_editor | 24 px | light pass | Cube block reads as one mass | dark pass | Loose cube clear at top right | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- resource_monitor | 20 px | light pass | Coloured traces cross in dark panel | dark pass | Frame faint but continuous | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- resource_monitor | 24 px | light pass | Two traces remain distinct | dark pass | Pale foot visible below graph | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- security | 20 px | light pass | Shield retains pointed base | dark pass | Green circle holds white check | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- security | 24 px | light pass | Badge clears left flank | dark pass | White tick separates from green | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- services | 20 px | light pass | Cog at end of list | dark pass | Coloured bullets spaced | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- services | 24 px | light pass | Gear teeth clear right edge | dark pass | Dark hub contrasts with rows | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings | 20 px | light pass | Blue centre stays round | dark pass | Light steel teeth catch light | light clear separate visible matches normal centred inside | dark soft-readable separate subtle-visible matches normal centred inside
- settings | 24 px | light pass | Steel teeth have clear gaps | dark pass | Blue core surrounded by steel | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- settings_accessibility | 20 px | light pass | Open arms read across disc | dark pass | White legs visibly split | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accessibility | 24 px | light pass | Head separates from arms | dark pass | Hands clear of blue edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accounts | 20 px | light pass | Round head above shoulders | dark pass | Gap beneath chin visible | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_accounts | 24 px | light pass | Shoulders curve evenly | dark pass | Blue shape rests on flat base | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_apps | 20 px | light pass | Three rows evenly spaced | dark pass | White panel separates rows | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- settings_apps | 24 px | light pass | Each row has two grey lines | dark pass | No square flush on the frame | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_devices | 20 px | light pass | Headband arches above pads | dark pass | Pale mouse separates at right | light soft-readable separate visible matches light offset edge-contained | dark soft-readable separate subtle-visible matches light offset edge-contained
- settings_devices | 24 px | light pass | Pads sit level | dark pass | Blue wheel visible beside headset | light clear separate visible matches light offset inside | dark clear separate visible matches light offset inside
- settings_gaming | 20 px | light pass | Buttons spaced on dark pad | dark pass | Cross visible on left | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- settings_gaming | 24 px | light pass | Grips curve inside margin | dark pass | Colour dots remain distinct | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- settings_network | 20 px | light pass | Arcs open above dot | dark pass | Cyan band visible | light soft-readable separate visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- settings_network | 24 px | light pass | Nested curves keep their gaps | dark pass | Blue dot sits centrally below | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_personalization | 20 px | light pass | Gold brush clears monitor edge | dark pass | Pink landscape visible | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- settings_personalization | 24 px | light pass | Brush tip meets screen | dark pass | Stand clear beneath blue frame | light clear separate visible matches normal offset edge-contained | dark clear separate visible matches normal offset edge-contained
- settings_privacy_security | 20 px | light pass | White tick centred on blue | dark pass | Shield point visible | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_privacy_security | 24 px | light pass | Long arm rises right | dark pass | Check clears rim | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_system | 20 px | light pass | Hill curves inside display | dark pass | Foot visible below bezel | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- settings_system | 24 px | light pass | Blue arch fills lower half | dark pass | Light neck aligned with stand | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_time_language | 20 px | light pass | Purple letter tile below clock | dark pass | Dark hands remain clear | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- settings_time_language | 24 px | light pass | Clock hands point up and down-right | dark pass | White A separates from dial | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings_update | 20 px | light pass | Open centre between arcs | dark pass | Arrowheads face opposite ways | light soft-readable separate visible matches light centred inside | dark soft-readable separate visible matches light centred inside
- settings_update | 24 px | light pass | Tips clear opposing strokes | dark pass | Two blue arcs remain distinct | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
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

<!-- inspected camera 20 light 77abc651c9cecd0c5d17c2c2683123d9c49753c8037a6863cd68e024924395fc -->
<!-- inspected camera 20 dark f3f1ce48d9d337b1cb096dec5a872fe656ce8a9ac07cf54eaf8389ba8ee20fca -->
<!-- inspected camera 24 light 4555d7f752c208e044143aa3560380728480393b7ccf8dc7df473d21e157080d -->
<!-- inspected camera 24 dark e6092874513eef6a07eaf4886711c1395cfdabd6a6b30ef9355ab3f9b40b1eca -->
<!-- inspected cloud_files 20 light c82eb756c937397bfaeac8b9f2898e4567a740db9a00f17ac698e136079d1d02 -->
<!-- inspected cloud_files 20 dark 4a4f38e43e45cb89cb2e369a4ee77e9f87155af2d72565cb7e4ce77d39637f1f -->
<!-- inspected cloud_files 24 light bcad42a816fac5c0080a53f37195bf46959550e7624cc2d9393e16ce6890c042 -->
<!-- inspected cloud_files 24 dark 4e313bd62f3fdebb730fb71c8c59736ef088e908720d482f3ae4a1458621d800 -->
<!-- inspected computer 20 light 747d38d35448d3803ab7da47c4c1fd35bdf13335f13143217d046b8fb8cb3d8f -->
<!-- inspected computer 20 dark 58a6d2b9bcab85b96c22b9ef9d55d09bd494b1e94bdb042d291568fbeb0efffa -->
<!-- inspected computer 24 light 0f29aaaf75cc1ee189f7482a8830f1fde55cc473311184db6531a225e1f447b8 -->
<!-- inspected computer 24 dark b5b82500c75b357c2a00efe75bd8f4ddcaeed4495f8c89a04a68686772c1362a -->
<!-- inspected computer_management 20 light 60470ae041f7867b753959c8e216f776f689c4bee580ffcb54d4779775d93393 -->
<!-- inspected computer_management 20 dark 3a0baa0f5f9f5587d6624627004caa8e041b15c4ffd885327a38ed6f825d6462 -->
<!-- inspected computer_management 24 light baf5c8f58e7fa61c2de2b86ee9ad7a028ec22841bcbb2b9070a50613b1c573b6 -->
<!-- inspected computer_management 24 dark 04126a5658691b0c6a9e4c82e9624768bc1ecafc5273177dc2a2a94112ea6d85 -->
<!-- inspected control_panel 20 light 2b595857312256f7f0e862279c5441a4d601e2f19afd6b4a8af552792429ba2d -->
<!-- inspected control_panel 20 dark 4b4500aefc4fff48abb7b9e1e83938210c1f23221538386aa20b22d84c12f22b -->
<!-- inspected control_panel 24 light 041420b1b1bd7fc3f11f736de5d477786a2d41a526abb1fedb9441a8c699a5b7 -->
<!-- inspected control_panel 24 dark 32695163f75bb1603d8fedccd52d19654df42a52b69dec1e9672a35cc693fb3b -->
<!-- inspected device_camera 20 light 54a90036aa89aa8617cc4fc96f4ae442fb37faff1bd7c65bdc256403f75415e2 -->
<!-- inspected device_camera 20 dark 5d6740f4f6e5a48d1e2a05747b7c32fc2b5cafb53e68a070d52a45131fc2d6af -->
<!-- inspected device_camera 24 light 2113e919c18c843bfe32fa7d87ccd47331c66a07c8b42468eb51cee07cd2b469 -->
<!-- inspected device_camera 24 dark 851eec8d36cd197e1b895a68c8ed7e40be7d3fc83e0e300cdd0a95d5e5d3a975 -->
<!-- inspected device_generic 20 light b24a2391c23eadfdc31fa882f427431398e9acd480a57fae4059f7b25560a736 -->
<!-- inspected device_generic 20 dark 05f5f9bca9252bdb471e323981a62a30d71431f5c8abba858ef671dfff8469c7 -->
<!-- inspected device_generic 24 light 74a5563b45b99e8bad7f1231467a9330cfaaea30ecf8e6894cd5e9103ddd155f -->
<!-- inspected device_generic 24 dark e55903902b6213bb39822b7146a18120956d5cc1196d27cab77560622deb1c82 -->
<!-- inspected device_keyboard 20 light 3369b3b5142a2569a13e06e06a03e8489df440bb1e7bfb05298e6fdac5916342 -->
<!-- inspected device_keyboard 20 dark 51b7b62a7c312ed8db00f241a92b123ba6b24078e46a639f9989812ca99ec657 -->
<!-- inspected device_keyboard 24 light d8235c3ca0e6e8b1417cf646d492157039dc721ca1767919519fc70a583d7ee7 -->
<!-- inspected device_keyboard 24 dark b6641ca5dc7e9936c055dadae292ce38e38de3689ca9f0964b302746362ed671 -->
<!-- inspected device_manager 20 light 0aa8b8246ee261d121f2664c4bebe5af1630c745a3e09905f9e100e2d3801a2b -->
<!-- inspected device_manager 20 dark ab08a0ec699ed62a60a345804c19f329ab336e0c43a82d9863a1b9bb6b5aa330 -->
<!-- inspected device_manager 24 light 632b88196f023cda10d16eb02c7e40a6c68f4b742c91b88d4e955349586b5d53 -->
<!-- inspected device_manager 24 dark 71f2f1ec6ce662d60d784e1cf8f1d2dca892c825043003a380010e3e4e828c26 -->
<!-- inspected device_mouse 20 light 4c0cab30ab353a9b325ea37bb56e225df3d4778ef7b0a151cb296561fc76b22c -->
<!-- inspected device_mouse 20 dark caccb0481c1d8bd356dc29291f5a8b484129c1f0bb031da0d37021443609b675 -->
<!-- inspected device_mouse 24 light 55a04db0ebba4d7913188fa7080b82342e785e25e6e8c15d9bed7477efa5a478 -->
<!-- inspected device_mouse 24 dark 814bc756c64ead8bf37301e8484e4ea79fa8cd0dda8560de99f693cdb40696db -->
<!-- inspected device_printer 20 light 3c0a54f2accdbb76cd19b75a82e2338426851a55cd0d3ed18af058613039f5e9 -->
<!-- inspected device_printer 20 dark 946ca10e7a2986419c4ac578aa176df28dd8fe54f23d9a2c85f29dbcc60411d8 -->
<!-- inspected device_printer 24 light 2c423a5ac7ec0e70de5dbcced4a28b4538fd18efba95f77907cd5a952cbb1c7c -->
<!-- inspected device_printer 24 dark c931b00a8390d4e8fafc1bc347ff4ecd86e24efef8b3d1eadc2c4435bb9d6e07 -->
<!-- inspected device_scanner 20 light 9d8a4d589113b0977f2f28a8c29e82617469d13d03773f69b8b0d129d5b338c0 -->
<!-- inspected device_scanner 20 dark 78987e02d8082fe8bc3be3e73f18377991e235df95efeb09781d117525be124e -->
<!-- inspected device_scanner 24 light b90b14da6ed491057c756a17f974de5a4303c3f1b33c3f14a3e7eea39d0abe1d -->
<!-- inspected device_scanner 24 dark faa0c3782996d9a7ef0a5383300f3ebd985d7c43b43e424c25df5b52de88b62e -->
<!-- inspected device_speakers 20 light d0ebc59ddbac44304597dbaedb8c1f14c4f6f1bbfd61d5928678d49149ead7be -->
<!-- inspected device_speakers 20 dark 0f6a1978bbe18e07726644fb09709f644526c69fb6bce49834e487011efd6430 -->
<!-- inspected device_speakers 24 light 2bfa0e19533a67f6fa106ac7ca2ae1b0d4dc2b639de9926384beeb86d5e096eb -->
<!-- inspected device_speakers 24 dark 7e6924f8312ca28ad20b5c5ba48c347bd5df2bed986e71596689977e7c37d68d -->
<!-- inspected disk_management 20 light ac3cc54c7d5cb4051e893bbb59bb8d7faa5090e150cae98c9dc993fea2407ce9 -->
<!-- inspected disk_management 20 dark 12cf2d788eb8dbb1fcf1461b1199e63f237411679f1fc13277743fafebb74733 -->
<!-- inspected disk_management 24 light db419f7f2835a3ace1422e4736d5fc78e3011ce1346419e64cd9bef23fa43163 -->
<!-- inspected disk_management 24 dark aa33c094774347ecff047d67f4354c76aa3b1eaa3161ac7b646f06c5ae044540 -->
<!-- inspected dll_default 20 light 8c7f4d82f6a11e75ae4b5e5ae9d2be6cb94821bda3ee81370f35f204ce10f0f2 -->
<!-- inspected dll_default 20 dark 2dc90d04129fc8b3ceb9cabaed6e13c7c7606234271f2150402881435e83b6e1 -->
<!-- inspected dll_default 24 light 19695268e7938f977d599a6f941ba7d3da194e15cacbd4d011670c2a60f12ab1 -->
<!-- inspected dll_default 24 dark 12533bea6524fbe1ffa2c7f8ab543ad9c72311cafa2f97a3f4acef1a9408efa8 -->
<!-- inspected drive_fixed 20 light 9783cddab38884a43b21b4efb76942692012a0e34bed75c38d42f7eae72eee48 -->
<!-- inspected drive_fixed 20 dark 212ae23322cade3a7b9c13b731f55c3ac500d427ae3d38f9219a216940cdcab6 -->
<!-- inspected drive_fixed 24 light 20cdd3296739c762115f7bc1826ef287bae3b01099bec5a6d260b968793d91b3 -->
<!-- inspected drive_fixed 24 dark 00e73eea9a5b99591fe4d1c2bf639637bf52548b74478108d0c72a4fefacf7b7 -->
<!-- inspected drive_network 20 light 4bb2ee53942b23f84b18b04c7d80cf40813f23a39712e324c6eddd2d57db074a -->
<!-- inspected drive_network 20 dark 6d56b1fbe80473dea0f8507e86644e0c9147fd42b9072cbd9665d5cee713b3b4 -->
<!-- inspected drive_network 24 light f319f9440342e97800d59e9f868ede964e04e5730d745bfe83023e577aa9b91c -->
<!-- inspected drive_network 24 dark 9d10192a4aa6282dbab9a83d5c1a38ec7adddc1db9147b1a705ec9f12d71fd2d -->
<!-- inspected drive_optical 20 light f3d7d0a3fc30948ebd2ac6fd781d734f3fb79f32b04d1df7d68c382a08e5fad0 -->
<!-- inspected drive_optical 20 dark 087537c07a9c2f27b07c89303dd2607ef47281666f32c1d2037dcffb14a7c663 -->
<!-- inspected drive_optical 24 light 2f80fd00ef9f9fdebbe8467978dcadcf01b51df374a3fd62b41ce8d976f84643 -->
<!-- inspected drive_optical 24 dark 1fa530ef695fefc0a99345fd248e22773830115d49075268caa1afc8023bda76 -->
<!-- inspected drive_removable 20 light e15d6b6fbccb7090eeb1440df8ad3f0cf7d5997a244c01b45662d7564f82dfab -->
<!-- inspected drive_removable 20 dark e980a36ec3ef7d7476b122aec24639df70e7c74146083d12f44b57adc2bc780b -->
<!-- inspected drive_removable 24 light a56ff8532cede1d36523e1fbcc19c2c12f081911dfd053e84c5e25b58f1f86a8 -->
<!-- inspected drive_removable 24 dark 54640de23be4498dcdf189e61ab700d90c87f6ef61b18abaa6f789837165b9ed -->
<!-- inspected drive_system 20 light 80e9cb658ecb6f4bc110dcb4a2eb24312748d5654a7cc48cfa0ca91a54b1fa6e -->
<!-- inspected drive_system 20 dark 10bcbac7aedb53bc243cf8f468da76dbc57a59bc871eacba55a27db3cb6fd0d3 -->
<!-- inspected drive_system 24 light 90043d76e50f331cd3a619a8913dceb7057989f0256b7ff18aa5a201b6bb3f27 -->
<!-- inspected drive_system 24 dark 2896104b47615d35705e24f2b43cb083811150adad4430f7f705d85a6d409b55 -->
<!-- inspected event_viewer 20 light a440696eaa5621c7083a50e3a2bcad89be2f41fdb0af1e9cf086a01b755f1e7f -->
<!-- inspected event_viewer 20 dark eb28b3418c38b900062eda708f2d59274d8369a2461af414e4f3548b8aaa0d39 -->
<!-- inspected event_viewer 24 light 08c0e9c8136d5573250ce76efce394322facdb027b5a04bfe37e8dba189c4933 -->
<!-- inspected event_viewer 24 dark 22cb25cd7bce407d240bf04b75902d2e9f060ca34e481b24fc3b141472544a25 -->
<!-- inspected exe_default 20 light cebf76429ff4da48465d8805ce0f5fd5facf5a78333dd8a129ca03263068b998 -->
<!-- inspected exe_default 20 dark 70043c7395ac39a6c567583ad5bde546064f89277b2c2ddb323eb1ebdca10655 -->
<!-- inspected exe_default 24 light 161b52454ec069567e7ef264b16aab8661f503f9e1fe6d1ac720fc310710fb97 -->
<!-- inspected exe_default 24 dark 7c1b24ae5003c86389a3b23b9cf677370311fe86fd3fc85b2552f4122cc45d94 -->
<!-- inspected file_archive 20 light 634d297fa9440fd7e2f1b9ea00a726bc3cad3c1b3b1df2664d6a1b9053ec16fb -->
<!-- inspected file_archive 20 dark a653b020b9061f85e8138b059f25df15235a331ecc59611939133039dadc3e96 -->
<!-- inspected file_archive 24 light a2d15f57192e984c2deb51a38628ba8538a377e1a1a4a659cda5664b3751981a -->
<!-- inspected file_archive 24 dark 770cb8c6f48f3cb46ce89714d12dd850937c1b268e5760426a992bf7a75aec10 -->
<!-- inspected file_audio 20 light bd32c58026e6ea5dfbebfd1884a31e1715ae46209e0a1228284b2af102902a65 -->
<!-- inspected file_audio 20 dark 63ed51d5c2a28c4e2f24f9d389e9e3f46c3dff72a400d98ef5c8ef81a7c6453a -->
<!-- inspected file_audio 24 light 73eb9a81e1e0a9ef8e483d6a6c9f34c6efe4324693606af497a27f0cd0d4bb32 -->
<!-- inspected file_audio 24 dark 181de9c12c55413f30432d27169720bb1755687432fa27230eb04c4451f0d1f6 -->
<!-- inspected file_calendar 20 light 5d9d65b9ae79a78df2fa6a698c87f5cd1d01ad0fc616a9a78e1259f2461b4ab3 -->
<!-- inspected file_calendar 20 dark 2d22b0f460c76ee3214f13fe3743cfe1e0f222a50087c8ecbfeb08e829636d94 -->
<!-- inspected file_calendar 24 light 8b5565f9e4ac37f41b21d9985a5384d9eef88c0f8191ede2f09b9e203bad467c -->
<!-- inspected file_calendar 24 dark 650f30e398c931e37af0a9f6c027397acb52bc7790768a8e186d40c99b8d678d -->
<!-- inspected file_code 20 light b2b23dad1f07cc379dce33d2aed2cdf773e3f2158a64727465a7d2053130e8fd -->
<!-- inspected file_code 20 dark b6af471d656c9834594763d850efc4e812091b6499d9fc5d2b0957cd3d9bc3fb -->
<!-- inspected file_code 24 light fa310716c49b98339c90ac1376822db7c22d1a5ac36f1c5863c6cf1ee7494c16 -->
<!-- inspected file_code 24 dark 9c4fe19741e16201943f37e1b63a0b15e57f4c3a53f1eb47b58ff706617698a6 -->
<!-- inspected file_default 20 light 570f2ca3b6ed58253a9b84ad67a486631e817950f85fcf6f069b764582cd44ff -->
<!-- inspected file_default 20 dark 193a9fbeff7d2faccefef8701ef574b9eec6b691a720e0b9592b5f1febd27d77 -->
<!-- inspected file_default 24 light 80bd62cf5b9b223485e0dc7dbec2d21e0f83111787ab9e4bb2173b19841cff8c -->
<!-- inspected file_default 24 dark 6a6cd8597c6f7e9c38fb858b162fc3328bced67db06a79779e65105541a85abe -->
<!-- inspected file_disk_image 20 light c4f7ec76a45ec071eddd13ffd2432d4da7b56241008499347bfff4737a037b4b -->
<!-- inspected file_disk_image 20 dark b5e51e03ce87f186fe96754f6d49be66bbca232de0259543dd860cdaa9e03839 -->
<!-- inspected file_disk_image 24 light 39378b6b489a2396ad4d68cae9995f68d3f514b996d3fe04747bb92a9a113948 -->
<!-- inspected file_disk_image 24 dark 395c87a5f5a1957d3fe02e2369e9c458d16b336a003c49c484d02cae674a60ca -->
<!-- inspected file_document 20 light cd300dc2569d15ef754478f03e253049e102da2a6dd4b9b55282df30df4b9027 -->
<!-- inspected file_document 20 dark 9112e70ff184418dbdc67379fd60f739dd591050a221276ac59665e2c3dc3ce6 -->
<!-- inspected file_document 24 light d5f5f4bf2c1215c1198d7b065d32485aaac1941ff7d07ac8e2913a3d7ee99f72 -->
<!-- inspected file_document 24 dark 8d4747da4771e4fd973188b3421f23b08699f70d53c145fab6c63eaba490ea12 -->
<!-- inspected file_email 20 light f31a08a38c97dfd6f0c0b73a1d16a4673e9359b7ad6774e33ca68c3f2cf0eb18 -->
<!-- inspected file_email 20 dark ad07671a089615dfc2e9e50cee047ab7a7f1dafa31cc782330792808154bed8f -->
<!-- inspected file_email 24 light ee80579dbe330496c8cdc0a4b36b440b96d8f040efdc1dbbcc4b17b540dfb365 -->
<!-- inspected file_email 24 dark c98b327d84c77409736d1d36fd43db7c031ba5a7f2b3acee47dbdc43152af70f -->
<!-- inspected file_explorer 20 light b3bbd0d7e89e05f955e8cf50ec04d2146e8a82e46ca7dfce6e4454514d8fe15b -->
<!-- inspected file_explorer 20 dark 4d96df8dac017c9961d6a314ed0cb7f1b6a240d45e4eb291277457d8fda54316 -->
<!-- inspected file_explorer 24 light fe24eca3b460132f5243c0e6b6ebc045ce13fee7017645e655b3b809e85a09b2 -->
<!-- inspected file_explorer 24 dark 6477b706b464f4121c47e39bf033fb743c22aa072fb7b146daab39a84c54fd98 -->
<!-- inspected file_font 20 light 19231fa7c3df5df263d4931a03aad447d4010cf0184eb4a3dcf0316e0e43d879 -->
<!-- inspected file_font 20 dark 54de7827a84021425ed397f32e9dca8b60afc56918e2a55f76b1e81db6a8f914 -->
<!-- inspected file_font 24 light edfadee8f37b532414d361d575f89752b3c61d8238eff852d52e1917438028aa -->
<!-- inspected file_font 24 dark 077688ec3aeba84fbbb0e3d47dfa96c55fbee5d2d613796f26ef3b9ffcb3ce2b -->
<!-- inspected file_image 20 light a70059f8df72af85f9628ea985848786628855c66aa8b0212b2c4cf863ebd536 -->
<!-- inspected file_image 20 dark 2c8665948e3407a2a613d61694096db6c4f7ee77988b7681a5294e5fe417a644 -->
<!-- inspected file_image 24 light 5b723dffca29ff81f9d8f08b5e84c9702811f7178f6d471a948e3988da8b5195 -->
<!-- inspected file_image 24 dark c83ebb5e07554d56adae40fc3660a2a6c367bd8ce4ee476c7ad3b72d58c7f77c -->
<!-- inspected file_package 20 light fe40182cca824185825636d182565ea740b74bd90077c00689dd7f9c50a391e2 -->
<!-- inspected file_package 20 dark ebac13dd856d8b9a6f42f19869d70ffed9c1b4e5acbad57ef74c793367377141 -->
<!-- inspected file_package 24 light 77bfbb82412cc6df8b4d5a6f588ab4891399cd26c51e69e3f281919243228dac -->
<!-- inspected file_package 24 dark d52004b48ff7b2913a2f463333b681db68e3ff39c061c7be6fd795e6f2a5c0af -->
<!-- inspected file_pdf 20 light c0763b7bdb2f0a343af3af176a9bf60cd1a7a2d1e2c1d1c1cdbbd1edabf7d412 -->
<!-- inspected file_pdf 20 dark 0b5a90fa3b3fa06061f089afea5e89563cf85f3194b47091ebf7e70940f7bcf8 -->
<!-- inspected file_pdf 24 light 20b2f7426a5fde715f23a7bc1d3867b0a1dd1f0ce7cb08218925cf5f085772fa -->
<!-- inspected file_pdf 24 dark c1cea5650943dae5bb2ec6eb1527578fe2c90ce15e7ff63b18631671d44d6341 -->
<!-- inspected file_recovery 20 light b6f4ddfc591b950701d1a9f73a750350452b929b1597a7317fbc1cda4d43a805 -->
<!-- inspected file_recovery 20 dark f510117372e4810394182ff61aebeaa32ec0d17d0c5e3ea2443b6789b6d0483f -->
<!-- inspected file_recovery 24 light 2aa9a02d931b03755bbf1852e90fbe02c11c78efced38aa06d41067eb1bc9d76 -->
<!-- inspected file_recovery 24 dark 3d6677519660aac6fc83d2beb54f3be2a24368d89b2442e37670455695bc45df -->
<!-- inspected file_video 20 light a4f0fe80a48aa8e420325c11353a452ffe141db764ead6d0eaac938a2d76fd83 -->
<!-- inspected file_video 20 dark 1f64b7bf2841bf7dc988a88f6752d8473b3bc65399c20f33c7d416d539f74245 -->
<!-- inspected file_video 24 light 75d374b150b418b2c6825bb1c579aee320929f7f5e48a1e78934c382ad13d0b8 -->
<!-- inspected file_video 24 dark 9bf204ace0ed93f59fd40c36c47215699ed5bbd0a41f6236e633c3598830b131 -->
<!-- inspected folder_closed 20 light dcff3e90e4a0f02a33ad363b0e8704f043df6fbb355ea0f3f6f8513dca994e98 -->
<!-- inspected folder_closed 20 dark 6b415fa09ae1cdbb0111fc7b8395b797c82e3d94ebf6bac3de99f41e8169bc28 -->
<!-- inspected folder_closed 24 light 5aa488e94bba65202c30fc0b0a834071c8a2415801d862a7552d4bc0d47fe106 -->
<!-- inspected folder_closed 24 dark 8cfc6d6d8d463cece250268e56df2296f27aa6cccf235e6d698ecd283955a0ae -->
<!-- inspected folder_desktop 20 light e881e3f7e16bf341ff25aa83d55faaf1ce7fc153d945c50720c64a72eb91c629 -->
<!-- inspected folder_desktop 20 dark b79276ec6b360662bad23013222ab924ac7157689b1de36afee8585d91e9b57b -->
<!-- inspected folder_desktop 24 light 184d217b73fc02fca14bebe71201b789199be7b4f666e1f6bf9d1f64160cd9a6 -->
<!-- inspected folder_desktop 24 dark e7d754f47e503f3bdbe7097d6aa2c588581dad66a2c2505127c68dadb904f0a6 -->
<!-- inspected folder_documents 20 light 96f5fc12474b2560774455ea9c3b9b11dc5d2f57b2436f6374a21e64fb53cffb -->
<!-- inspected folder_documents 20 dark 9a74487875b36cf591831eed20891cee9869e0f4026f1f7fb7484c60c8bee4fb -->
<!-- inspected folder_documents 24 light 71829a6a43cb1baa5ce2efdcf1eb95ba565e66d3e67c34ec2186693b5f2b342a -->
<!-- inspected folder_documents 24 dark 22bf07182341493edea60bcfd5a36f98ffc0b7b89c0f94b0069f947e685f7c14 -->
<!-- inspected folder_downloads 20 light c5fe530f4e703f554c367efb67f60ee145eca92ae601ff9681fcd3ef7c5f861e -->
<!-- inspected folder_downloads 20 dark 84e736e100e6c5d7a4291bf361e706725db509ac7878f01bea3ef73fcd39a54d -->
<!-- inspected folder_downloads 24 light aa9ea4a02a94965e423b64fb43e01b4101e496f26b4934437ec51ba130d948e6 -->
<!-- inspected folder_downloads 24 dark f323bb953d7592d8d60f39513887efce4f97b39f361a38e2958137dd688bd292 -->
<!-- inspected folder_libraries 20 light e63a5747980cc0908b15d2350573d399dd4926b803007d2b602a4e3faba4f5ac -->
<!-- inspected folder_libraries 20 dark 900f7e3d242ae36a1311d0b46f45709ddbd6288faa8e368c0b4f848ee7addeb4 -->
<!-- inspected folder_libraries 24 light b8a23b6b268c9d0e59aae18821df8937c4bbe0b5ac646445458a9b733a5abbe0 -->
<!-- inspected folder_libraries 24 dark 721305e793ae16ba52cff9862c788e1563754a1c003f7a6f85cbbbe28c094741 -->
<!-- inspected folder_music 20 light 92702ad4a7bd7c18311874b3aebcb8d17466f1a74ae2e37260e4f440f4c58664 -->
<!-- inspected folder_music 20 dark 5f073198545e0015df7db0c39b6a3f5dacc27a0b9d0d72ad1887f370deebeaaf -->
<!-- inspected folder_music 24 light 50b74b4363fb18d94718c3e204547491aa325b46269961a45bc4f4bfeec11904 -->
<!-- inspected folder_music 24 dark 1eb89dd17c957ca6ae9748bea76de32bdf6081caf147fcad95f6ee0e5910643f -->
<!-- inspected folder_open 20 light b28c0e968654cb28d19082fc0ea0c92073b4ba5d625c57cd78b232266ae86953 -->
<!-- inspected folder_open 20 dark 7df18d12ebdab342d9a09e50c4692668f44562d756240337ddec081616e0c3a1 -->
<!-- inspected folder_open 24 light c0c03d967cf2308eeb517e912ac065435ba3677d1884d84aef0f538a76904f99 -->
<!-- inspected folder_open 24 dark f94d33bd53e6260da2a58903a55e8c81ac7cdd382fb405980f00231ff219a458 -->
<!-- inspected folder_pictures 20 light a0d0754347c3ddb379c1746a81c2895525648c9f34c87f5b8e9c611a62b1eea2 -->
<!-- inspected folder_pictures 20 dark 23061534c09bac921c88ed95de6cefabf6de9300a892e1fabbfe5e12d3fb7bb7 -->
<!-- inspected folder_pictures 24 light 9ed88fe2ec300c75d3e39e8329cccdf6be52b19e6d693ecf7433e5fb945740c2 -->
<!-- inspected folder_pictures 24 dark 6d41cc8255282f4e46e3a24774ce210c26c3c9f70373efed7f00a08e6317f05d -->
<!-- inspected folder_screenshots 20 light ee069860a46c80f76ea29134cf1311cc7901104929713ce2fcc01887c73df541 -->
<!-- inspected folder_screenshots 20 dark 7bfee5776c6e1c745385e08ac214b87ba6b52ef397186fc0c97dfae465165bf1 -->
<!-- inspected folder_screenshots 24 light bef96c9109bc59308c691009a4f9cd0b8ad5067539fbf6fd3eed41c702aa4b1f -->
<!-- inspected folder_screenshots 24 dark ee93c35d7ae45c519bab9fa34cbbe9317fe4dfcbc8b23f82f648539137614b8a -->
<!-- inspected folder_videos 20 light a3af979b3f160867fedf755b06c638b3556129d654bc10e34b1023192866bebf -->
<!-- inspected folder_videos 20 dark 3da68d9727c79324bf704f3167a442a8ccf3ab74a9ec57270a0429172c04a617 -->
<!-- inspected folder_videos 24 light 433b9d9d93878ebdf9898c4ade0ecfecc238641dd78d2a01e99d4ac427738881 -->
<!-- inspected folder_videos 24 dark 7a7a99a62175ac31357ab911a81ae640ae88a286541aae5886cc3626461ba861 -->
<!-- inspected gallery 20 light 3ae338af43da18ba07fc4f85a6669a960aca1426a89c84836b8bbcc7e5ccf217 -->
<!-- inspected gallery 20 dark 7415a56ca00314343729490746c3197378f9403fd0fadbc4c7d96565e3a9f8b4 -->
<!-- inspected gallery 24 light 6f746ca13d971df575fed05b4c90d5fe7a60179082df31017ced897748f23503 -->
<!-- inspected gallery 24 dark f9dfabad4af3473a017b33078ea255734cbfd889e89d8c66d030155ead186f41 -->
<!-- inspected home 20 light f746cb9ca509477a90662f083e7d6825b071d5e318531f2d83566e0ed0d9b7fb -->
<!-- inspected home 20 dark 69fee43f4a382f052d08f5268fa1c09d18a907c2ebf59f81e1dec044647afeee -->
<!-- inspected home 24 light d369dd21a771bb756087f8472b3cbc98f579873fef3e28c84a8b76a3ec88343f -->
<!-- inspected home 24 dark 0e1a898248796c7e4bef9835b203a5066f29cf8d2fbcdbf8c5eb6e570e7abff0 -->
<!-- inspected installer 20 light 73e6f5f1a35c05e89e75022fd44fa620fe414a1f6d5eba5aaed57e04124ebfc2 -->
<!-- inspected installer 20 dark b9b312bdd900c6147681d642818f5d963ecc0b2f982462923e52e1ab52e21bbe -->
<!-- inspected installer 24 light da5a8a5fc2a8aaf32483640bb056425e158063e27d882f16c5e476228c2d79b3 -->
<!-- inspected installer 24 dark 65aa48b7f620d6d068f2bbc3e7f56c50499f662f882fad15719f939a084b6801 -->
<!-- inspected live_captions 20 light eb342e28927c01edad347d26681409128d35e90d4a08fd69157d3491e8cd3010 -->
<!-- inspected live_captions 20 dark a7658c451dc0843dc2646956df72e2d751e4240c2464323cdfeda2b4b6d34284 -->
<!-- inspected live_captions 24 light d08565c04b22ee3e311275783d303de651f70809db505ddb88d76128daefd9c6 -->
<!-- inspected live_captions 24 dark d77f9b1ba3fab85cf9adee636c87c32ed328213ef089c10974ba8fb8a44d17ff -->
<!-- inspected narrator 20 light 5de0495496fc0310de7bfa9b5e42184267dd046dbcf724092218e11520ad37e9 -->
<!-- inspected narrator 20 dark 2f37cc6ed46b48c74363ec4cf5f8f7cfbb3580cef28a13557ad6c14195445123 -->
<!-- inspected narrator 24 light 127253711beec9aec1e05139ea209a74ed76eceabdd4c58b9aa4ef0e25f5ff20 -->
<!-- inspected narrator 24 dark fe430d38b09f785393de31c51a418fe933a0e1a04b528cb2d4ed92ada99d0c81 -->
<!-- inspected network 20 light 49a97f8158afcdafde0db3aaac6dc78eeb04ee2bae8768b64aa962f382c4d72e -->
<!-- inspected network 20 dark 68e7bdb039d7c3c6ed570ee511e1ae677b4ef8f730d54db96a16cd2e66fe6e4b -->
<!-- inspected network 24 light f59315aaf090f1bc8322df9d32f429b687c64576947705e132b8df02648ed178 -->
<!-- inspected network 24 dark 50cf4b7f32be28b2f9e74325108e0cae5833dac58ffa195b116bf286a5f821ae -->
<!-- inspected network_computer 20 light e242b031a22f806d942e8fa65fcfbd06c8d7ff5aca33650adde8f0bbdaab34d4 -->
<!-- inspected network_computer 20 dark f218cf8999b9e8ab1a6733472d252b71b40c39f6d62cd5974122df1730d6f7ed -->
<!-- inspected network_computer 24 light b11a6a63fb2ebe3af69883012f91c9932a17fc5488e52e5eaf319669f8e2b180 -->
<!-- inspected network_computer 24 dark 53e3615c4360a5d910d3387587ba8490d1fb0a002184815c6bcaf67d2e0d343f -->
<!-- inspected network_share 20 light f94fd124f828f201e485c17166287017d8de081d3763dccd00bdc01e277e059e -->
<!-- inspected network_share 20 dark 7d0c49aa728ecdadf5cf9a4e543d69c57969130667757e3b3865348271233921 -->
<!-- inspected network_share 24 light 02a384e1a9bac557bc3d3900bb0e468f553ee82d841cf6bd8843ac1c0b4508c1 -->
<!-- inspected network_share 24 dark 0405963b59de537f37c5f5796cacb5c1fefe97140939cd43aa594036b5d0b0dd -->
<!-- inspected obbrowse 20 light cdf81b007ec996cfa80ea039c97aa1532c00d63092c51d01faf043fc2ced8eda -->
<!-- inspected obbrowse 20 dark 074e4bae143144a1fb23f7891afa1897d4f086816ccc47fcc67f196f0dd6abb9 -->
<!-- inspected obbrowse 24 light a817f70a51b784e0b39268fa91d9651acc356b5a271e5d3cc3eb31770d1e2c06 -->
<!-- inspected obbrowse 24 dark 6aaad661bb361e8a63d9441f73fc4590c1de0233d4ee467a513ec1c59bc231d9 -->
<!-- inspected optimize_drives 20 light 087283f01f8e4c6c0fe2fd95bf4c2e92146f40b67798c362aaf4539b277452c2 -->
<!-- inspected optimize_drives 20 dark 728a84178473bf94c18d3e0d90499499e7377f40d827d5368668f036b79f990e -->
<!-- inspected optimize_drives 24 light f5415240d1cacaa5b7b4b744f7c3c737c2cc2d1a978ee34fe7d253980b016607 -->
<!-- inspected optimize_drives 24 dark 932aa29de6ab3a534752aeb12d77ef826e321f1ba11d41e8d6c498edc99a2fcc -->
<!-- inspected recycle_bin_empty 20 light d09156213b2d907455da9e7e6d182e130c521efb134bfb64b5bfa6f5a5eb30b7 -->
<!-- inspected recycle_bin_empty 20 dark 044aaf3321fb013341ccc3dec8d982ff6dca7c08836c0073214a861d113d4274 -->
<!-- inspected recycle_bin_empty 24 light 85a2092cfbaa3a00bcd7bd058f2bad9c41aabea6b3476974873f256a0bd2948c -->
<!-- inspected recycle_bin_empty 24 dark 6ffa2faf8cbd39979f457726fe2971f6698d222e51650c30aecfe0940d429ca2 -->
<!-- inspected recycle_bin_full 20 light b0c67aee0d5b8055f5560e11ed792e7097923e78d27fb9aab9a4da3e20140b7d -->
<!-- inspected recycle_bin_full 20 dark e360c0572389dea43b7a42ebf951517802f79c710d3d36c1898c3e97528995b1 -->
<!-- inspected recycle_bin_full 24 light 9d795656c2c3d7f52a93b64cc639864e573386480a2ea3d0d7a8a719fa07ae06 -->
<!-- inspected recycle_bin_full 24 dark 0bc9818e99d7c0ed2b587db32a0e272b4e3d10bb38f81dc799c1760fb0c84ba9 -->
<!-- inspected registry_editor 20 light e5873ada1fdfd6302f71eedcd01daf0d908027ca74138cc8c44140561927e96a -->
<!-- inspected registry_editor 20 dark 42db0a14267f56bdd2d61a016ba78e1746b7fd9ecc7c7475375a82d23f43ef9a -->
<!-- inspected registry_editor 24 light b66017324b7afd19d2767a6e5847624f98bb3bffcd1c67e6d98511a60e13fe0c -->
<!-- inspected registry_editor 24 dark 9f759b16be84184176ebf6301e9381d1cdb73275412abc75e12d057219f953e9 -->
<!-- inspected resource_monitor 20 light a1be9b778139c0efb3af4aa1ea0b4383d0a38fbed7e5ca82c7e96ea9002b9409 -->
<!-- inspected resource_monitor 20 dark eeffabfa466942a9af244df8a6426b0e80c05593cfcd3d384e702b9bd4b0a236 -->
<!-- inspected resource_monitor 24 light c09bb7d0350ab8c115dbf26d7599125d3e898e69e0ef6b0ec46f751c890a1961 -->
<!-- inspected resource_monitor 24 dark 033d9280cdcb560194e2ae8b315b3a17fea4b9b2516fac0ba8e7646b28ecaf95 -->
<!-- inspected security 20 light 3dbbe1c7aca5bca4645a2df6c1ed40deab1d2a7bc31adad7bedd019f1cad4166 -->
<!-- inspected security 20 dark 8ebbc2c52c0dc407149e29a52cb1a4264fbbfac03a43d630a8528ba0a8a95584 -->
<!-- inspected security 24 light 6d07b60ee93dbe147c0801687ece66347dc6cfd559c9e5bfc46d77f68a6f3ab2 -->
<!-- inspected security 24 dark 8008eb8a6e4a4f1968e3de0c8376b7fcc8036e554e64cdd762c50c403cf74024 -->
<!-- inspected services 20 light fb3194daa2418a1f09c3d7482da748e00ee9535d7ba5b777f1fada3a82c2ca4e -->
<!-- inspected services 20 dark 4a7ad8291c3bbe17a5f551ef335a0546168287ab647636b4cb8fda4393683b0d -->
<!-- inspected services 24 light 6a99935eae1b759497bbbcc77179df57cba3344b80ae9aa72cef13e687824ff3 -->
<!-- inspected services 24 dark 432355a62615c54cae1dcec62338ff56ee16b897473d1100121ca6098d8cf21e -->
<!-- inspected settings 20 light dbb132d74b5c2eb5197e7341bdee7a92e696245d219c3108c0c155371112e2f8 -->
<!-- inspected settings 20 dark faca01195f03145927bb93f5483b1503b2142f0cda57b376d9592f5030128274 -->
<!-- inspected settings 24 light 07214c57a5df513f5aabe64bc679c18501bec23b048d7c00d5d43223f4c02e2d -->
<!-- inspected settings 24 dark c38b8323cf85a2be9a6b97d6730df14663f3c4dbc62d6bb80734b1a6ffdeb8e0 -->
<!-- inspected settings_accessibility 20 light d21172bd9d2ca8697c07148fb8b7c2b7cb662f5178ad86479b85aa91440eb222 -->
<!-- inspected settings_accessibility 20 dark 596a2919e110899988cae14d9b9fdadb78d15264ae8d2496ee20fc1a2c6447bf -->
<!-- inspected settings_accessibility 24 light 9fba90dcd73a8d009ee5066649b60bcaa698a20bc122c51a67382f6f581ea51b -->
<!-- inspected settings_accessibility 24 dark 81e2a04bc457de5b24ed0ce88b70080378c2ae113018891d37b095464f638dc7 -->
<!-- inspected settings_accounts 20 light 1337ba92c1001ef48fc96e9848f658aaedab7d9a410711f9397ce5841c813925 -->
<!-- inspected settings_accounts 20 dark e5ab72255e4ca7f53a5fef26933df004467adc8eb09ffb12475296729fd79fa7 -->
<!-- inspected settings_accounts 24 light b8da670f56c3e2fb0486dd5885d543c8f487c6cbace5181aaecac9af5fbee8b1 -->
<!-- inspected settings_accounts 24 dark 41619623aa30a969883bd926ce8da58dc78a7be4e1d5d6d365931f61a240bf5b -->
<!-- inspected settings_apps 20 light 8745e4c427313ed7ea61bccd31eb062c7bd53c26bbb12f08d24b29d0f40b943a -->
<!-- inspected settings_apps 20 dark 905cf17aca19963c2a118907ce23bed7ff75ac7925c785fc585dcdc709c6ab11 -->
<!-- inspected settings_apps 24 light 7ff033d3efdd7314b23ea55d98eb341347552a4ebd945fac9765a679a9435cc7 -->
<!-- inspected settings_apps 24 dark 75284bc8455b57185c1de1df76f9b54ad23c8910652e33934cd8af4d4b7c09af -->
<!-- inspected settings_devices 20 light ea32fd86b69c6ac68493ee819d9c78847d53b6d92560cdae9879ab28a439ca73 -->
<!-- inspected settings_devices 20 dark c71d73b4e397a7f5586cffb14c9f1d2cc56c324ac3bd42389024237744d9a25a -->
<!-- inspected settings_devices 24 light 967a4eea9a8fb624709451bdbc595b65850f709eb30e88ea3743d68acd4cec0c -->
<!-- inspected settings_devices 24 dark 1145811f00b418a73d2437c2375805162d59f99055c180d77ae61c7754cd85d7 -->
<!-- inspected settings_gaming 20 light 5f81da4698f2baa39012fb09ed8f9768df73f8954a317f2baf9d32c7f93fd421 -->
<!-- inspected settings_gaming 20 dark 1524e1325f2ab92a67d572250ab74b6a53e4da01f3035acd9ae605d9a080a9c8 -->
<!-- inspected settings_gaming 24 light 245399ebedf19818714d5b0da1f8c79e16b3c84376fb45192f1d404b9ed80101 -->
<!-- inspected settings_gaming 24 dark 5f81b106d583c409badca2e0d193b9631341abac1bb6d40bd038ccb196ddf968 -->
<!-- inspected settings_network 20 light 3e18ee97a13af80aefd2487cf66eabf0476efce12c744c06b74cfb50bd47b97a -->
<!-- inspected settings_network 20 dark 13d26f9064ce816b379ac5c37b711b463bd0cdce517695f5ebbe913c25163911 -->
<!-- inspected settings_network 24 light 766d459ae9c4ede178b67391d1a53f1de063a903eeaed4bc10c6cffad9cfdd5a -->
<!-- inspected settings_network 24 dark c6c69eb18eac5b81cfe7d1cfc18e597ecd83f22b8010958ec2fde54048c467de -->
<!-- inspected settings_personalization 20 light 818a321e9b875c59f45cdd3e174e835cd8330ce1a83265e60a7129fc726a3854 -->
<!-- inspected settings_personalization 20 dark fb1ba4bedb1d4abfddbe4c4b86add147d798b7f0b79a85bac1d01b635ab3b6f7 -->
<!-- inspected settings_personalization 24 light cb59af12e24a4f9284a9a081071e38610e2598d2c79731e7fb8e2753b3ad264d -->
<!-- inspected settings_personalization 24 dark 41c06bd8a16027e45f21d2cc0522cafdeeb7f3b58a2d200a90081b5ef66fd6ad -->
<!-- inspected settings_privacy_security 20 light 8d3c9785d7c25a37c3045d812bfb12b614659aa116c89fab0350a6a69c96f802 -->
<!-- inspected settings_privacy_security 20 dark 5d73232b549a956dae9e476968994beda4ec3f9cfb03d663d39d92b2f5ce83c2 -->
<!-- inspected settings_privacy_security 24 light 34daef7c0f497c77d85a541cee47e811c575c2b09266e714a069e2bbb713db0a -->
<!-- inspected settings_privacy_security 24 dark 979d9fee5ab20359714194eceb1664edab33c397610a1afaace13f96c117c326 -->
<!-- inspected settings_system 20 light 26de472bb685a4e83ab725be00e773396e9e3170d298da614d518d12eba7820b -->
<!-- inspected settings_system 20 dark 4634a49dffa1e93735227552c777274a3fa70949398b3a97b8d05a9a617f7ac8 -->
<!-- inspected settings_system 24 light b1e9000163ce19b12378352e872b7bfcd80e91eda8180198219dd848927a6fb7 -->
<!-- inspected settings_system 24 dark 25e4df2431fce31c882013257acb52cd99749a3eb6ed4655f10675e642903c19 -->
<!-- inspected settings_time_language 20 light 9f3a64063962ac00a76ba61e908eb1a5ba86b6dca747f0f3522a9027fbf7f100 -->
<!-- inspected settings_time_language 20 dark 0ea6ad66a3dc1aaed940598dbbfe5a52e8a1a98d53a37adca557c3c47e6679f5 -->
<!-- inspected settings_time_language 24 light c797a5400c868ad7042c5fd6c6597760a24f70c4b4b1aabc12fd28a6c301872f -->
<!-- inspected settings_time_language 24 dark 9e35cdfdf121fbc5fbd974fc8597c517062ec854de56707d786c01fb883fae51 -->
<!-- inspected settings_update 20 light a9cc8d59a4972089d7608092969df348b7ca7bb84a28c3203595e20ecc0e6818 -->
<!-- inspected settings_update 20 dark 3452fa09948d5000c541e730a6463ff3acaad3556392ebcf8e5679acffb3bf59 -->
<!-- inspected settings_update 24 light f2e769532ec8b1179ca19e9e3a28505efc130314f6447626e93c13f727bb32ea -->
<!-- inspected settings_update 24 dark fff095a4b28b086e155aa6dde38a729e80c42ad307f78007c2b4b72ba4129936 -->
<!-- inspected snapshot_manager 20 light 17730ec52a5d66470a742e14e4d322fa06d8fbbb859d9502399c206c03e86b3c -->
<!-- inspected snapshot_manager 20 dark e8cd329e7732d035312f97d4fe07a1a6a4e8577eddefd6fd967776e339832761 -->
<!-- inspected snapshot_manager 24 light 9e5cd239a3a86b85997df37ed3449baeda83546b198880033d64448f552da8e9 -->
<!-- inspected snapshot_manager 24 dark 38b967498c3368362814398382755d9e3b117ea3d525b3915cfcf7a7729c1b25 -->
<!-- inspected start 20 light 8a37ba65215595e93b6e68a2cefd3409411d56230253c8a64b0c1a597feb7b52 -->
<!-- inspected start 20 dark d80557275e9edc9ac60dafb41b659bb6944b0ff86d03a287f8597ce5563bf330 -->
<!-- inspected start 24 light 939bdba7f84aa5ef6af6619b307ff0ed7f95a9edadfb8006dc4076dad5cfad50 -->
<!-- inspected start 24 dark cf619ad59c9b62c04be4c6c19155190282da28dfe421556e3a280859c45d77d4 -->
<!-- inspected store 20 light 4584cde9725b97851198b4c9fb8ad2340bccfca1a3e88463ba63ca3a7d7e3235 -->
<!-- inspected store 20 dark 54b432129e62355983094bc4ca2518f4ecae06d864032ada2ee02dc7cd71de8a -->
<!-- inspected store 24 light 93de2b22e7a02621072565e840eac4dd5ca14bcdce3ca6b285e763889bf4a5d8 -->
<!-- inspected store 24 dark 36b882b44857b8181ee5b39171c1bf58c49263728bbf51255cbdcf4fdf8f385c -->
<!-- inspected system_information 20 light 81fda5f810c11f05521a5db6a87ca79156c3a46ed02cc8c701047844bf48bf4e -->
<!-- inspected system_information 20 dark bebdc3a71aaee8994891248b05bf35e3597ce30e8355cd02ee04d2b36c4f53a6 -->
<!-- inspected system_information 24 light 46c9140fc16b9ab1a42d0db60fbe7380c7015535114289cf9d0ddb3667ba8bc6 -->
<!-- inspected system_information 24 dark aa1aa8f8bee76b01356d913ee75de343c9d6e05537249010f6bb03cb39b11cdd -->
<!-- inspected task_manager 20 light 81c787bf61f8f1299e782957b4457d122989311827d845e2a6ca3e55acea8a96 -->
<!-- inspected task_manager 20 dark 0487015314a9f625556ac29eb22ed58ab1381473d3327b37c5f117b3fe4bdb8c -->
<!-- inspected task_manager 24 light 697d2643e08e6b575853fc9920058e9e60ed88e723ac252299745321ac711a8d -->
<!-- inspected task_manager 24 dark a22acecd9e3feb971e96aea02ecee4706d3239e1945ae4ee79498b6648970918 -->
<!-- inspected task_scheduler 20 light 052fd3d87f59255e63c6797ba4e6b750973e481c588e010335237c61032f8a72 -->
<!-- inspected task_scheduler 20 dark 0e6d8409f02f3b4426d8ddccd4a75167156ce8f60a8104e9206cb0bb0e64c18c -->
<!-- inspected task_scheduler 24 light 6c26a67f0c8e53f95fed6e514937c80fd14124490d0d43f48895061fa7948312 -->
<!-- inspected task_scheduler 24 dark 991e62d24b9d4b9597b95cc450f83a760957344ef59e049bb1ecba6b4ee50d57 -->
<!-- inspected terminal 20 light 5f75e84ba3b178d5547dfc4430f36435f1238ad90aadda312188d6c8bfd37f06 -->
<!-- inspected terminal 20 dark a766826e177243f1790ac2ee4630ee582b0d3fea4df18316222adde4a33d7aff -->
<!-- inspected terminal 24 light a375d83e07de20283a89bb2da63732e22c3ed50fdd8b50cbfa7d68663e493aa8 -->
<!-- inspected terminal 24 dark ce9f7363478be163d66b12311b0ad5f92c761a3d4369f0ccc5a2b8c4a74d7eb2 -->
<!-- inspected text_file 20 light 635a3b78cf5abbaaa3be2f76abf854073ad0c7b917578fbba4c5d104ca77598b -->
<!-- inspected text_file 20 dark 8a68c11fc9728948aa4e26e45fb5f0b27584ef9edc18f11471fceb172d26921f -->
<!-- inspected text_file 24 light 1fccfd743f57bc355d58ce6c29363745aed833d248c77617d2000f631f8dc8de -->
<!-- inspected text_file 24 dark c0b7cb02293741b6cf005c7142cd7a80b031bde5fe0ae1ddb58301fb5b443e4a -->
<!-- inspected user_avatar_default 20 light c171a0d55bb26f115fa904cc43ae34508287c5c0c4281e04799e5c3b7a3f89e9 -->
<!-- inspected user_avatar_default 20 dark 73b84f2d529a5c4300ebad31fc70127bfcb4645df6929a4f10cd8e8c92312489 -->
<!-- inspected user_avatar_default 24 light 8f7d9371d0f9cea66e1025fc344442a6725382e9026c80d567ffa2abdfd866c6 -->
<!-- inspected user_avatar_default 24 dark a99df942b8face354e807d0416c8eeb11d1e8eeb3ebe51c3e67357e9058aad7a -->
<!-- inspected user_folder 20 light 40b3c0511c1a360fedb1f99ebdc7622a0960c7150e63c7fcd55ceed99a0a608e -->
<!-- inspected user_folder 20 dark fc588a5e683d14d3718dfe9597c14c947fcde36fffde4a2d0d37b1755c7d2ab1 -->
<!-- inspected user_folder 24 light 88fb5aa0067ae3538625b55b4f6ca00778cb9fac097e7f82467b5dec382ddc6a -->
<!-- inspected user_folder 24 dark c327a8d24a3788f2579c15043e163c5137571a993beef01f7d2fd0835e04204b -->
<!-- inspected voice_access 20 light 6e044bdc39ee881bf4ffc9d86f3bbd8296ab03ba97c9ac071c4c3f9aa57d1315 -->
<!-- inspected voice_access 20 dark cd634688a1a968c2954b825fdbde2374fbc346ac976cb9622bd404ddc5c5535a -->
<!-- inspected voice_access 24 light b515acd2ff135e8ef7db0cdc4546df88292bee9205cc41aecfc984c70b2b1714 -->
<!-- inspected voice_access 24 dark 2ce90d369075422fb3b07a211573ce3f39dd1ffab085866184680d4cd11ba13b -->
<!-- inspected widgets 20 light bceea7da6a9cdf148a80b1e80866630318640fb0c4d635a4a49a1772dbd1ede0 -->
<!-- inspected widgets 20 dark e566989ccdb777839ec1e0e2306338ec9da47748784d4bdb09e19cc02c733c45 -->
<!-- inspected widgets 24 light a4bb321432771ad62bcb24f539cd0154a5c0a52994aa692cc7c5ab9455baea4c -->
<!-- inspected widgets 24 dark 6777ea63440e3df205a7f63534185993ec986d88073cd3c8f58669c0a24e23a8 -->
<!-- inspected windows_tools 20 light 97868a034dd63aecf8059f0bb38f3ff97d0c059df7917cbec8ea9f42355afe50 -->
<!-- inspected windows_tools 20 dark 317c08677dca3b968ff26b78bef8c8c0d1735e863a304c01557462ea31f241a8 -->
<!-- inspected windows_tools 24 light 6c80db2d6ecff7de357fce15081b541b4ff733779545b002c3b3425b6cc19c50 -->
<!-- inspected windows_tools 24 dark 19f9e0bf61a4c387d86149d646c5d8a20e1a1cb4553779d1f6644b10defcf90c -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
