# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eight 24 px drawings changed, seen at 20 and 24 px: file_archive, folder_documents, folder_downloads, registry_editor, settings, settings_apps, settings_gaming and store. Clipping follows the measured clearance: registry_editor at 20 px now touches the edge, and registry_editor and settings_gaming at 24 px now sit inside the margin. The other views are unchanged apart from their 16 px reference digests.

Measurement SHA-256 `820f9fbdf27c3257126020404327b20badd94816be3ce77948d9aacb779561e9`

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
- folder_downloads | 20 px | light pass | Stepped arrow head visible | dark pass | Blue shaft clear on gold | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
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

<!-- inspected camera 20 light 71dc6a309ad73ad5284712fc365ae592369b8c5a00b725d2ff29d828e56c7e17 -->
<!-- inspected camera 20 dark 4288e0838ac3a754876ae79a5a5ddc010076c7192ac82a769ec5db2db0cadc20 -->
<!-- inspected camera 24 light 8c23710013e29c642ef38014820773dae68c250c7d740ce1648fdad9ef669602 -->
<!-- inspected camera 24 dark d12e7003f30ec6d276dc8f25610bb6fc64df2dff502b4683dfc72a5a53df9e8d -->
<!-- inspected cloud_files 20 light 3582f49b8c4b32e4c42cfb0009749ff9833682fbafcc7af81202c56e5d5de3be -->
<!-- inspected cloud_files 20 dark b3c43dcfb8333889de99a972642cd075690af7ec0e13fea89b4796b66886f80c -->
<!-- inspected cloud_files 24 light a5e4f832607b3cdef8f7f7487f5e2a480699f3bc27cc9786387169ece5e6d635 -->
<!-- inspected cloud_files 24 dark 2fc7f0f94ec805aa520b500ce72959d9f02ab4bc576c4b9f859239a2597c42eb -->
<!-- inspected computer 20 light fda0bfebe5667ee6327946fc97eb94dec2d2d877b5b7b91664382bb36b8fc135 -->
<!-- inspected computer 20 dark d9ea850090d9dbbf18735c01ba025a6cd88ef2e0aff03f7a25d3926659530089 -->
<!-- inspected computer 24 light 7589f7e83b3f612499b64e49ccf0b4ebdc8c90a2a4c55bce0c8720b9d28ff54f -->
<!-- inspected computer 24 dark eed4af0ddf57a66a8da6089865413680a1376dd8d34880eceeea31ef76c9b5cb -->
<!-- inspected computer_management 20 light f21312e28d9a64073b5ceef448ffee7892e1f930ec7f604cf7afe7ba1b715c1c -->
<!-- inspected computer_management 20 dark 20edb783c74438623553444841baa7b75adc4c2a6909d47c52af38c64a13ff0a -->
<!-- inspected computer_management 24 light e61abca57229958141fe9409031f41806007e60020763a348f73424b879f2276 -->
<!-- inspected computer_management 24 dark 5e0a4857d60550cf2e3f40fc089ea0be5958193ac0ee1075ec590955d306f795 -->
<!-- inspected control_panel 20 light c1ba9597f7f6062a4de87ecbf6689c31a47970974d00fe7b103062cb67e4f0ed -->
<!-- inspected control_panel 20 dark eb4421c451a130982e6d6f606759ce58ae932ca0472aa41ac197350a0929db85 -->
<!-- inspected control_panel 24 light d92409a8b82a85a120695f2b1c5fa81e1660eacb2a4fb2db051643afbaf7c00e -->
<!-- inspected control_panel 24 dark 169e7005a4d4ed8805e5c366773b723cb89b506e525c8f7efe1f679e41c64d14 -->
<!-- inspected device_camera 20 light 6328daf2aa8ce1b94a8ece0c4c59c315ce162d34500a405c69854d3875fc23d0 -->
<!-- inspected device_camera 20 dark 2a8174517fbcad52181339949c022876400d492f7e66b779875cf4356d92c848 -->
<!-- inspected device_camera 24 light fbd8cbef9572d8fb3f18d792deed177bd0bdddc6a0c0795e85bbc8db6f9b44b9 -->
<!-- inspected device_camera 24 dark 0446a9ab17f513956ff51d7aa9592dbb4383d2713981b613dbc9437a302f2df9 -->
<!-- inspected device_generic 20 light a650418b7a9138e5d1e897e2641fd3c4ef830196123561a64991403b9bded432 -->
<!-- inspected device_generic 20 dark 7409aaf357ab90c6b5bbc6f520bd172cac3aa2fb4a3610b20418491f066ebfc7 -->
<!-- inspected device_generic 24 light fcba8bfddee0ed27ef218a806db2e39105fa33f13416ddcf54bedf73c236b453 -->
<!-- inspected device_generic 24 dark d80331d9efc2b073694624836338c55a146cb11a71a6a6e83d0a5adca955d7c0 -->
<!-- inspected device_keyboard 20 light 6f866cf5549002ace108816899b79c3b2fc3538d44e2e6264acd8e6dc8749fef -->
<!-- inspected device_keyboard 20 dark 32ded0d8e81bd874871e007845b8ce0e53836b98acf80e764f6ef848c9d56282 -->
<!-- inspected device_keyboard 24 light 6f37a1eb84e07d731a626a94c0c97895825044fb1fab277ba11ff35f80f1af5b -->
<!-- inspected device_keyboard 24 dark 25ec1e007d484805e5e772bc98db33c00ed988716476d1aa1c71052edeaad214 -->
<!-- inspected device_manager 20 light a3391838498c6ecc5deced6772df0012d962530b7f61c0f70ddec98980c9813e -->
<!-- inspected device_manager 20 dark 49efb574ae982d69aa6d9bbd71422a64c49369a584491228c94a13192d1e51ab -->
<!-- inspected device_manager 24 light ee3345cba54e9fa979c8d4f3c46eafda96d9881aa6d5b36da907a88778b10a10 -->
<!-- inspected device_manager 24 dark 9e19a48d234f6490e8e25a8190a639e7c166b975fcb5d422ab2947836420231d -->
<!-- inspected device_mouse 20 light a690182f501d0384543a7c6f58ec60cda741172a241efcfa3b034ddc2f5f78cd -->
<!-- inspected device_mouse 20 dark 10c7a96489d2540f7c1c3d6cdd5abf3828a6facdf8a5fa485cde8a8b847ddc43 -->
<!-- inspected device_mouse 24 light eadf429456044334eb0ad89464c0333367b8635f3112600ad001eb4710b30091 -->
<!-- inspected device_mouse 24 dark 5863f6ad3d77325c1fe62a5833b923a4f5187352ad04b20bfdf4272a68a1ff1f -->
<!-- inspected device_printer 20 light ae951b593cb1be03d72474a8060db2e350541ba27210d36f77a8c26961089bcd -->
<!-- inspected device_printer 20 dark 63633c61c06dae3ca6c86b10e8ef4ae4c0ac3669185a4ea39844af68201e6ca8 -->
<!-- inspected device_printer 24 light 9d36ecdc506e528ab92acb5a232576e99e9ec3f55e384691faf81347d8336b30 -->
<!-- inspected device_printer 24 dark e8ee58500b3257c16db64cb62b0407d39d30e72890cc68b0be24c92cfeefac63 -->
<!-- inspected device_scanner 20 light 7c7db1afda7627be7bdcab634e4b2cec6b6f1190c457f686d326ec592d602a51 -->
<!-- inspected device_scanner 20 dark 7250ddfe6a5dbb1aafd971f0345afac693b8e7850c6a6495ce6900387d2c971d -->
<!-- inspected device_scanner 24 light f63b8d1ea387ea72f7b2309cf98fd4fa4c00022a45e9b1caa98e8bb0415ad2af -->
<!-- inspected device_scanner 24 dark 5309e246f92b15ff93064f76264b05bf453d64f0c64d1762504b059d6213478f -->
<!-- inspected device_speakers 20 light 72889cc7e24bcc42b603b78909d0ceb20cae2ee84ade8ebc28053e94027e89ca -->
<!-- inspected device_speakers 20 dark 5867fc1a076b82c69a0a1ca2804fc27666d8bbbd0d41e35673db5bb3af629c82 -->
<!-- inspected device_speakers 24 light 9f0de7aeaca6aff323e9c320d9a77caacd62396ea99c4c46e2d85176f1ecbe92 -->
<!-- inspected device_speakers 24 dark ffb452b4222c2cec4e2174903d530b464fdeafd34cb7fbf7481b6e6a9509658a -->
<!-- inspected disk_management 20 light ee4dfda24f0630bc800131bb5914e828805d31c92c4a34fa052761cbfd7183e7 -->
<!-- inspected disk_management 20 dark f37e94cc03b794ba96ce7be610538c8c39a0d5467a445dd4f599cd36ed318e86 -->
<!-- inspected disk_management 24 light f2ee601cfa60c18fc0f6dd9003277a563668671be2140a0297ed6c78d64629a2 -->
<!-- inspected disk_management 24 dark 001126429e8a3be08e9a680f1d64369d5bde4642c240b049669665d6c31dd7fc -->
<!-- inspected dll_default 20 light 7ad17fccadcd9ef4e55e62d3d10073c5f6b7e09a0ac8f9ba6bdf647f63687283 -->
<!-- inspected dll_default 20 dark 9eb0de765e78b4e72cff5881b937872ea5dd0c7f80186a82ff4a9763db0cae90 -->
<!-- inspected dll_default 24 light 975d8c0c2e50ff9ba322286683d299b308c6febb5d790d081258383968bd21aa -->
<!-- inspected dll_default 24 dark 531a36257f06169e6d7a8e1977eb8fb90a180e5285d12c2de7b545991d5430f9 -->
<!-- inspected drive_fixed 20 light 9c01a57458a3bd5fdc2a2dd5b37ff02859ce44c450e0994f81ed0869b8b8d581 -->
<!-- inspected drive_fixed 20 dark d1835b38eb49b6169956f415957c52a31ba58f5d17c0273f31038c25ced500f3 -->
<!-- inspected drive_fixed 24 light 1bb39e30c02cfcb415540ebcbcb9832baa1c76324f5875fcec9a55fee15a8199 -->
<!-- inspected drive_fixed 24 dark 0e4ae3327645d1b4c39b9dcc7608d94548df2f86c8560b88c03f47e5f915607b -->
<!-- inspected drive_network 20 light 60fa6fa76f74328cd81afaac230669724c0f8cdbef50dbd396c8fbffc7275f42 -->
<!-- inspected drive_network 20 dark 735a165cf4ca11ea04ed1d53d391b3544c8c74aa48e145ce2b345f332221bc48 -->
<!-- inspected drive_network 24 light f4b9553f76687b395bf2a648953cabb89272abf1bd5c249050d699268acb68de -->
<!-- inspected drive_network 24 dark d336eb52584efd97d03d256f4f7d9411107f2a495816662c868db3a84cf4c757 -->
<!-- inspected drive_optical 20 light 1b60d4e42971a5d34a17060e9e06ef24c75a6d18a6732bcb48a64c2824ef0701 -->
<!-- inspected drive_optical 20 dark 462d69342c9fe8a135588aea0e20eaf05a7d89d717e9b4c88bed0b7e5cf31986 -->
<!-- inspected drive_optical 24 light b5c6fc2c7f25b0c60914240a7caeed12687cc921d47c99e667fe8cb3bc72001f -->
<!-- inspected drive_optical 24 dark 8eb2f7af5a8cc09c1cb74632027a1a2b4d79a584703e61058fa1987adf6d66bf -->
<!-- inspected drive_removable 20 light 381dec6c750a8af3c12fb915d1926d05938ef5468f25df7920b88114eb890ec7 -->
<!-- inspected drive_removable 20 dark 955bd2bb51280684a3e5c5ff7a48ccd8ff2d9078c9aa20ee302a5b1d183a720a -->
<!-- inspected drive_removable 24 light ae496e34728d82b2c07173899065550e74759ae7c5d208a69c50299e1d9573ee -->
<!-- inspected drive_removable 24 dark 943e0d22501705b794a4db1f573132a7868e9dbc1b167383539f058604575765 -->
<!-- inspected drive_system 20 light b35ec5ecbb9c19b016bdbf870eba8803b09786239892bf886dd9f4eedd941dd6 -->
<!-- inspected drive_system 20 dark 61545512335633f8f14356d41f0c2812f6171d6f7142ab4775e69967952b3ce1 -->
<!-- inspected drive_system 24 light 6bd8792ca042ebe3473ccc4a4935ac7821c103cafe8685af7e9518a6d901bfd4 -->
<!-- inspected drive_system 24 dark 55ea7ba2d003dc87d4030ff06e7e7cefca98f3ff29b72ff5fbf5d9c8032c49b0 -->
<!-- inspected event_viewer 20 light 165f159e6a9b1bf7d227b58feeb8dd55af3e74daa2163e952c77bc8342fa6da7 -->
<!-- inspected event_viewer 20 dark e4bde9e24ed728e1ecac26fa120d7db76617e0f316ad694f5e65b1defeec5c01 -->
<!-- inspected event_viewer 24 light 650cedc6bf3da4c5a1f243c819fdb31a58072c83b02e94e695b8613a2bc49d6a -->
<!-- inspected event_viewer 24 dark 2dba713e4dc9072059b05b4a83b669ac759384cad1b985e2388c6879d4565f20 -->
<!-- inspected exe_default 20 light e7d8cd3dbf4642acef9d22ec8b663275e93804339ff7473f72955987530b0820 -->
<!-- inspected exe_default 20 dark d9c2837adfa60b0953d8eaf820eec0d2939a205c9a0ff9a79897b50af573d097 -->
<!-- inspected exe_default 24 light ef6da1c1b314c02e9642eb7acf00c7e032989b6869aa997858662e417c603cf7 -->
<!-- inspected exe_default 24 dark be42134c34baab04b3f84d2b83494491ac4b4b600ff83a62ba728854dc8290c5 -->
<!-- inspected file_archive 20 light 4e4cfc0fa6883a261a37af6e15986cc10c31c2ca733687be8978b90cc41b7100 -->
<!-- inspected file_archive 20 dark d7621af13a75ab569c954bbfbfe8e2f7f50b7393c6210a3495e30aa0484bf131 -->
<!-- inspected file_archive 24 light 5f16ccd2c8555ec6c1db423ec11f31c4f2775a3c609fe1149869a5684690ab7d -->
<!-- inspected file_archive 24 dark c731f172ef561810cb43ecc79774f4b81a263870e7ed96784f05a924d5e7bc28 -->
<!-- inspected file_audio 20 light 478bdc836560f7ea3afb5c6dff2b3a9429ca1d51fdd139572389313af6a142a9 -->
<!-- inspected file_audio 20 dark 8150f087f018ff6b73f5317111e17a5cec4b3c3bf113d3c6ebbfb771c15b2c88 -->
<!-- inspected file_audio 24 light 722ebf2c60d2bff821dd4667dd7f3476155ab5428bd814b77da6b514f6420f7a -->
<!-- inspected file_audio 24 dark a27042347b5b8429a017533b028a97e772c8bf6223a500813edc1438463047d2 -->
<!-- inspected file_calendar 20 light 5db5142a19b4e2582d516dea4914e686edb24bab974dfed718b93fdacadebc5a -->
<!-- inspected file_calendar 20 dark 79d69791bf0c54fbf47a7fc1ead036c253033ebc6150a7b4174e70553022ebbd -->
<!-- inspected file_calendar 24 light dff4ab1079bb6a9d6204bc29299e6c0d660bef265c7406df50b4af713e655e59 -->
<!-- inspected file_calendar 24 dark 57b626d20f5e2854cb87e9e072f021e1628954bb7862a4a706a9a389e4272991 -->
<!-- inspected file_code 20 light 15738e593f465a5bbad65af9a4eaf5c9c0afeccdef1bf411e3f221f0a82a4e26 -->
<!-- inspected file_code 20 dark a403e8bb4147a669fd147683ebb4168fdcb20fe34805a8bf3a348c1368d57dc9 -->
<!-- inspected file_code 24 light 72439b607a1857f70983f5fe8d9c81f5c4b9fc507d05e69321abef1ea8e7a5d3 -->
<!-- inspected file_code 24 dark 9abd553a584f4782dd6e0d3c7c2bdc74419c4634437724cce24ae1feceb73e85 -->
<!-- inspected file_default 20 light 30bce6de89b2f406a11eed2e2d8d95c4610ba6b2dd4e3f171ac13dc82bfa2f01 -->
<!-- inspected file_default 20 dark 68712a859ccb97fddd277fbd933e311316e2696c4414ecf2ade74155088ceb9e -->
<!-- inspected file_default 24 light 82c8306dbd21bb6634954ac9048979852f33153477c63f2d972add8a8b5f676f -->
<!-- inspected file_default 24 dark a56188f58275d7ee0a877f99a5ab748c691397cb25fb64d34a4d27c3121747b2 -->
<!-- inspected file_disk_image 20 light 9676afeff80a9286546202e737e071066b75d837561cf92c650969eed6e7d1a2 -->
<!-- inspected file_disk_image 20 dark e1a551254911809a544ce7ed77cdf6f688ec3ea20bae32bc24e9012b3ef91dd2 -->
<!-- inspected file_disk_image 24 light ea56c4bd0d785c58ae33a21dbb3b374779e8d6be0f125bfad37b9cca42073200 -->
<!-- inspected file_disk_image 24 dark ef163ba639b29679ec5529a732fbb028c79fe3a290c9b10a60e48715e688e12e -->
<!-- inspected file_document 20 light 47dbe7f162d8aa44ad030c986f03e08b5233c1effb255b8d2ce19a4f813dfd45 -->
<!-- inspected file_document 20 dark 5d76b9fd77ecb552a043cf0c37e6b8d17f3e7df7774992a3cf82787d8b0093ec -->
<!-- inspected file_document 24 light aeeaf002b3abfe4eccc200e24fe3a9f012fafe38f7a489e500d531d9d339e4f0 -->
<!-- inspected file_document 24 dark 6a5560d68ca9d9ffec66f364da3daf2a50193eff21bfd9a3746e2d8faf2d1a62 -->
<!-- inspected file_email 20 light 5200dbc7b937f1e0e05603607db8774e737b31807fc084ae81f3e89f1676d75f -->
<!-- inspected file_email 20 dark 2408ad616471950b7ab727f797be0f21e4ea845ab30612c654c86ec57dfc6e91 -->
<!-- inspected file_email 24 light b43b593493d5a98de6f6d7c09fcef3f29805b929cb68ada31a3479d05c6999ef -->
<!-- inspected file_email 24 dark e0867da029a73a253080b4111064ab56788600fccf624d2956b75362e43c41dd -->
<!-- inspected file_explorer 20 light 4dd497b28704028c26ef5b58cd30d5aae8db47c778c6a319b28cce25588322d2 -->
<!-- inspected file_explorer 20 dark 1210f43eeb7987b9002de2312c8257ee8cdd1dfe9a93608cebca5a75db89797f -->
<!-- inspected file_explorer 24 light 40073a2b097bef007dfb877d3d16baf147fcf9d5f5c2d9fac89fc2b97324cecd -->
<!-- inspected file_explorer 24 dark f0e954e29bf7a8303e067c5a3f29fa101ef75a18a57a20170fdb61c78fdd4c4b -->
<!-- inspected file_font 20 light 3a728e938a76799e4242c7fc071a5ec4a802e3dbdd7f7feecb44fa849f6d6ebc -->
<!-- inspected file_font 20 dark 2bc995e3dff033b87f6016781944f7dc34e5c413290256cce918e169069f253e -->
<!-- inspected file_font 24 light f5ef8abf93d537a23bf1da9f4b6b1df85067c6f1b78b6ade6f81df577c3ad82f -->
<!-- inspected file_font 24 dark 676dba81a2e9c9cbe9683c4d63cca22531a2a976ce040d6cfbe4ef9a75488fa9 -->
<!-- inspected file_image 20 light 088b85207e2db7703938abba470962bb3d8f4ae36d777e61a58c70fab9d00671 -->
<!-- inspected file_image 20 dark 4bea7ad6e5dcb46ac26957ffe7a84c2f0189461d4119c5208b7826a4de94a7e2 -->
<!-- inspected file_image 24 light 2d4c80006473733b26df20f15a0dcdae07f1ce862d09f79c93d8fee2c4d061c8 -->
<!-- inspected file_image 24 dark 0c8c0763dc855fe8612c07b6a5577620cef1f004b950132c392b7a07254d0fad -->
<!-- inspected file_package 20 light 7fe13fbe717840e08850089815f285edd7a74c21b45edb550f9395fde746e633 -->
<!-- inspected file_package 20 dark 711358f282c9f66638e5b2dbc77194c4d20e398fe6334de16d7d43d55d4d92d1 -->
<!-- inspected file_package 24 light a203896be08f2decc2a4bce42c808a0b73ed4dd9ffd07a6c4c3e416d99251f6d -->
<!-- inspected file_package 24 dark 4e1165cdf41fb8c5943c82c1e3747a63835259a6f7078c5c3b4df97ef4688dfa -->
<!-- inspected file_pdf 20 light e8189b059b76c41c99cfa4c316012b9472a7925c66f6e9d623a5004a70f6307e -->
<!-- inspected file_pdf 20 dark 02c2f998e5c9ac4d55f67e5ae995c5030efbefec60894e13383680d44c6cec32 -->
<!-- inspected file_pdf 24 light 8d5775a01fae697508260ed93d3d5aebf8a6d5ae91c0b958cced1be9d18bfb7b -->
<!-- inspected file_pdf 24 dark 852d86783ccd6d2426f28e0a8bcbac06fa6028a732a02d62ec44644d1fdfe172 -->
<!-- inspected file_recovery 20 light 9433b3116e8bc18a543b467e53246691bc080cc2f63d9fd7ddae67810150116e -->
<!-- inspected file_recovery 20 dark 6b94eb8be39aedff0f61f3cd519af60808ca80099e558b4e440e1ad38caf544f -->
<!-- inspected file_recovery 24 light 887870701833bf0d7a9e752e51208e101e02052e266268f68d031e78a9f11d0b -->
<!-- inspected file_recovery 24 dark c3cb133e3286921212b1fde931cb0f4551db5955df45c82aec1011d1aee46909 -->
<!-- inspected file_video 20 light f497248f4a890ea0ddf847e0d2f454d42a3378d0dc52d84aa2d5f748dfe37976 -->
<!-- inspected file_video 20 dark 982e7306eb7ccb780a8e8f9e5cf463f096539680efa492187ca53073a8fbc5c6 -->
<!-- inspected file_video 24 light 07cbf423aa9acc0afd9fdfea9e43bae0b6d761356af4a627c9ff5b1a682bc089 -->
<!-- inspected file_video 24 dark 89d9b6ef8c2c183233b170edbfdf117ed8a753fc21d33ffd12393e6f65f904c9 -->
<!-- inspected folder_closed 20 light a1a94d77f19a177dc3958910a263ea9e243f45383f9238ad5f181ff0c5e1c32a -->
<!-- inspected folder_closed 20 dark 63177a970e43dcbe36be6b9340e04f54a9e79fd2b875fcb2e0b680c39893bc5d -->
<!-- inspected folder_closed 24 light 4186d0abad59b1f5f8c9cb55ac3b423ea45a6d669e0937c50c14d439386bed23 -->
<!-- inspected folder_closed 24 dark d1b4449ffee012cafc7b83ac23ccacc2c1ab165a42f329f7f620d90204d6ba36 -->
<!-- inspected folder_desktop 20 light bd859d27723a136ba52380f6c11743e94b11ff4226a0ae170493bc1c9b510520 -->
<!-- inspected folder_desktop 20 dark c299660d8741f78e9a08c5a8c266022f9abec656a919d1603d49a6d891050e86 -->
<!-- inspected folder_desktop 24 light ef12abe1b45853110b7b3285dcb23cc716454a1fa44dcd7bf3bd3d77fd69d654 -->
<!-- inspected folder_desktop 24 dark dbcf0ac4f2a8481aaaaa2935b839fb1198adb761bb9cc0c65efd6f6e33f864de -->
<!-- inspected folder_documents 20 light 86ca60510984dfec0fd81ebaccd0452073d8c7d0efec335f82731dba21a0c86d -->
<!-- inspected folder_documents 20 dark 61bedd47b8e5724de77d53d6f266c279fa7058d2b4a95bd32a07e2a6aa20a76d -->
<!-- inspected folder_documents 24 light bfa49bb3d2b549216815f08bc2c97a8222242d0d29348700fa50cd0af63d256e -->
<!-- inspected folder_documents 24 dark eef3a19178101c897f9fd0155f719d374d8ff88eda5cb1f07f4d3b302e3e584b -->
<!-- inspected folder_downloads 20 light 2b335144cf98141b099f1aed440d81a43b79f2067c66a4a289103c0cccc8e640 -->
<!-- inspected folder_downloads 20 dark a325cc8bc051adec3ee97abf86437775d52b10b70b0266343c5227addd72ee70 -->
<!-- inspected folder_downloads 24 light 109cd0d498c3041242f59d142cd86223cd936005ffc478ccb0e25e037a1432de -->
<!-- inspected folder_downloads 24 dark f87a9cb79adbbc71f39e69498d1e4ed055d035089505281d1c7626c1823b0996 -->
<!-- inspected folder_libraries 20 light cb0fa421629a16138d3e634ce5f57fabb103493d8625d8bfd7a855eaa3f31780 -->
<!-- inspected folder_libraries 20 dark 014cc7e80e4ca2b011b22851d442658283b3c23dc2a0483ed34d307634ed6e72 -->
<!-- inspected folder_libraries 24 light 39803acab0bda1da8c663ced21ee3aacac5e6fee005b464629e214e54bbf4bda -->
<!-- inspected folder_libraries 24 dark 28e79cc63159ba2eca8b0db22834bc7edb9cd032baf406ce7cdb3fe4e0c4e17f -->
<!-- inspected folder_music 20 light 83eb400c1b1272082ed79c64fbc1c958c3234ec02882ffdc80d0b63ab1db9f67 -->
<!-- inspected folder_music 20 dark 6a0d8a5ab43ef5579d9768bcd5392787727cc44799de2960583ab1196ac99b29 -->
<!-- inspected folder_music 24 light 08beee829db4602f831470b116f597bf777999bf4cdd10c306097a2008f371f4 -->
<!-- inspected folder_music 24 dark aea680da7756b6cc9f36c453c8712c478e1863afcbd1635dff1f434a4651fdc5 -->
<!-- inspected folder_open 20 light cc098c422a1321dcc56d9db124b328616f1c48d50f8c943662a7677f51a7fa94 -->
<!-- inspected folder_open 20 dark c2e7b16687faccafd9c779f68daac08a0a833a6a0d83a30b578da64c91db2d33 -->
<!-- inspected folder_open 24 light 5e22197b14b6d23e0abda957b33f4c6b0647cc7ef2a4f261e96da347c0abba18 -->
<!-- inspected folder_open 24 dark 040e594a8863519bdc057a297b8b5021fec6f06643c19a506fb3a36598735642 -->
<!-- inspected folder_pictures 20 light fac876143f95ab590efb7b89f6637a2aa4690171bd0d89ae6f0aaab0020b02e6 -->
<!-- inspected folder_pictures 20 dark 1183fc98775dc4fe8595c5256dffc5cf6ca22a40b10eb1acb656cb8301c1f37e -->
<!-- inspected folder_pictures 24 light 44edc9a0f3513acdadd53b8e723080da5f4f9fc619838af7034431bcfc407589 -->
<!-- inspected folder_pictures 24 dark ba7078a47c754cf5925c049a67cb1cda8964a12b7d2877a90dd2e6c64a881c28 -->
<!-- inspected folder_screenshots 20 light 9e6b6368aff77453ec9971eec2866ef2dc46f60e0bcb49dee59c7d74b0f912d6 -->
<!-- inspected folder_screenshots 20 dark a567b8681686eb006e12e1fb0f2a83f7106c8b51b0c8f5dd175fd22c845490c4 -->
<!-- inspected folder_screenshots 24 light ebca0d9ae26a0b5115678357a9ebb7b4649ff46f72b8f5e8b952922173a5c108 -->
<!-- inspected folder_screenshots 24 dark 69c689fe0ee29ca9537da634ae872d0c38bd420a6e380bbf0b56eb2ad4b2c581 -->
<!-- inspected folder_videos 20 light a685b6583104a05b9a8974745af8994a14a839ba708a8f2b4d3f8577c303dcf6 -->
<!-- inspected folder_videos 20 dark 662a94b16b52aed6156ac4c2fe3c9e6a664400ff2bb7d5e46857272c8fd56720 -->
<!-- inspected folder_videos 24 light 40291f673059df9766d17af2589162ff58c173380e68944967badfdb1750fc39 -->
<!-- inspected folder_videos 24 dark 9d2642809880a2266c9f72227605a6b12012ee13fe3fdbd2dfbed49f1838b651 -->
<!-- inspected gallery 20 light ea77d81c9813a40d576c3b30ffd0de91c8937d4ffa46413f1d7d8ede3643f5f7 -->
<!-- inspected gallery 20 dark 688939b4946b51a046d6802bfbac90faac8ef3e56db027333cf3c04f54205940 -->
<!-- inspected gallery 24 light 4e42dfc0b4df0c85c63dfa62ad2fff63f5f7a4b40e12f8fa991c5ef478d79011 -->
<!-- inspected gallery 24 dark c228f5958015eb37def1b9bf3f300943b929cd0d38a31fb3389dede3eb2b81b9 -->
<!-- inspected home 20 light d9c886b8fb81ed9ba0c9e50c96a6f82043444b27391eb2c706d879a8c9bb7e61 -->
<!-- inspected home 20 dark c840c28f97bb2a69555eb226a167b4c6bdcd9dcb2b2724d81bc3cf681ec57f32 -->
<!-- inspected home 24 light 1de12605c8cc2dfc27e2c5842d538aa794ad73bb10c9b35a8085c7bf0e3ec9db -->
<!-- inspected home 24 dark 25ae32f8764955931b5b885760cf865f61d69581ae64b7e17164ce60fac4003c -->
<!-- inspected installer 20 light 44db51610ce2b97c4e3139972c4cea044b5e7815d98aa0a5a323d62727208b93 -->
<!-- inspected installer 20 dark c214bec886986e13ae0e008b98d33214fe63be2e24f23b4e12d5274ff6e829f4 -->
<!-- inspected installer 24 light ac559458509d2f9d701dde87f4d81151a744cb39801154d5325b1919da0043e5 -->
<!-- inspected installer 24 dark 4cccff1b0779a8d405d30de5348eb3fa836a0efe71c98008894cfe75e53ff423 -->
<!-- inspected live_captions 20 light 7a6c8add8889e3ec34134c6ffa0cfa9bbb876b09fc6e25b6afbaa27d6b2d031b -->
<!-- inspected live_captions 20 dark a39b70e9a7c6678c904e7dcb136b6b4afa7f186fbd41e27676a527154d329dc3 -->
<!-- inspected live_captions 24 light 6197529efa41ba422a761480aa4e2a2ac2bbcf83793e19a55004ea9f7fba6b3c -->
<!-- inspected live_captions 24 dark 249f1653f1250fbef83f16d53447f144584a0375a39985c69edb51a92caea769 -->
<!-- inspected narrator 20 light 4abe3ed3a9a909df8272bcb26324009f0cc4ea6812ff58809c2446e691f0e341 -->
<!-- inspected narrator 20 dark fb20e69a818900f8ae42aa3030e6780421d0bf63eea6c6c82e80aee5c675ee09 -->
<!-- inspected narrator 24 light 5e041bc24be4c8c514c507504cd0e08ffc0b55a3cf3d276115b0cdea0022dd14 -->
<!-- inspected narrator 24 dark d87a33b81ce1fb83b776238c7cedbb67a3de9949c6e55494499dc1b9ce33645c -->
<!-- inspected network 20 light 6b3dacfb9104c2e8dc645423ec4333ca27036b1b114bdfd457ef3a2dc1542841 -->
<!-- inspected network 20 dark 6a28793fd65224a6809d26e8677cd86583e851a99d65c3435ebf79ebd4955fa5 -->
<!-- inspected network 24 light eb68ee33b04091f33e587b2744f2bcf3c4362ca9622fc6e50bbf1bd0f1500ba8 -->
<!-- inspected network 24 dark c5c9f8a1af5d56b352e3ba18665a7c5e34225fe5c786ff7bc60d2d7007bd5463 -->
<!-- inspected network_computer 20 light a2ea4d10b4494ac4dedf9129b17e7aea0ad60e384384f70ebf6537233e9fa828 -->
<!-- inspected network_computer 20 dark 3cdda2517f085f2aa122d552ac5948767c5d43a5b52603ea42f8e3377d5263ab -->
<!-- inspected network_computer 24 light 3e55457662186185206c7ae17ce4b0726861078534a8328228c9b429489393b7 -->
<!-- inspected network_computer 24 dark d504a66970407b3d94a6341be1fe2a2908af404220c99b7ee5179f1499d67bb4 -->
<!-- inspected network_share 20 light e57280883343403966b59662db84419061d3dc2e7ee954bd04a9df5ce672d09b -->
<!-- inspected network_share 20 dark 6b6e3bfc449525208c1c76d04415ba07dd4bf39c0dc7450ff10aebba8debf25f -->
<!-- inspected network_share 24 light bdd140659717df722cc85fe42d454eae452080595871139cff000aca806eefb4 -->
<!-- inspected network_share 24 dark ce8187616fc0023250cc881be5614e253324fb4124b627047cc1fa598cec5c7e -->
<!-- inspected obbrowse 20 light 9b42cde66b6d4b8e08140c19cb434d800df6a0098d6278375ba71acab202726a -->
<!-- inspected obbrowse 20 dark 18a04e517f3408a227894e8b6ccc567a5fca70a2f39428af604d94f292a32209 -->
<!-- inspected obbrowse 24 light d0f48adf389069a00645fa603b0a7b647702421994fefa73d38d2656dc5dcb47 -->
<!-- inspected obbrowse 24 dark d54c21db29300944c74850408861d9da5f3d617398bfabe61f3cd1750a92fe51 -->
<!-- inspected optimize_drives 20 light 21c635d9c7f0037281f819fa0732fa24b58e9428086f663f6d4d7051d625ec55 -->
<!-- inspected optimize_drives 20 dark 1a43e7fbb88762d638c273ff8468b34811c669218ca630144ff0ed76a891db93 -->
<!-- inspected optimize_drives 24 light 424a607338e8944429750bb852975dfbcd8a7f25c1ff409544eebaaab1fe8af5 -->
<!-- inspected optimize_drives 24 dark 8c5de1d4140259906286ab135180c7b0e866294f6f27f47386159a35fccbe319 -->
<!-- inspected recycle_bin_empty 20 light a2717a674a122e7c753094004ca29d95784acb40eb95cac064c9a4017bcc7d14 -->
<!-- inspected recycle_bin_empty 20 dark d70b7658d472c94f84942d46d4579d6ea707570da525ce1db5fd6658f2c0a4ea -->
<!-- inspected recycle_bin_empty 24 light 1362293b272971970872950d5b156cf610b282ae30d154e5669cf4cc8aebcc97 -->
<!-- inspected recycle_bin_empty 24 dark 951eecc109e4a22fbf8c300db6a29912397badbd080b81e5552b31c49f113bcb -->
<!-- inspected recycle_bin_full 20 light b4ea4e69c01d1eb95126a71b3731abf5227189388ad41b814c7ebf13915ff421 -->
<!-- inspected recycle_bin_full 20 dark ddd5dde1fc6c632d6f812825584533fd6fbe8b1afe49bd078fb3e3dcce1a86dd -->
<!-- inspected recycle_bin_full 24 light e3cd4bc4c5ef5f3b98216e27018c03f94c514feee661f85f952aacbb2f5b2b4d -->
<!-- inspected recycle_bin_full 24 dark 03b2e5bbfd876aee3d6fd751c85b79f414b12238818ad677484925934662460a -->
<!-- inspected registry_editor 20 light b46526f69df0816a86ea351d1bb6843204a9a230910d8ac1a6cdb24586d52df0 -->
<!-- inspected registry_editor 20 dark 1276442df035f65b900daadf191fc2fe096708c7f7274fdf43b428206674be03 -->
<!-- inspected registry_editor 24 light 6e9cdb36b9332165c12e714d3e998ee1f23184f468225131abf4f7be72b4e0f9 -->
<!-- inspected registry_editor 24 dark ffa0287ede6fd89a24dcc6b4d31c6b71072e55ae451af0886845df5a2cf1e7e4 -->
<!-- inspected resource_monitor 20 light 609d274a1257d2c6264855bb4457e38de1980ada8c84a07219fc6035822ff2a3 -->
<!-- inspected resource_monitor 20 dark ded840ccfe3e92289aa0dea1628ee654fa394113c34b35cf8ab78af26ffca61c -->
<!-- inspected resource_monitor 24 light 9081db9491cd493df61e6756cffe58514ef3871eeab3b738d81c75dbbee55e51 -->
<!-- inspected resource_monitor 24 dark f95aba7fbfc55147a09a82439352470f08575ea6efd9e461429b1e5f8ea66f2c -->
<!-- inspected security 20 light fac1174c4f20303901fd7c1b739e9b19d625cc56b8c4c7ac3603f9210ad7b412 -->
<!-- inspected security 20 dark 76f843d1100a74be7727a6820fa253358b4d6508c9bda2c0a0521c54a7ef0f6d -->
<!-- inspected security 24 light 8dd4fe7a7001dcd1bfc10dca2ba2be80f22bb79b9fa12fda68e5e1db17b5fadd -->
<!-- inspected security 24 dark c0b13b953ecb21d71adbbd8b545fc623e4e3872bab1dda8275e26382b885dd7b -->
<!-- inspected services 20 light ed7ba6007ead310e539e5e6ada30cd8ef42dc13c836db232886fca9977bb5b3b -->
<!-- inspected services 20 dark 4d7d019e21900b70533f03ad5be588189e536ce1198ec21cfa703d39528454fd -->
<!-- inspected services 24 light 7af29869a54a63d45f5020b7db3170c7fc62c036a05f2212a2b13da904d0ae86 -->
<!-- inspected services 24 dark 83957327550d186d0c0db8830e07a47bf307aa429415f12c1aa61a9a1264c15d -->
<!-- inspected settings 20 light a5a5d51356a4b9cb6d874ad3f4db1949326b9c62b68c188e4a3cc2a26c0a6372 -->
<!-- inspected settings 20 dark fe6f0c772bda7f2b6c7fd838a502787cd070521e2ea3b1f3743c82ae970728df -->
<!-- inspected settings 24 light 770ee7a135f6d4494c1d9b1ac8767e3d0f9ea6fa95ae769acc7bda77d550ac2b -->
<!-- inspected settings 24 dark e80498dd348de30176b6546ef1fe6ff49b88edccc73dd718fdebc788834f4b8a -->
<!-- inspected settings_accessibility 20 light 4bac4e236c4b5d656cca6c7e307b64670beb705de4e20dadea1b8ec119045918 -->
<!-- inspected settings_accessibility 20 dark b3929a41658f6442d52e0f33edb5fe079501b6324a7536a2ae7a0eebc20cd7c8 -->
<!-- inspected settings_accessibility 24 light c9d71aba183813277aaea5fed3badf7c910a6aca4d6663ce58cfd3a20959b7fe -->
<!-- inspected settings_accessibility 24 dark d523d1c0991787a5a8b9643e66501b5ce44c0ae0045890987d0e0e385c75c282 -->
<!-- inspected settings_accounts 20 light 0601a91e620d623c1a529c556d689812bad9ac8cd21ba81cee63abc613cb26ea -->
<!-- inspected settings_accounts 20 dark 624bbfd3aca16cb17b1052d97045de9b893365fd37612ead5ecc1a9516bc235c -->
<!-- inspected settings_accounts 24 light 96e2556d94e6ac2b8edc4b1f3bff49a2555c56eeafc95e0437760a267e010609 -->
<!-- inspected settings_accounts 24 dark edbd6ca260df1012c269a7a9759b0fa843c5d9aa6effd5df6f9e2ed147b249a1 -->
<!-- inspected settings_apps 20 light 468c679490817067da7d5007bb15ba2f9b24815b7833bbb3d7094504ca71175a -->
<!-- inspected settings_apps 20 dark 03fa8cdcbf8e6d42697caa9174db5de18851577525524f8fe1ec3a8c9fb972bb -->
<!-- inspected settings_apps 24 light 85fc83d55ca5efec73a98bd2c66ea340a520d5ad3902c4bc5b410e546a19134b -->
<!-- inspected settings_apps 24 dark ed5a52348bbc4bc440f65656847241fc04002d18f001690e5f215dc6c66972c1 -->
<!-- inspected settings_devices 20 light 1510199aa16d4535b4a136888b9f662e325b43baa6097f1bfb682d3b2ed9cbdf -->
<!-- inspected settings_devices 20 dark 0deaa9c1949e412fb47ba90bbc90514c70820d0f36100d857bfbef5e9b43c6d5 -->
<!-- inspected settings_devices 24 light 6cf4860781cfd04c4b18335413b9c875ba2b5752fa39dd13521b13c891a13ebc -->
<!-- inspected settings_devices 24 dark bbc274db172f27e7530fd27ecb96a6e03bb3bf2f037f02431296e6ca3262979c -->
<!-- inspected settings_gaming 20 light 01d6101e286d10df4b69ce24866404a53912dabe4f40c490dfc46f0c6b8b9fa7 -->
<!-- inspected settings_gaming 20 dark 1ea6c8b4f847cf968719df7e8dbfe38214254c0feccec19054ba67f0b50200c8 -->
<!-- inspected settings_gaming 24 light 49ee2a7f48284d1d3fc283d5aa7455ac319c66f17d5e9a96eb35ddad497eb3b3 -->
<!-- inspected settings_gaming 24 dark 4e75c7669d67c05be60e6c7982ea4e3b71b263d9d10d176af1bca1a7662eacc8 -->
<!-- inspected settings_network 20 light ed018956a666ab3442db9a42fdc92076a86174c821a8b321d4f9d8601515c92d -->
<!-- inspected settings_network 20 dark 07449f74d7606775336d31fa828fcacad14383b8a356784026a92e4ee8b8a2ce -->
<!-- inspected settings_network 24 light 83dbd199e0a7c6d48b33cabfbb682d6a74ce2f1591c44ca68810d936b4fe267b -->
<!-- inspected settings_network 24 dark 094e9b3eafe6613e870bbcb61216510b975da5820f88db94d5c9a668ee968cae -->
<!-- inspected settings_personalization 20 light 1e27f6b95086b31a76b2a145b0a1c97da0d22015d7db057ada156cb9602dafe6 -->
<!-- inspected settings_personalization 20 dark 926e7bf37e9eaee0deae9dd9fcc58eac5f69a6a6b9e467d590dd00bb992e44e4 -->
<!-- inspected settings_personalization 24 light bf10c6d28df3730d7e4e6c56e7a657debd3bdf0c419ffa76b29661d80134dcbe -->
<!-- inspected settings_personalization 24 dark def72d073f06f451ef52906f20421617316eedb53fb8d671864494732afba236 -->
<!-- inspected settings_privacy_security 20 light 160802a32267e715f6a46eefb062cfa6c060e4334348a3de11cae486ee1e91a0 -->
<!-- inspected settings_privacy_security 20 dark b3728254ce2626015dd9e5987060ae3a09881e2ba0ad0f98fe333d4fa1bb5cb5 -->
<!-- inspected settings_privacy_security 24 light 4202ee1156886c24830f2df1e956766b730ba833d6cf2f659d28aaf26dd363a9 -->
<!-- inspected settings_privacy_security 24 dark 792ea74c8e9d2778c3610d1627352b2104cce2984370f6eeb715940f5becaf0e -->
<!-- inspected settings_system 20 light ce3a0a8845368d9b55f22048f092748e8e17e33205c5ff7e08b7b7d9cf0c0462 -->
<!-- inspected settings_system 20 dark 3756a6f1cd9ee58aae2b187173cb20897f1ef504e8621a1bab84085a92c7c1a5 -->
<!-- inspected settings_system 24 light b002f617251032893cbce7283186d3520be4b54e3ea09af6b91c8022d5371cf0 -->
<!-- inspected settings_system 24 dark 32674798e84261a29c9d734193b2e681d91758cb85950c102e6dc65f91b0c74a -->
<!-- inspected settings_time_language 20 light 9c8b45da604cf5874ebf382f2381b5d7a708008861af1b6867d109c626f1cb0d -->
<!-- inspected settings_time_language 20 dark 22c0f6c3b3b680411e5cb9edccbb778c6b6ec5fe0fb1b458baa33de78ae1c1d9 -->
<!-- inspected settings_time_language 24 light 21b2fd9d700feaf626e93a3343c9302b4f2e93da3f0512e2749b45fd7c159957 -->
<!-- inspected settings_time_language 24 dark a6b151e91420e9e3df8cd539e1b22d04e4896d4bf2690e49583e370419f72c71 -->
<!-- inspected settings_update 20 light d5a2da59357f31e0b2375c1ab3390c40b5719594b7de22ee8a6c29f5b6d204bb -->
<!-- inspected settings_update 20 dark 66ff9b54c0bb33f37292589ee6ffde78fc4907ed520a6f4564d6c541d5b13239 -->
<!-- inspected settings_update 24 light c195c266eb63bdcef98ae6c78a58227a3e986cdae80d50416f4f8c5cec9d3e89 -->
<!-- inspected settings_update 24 dark c5d58ecc8f9c7abdf5a7db7443e8d07bc6c20ecb5ee286d058c6babb3ca956a4 -->
<!-- inspected snapshot_manager 20 light afb08a96191089435e9b2bcb85c81602dcc1f6c1b21b495785130663281ebdf9 -->
<!-- inspected snapshot_manager 20 dark fb1704122fec101bf35ac850654bd41eac65c726d27c03f0c6919fa9f600ab08 -->
<!-- inspected snapshot_manager 24 light 5d4f3a3052a670b6978bd3e8a0bfafd9f1c90af9e940b39a0ca817f6e802b61f -->
<!-- inspected snapshot_manager 24 dark d0c8c372211e65b1155af0d335efda0196ecf9be25e0aceb0972b7bbb37ed22f -->
<!-- inspected start 20 light d6df17388060599cfd03a083f24037bfd8642e29f29feafce310bdf08bef5ea4 -->
<!-- inspected start 20 dark d7cb1f9a83a42eb2bcacd3b77be43b3512f2ee165da395306040c61fd2b1a83a -->
<!-- inspected start 24 light 53abc8d39930938c6a1f740f82ccf2c688b7f1ee81eeea9e5de30416a134fee0 -->
<!-- inspected start 24 dark 438f372fae51c4b4092d90a098e5de20ad5ca47aab1e8b1acd64b6c7e106c157 -->
<!-- inspected store 20 light 40e38c23c5890d74246a4f40eca39dd496b259a3a0363af1a4ca8667be22cd58 -->
<!-- inspected store 20 dark 79d68f6c7b3d45b0bf13999afdce2b2f6b3e9ae69db163b30cc3d40a760f4f4b -->
<!-- inspected store 24 light cf8cc4e989a8028382ab4de15fbca5e7b80c47b958717fdf9f66f955c7512fac -->
<!-- inspected store 24 dark 4e91c3d19a7fa79b47cccc480f1f48b1cb9bacf94c2358f7daac6c1286b840bf -->
<!-- inspected system_information 20 light 482653391b29818cb4bf3d87fa308b53fcc6214a8e16f90692ea37d9159b6062 -->
<!-- inspected system_information 20 dark b36d72a7cc04b6d13a6608666d7995d045bfa5ea1b5542524f01bc3974c722a3 -->
<!-- inspected system_information 24 light 68a36b10a094d472232ea136810717e04a4b64125e5adcb209665144441b2405 -->
<!-- inspected system_information 24 dark 885a9af254e128de129032ac95f902f0d9e4f1452e9345678c26c2d088ef27a7 -->
<!-- inspected task_manager 20 light 4f25c8f48201c9938c09a78933f96b6da59a02741cebaf7c491cf2e7c8b5e950 -->
<!-- inspected task_manager 20 dark 4d4036f0833fc387b2387065274738551d372108ce4b7631a89bd0c357bfc8ca -->
<!-- inspected task_manager 24 light 7cd99b3f5c0cbc63ef691d503a0a394a55f12de1bb707c0ce5c9b7198e497c03 -->
<!-- inspected task_manager 24 dark 0a00be357e370956b2d1f62e7be209eea7d6eab83ec4790a6c78ae69fe53bdf0 -->
<!-- inspected task_scheduler 20 light 32641948492e8be335acc33d1732db50ec56b0f40ebe6491e6b6c4056ce8a64f -->
<!-- inspected task_scheduler 20 dark a3a9fe45de6e3b522ebc34d460d7886433709ec28350e4d50e9f209c1a7efa41 -->
<!-- inspected task_scheduler 24 light 8b6492ca36b50f6c280270a7978d48b7db7baf8f14d16151ac1f29aad21b079b -->
<!-- inspected task_scheduler 24 dark 380e63db62233e4bf8faa4fe84441664cf86a3b1b27d419b7a1f7daf857715a7 -->
<!-- inspected terminal 20 light ee58414414852dfa2ce194ae4861c625b6be37354c3050d9c42a311c5520855d -->
<!-- inspected terminal 20 dark 4ee9a7d48834d9b14dff16fcaa3964961afabd4f424e012e6b59a234d0ede5aa -->
<!-- inspected terminal 24 light 83578b599ebd382f7bb8d1b6519946b0b001f5670fcc196de14cf86cb7607b65 -->
<!-- inspected terminal 24 dark 3bc59c459befce72c94a4a18e433c0f60fb8b47d83aa45673297567009f2d4fb -->
<!-- inspected text_file 20 light cadb4f9a978c4ea70790c6738de89f08ab2131d90179e64681116e544f28f85b -->
<!-- inspected text_file 20 dark 7251773148c091a755149535dc440569ea139a618c0582f0958d6872497a76d1 -->
<!-- inspected text_file 24 light f9f6ba2b17d2bfe0b20abc688e4c3b9c05a3618b1aecfe0766f31ddf5ff3a2f3 -->
<!-- inspected text_file 24 dark 01220ad42a9158ba59658f8be38a0b557f18c847f627c6e227d329f8da9ef091 -->
<!-- inspected user_avatar_default 20 light bfa234133d1d3976187b242ae7e4d26724e2213e34221a2670dfc4940a71b152 -->
<!-- inspected user_avatar_default 20 dark b0722c4a5bc4beb10828bdbcee9d079d7d1e0d4415e607a09f734227f81baf0b -->
<!-- inspected user_avatar_default 24 light dc7bce57c74383bedae916e1b574ccb8fc3841e71efe42c5516425dd2a6d01bc -->
<!-- inspected user_avatar_default 24 dark 611ce14bcff92221bf4f2dc7e3f1ee66d36241d7a07f7bd477606e828daf87f8 -->
<!-- inspected user_folder 20 light 4c25b88bbbc8e070b30f326a850c8ce39de16cf9dc6c13ac58301562955d4050 -->
<!-- inspected user_folder 20 dark dae4132a206ab52036c3286481e3409f537445950fe2fd78441fa6fe0b4bd32b -->
<!-- inspected user_folder 24 light 8ef696e6533b6491cedfd725924bcc0fe93891c6b576deaed07d2f14068a6a73 -->
<!-- inspected user_folder 24 dark dc2a648c01e49bc6135463107ed318dbf462529f9b9341e36494d21484b4f347 -->
<!-- inspected voice_access 20 light 3f0c4bc1a0c53b00906681ea43e822a8f99a15066adee5a185d809740333ecb6 -->
<!-- inspected voice_access 20 dark fc4b315f71d74ec4c4e8fc58b08ad56a3fecf0ea809c7b21a24917ebb1391d35 -->
<!-- inspected voice_access 24 light 5d9df2d5ee77c7a466755c2690a1563c9ab6921ab0aba154cc4d494b8d29d12d -->
<!-- inspected voice_access 24 dark ff47d600f45c177fe4aabc938a9e4e5539e8f81b0847c96d47c1911dce0f1216 -->
<!-- inspected widgets 20 light 1a775beffc117b2e8e734168a7a10f42f9a63f397d231c9ac544601160356f71 -->
<!-- inspected widgets 20 dark 636f447fdc90c52bd36c4f7dbe8bce2cb6d0e18de288243493271785a69d7017 -->
<!-- inspected widgets 24 light 566949379c8c2518d957091ea933344d8c2d2e98928b93ae54152cb5d13f3491 -->
<!-- inspected widgets 24 dark 1d7a587bf6219f66c2ff908a28b51a030ffb2c95e9ec6b1b7d16d3ebb936db9f -->
<!-- inspected windows_tools 20 light 2cd0c4d02040e4301ca89927aeedfc732763c9d4c4d8f0f9056dd2c8a10608a2 -->
<!-- inspected windows_tools 20 dark 65f4f4e673993a010323f315ea566a788f11933cc9b5af9b12792669aa37408f -->
<!-- inspected windows_tools 24 light 3b931205e662eee7787d8af6c9726ecbd0ae15c068eece07a6853c424a55457d -->
<!-- inspected windows_tools 24 dark e6ff181388f50f93e48c76250b27ff3a9386848f1e2ddac4eedcff185c3012bb -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
