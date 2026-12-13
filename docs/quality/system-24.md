# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I inspected all 88 names at 20 and 24 px against the 16 and 48 px references on both grounds. The PDF letters sit centrally inside the band. The package faces meet over a solid base. Wi-Fi and Update each use one gradient across their shapes.

Measurement SHA-256 `d092427ee037450d07d0ad3192fb58aab7f17fd1db169c00fbc9284f0bd1436f`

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
- file_archive | 20 px | light pass | Zipper contrasts with gold | dark pass | Small pull marks foot | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate visible matches normal centred edge-contained
- file_archive | 24 px | light pass | Alternating teeth stay aligned | dark pass | Pull opening shows yellow | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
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
- folder_documents | 20 px | light pass | Small blue sheet retains white line | dark pass | Badge below stripe | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_documents | 24 px | light pass | White rules fit inside sheet | dark pass | Blue page stays clear of gold edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- folder_downloads | 20 px | light pass | Arrow shoulders visible | dark pass | Blue shaft clear on gold | light soft-readable separate visible matches bold centred edge-contained | dark soft-readable separate visible matches bold centred edge-contained
- folder_downloads | 24 px | light pass | Arrow points to horizontal line | dark pass | Shaft stays centred above foot | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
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
- registry_editor | 20 px | light pass | Teal cluster retains stepped edge | dark pass | Top faces visible | light soft-readable separate visible matches normal offset inside | dark soft-readable separate subtle-visible matches normal offset inside
- registry_editor | 24 px | light pass | Cube seams stay legible | dark pass | Small protruding block clear | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- resource_monitor | 20 px | light pass | Coloured traces cross in dark panel | dark pass | Frame faint but continuous | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- resource_monitor | 24 px | light pass | Two traces remain distinct | dark pass | Pale foot visible below graph | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- security | 20 px | light pass | Shield retains pointed base | dark pass | Green circle holds white check | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- security | 24 px | light pass | Badge clears left flank | dark pass | White tick separates from green | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- services | 20 px | light pass | Cog at end of list | dark pass | Coloured bullets spaced | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- services | 24 px | light pass | Gear teeth clear right edge | dark pass | Dark hub contrasts with rows | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
- settings | 20 px | light pass | Blue centre stays round | dark pass | Upper teeth catch light | light clear separate visible matches normal centred inside | dark soft-readable separate subtle-visible matches normal centred inside
- settings | 24 px | light pass | Dark teeth have clear gaps | dark pass | Blue core surrounded by steel | light clear separate visible matches normal centred inside | dark clear separate subtle-visible matches normal centred inside
- settings_accessibility | 20 px | light pass | Open arms read across disc | dark pass | White legs visibly split | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accessibility | 24 px | light pass | Head separates from arms | dark pass | Hands clear of blue edge | light clear separate visible matches bold centred inside | dark clear separate visible matches bold centred inside
- settings_accounts | 20 px | light pass | Round head above shoulders | dark pass | Gap beneath chin visible | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_accounts | 24 px | light pass | Shoulders curve evenly | dark pass | Blue shape rests on flat base | light clear separate visible matches light centred inside | dark clear separate visible matches light centred inside
- settings_apps | 20 px | light pass | Blue rules beside colour blocks | dark pass | White panel separates rows | light soft-readable separate visible matches normal centred inside | dark soft-readable separate visible matches normal centred inside
- settings_apps | 24 px | light pass | Markers stack below header | dark pass | Short last line distinct | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
- settings_devices | 20 px | light pass | Headband arches above pads | dark pass | Pale mouse separates at right | light soft-readable separate visible matches light offset edge-contained | dark soft-readable separate subtle-visible matches light offset edge-contained
- settings_devices | 24 px | light pass | Pads sit level | dark pass | Blue wheel visible beside headset | light clear separate visible matches light offset inside | dark clear separate visible matches light offset inside
- settings_gaming | 20 px | light pass | Buttons spaced on dark pad | dark pass | Cross visible on left | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- settings_gaming | 24 px | light pass | Twin grips retain notch | dark pass | Colour dots remain distinct | light clear separate visible matches normal centred edge-contained | dark clear separate subtle-visible matches normal centred edge-contained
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
- store | 20 px | light pass | Bag handle remains open | dark pass | White mark on blue | light soft-readable separate visible matches normal centred edge-contained | dark soft-readable separate subtle-visible matches normal centred edge-contained
- store | 24 px | light pass | Curved handle clears logo | dark pass | Light loop centred on bag | light clear separate visible matches normal centred inside | dark clear separate visible matches normal centred inside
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

<!-- inspected camera 20 light f125bdc9584294db3d1591598f4b3b9b17d711c676689270e889d5d60501be9a -->
<!-- inspected camera 20 dark 6d53df2f63fce133b706cc56104cab4c3925b5ef3da51fa77dca48005d97a6e8 -->
<!-- inspected camera 24 light b9c9a0efb904be747dea183253715a2110ae8a3c7cb6bd7d12daf0fa9afebfb8 -->
<!-- inspected camera 24 dark e29037b8bf2cc70c2cfa65467609f6ef91324df5ed11f95c3cba7314dd268415 -->
<!-- inspected cloud_files 20 light b342bc34741c029ee4d2843381324f43a83967856e7aaa5453fa1ce25ad21e6b -->
<!-- inspected cloud_files 20 dark f0294ecb313587e9706e68c6d7a1125cc5d9829547029055fd87d09f64c22c0b -->
<!-- inspected cloud_files 24 light 4eedb60c34c45065f6b3d4245f057237fb04666460bb0ee5c3fddb281b407b1a -->
<!-- inspected cloud_files 24 dark c6c4836db945f8e3017a7b77b87fda8d46e4325fa214c833f8eedc08d502c75e -->
<!-- inspected computer 20 light 42b0b59309207cfc4eb09691c2c643670c9b4581909bcb0d981f22681b94443f -->
<!-- inspected computer 20 dark 9c48ea414b2c27abbd93e8205891401c807ce76c6784868e2154782d01c996ae -->
<!-- inspected computer 24 light aa93db3c892ee09c299cf73d4acaebfc4fd768198dfe44e71165d83ef53dfee7 -->
<!-- inspected computer 24 dark 555022abc1497718b09efa08a879ffe7074185ba2edf7a06ddb3580709306d14 -->
<!-- inspected computer_management 20 light 7b1e3ea3d71ca7d2bcb1438b25c4d7b5834ce98ae12fa39d22725b0363d82f51 -->
<!-- inspected computer_management 20 dark 8a7b57ae3af2f32808c12ce792fe8d353521769682326ba3a8b4fdd764147cb1 -->
<!-- inspected computer_management 24 light 573ac3338fb26fa3b3ff503bb6caf0ef495a482721c8063438d3c46a9fe9609f -->
<!-- inspected computer_management 24 dark 5c36943d46778b9859de64ddca91471db8785db3c6a146d9b7e4b63decc042ef -->
<!-- inspected control_panel 20 light b145c7834bbb41498127691e07e7ca4f9972d3d923d90d3a61bdd9aede6d2929 -->
<!-- inspected control_panel 20 dark 25b3e01d93a6744e5dd4ea6d7c3c4cdf28c698065d10ffaf65c6daae2b231a89 -->
<!-- inspected control_panel 24 light de110eaf0c3a4342a316317e2d3ad630d00a3c798b5ea301deeed2726b2ff793 -->
<!-- inspected control_panel 24 dark ae285311df9fa055704a8da92d2d6c80e35fbe02bdaf587d1b025712b0ab0d7c -->
<!-- inspected device_camera 20 light 3d4986478815190239849eed51c2c5a14c44011c2f8ca94fc1e96dad73b72bff -->
<!-- inspected device_camera 20 dark 8b528ebc5fd00043eb9900dea968f2b443e0fe5bdd920108dd4ce7ae526775d7 -->
<!-- inspected device_camera 24 light 80fce6d9cee8b2e3b951fa0667c66ef82a57dfd7bdc7b5fd2c31cc6fb7faefed -->
<!-- inspected device_camera 24 dark f677ca393033f8a003a51dfa5b9b2dc6c03a2ee0a36595ed72a1cc29494d9ecd -->
<!-- inspected device_generic 20 light b955c7e27cca1cc5f05e77c1089f9d3d995e9a8abbd7d70a78b9fbe21f6dee06 -->
<!-- inspected device_generic 20 dark c5e5dfa8ad830f1acc83a5ef863715445c0cdcd305dcdc19891f2fc35004eef2 -->
<!-- inspected device_generic 24 light b1ec7ec3684109dcedc3b1129ff7f21fc49322060fb4a4823d7a87a60ce13006 -->
<!-- inspected device_generic 24 dark 6157c4c6fe55a93531de9cceeca877734207dc02c70709dcf3c9fac639cc2079 -->
<!-- inspected device_keyboard 20 light 760681dd2401f9164d89b14b56b3ebfcb8417fe55b0bef5247fb032eca8c45fc -->
<!-- inspected device_keyboard 20 dark 449c509486a6b6205878ada768d2de6a16e543380a2545f1d719ff02037724ec -->
<!-- inspected device_keyboard 24 light 670aed94081c26678fddb6997d35ebdcb1286c02fc351ae72e385db111bc61bb -->
<!-- inspected device_keyboard 24 dark 02c0c41d59d97a09ffe3b546d8a3730154036a69ee6005aa89d1e80fcf537d3d -->
<!-- inspected device_manager 20 light a383129a9ae6bc6c85eb413c6dd06bdea042332b6c41cb68851fe166f0846359 -->
<!-- inspected device_manager 20 dark d50805f6a5089e0205e3247c28b75e3a302059510160ca5ef3a1d44af98dfb39 -->
<!-- inspected device_manager 24 light 6198a2c6af58f67f7adc11734c8e14eaefd44da4815147678655544c2366bf9a -->
<!-- inspected device_manager 24 dark 742e6892b1db9b8088f91c72c6fcc2b9103425f15aeeb6270cb27fd119ab496d -->
<!-- inspected device_mouse 20 light 10343e467e7256020f33c094bcb0342fbdfaa2eb73f3ecd0cb4d1175809707f8 -->
<!-- inspected device_mouse 20 dark 6e7f772c39fa711284bd85856a2cbcfb8013ed735f88082fb32058930fd5ea87 -->
<!-- inspected device_mouse 24 light 66c3c888f8503934836daad0726d141ea9e42afbaa2d5712908998c48760f782 -->
<!-- inspected device_mouse 24 dark 7d5ea180db692cdedd449b5556f85e731d066ee146695c172b2319608182858a -->
<!-- inspected device_printer 20 light c9ae1dde201e48e7f2c1c0c9e6a3318e746fd3fad3c24ae555f5181c682948b2 -->
<!-- inspected device_printer 20 dark 9488a6f83df170d1f7c64ca55580d716a8bfb9a20867a2463ca0c727876f3b5b -->
<!-- inspected device_printer 24 light e66c4ccc701906e508844e8cb16df55d92b747439542a29baa14bb43460583bb -->
<!-- inspected device_printer 24 dark 7ee2f87f3bbbfb7b52291a1d06653215bba2b4a375288e7985f7cbf794ed7c09 -->
<!-- inspected device_scanner 20 light 779bc0a8cceafefe259f14b08674b2f266047d4c48c8161b3ed54a10faf35525 -->
<!-- inspected device_scanner 20 dark 2b6f98b182ab8b530969e9903cbde7ea18fcb8cdf91085ff6937258f2498842d -->
<!-- inspected device_scanner 24 light 00c497f4b02b4659f4a4a843f45531731f9b0704b82c675bf9988c7cfc2c5892 -->
<!-- inspected device_scanner 24 dark 022edb9691f5a6f6a302835fba86dcf8bbcd6a9e2320b2989f993129a56efc95 -->
<!-- inspected device_speakers 20 light 1ecfe9aa657fcf5f9e4d3d8312bbf4ae613bfb8c258f968f000d749dab18f808 -->
<!-- inspected device_speakers 20 dark ad084d54523074fdbcd8ea14d922a0b9b3d073cac8d54859db69340cfdd1601e -->
<!-- inspected device_speakers 24 light 04851cdd3eadcae559bbab31ba244acf398f26945714366ec943e18010523e66 -->
<!-- inspected device_speakers 24 dark 7c62852ad5133f968477c52a6fbef46353d411b616711f17b75e4b56783624e8 -->
<!-- inspected disk_management 20 light 7a11c63f57b151094b4afbe59d6f4ecd5689a2518ab396dd94fa448329f48b7f -->
<!-- inspected disk_management 20 dark 4079a09c4b740481649c88aed163da41612cb38df858ff6eb6170d7f8546f84c -->
<!-- inspected disk_management 24 light 49c70eda6522ecfdcec7e76ff5fde5fcd8208628cdfbc896699130978402d177 -->
<!-- inspected disk_management 24 dark 48bc0d792176f48b1aab82bb172abe27cf55af609b8d15ff1340d87f2e332862 -->
<!-- inspected dll_default 20 light 05039537fc19da000a60b7080ff45cf3ee2dca0ff6789b51d81c0402421d71f5 -->
<!-- inspected dll_default 20 dark 684ed6aba1ccfcbc2b160a8474b84c51074044cee7b6c7d8ea63e222c98772dc -->
<!-- inspected dll_default 24 light 6baa68b0141cd27b6963d0c6dfdc25c4e8ba0eff81fd1d66b67229384469091e -->
<!-- inspected dll_default 24 dark 8f4d6a2f6795f7c0640760ed1f1b6b00eb0c3f423fc67d873b53ddb8fadf3859 -->
<!-- inspected drive_fixed 20 light 1373d4afceaad60482ba1a26adc3bfdeea0197fb375d385074afe7d97ea4ee3a -->
<!-- inspected drive_fixed 20 dark 872ed76b4cc55394a811eec15b97c48808352f1f44ee380422f487b07640257c -->
<!-- inspected drive_fixed 24 light ab080483939d519d005ca053ffb7cf5f86a1111a4ffd56da9001f5fc28082a78 -->
<!-- inspected drive_fixed 24 dark 6a25c018b4cc236e151df2ea849193990ec1723732b3008423d1f22f5409dedf -->
<!-- inspected drive_network 20 light 24074c7023e42a56667c34c775b5586decd4867bf01470a1fea3e838b90c3bdf -->
<!-- inspected drive_network 20 dark f49fd3d7615a6f5f69dad694d123ab2978916004c5311413ccb5286ed4cb61a6 -->
<!-- inspected drive_network 24 light d03fe56ff14c2567d7616eda5458ab5b058d1e604a14a78838f4a85ac418b57b -->
<!-- inspected drive_network 24 dark 443c087b528c0d6d8900799223033d4c8d18bd4b2e51b8f0f561963a29f4c132 -->
<!-- inspected drive_optical 20 light 19de0a9a6ae0daf75e70fc6bee6901356e72cb144ac55b373f381ce42deef7a9 -->
<!-- inspected drive_optical 20 dark a98a96cd9360776850ccde37df5dbb1328151f2197817fd197818f3abefdaa20 -->
<!-- inspected drive_optical 24 light 7d6bd096a63ce07e6ee495da36153087c6987fd307d36bf7561310a0e95e9ff4 -->
<!-- inspected drive_optical 24 dark cac129d717306f053c164b2c3d0fe9dbdce11033186031772ada896f55e9f92e -->
<!-- inspected drive_removable 20 light ba6e43dfc15dba1abe412a61a039ee63a161b45f3fa0948a0a7999c31fb75f55 -->
<!-- inspected drive_removable 20 dark 974d69e3f77df20b3fdd4cbc53316ca47468f28278121f20bf82d98649721b98 -->
<!-- inspected drive_removable 24 light 275108ab3fb9493592d41eedc18080aa7f00cb8266f2b98572bbeae4c762c59c -->
<!-- inspected drive_removable 24 dark 5f45f0ef4226344f8315757db90ddd7ffcb7fbb35d3dfd189056e113fe1245d0 -->
<!-- inspected drive_system 20 light 8db084a2aecc88d476f2024423870bc3ef95094729c79728599ae0c0d1e5cc30 -->
<!-- inspected drive_system 20 dark 8fee85e83ab963c53d9ba9315acaba00a43b01f9ec6d36dc11152c5f017ca46f -->
<!-- inspected drive_system 24 light 3ad619d195fd95a4c3b7b446b4fce9682c651674e45b26947a354a821c619252 -->
<!-- inspected drive_system 24 dark b8b193dd0fe5822a7e481ed63f9971a789e117eeebec91a6638bee338cae9d42 -->
<!-- inspected event_viewer 20 light 10613200034189009dd0752e9873e81d7cb1e4052119312525cbe1359d498b03 -->
<!-- inspected event_viewer 20 dark a8b15833c25cf05fd0f2371b7b8827c2e729a08565126adcd60de2191538ba44 -->
<!-- inspected event_viewer 24 light b1344c3ad593dafe33b065651604a99a93a758b2a09bbb8e48981e580faffa4e -->
<!-- inspected event_viewer 24 dark b2da7cfd55a8b5fca05ee1caf4548c576f61229db2ab15836abcd49999e86902 -->
<!-- inspected exe_default 20 light 386d21e1a55354d8f75fe584b214ffa9332316f0cf5e05b07e5bff97b31476a6 -->
<!-- inspected exe_default 20 dark 2168ff00363bd8d8619277c041ed9ac89e5d0c995f60399fe6b3c11e1a2b767c -->
<!-- inspected exe_default 24 light 04b73a2dd739e991ca997503a71d0581b2e5a2125f0bd2f44a2a62962736aa61 -->
<!-- inspected exe_default 24 dark 55c9b48a997cfc1a36349fc62c12f90750ff55aa3dceac75ec43415449217e89 -->
<!-- inspected file_archive 20 light 0b7e3d0b5d4d13f5cc8dc56008d168afc57e57033d6836337102488f8d913296 -->
<!-- inspected file_archive 20 dark fe45a578a56e87783c8abc8d8a7ce070b7938476a28822e8a7a32386a16a2ec4 -->
<!-- inspected file_archive 24 light 881c3a713112a022f2fa10ebe8a182310814a7ca5feec719ae5e3c306b5e61c2 -->
<!-- inspected file_archive 24 dark e7f1c2c02d2a6ac3b826479b2fc6a1cd54ef9b795eedb55d0d64137de52c555f -->
<!-- inspected file_audio 20 light 3bc679ffb4245d7e5aaceee3196c5a45d97b688c3ccd74e4d096667980ef983b -->
<!-- inspected file_audio 20 dark 3529fddc0c73609880b1e4e32e0905874b71b8ad1b07fd32fc6ac545fde14b08 -->
<!-- inspected file_audio 24 light 0908b5ce6180ea6b2c773dde49a149b7827135de4d6583ac9e75615c249d0703 -->
<!-- inspected file_audio 24 dark 46f4c6553d6d8cac4c7c0b35dba6def2419ea9052c93c9e092f4eae4a230ffeb -->
<!-- inspected file_calendar 20 light 0925ec82da7faf7e71a4c6553de7840bbdb0699038b7a96533fde1d282caac70 -->
<!-- inspected file_calendar 20 dark ba258261ae179dc49b039617871c8ee5bce17aa567aef5f921b84080fde3a89f -->
<!-- inspected file_calendar 24 light c150789be55597fc22109f66fc628c7078a1cc5a3df2170cf91815439fdd4fe4 -->
<!-- inspected file_calendar 24 dark eeac1b77f2146afe31685239a253e4cedd777c157021249ee8352b5ad932238e -->
<!-- inspected file_code 20 light 34655463a4dd251c4389295b1dd8d739f0cd9bf7eec313a3080a3779d8c31d9b -->
<!-- inspected file_code 20 dark c45489b80814faf835baf36104c6739755258a65a542ef45dc58833d0990fc51 -->
<!-- inspected file_code 24 light 9633e6f89b51cbd4bbad85c1838c453328a7b44f05dd3682829951fec531afd2 -->
<!-- inspected file_code 24 dark 1ea54c21689d1d6a2ba1ac7c5dc81b83546198994822a419befb3bc4356c6808 -->
<!-- inspected file_default 20 light 75c5e922a8a509feffb9d7b49e916a11ae60bda1dcd2528a5458ad230a8e0e76 -->
<!-- inspected file_default 20 dark 9b9fbbceb585084e99b44c77471883777c1c1eeea776fb2be14267074dd903aa -->
<!-- inspected file_default 24 light f2aeb3e153e44b9e8c652c13b62a8a09b943d14d20e2434d774ec529f2b8a9a7 -->
<!-- inspected file_default 24 dark ead2b2a5fb04aed8db46c9b881ed173f8c2f500d29fea5288eb2828ccff4790c -->
<!-- inspected file_disk_image 20 light 41d7f10c0a3bb362b06c0bd38594ed30fe26b1acbff74959965b00e510ad3dde -->
<!-- inspected file_disk_image 20 dark c6a5902578a33bd7f50197c149a7f3837fc8fc3739fb6f37d39522344344aa13 -->
<!-- inspected file_disk_image 24 light 5ccabecd52c86fa8638ecaf79db205e1d738d4f6e76d612b0bb70675bd0cd960 -->
<!-- inspected file_disk_image 24 dark 843db25a8417d109468cc3dbcd14a58408a545c6e3bbaa265b7dbdf9f5a13b6d -->
<!-- inspected file_document 20 light 4d61ac03e2f2b467ece83844928f514e33ab2cf50a3a70bf8f7ade5133eda35f -->
<!-- inspected file_document 20 dark d8ca3267445026675e43230e467ad471cf58fe2cafdda9ee570c3b7ff0d4ee87 -->
<!-- inspected file_document 24 light 8ceb9ff229b12c63acfa674d9a0f04f8a6ed79760b1b8f0e42bba4f4633a90fe -->
<!-- inspected file_document 24 dark 9b733cd68c1b3b4df6cdff9a65c6fce55822936f706bdd1b521a59c60b967785 -->
<!-- inspected file_email 20 light a205f17ef021c1794f1116eacabe33d2e1c581a52e5a9c293340dedc2690df91 -->
<!-- inspected file_email 20 dark c03d59bb55b3395957f60d89ac8baf59b716fe284150d629f2db8f87564be490 -->
<!-- inspected file_email 24 light ae9f8a6bacf368e3c0da1a8e0c24ed07d4a9a687a86e93f74833ac5944d662fd -->
<!-- inspected file_email 24 dark 58476b2fd7c003a28dbf6a8287177e9b3d780c9df0ab4fa4b7f25726aa745c58 -->
<!-- inspected file_explorer 20 light dd61610dc4043fd5cbe6848975f99d378a4bec331966a0e4dd695a88ba61ec6a -->
<!-- inspected file_explorer 20 dark 3e99760c4bee90818bf017c016769dc7977c0d55c25d2d83c3c4f8d516f004b2 -->
<!-- inspected file_explorer 24 light bed183c246b579c4960a95d861ed99ef2e394491895331180225f719074faa9f -->
<!-- inspected file_explorer 24 dark 49bae22cf4eccbf560ed8211b02e2e33577b8689caed127ec2d1cde3509c2781 -->
<!-- inspected file_font 20 light 2f5829b56ba31c90c2f822a3e64a6cfff38e38b345051a9937b3e37594c7f9b8 -->
<!-- inspected file_font 20 dark 55da3fcabac9481d6fcb24cbd72938a265d31e29dae61641c63dd6f3e0cadbad -->
<!-- inspected file_font 24 light 7a6131f5611b3dff7b67d64d0d2a8272b4ca34ed5f3d0efe40c0ba42cd142e02 -->
<!-- inspected file_font 24 dark 3e66cb05e2c1a2985822b37462e705efb910476fc96ed8d49c9038f1ddc9b524 -->
<!-- inspected file_image 20 light 5ac8a4709f075aeba1098464c9d158449573c4c2568c2b31036ccc5f268e4765 -->
<!-- inspected file_image 20 dark 21e63e3b6e08b3230dd32dddd48b28d82dab97fb3056d8aaa81701ddd3067d92 -->
<!-- inspected file_image 24 light 734f7c0b875bac986a523350af59b90cead45e37b9dfa60f188b0328214de7fb -->
<!-- inspected file_image 24 dark 00bebcaec5b89514e4c40ea6d6d7859289f2088db67ab13cd9e0b048c3672e30 -->
<!-- inspected file_package 20 light 117b1f9fb1c2aa0e77e6413ff6136a414adecb819821092f7898b6f8ae424eb8 -->
<!-- inspected file_package 20 dark 47c7346dba8907864ba23bf86678030766a62fcff96deed9d001d7bfaf39490c -->
<!-- inspected file_package 24 light 64390cdc4824e268969ee61306cc2ecfd75523c597142987e366c6a38ebf085e -->
<!-- inspected file_package 24 dark 55d38dd7e56abae3a98e9211e7ea50bdad0494b856af015eae490dd4e9514965 -->
<!-- inspected file_pdf 20 light 5f4f919a9d4bba7b9c8a44ae45f0cec6fbc1b35d92c80bdabd086dfba635b4c9 -->
<!-- inspected file_pdf 20 dark 31e94b82861f064cfe44c93fd28d3cc3fa87688753685f3a04617f7da8dc35fc -->
<!-- inspected file_pdf 24 light 54a229e7f7c0cf4e5bef661e04bbd5076163764b8bdfda635cd844e0ddb48290 -->
<!-- inspected file_pdf 24 dark 0a9124d61674b031545c0f0bb344687a65abac943aa69a1e9782bdf094798954 -->
<!-- inspected file_recovery 20 light 9aca231cd2e9033b7465de008475113ae420ebd7e92cf90d6b55f8e7f2a1d0a9 -->
<!-- inspected file_recovery 20 dark ebfd9187694476f1a2782560a8f8af2c0218bcecddc8f9cbea237549a2d9cf41 -->
<!-- inspected file_recovery 24 light f4fedc26399578755cf50ea641afd5c11fdcae083bb7e9c7b68ed1495fac9309 -->
<!-- inspected file_recovery 24 dark d5091eca04d312a4b70385f921bdcbf768b394a75ebf73b54da95904cc60b156 -->
<!-- inspected file_video 20 light 12ef1fe3e9cadba7e5df25a0db03c8b6a6d617f2bf9dc9a704ee4314d2178c36 -->
<!-- inspected file_video 20 dark dd9482f73b2ca92eae1351a3383beca39f6c151f58e427c097ba96d569a8e535 -->
<!-- inspected file_video 24 light dc5ca3daebab02da833e4c658d6c9cabe3eb585f5dc1a8b58ff5aace55b275a1 -->
<!-- inspected file_video 24 dark b2c3363c6c35031447f569f267a5d5120c3b7db2bbb36fecae5f0ff45e194a12 -->
<!-- inspected folder_closed 20 light bc59d6ea8166ad5c1cb2562e4f1952d2ac421ea1a154c9447b112b75b2c77cce -->
<!-- inspected folder_closed 20 dark 2d80fb1d3e104d6d4c2bfa8b877e28b0a20517827ecab2b79d60ca0efad7224b -->
<!-- inspected folder_closed 24 light 080bb77013610f91a7df47148b95e1063af52a2c8321c4355d35fd489cb2e68d -->
<!-- inspected folder_closed 24 dark 5eb3c3936a121be3d6158051a0c84076bc6214856c7cb414c875035736a8809c -->
<!-- inspected folder_desktop 20 light 3f10d55b5227a0bdec0ab15c7358fa4e8f81bc532aa8dc3599e8b15af2384015 -->
<!-- inspected folder_desktop 20 dark 3f573964bc6179febd6e17dee9e291db7de22d61b4825fb4e16a7bb3b5266af4 -->
<!-- inspected folder_desktop 24 light a7cc03559306b9c7f0af82a90e780de4335664c1de0161aee370bc67b2b4165e -->
<!-- inspected folder_desktop 24 dark 7fc618e40e040733eaf99b72a04ef838bf48c14d85b547baa700398e52c09d35 -->
<!-- inspected folder_documents 20 light 2a2d093b9cde57668dc7ab36d73a21feb365e115ab846e7c98bd17143042fa90 -->
<!-- inspected folder_documents 20 dark bc707227e7404f1fc1da4f2f70ec6cb5d88173382f2cf031bc63d04b9de2454f -->
<!-- inspected folder_documents 24 light 8ad28bbd37c8989f357b2363261a02105c0b9345d96313078639c0678c6457b0 -->
<!-- inspected folder_documents 24 dark db330822fab72fa743b57fa9a399bcd04bb39e242b8436937a2fd89d03fff43e -->
<!-- inspected folder_downloads 20 light 58cf02b5876c43630b407534231f7d3edf18eece458d5c35ab89da812b5dacb6 -->
<!-- inspected folder_downloads 20 dark b3fd7fa5f1d987e320f5ccb057824000802974578d45e28c142c59dffc89bc41 -->
<!-- inspected folder_downloads 24 light 90f30e5b9041095f3def8dc494aa5111d280f9d355ed058b219c4c0dc3ff5f77 -->
<!-- inspected folder_downloads 24 dark 519cc90f2147c4b7a6868e8c1be2f42ee5b42fad5fd9082109fbe05f339575e5 -->
<!-- inspected folder_libraries 20 light db67dbaaa0b012b92587ac2a64a98388099d13461019e770b2cf14e2210ecb0d -->
<!-- inspected folder_libraries 20 dark c7cf85d051a6cee96a908d515477aeb767611fb653a8dc6a10e9514aebbf2eb3 -->
<!-- inspected folder_libraries 24 light 2258fba8937def205c1a40ecd11134f5b921380159da0b27e305ef9b06f1df5b -->
<!-- inspected folder_libraries 24 dark 43c19e02806eb76e9b8724c0b15e625d52932f863f8ae20d0be163d3a430a1ba -->
<!-- inspected folder_music 20 light faf68fdab688d8dd56df58566d8d81b03b749efd70b59a09753ad5ffbc844f64 -->
<!-- inspected folder_music 20 dark cb0de7a6ae835a4ceee1ef6a77f791f32a0fe07c7a6f8885973a33ef5a279a5e -->
<!-- inspected folder_music 24 light 51917d2f905c8bffb58959579365b79ab75531119775935a0788811f4e096ca9 -->
<!-- inspected folder_music 24 dark 7c5fefde990fe6062185e3933e44883115a44fa2cf48fd13e3102447ea33139a -->
<!-- inspected folder_open 20 light 13f37d4482667762277d71424ff312e0f026d51395ca6acf9f80cdc6538849e0 -->
<!-- inspected folder_open 20 dark c0485c3f2ab4c125e8b83742331118af0af6467ea34daf675c3bec2612e04d8f -->
<!-- inspected folder_open 24 light a8fed6893aefc9d16ba4b6a30bae7918338432ff1611dfb53e5be633eb82cbb7 -->
<!-- inspected folder_open 24 dark b29e2faa8f2381fd146add48c2a28859b927f1ffcef93128279226191e0db0c2 -->
<!-- inspected folder_pictures 20 light fb5226277a8e4574bcac7d11463115353067a96b86c6a610622c818c2734ec72 -->
<!-- inspected folder_pictures 20 dark 65298250822190965c1381048ab995cf39c1cbd7d28a522f49387d7e11973140 -->
<!-- inspected folder_pictures 24 light a2627be0515637e8e066d5cff635966954b11299aa4c6296582724fb01e4f08e -->
<!-- inspected folder_pictures 24 dark 928d654d680f072f8f8e18d696d4f96968502f87be4f4fa03e205a4dfb80d3f0 -->
<!-- inspected folder_screenshots 20 light 78bd2d9ba8005350f9fc7e107d7e2713a3f11b91e4ff324ffe98919c5752c7c6 -->
<!-- inspected folder_screenshots 20 dark f5bcfeda015ce233921b616533d6f96770e2dbd786aea7376b12cf552b90fb47 -->
<!-- inspected folder_screenshots 24 light 35a3b9a0db826554992442e69866b294282f33d0c2792753e9a1e1c9ce8efa0e -->
<!-- inspected folder_screenshots 24 dark 42e16ca2b2c67a92cf3b6c4b018ee463b1444434106dd9df2a59c2454345af4e -->
<!-- inspected folder_videos 20 light e57d92d62713c930bc17944393e35007799200a1992f97c9964fe04bf651f299 -->
<!-- inspected folder_videos 20 dark 31675cee955ea7a8c47eb84de8eb9dcaad42f6cfdd2a6353865c51086956314b -->
<!-- inspected folder_videos 24 light c00b649f449109bcf274965387fb5c9bb996a2857eb53b4b053373626a5e547f -->
<!-- inspected folder_videos 24 dark 27291885245b8303eb806a88b838a8ea71f9ff03734585e5b3df03e6e7455127 -->
<!-- inspected gallery 20 light d05f9a22d91289eb86214678ac52347a0c850f6ac7959be11dc0399b52e9f1b4 -->
<!-- inspected gallery 20 dark 8ccf75bf52b7c9b9acee405887c37108338d4097483020d4db930f631c87aeac -->
<!-- inspected gallery 24 light 5605510505be025fa9b11c3515770d81c5e61e67717e81b450601bccfe7d3aec -->
<!-- inspected gallery 24 dark 77efc257d42764e715ad0a8b5f056f8342eaaa513e1419d4786f8ad64f2d7f45 -->
<!-- inspected home 20 light a7ff524f74831a5c4f097f7336c20fcfda47ca1c4bbf72627b2d08ad6bf3dffc -->
<!-- inspected home 20 dark 709eca591f13c353006cba80a2ca1ce1717decfcf4b47b5f55f58998cb6553bf -->
<!-- inspected home 24 light 2b0592e3a02c85e343e909c826cf9ec8aa5e9930303010419804c8bea96c4589 -->
<!-- inspected home 24 dark 676f876410c231d8f5549a99f4b9de3af9211ceb03748a04440c4ec70111e87f -->
<!-- inspected installer 20 light 3e6277bf9987b622e5384575c0530b13cf8c4145428e0a17e275891a3c618420 -->
<!-- inspected installer 20 dark afb8c2183397096897b193fd1a6b07df56df6c8faccd0593fb446e028a22ca3f -->
<!-- inspected installer 24 light 322539d8c2885da7d091f13d1db63fea30bc0fd009432d9e3d6242000edf8be3 -->
<!-- inspected installer 24 dark 5e99db0ed29b38fae1d62ede4be98fe144a07f28da6836d4e78b3d4010e5bc3e -->
<!-- inspected live_captions 20 light c028a05c695aaa577b7e96beb580d7364f0b4aeac83c9abd6b310c7450497366 -->
<!-- inspected live_captions 20 dark da40e4f501cb5734012d5717cdceeeb9209956f9be1421a3ec23cd4907c60c87 -->
<!-- inspected live_captions 24 light c72ecd044b0405440b7625c27d7cd6f91db4a38305f979df45e67ec4482a0bad -->
<!-- inspected live_captions 24 dark da35d0cfc8aef72bde82ccf27314cc4009f63a2db2ed29e30bc8bba9029d3200 -->
<!-- inspected narrator 20 light a612247a29a91a2825ce4b2e3c29885f77f8df8d21c6c88b0687afb2de4c4ade -->
<!-- inspected narrator 20 dark c2dda27115cb07e83b25f152895917eec0bded4328e89052d3a7c7bc13cd94b8 -->
<!-- inspected narrator 24 light 278d896a3db92311bf89fabe03779707e7086bdc270e6f715112dd28d98f3773 -->
<!-- inspected narrator 24 dark 0bdf40285c7508a1e95352a05879f494a1914c32a01b32d3825122cc0186ba11 -->
<!-- inspected network 20 light a8d6309d18290ca5cb4f1103617f8b4aee601982f0e02274fc08825aeaae0780 -->
<!-- inspected network 20 dark cc625761e7ee845b14448591dd8bc5dc6faa71d9c2d35f59c2b7b42bbd1ecc5d -->
<!-- inspected network 24 light d4502014abe625640a40d47fd960a089003f5e77d3a8b27aaba421906c0d6e37 -->
<!-- inspected network 24 dark c2de7667aa62a9f962c1c21f5247f34b96c2bd74991c0444b428997801476140 -->
<!-- inspected network_computer 20 light 3f63f46d03345eb6456e116394891856be386ccd078d40e0fa7194812daf3ab6 -->
<!-- inspected network_computer 20 dark ff748f0d5803316a08ea59a5807efa4f7cf1f75b2eb92a45e163b72b5f724bc7 -->
<!-- inspected network_computer 24 light 1741c4611b80f441345f1eb57e4618abe29e4d21c9ec96f5d4d7cff062bde77a -->
<!-- inspected network_computer 24 dark d8f0f602d50c9ee904598caf81cddfe48c5f679b8ca4538fdfd57b3f1bf2e1f6 -->
<!-- inspected network_share 20 light 55526bc165b7d156c32dfe74b0b8e721951d1ce7e73d0a40bf88444055f560c9 -->
<!-- inspected network_share 20 dark 0df543ed1447611b12b1b5c0086421eed73187c386dc71109cce656965bb634c -->
<!-- inspected network_share 24 light 7c5ca59926660a17765d6c794efb0e6161e1247cf2e1e0869425db331e52a929 -->
<!-- inspected network_share 24 dark 4aee5fb36a43ca0a5f7e49228b3455af1681bbccc81f0cd3f54cb1b68dfe8ff3 -->
<!-- inspected obbrowse 20 light 5d54a56d656b861a8cce3004292548cb91056b9753ffa0a6da25787e199fa572 -->
<!-- inspected obbrowse 20 dark 34e7cd2ac11c7072e1e4db5b2f8c0a0b80ab6d68591fa6144e0a8f0b1647b87f -->
<!-- inspected obbrowse 24 light 64541f7c579f1aae173b078a4ebf108596df42e8dfe269536de082f23722f0d9 -->
<!-- inspected obbrowse 24 dark fc974b74d4975a4872cdbe3da23561bd1d354330ba19e5e832711c9ce0464b74 -->
<!-- inspected optimize_drives 20 light 146914c62fabefe58b21ca78b6c44850ea7f3e60a7c789312ff061001613b075 -->
<!-- inspected optimize_drives 20 dark 602117274101db727bc9dcf3e7dcf33247394a7e1e7c2cb8cfd4c76b105c5b4d -->
<!-- inspected optimize_drives 24 light e6a703b881bc012f4b536d79019cb3cb7c7c216265c37ed3e820ff8e2b07841d -->
<!-- inspected optimize_drives 24 dark 251821b1b1dc5d9429d6b20278697bf04407f5b8972b9fb08d86d8cb97f6726c -->
<!-- inspected recycle_bin_empty 20 light 10945e6d06208045eeb02db5bda3c0edcb4e9b37dab470278e3a6c6e63a5ec58 -->
<!-- inspected recycle_bin_empty 20 dark 8d97deb066b38aaa05e517213eb80ffdceb5befcc193577dc8557bf0ec0ccbdc -->
<!-- inspected recycle_bin_empty 24 light e8427ba06e1d89e1e6be5e95ccf13fa939bbdf92bf045947e05267ec4023dd0e -->
<!-- inspected recycle_bin_empty 24 dark fb4803cbae5d5925762ca13795528616b8f50447fdaf31b6e138493b20f91995 -->
<!-- inspected recycle_bin_full 20 light ac06501f3d40de3facbf6466e3a09cdc55e29af90d8762a014a77ffd04c7e101 -->
<!-- inspected recycle_bin_full 20 dark 4f7bf9151aac33a7aefbefb460f71cbfd2afcf5cb3f1d74393cabbc95ddb9489 -->
<!-- inspected recycle_bin_full 24 light 8d085afdc285c4ff81125f12863576d2418a5d6ac4e74e3ce655e796346b0a69 -->
<!-- inspected recycle_bin_full 24 dark e39f81a1892edda61b5e4948da3288e94b84b616058ba63921924f03fe876615 -->
<!-- inspected registry_editor 20 light 77c7ff5c1b5dac161a32c5ad1239324f7baaa46a1ce5cc91d6434933801e36d5 -->
<!-- inspected registry_editor 20 dark b46084189ff18af48d46c98c7b18db366e9697f9e5965090b6ccf50c523e5e91 -->
<!-- inspected registry_editor 24 light 64578fbb4490a464dd2ed07a3649145e5088d4cf122b1647f1dbba5573e99d26 -->
<!-- inspected registry_editor 24 dark 9fbab8a66820aedf7d9ef0dbd5ad8adade7b925c095d1ac5c6db179cdb97ef90 -->
<!-- inspected resource_monitor 20 light eb48ae13df4a9a5f3eac278bcc03d314c03398df8a3c5a0107c64df300887414 -->
<!-- inspected resource_monitor 20 dark ace614c33bdfd89f56023822297386f2b552b2ecf2b0db916712cf6bcba5745b -->
<!-- inspected resource_monitor 24 light abe7161382070b824fb070dcdf10a82c467b770d1f0f8c728918c721e5c73b89 -->
<!-- inspected resource_monitor 24 dark 83d0dc8b284f83f213d7aa63c7afc0b7722951660391dbdf0deb877442b8b666 -->
<!-- inspected security 20 light eb0b65b34479bbdec435cd89ec2d55d61f2e91ebaf34621016ada8993e5c88d1 -->
<!-- inspected security 20 dark 1a3365305d0349acac7db74c447f3b7c99f88ae1ae4964fc81f00f10c82889e0 -->
<!-- inspected security 24 light e7691532615e2f8e73df0de1108455266cb7e4863ea4dd4b2c8c32a2257de07e -->
<!-- inspected security 24 dark b581fbc9451e16988d3d4fcb397deeeab2ae2873c8c799262eac32574bcf038e -->
<!-- inspected services 20 light 91070d23b3239f39ab1a4aec37e524fc57ae61cb27ad86fb32f72e57086ba440 -->
<!-- inspected services 20 dark b7bb4af944842a2ff3ad2d480d0cb3d467fabe46ff82d94c4bc14f3bc9b2ba4f -->
<!-- inspected services 24 light feb88031f66888b565e43cd88259d8ee2b695fb240fea75ce95337141d47a295 -->
<!-- inspected services 24 dark 44d42517c407e4bf8761bfc94e3537afa0fb3c7c554505f0aca677f3713f7200 -->
<!-- inspected settings 20 light 4beb96d7c7b2241ac086569ac9fbf804423d5befb429a7b7ad8978170513ab43 -->
<!-- inspected settings 20 dark a8ce476fce577de56c6dd3cdac8db65abe4e7b5665f969d2450a7e21646e3176 -->
<!-- inspected settings 24 light 8babe6920e60a745f70437ba9fad9f5b0341036a7aaf1e6b2d4c679c439ea398 -->
<!-- inspected settings 24 dark 4bd8fbad8dba80b8e7d4f779e4020376d13d98ec0a0d26eeef5a8aa690926600 -->
<!-- inspected settings_accessibility 20 light 2e85fdd850facf580bf574e0fb768ecf0e6704477ea9e24d82e4a12fc7ab9e7b -->
<!-- inspected settings_accessibility 20 dark a508c0274640a5e478d29a5aca91eb993d81a79255cf429fea8186aa60324575 -->
<!-- inspected settings_accessibility 24 light 02904ce3d3269a7194635b84747ca1fb99b0de6def2cbf3d803c52263e3da751 -->
<!-- inspected settings_accessibility 24 dark a541e29e590dcb40f49866f282546108005587dff3632da7af5e709cf92c8721 -->
<!-- inspected settings_accounts 20 light f578173d9b5c83454917287ef58ffb2d41e4c45ac76e107115962e3c0c37c7c8 -->
<!-- inspected settings_accounts 20 dark 01e3d6d9fbc8be8aff7e95a02442b85725dae063e6603afaf470a01daef37239 -->
<!-- inspected settings_accounts 24 light 5bda84d3b7619bd8400775548325fd091d27fccd4996f65fbfe27297f9e70829 -->
<!-- inspected settings_accounts 24 dark 0f159d0320c12c4286e15861f9eec47ec29dd5c4c5bd3ca42a9ebe882a9c816c -->
<!-- inspected settings_apps 20 light ce16eaf9344253eacb7aa119f626d2518f2b6426c82c602dee1a1ba6f0e8cf74 -->
<!-- inspected settings_apps 20 dark 05ae32b7abc2759c9193f28b5a11ac05e666b26f48d99d943178020a86150f28 -->
<!-- inspected settings_apps 24 light 997c1ad9f8ebd90857baa00ac800c80353088bb5162139ab5ae0daef25a595a6 -->
<!-- inspected settings_apps 24 dark 4b4d23fb1c85e030078c1959af38d09826058c04f5d38f55c03c28a7400d2fa3 -->
<!-- inspected settings_devices 20 light e22a1ede110f9df916a33922a528e7fc1cfbd8f73d498cbf8ded87669c084866 -->
<!-- inspected settings_devices 20 dark e3062c49e5c9ebb0a3ba66ba90ef91b9b0bc8885ee4cee3b96035da6b4620e91 -->
<!-- inspected settings_devices 24 light ea74640b726ed851d1222fb58f86a77bc30e1fcb1046704d292ccedd7a178082 -->
<!-- inspected settings_devices 24 dark cb77f052c6806ce86fa0a87fda80aca6344adeadabbc1ed9096285902b271b74 -->
<!-- inspected settings_gaming 20 light 9ff54afc514408ec01e866a2b33c2a69e6e30013257063f3625987c91491512a -->
<!-- inspected settings_gaming 20 dark 9f17c838b7baf7c27873f7311009c1ceb5141faf9e4ee5ac0d7255657051a566 -->
<!-- inspected settings_gaming 24 light 6b6c4e3f41037274fdb8b52ca6ecb0c02e08fbb91b23a65d9aad31e4ed19919f -->
<!-- inspected settings_gaming 24 dark 4dbb0b1cf631442ae6c4c6435646e879b133dcb27424af0f6682f3e6e55a0947 -->
<!-- inspected settings_network 20 light 6e4e1f398fbcfdbc927a83c3b544ca528d920071ada5803b8fcaeababedce199 -->
<!-- inspected settings_network 20 dark 30a6b60ae9c3cad6fcdb0cf3ffc12ea4ec04036ca18abc0c5f15cccd0f495203 -->
<!-- inspected settings_network 24 light b180382a1f41146ca47255a1f38f6bd1090b8fba9242b3c5fc8e9fb41c0279bb -->
<!-- inspected settings_network 24 dark be248bb33dd9fe91572dce6e5258f76a998414089b7927f998d822526860db31 -->
<!-- inspected settings_personalization 20 light 9c74257da4c2ac7498ba3e22f161467c5d1120b293b16d7388542c5f49256aa9 -->
<!-- inspected settings_personalization 20 dark 69cd4898934d295cc4daabbacf71ce70c4858542be56291247b51fca47638f54 -->
<!-- inspected settings_personalization 24 light 675b3e5caee1788aace16db244ea305b881ed95ed8a5170b788f8959a60b6367 -->
<!-- inspected settings_personalization 24 dark d61cbc1b314877682627f0f676a26c48c06b67bb9e5767ffd59ac087a3b38c08 -->
<!-- inspected settings_privacy_security 20 light 54c665a978ea748972a18ad4326e67b82523655f09318625a10c48579f526f35 -->
<!-- inspected settings_privacy_security 20 dark 06aee41af1e27523d86098222b55fa433a7c56323b55f4dca196bbf586ddd94d -->
<!-- inspected settings_privacy_security 24 light 2884195d68621663f90c51f8580cf2e066f9ab5cb2d47796529853e4881339c9 -->
<!-- inspected settings_privacy_security 24 dark 1203ee841cff09fdcac069c22b00fa1938073bd8d65e385e242f02472fd1251a -->
<!-- inspected settings_system 20 light 0e6a7c4dc6b8545f1c17935d5dbcf1388a618b4a1864a9cb07483456be73c72d -->
<!-- inspected settings_system 20 dark f6e2fcde03360b47edb401f7bc1ec35ede0881f68e13e1e1fd3dd255574254d3 -->
<!-- inspected settings_system 24 light 05229d0e457f4c9a4c77e1fd0d67cc57d4997d1c5a49f3d0721688866b62e9ef -->
<!-- inspected settings_system 24 dark 19ca3af0f1507d38cc563bea38f48eecfdd9436a5121c6a74493d68438fd370e -->
<!-- inspected settings_time_language 20 light b66778f1608a51dddb40c5088659dd8c7c46c0902133723878ffe900225d8569 -->
<!-- inspected settings_time_language 20 dark 2685d111d1d269992c86af5e6159af48120a6607df8638d7d0f149612c95256f -->
<!-- inspected settings_time_language 24 light 2d6e312b37f26c8c6a6d2b37671c3a1b87f367033bb6e9d43500992a08e428a0 -->
<!-- inspected settings_time_language 24 dark 82acc5d3e2d04fc78db308ac83bfbf39f746e5d34650d1d99187cc316fc3dbbc -->
<!-- inspected settings_update 20 light d9867ef5c978b6f791cc147c8c511eade2fef688e66aa56d17f061e3cf94f0cb -->
<!-- inspected settings_update 20 dark 88aa972ea9647280e6f508844f11ae70eaa6ed30e821be7523d1bbd824ff90e1 -->
<!-- inspected settings_update 24 light b11a2a1c9c31976daa4a14c85071dd1bec89ebd4332e79d349a28dad4e19e14d -->
<!-- inspected settings_update 24 dark 77c9eb96b8ae46ac7aabbd4364ec6009d613ccf2dde9dbf82ecd8747b17a92eb -->
<!-- inspected snapshot_manager 20 light 08afbc72776e27390786350b39af7677a5b7181128d084b36de7355c3e4de96e -->
<!-- inspected snapshot_manager 20 dark 8160fdfbb5cafa9702b25d641ccdb0c6e94e9ef45c6f14af0656b7f9950a66f8 -->
<!-- inspected snapshot_manager 24 light ee19c58799cb65931cd36d29058f83bb54f64213e015a8e35e4e00bc3ba75204 -->
<!-- inspected snapshot_manager 24 dark 85a39bd4c6adf59aa455cfe7664c86f396c409f6acb82b35460eaadb7fa0ab16 -->
<!-- inspected start 20 light e4c74b4b857b0d2a8683f8abe0179028892ca527ff2bea331ef8696c525eeb37 -->
<!-- inspected start 20 dark c41c7f70aeff92e847098864a8dc3622ad941af750390c1f3a937748a0bae6d5 -->
<!-- inspected start 24 light 9375db8ba54f16c6a86093340a1a7e3ef8c49404645fc7fd887142f10e7e1c87 -->
<!-- inspected start 24 dark 9cce34e4779482e3f66c4e226bfe1ac314d28d3e5d385b103d00ad12e06f5f86 -->
<!-- inspected store 20 light b48f5a90fc74b37054accba99887483a6ede38371101e6a5c127b256ea8136c1 -->
<!-- inspected store 20 dark 4444388f91b25241eec2821d00af9a32bba23e39e719f82138d37a2b9bdb3ded -->
<!-- inspected store 24 light b0ce9667e5532f15d16f1169419df800b0740b4d0754fb11c1ecd3b60435fb8c -->
<!-- inspected store 24 dark 0eceb1b2cd952463e5be6f390e9411c183edcf1b7341d374c60a9de0caab1961 -->
<!-- inspected system_information 20 light 5062399487b66a6a4906943333a91b71b6f04b5fba062b33bc5a4e36b8242b96 -->
<!-- inspected system_information 20 dark bad794b10094914b5f40ba6d39970552fd901700764e609311348f00b2901aea -->
<!-- inspected system_information 24 light cd52aed4fbc259b7b7208e150668d29db144b38c63ad90e54542df9c539c00c4 -->
<!-- inspected system_information 24 dark 31986cc69b7988c3780ce611aaeecbf6154962dc84927996e784b991b0db4dab -->
<!-- inspected task_manager 20 light 6093f82f40ba9c76b0858e37723158e1c898dc9aa92ac88e5c91fc5ad7212d30 -->
<!-- inspected task_manager 20 dark 20a2d17f58c86c9d11c392272ba166f05dfa158e890c4d03c470a894cdf21c28 -->
<!-- inspected task_manager 24 light 651f5996f968f82d4846f5ee16e3be2e488033c74d1dbb001c71fa44af2d69d5 -->
<!-- inspected task_manager 24 dark 85dc0ca54d44652dfe90edc38b2a862fac9a6b680b561c5b4bcda174f2f1bc23 -->
<!-- inspected task_scheduler 20 light b752f8e7a95f753338c1b35b2a73fb8afae8badb5024a1c1b180796cd102667b -->
<!-- inspected task_scheduler 20 dark 0f3b38a7394f4294c508663373c416567c4187c346c92a88e535aafcaafcfae1 -->
<!-- inspected task_scheduler 24 light 11cc151f03cd80f069a6d9205ad392de11bb39bddec48b66a73b870b681e3c76 -->
<!-- inspected task_scheduler 24 dark 0ad5aecafcaa44a3543ae790455016bcb6e51e008c661926657457854471ad6c -->
<!-- inspected terminal 20 light 6266bd1a71340a99f8229561e92dd0bc8fd630648713edc61ef37144a9ea0c34 -->
<!-- inspected terminal 20 dark 876978dedbeb5f55ad6e682dec47d2ddc87c275b5e76f71c20e72e6d81c76a56 -->
<!-- inspected terminal 24 light 80f9458b49464882910f5103aa92da26ab3df2cf414f9cbce58f86776ad18f48 -->
<!-- inspected terminal 24 dark ae7a568086bfa25b2b3d238f2db8db80e504d80f866da9b0d35ba4613ce69a92 -->
<!-- inspected text_file 20 light 2fa913b3abd86e0a349b2e6ee48f9dbca9ad1d8675e95489f6c0f5ee2e0f169f -->
<!-- inspected text_file 20 dark b3c5f282ac9d46ba9e2a593cdbb2bff7c1e58a37d4541ed9675ecb54761afa4c -->
<!-- inspected text_file 24 light 947d50c56bd4cd94aad702ea9a059eced7384ced69556489fda01078ed05c950 -->
<!-- inspected text_file 24 dark 36f5eb0f5a70eb0b98b3494d01a4e48c916f1e93ff3850e4b3997ab71641369b -->
<!-- inspected user_avatar_default 20 light ba9f52b8031b2277ac33f459f26611c1ea2c6eed3b556b7d01843e97711620a8 -->
<!-- inspected user_avatar_default 20 dark 2081169fc17387d016084cb2f8a36f4b614b1b4c3f30e47a7eb042da95c2e886 -->
<!-- inspected user_avatar_default 24 light e0dce26a827d760365087dc0ef5014995efe5e2126be14d5f54a947f507b046a -->
<!-- inspected user_avatar_default 24 dark f871835cf05f33a7f3064021b5b9bb88b55aa5f0a7aabe87305a38d9a96b290b -->
<!-- inspected user_folder 20 light 8730914070cdeaf62e693cfbf1a9b38fb8cb980aeae299f8b6ac545624716b5b -->
<!-- inspected user_folder 20 dark 1707a9c88f0b729a2e904c55299a5fb0116aefccf893b4280b4f92071804abf3 -->
<!-- inspected user_folder 24 light fbfef2137c90d8bb9af1baf93fe8cc4cfc2b488878c13534b436ec17cb291887 -->
<!-- inspected user_folder 24 dark f7cf02087f635d645a26cad9fb170ca6e8909fff510b1d206789ad8d669aa04e -->
<!-- inspected voice_access 20 light 89bf6b155f8a691dc7ba85584018b2d00823d2fd075b8eb786bc872be05256ff -->
<!-- inspected voice_access 20 dark ee7c75fd3c49b0f6652c0f114c862bd868cf2ae924ad7b3aabcf863f81b8e46a -->
<!-- inspected voice_access 24 light 0f2854ab27840bcb20d203fec0ac12206ce7b26cfaec04e6610c8717d08dfb15 -->
<!-- inspected voice_access 24 dark 3b2e729ed25c5fddd219385bc71780db349f3e751b1d1f88c6b216774985375d -->
<!-- inspected widgets 20 light 8e9ac97282621fa1e04567b466f9673d19104a182b26403996c3e1a233ed76cc -->
<!-- inspected widgets 20 dark 1dd4155d8533839bbf3d75a165af0c10282e1a565336b0433ae62f2abf1479b3 -->
<!-- inspected widgets 24 light 68c6d8ae696fd4e2f09ef9179eb399f483a74a5f6650d10de626fc2239a9a969 -->
<!-- inspected widgets 24 dark cb76d8b3e436733dae13640c0e391d4794c066c1c1eabd4114da73ab8898013c -->
<!-- inspected windows_tools 20 light a7b4cf1b7454cab3c16cfa2abd6ee4cee3fd949888880f5093e956fb01a1bc7c -->
<!-- inspected windows_tools 20 dark 1e85e7af88b9225075999038893456bac3f621e442f87fdac6b3580d7e3d9c78 -->
<!-- inspected windows_tools 24 light 242017f4a6996fe546083d36866d6328bf55c585f10944f974fce33eb1d230ed -->
<!-- inspected windows_tools 24 dark f7942ffc241eec8fd43edf3e57790e577b28c4724a2f447e5b47d64ec8fdf0d1 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
