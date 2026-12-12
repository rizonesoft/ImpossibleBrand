# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

Measurement SHA-256 `a277f0c20aef502d5d72037fb414df61365ae56e979314dd5b52e53c3454d516`

Replay with `python3 tools/icon_quality.py system-24 --check --sheets "$scratch"`. View the four pages at native size. Each group shows 16, 20, 24 and 48 from left to right. I compared each name against the two outer references for identity, weight, spacing, edge definition, alignment, contrast, counter gaps and clipping on #F3F3F3 and #202020. The CSV binds both reference RGBA hashes and both measured views. Every exported PNG matched the fresh pixels. The two bin states differ at both sizes. Measured bounds, weight and per-ground greyscale differences use the definitions in [the 16 px record](system-16.md).

At 20 px weight ranged from 0.11381 to 0.78220. The lowest mean differences were 13.61 on light for file_default and 31.50 on dark for resource_monitor. At 24 px weight ranged from 0.11423 to 0.76324. The lowest means were 15.68 for file_default on light and 36.47 for terminal on dark. Clearance ranged from 0 to 3 at both sizes. The checker rerendered all 68 edge contacts at 20 and six at 24 using twice the canvas and viewBox `-24 -24 96 96`. No ink outside the original box. The keyboard repeats the 16 px contrast deviation from the main drawing. At 24 px, (3,8) is grey 108 on a 219 deck, giving 111 levels of separation where white would give 36. At 20 px resampling softens the rows, with 152 at (4,8) beside 197 at (5,8).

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
- file_pdf | 20 px | light pass | Red sash retains white letter shapes | dark pass | White strokes legible in red | light soft-readable separate visible matches normal offset edge-contained | dark soft-readable separate visible matches normal offset edge-contained
- file_pdf | 24 px | light pass | Letter openings survive | dark pass | Band clear of paper fold | light clear separate visible matches normal offset inside | dark clear separate visible matches normal offset inside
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

<!-- inspected camera 20 light 56a635b4740371ee564c1198c2cc887877ba48a31d6b02cd29979e3bb0818400 -->
<!-- inspected camera 20 dark ad03f99436cfb0bdd8358647cf120b291d1a5cf2e5e99743974e56ad2ecf34d2 -->
<!-- inspected camera 24 light 6c6b9123c5a1c6cc8b25d085efb4e4b7a1efc35d7cd81aabf3549d1855bf8ee1 -->
<!-- inspected camera 24 dark 5b064f00bd26a09ad3fa6941dfeb7a8f48229e7e26b55e7960dfbe97e29849ca -->
<!-- inspected cloud_files 20 light 277adcf66571c6548e8b6f755dbea612de11c6194f43976e1b5751c155650764 -->
<!-- inspected cloud_files 20 dark a5a77a681059a3b33194176da66479af3a78ebc5a9f06a3a5ea886a3e9ec7a6f -->
<!-- inspected cloud_files 24 light 43f89ff6a512c3cc9ff5264ae6c3fae2d6958f12071a076c805992252b8fbdee -->
<!-- inspected cloud_files 24 dark 4c0e6da82276de644bf88ef359f7478f8bf01b7c0d2123f16d2e0af1262bc1e2 -->
<!-- inspected computer 20 light 970c6e5e59f4296fa7533c5d12412e171aba81b9c2599e5e773ba47003489cb4 -->
<!-- inspected computer 20 dark ae6b976a56593d8092760af91872ae730cb46cfa4005091bc2952cb516f692e6 -->
<!-- inspected computer 24 light 087f19c1e3523026a8966fb26d7ee73a767391e36ade263305e5d4c68daad8ac -->
<!-- inspected computer 24 dark eb14d3b265a9008b9c86003997c47c9af5793f3ff8380ce70c33a42decd61e17 -->
<!-- inspected computer_management 20 light 41c8e0d17982287385d875821cec4ba37932f91a48a93f042fd39f1fa35bfddc -->
<!-- inspected computer_management 20 dark a72029c23b2b95fa78d6dce539bab5ba68a7f70a77545424be8791755c74c134 -->
<!-- inspected computer_management 24 light 2c399ca66a4b911e5423f414ca742847d50b7256112ee1b9563a37418628a373 -->
<!-- inspected computer_management 24 dark c4b3bce2dc5f9db51350eec087439c222c1aaa9d6d05ca520a4cd3a80a0b85f4 -->
<!-- inspected control_panel 20 light 6a828db24392a868729e0a286f1235e3a00f2a60ca7f818d870c50da05b9f92e -->
<!-- inspected control_panel 20 dark fba6a23dd675e85bd60f7f57544cbe4c6b33f0aa1bad4540e70f7fe2b8601182 -->
<!-- inspected control_panel 24 light 41c0b1601c10d77c99a1e490b766f9268a8b09ff7e7d631ca10018a4dc0f9d19 -->
<!-- inspected control_panel 24 dark e16e10afb4c1d9e5d95ead9c4988026ba3163da0b8ca821b163a3b20a2d39047 -->
<!-- inspected device_camera 20 light 10cf991f471d787ff9f80dc99f048ae3a20f4865b9381d24c444d4401f68b7c2 -->
<!-- inspected device_camera 20 dark f8888a341049e428425e634326d23066a0ea1743b637998d464677763a539fa1 -->
<!-- inspected device_camera 24 light 771d0fe24c52e35af8fc4f6fb5b1dacc93c096407456062aae4290e65b27de94 -->
<!-- inspected device_camera 24 dark 1b275092bce63bf4ae9e86d146f377746baddbc42c2f7310031cbd11a16b58ef -->
<!-- inspected device_generic 20 light d8453cb48d6c75e0da6bbed279560fa5d7e3714b21ffe0de981ff647b0e38a37 -->
<!-- inspected device_generic 20 dark 21e476af8c4f4498395eabe2075acd15376cabb359f93e5f108dc027ed81cedd -->
<!-- inspected device_generic 24 light 79b62a37ae2aa11db4b0cc56fc6c55b70b439311fbad3524684efa99ddb0918b -->
<!-- inspected device_generic 24 dark a875f358f2997f37afb2d11c3ffad057d6d2a4962dcd5bd8f6aab74ef8e07020 -->
<!-- inspected device_keyboard 20 light dce8e462e42cdf1801e327b1a96e510c12a3afc0aa5a0966552a701f9a8d943b -->
<!-- inspected device_keyboard 20 dark dc5a2d3ff9160b0d89f506683476de16c002f28d7088e8f1d581c3a9d394c820 -->
<!-- inspected device_keyboard 24 light 5b92ef5355d3aaee26daa6dc67caba9a2b3ec80e901e9bd558806f2791d22d66 -->
<!-- inspected device_keyboard 24 dark c477588a9c50ba990cbef7ac984117c53c77f7b7f1f3a83148bff585f6771488 -->
<!-- inspected device_manager 20 light 41e0d9af8b6e21c1ed5121b91ad1c56f4f6cb2ddc2f8e31f6547cdddb308e55a -->
<!-- inspected device_manager 20 dark eb417648ef1e94900aa060d902b13733f87ced5fbbc5eb65299b5ef37525d6b4 -->
<!-- inspected device_manager 24 light f55f1628f859dccd9a4c13ba340b271655a979fa0329f90bf2843df4dbcfa1f1 -->
<!-- inspected device_manager 24 dark 3e7ca46c147e15224b2b384e81f7dd8856070e428fb30758f89007219dcbd76a -->
<!-- inspected device_mouse 20 light be22709b2d026ff767db0f6068674597fc3191a02d347f648efdfbae7b79176c -->
<!-- inspected device_mouse 20 dark 53cd9b47c8d2343966d5c82f3dc095bf98576e61d7c06f4f05e8fbc4001172dd -->
<!-- inspected device_mouse 24 light 2a7904b116b9116b52675e1d3e93a0ef79106e184872fcd6cf9400a66decf3a4 -->
<!-- inspected device_mouse 24 dark 1c799611a7490e70df70db61efa47ecb7a6426fa5908c49469fb77fa52d1a9d8 -->
<!-- inspected device_printer 20 light 98a73c1bbd79d125653322d4fc5a751cf77a9955a56e38de5a918598a4168374 -->
<!-- inspected device_printer 20 dark eda8a88eb0b53dcd9e82c12374fdd7a15efc71d61588254c03279e7c248ab4bb -->
<!-- inspected device_printer 24 light 73ed7a6babf7f1f6960a6d66099a855c6fe3ede343aeb96894b4a30e99810213 -->
<!-- inspected device_printer 24 dark ce3d61683bd558cf8ebf5a5c4844c49ddf778c652026ddb30abf3971880b858c -->
<!-- inspected device_scanner 20 light b4078fc13c916de9111bfbc5b6faeba5bd34d7c366d57fd9b6087a865c6c90e3 -->
<!-- inspected device_scanner 20 dark 0a5a2bef13820810b6cebb6623c8ece014f33fbc88b3ba7841803a5df8abf895 -->
<!-- inspected device_scanner 24 light 74d276620710ad879f1a92bfed3d176b6d40e915c776c73e796f296bf8e6d9d1 -->
<!-- inspected device_scanner 24 dark 01bc983cc559406bace733431918cc90f17a8513f0d922eba653239e89f7c1a7 -->
<!-- inspected device_speakers 20 light a36ec4fef8e50e7c4115396390b9c7f4cce2456adc46d7e2340103315874ac0f -->
<!-- inspected device_speakers 20 dark 996b56507450a7861b2d97ed325a73734e9e6ec08642d764b4e30e22f210eafe -->
<!-- inspected device_speakers 24 light 598a33c13c2af5e8fc00bb3c342ccabc58f1ebebb24d28d5e7a8a9440bfe0227 -->
<!-- inspected device_speakers 24 dark 218cbda3502bbae85042b8368e3cc30797fb00b7601f9a99895d390741651906 -->
<!-- inspected disk_management 20 light b016f832d074ef97ae6eba6e47324f88d56e0227d6c88439ebae587dbc69e546 -->
<!-- inspected disk_management 20 dark 457bb465b4a3f2671bcd1b6e5887e6d2699d6b5e7a71891998e4bff3e4478829 -->
<!-- inspected disk_management 24 light 8efa31940a5f0b1b123516fec7787063a632875692f01831d56114435823fd8b -->
<!-- inspected disk_management 24 dark d918a5e9cb45fa111f4d0767b0cd7742ad4b98d6c1a593584718bd2efaabf80b -->
<!-- inspected dll_default 20 light 5e03d937a59c7f4fd9842aefdb6ecce7348950a547f9e9fd66efd5972c697b7a -->
<!-- inspected dll_default 20 dark 790e69a9552cfca4e4d14303438bcf58e022ecf02aa3d228cbfc9d16234c6c65 -->
<!-- inspected dll_default 24 light e82a323938195abfca4493a39e7d615522913af76660e7330cd7e48abe560f88 -->
<!-- inspected dll_default 24 dark 50996127a1c8c3932b17224797ab5fe25eb764e8f16e7d0b9f3150d286852300 -->
<!-- inspected drive_fixed 20 light 2ad081bc7e8901dda0708a126e1896b025f5f8a8881ece53398ea56888f514b6 -->
<!-- inspected drive_fixed 20 dark 054fa7a50348193482592e9a3b4cb2d01e4225d063d9db5f3ee3f273053b6b16 -->
<!-- inspected drive_fixed 24 light 6eb5effbce4f954de7141f4ce32d893010b9499135abbf78fc069d42df6841be -->
<!-- inspected drive_fixed 24 dark 2a8306cde394409c2d1fb8aa45e0177611593d5a2040f0b8de805d17bf16eaf7 -->
<!-- inspected drive_network 20 light d81bdf69133c26749310fb926d7a1c80a71a3b0cdcd37befb3a0a205cb8e4332 -->
<!-- inspected drive_network 20 dark 2169edcba09036ba1e9cce2c76afce6cc998c66fdc58efb4c83cebae291be0b1 -->
<!-- inspected drive_network 24 light cf7239d7fcfb7688d023864af72d01297003fd949a3be491991c5f00f69d2361 -->
<!-- inspected drive_network 24 dark 67211382e1ce9615fd6e33f73f135fe9dc794b5a9189f665ef9664cbacb54eef -->
<!-- inspected drive_optical 20 light 7a107a65861d47911c05b7a161cc284dde22f45704e84bdaf3b23a987772d116 -->
<!-- inspected drive_optical 20 dark 6eacc6ac57728ca41c3abba491abf4b33e6dff6b0924eab2adce8a2f77992af2 -->
<!-- inspected drive_optical 24 light 2b22a8130f1b1145efa5532dd6983431cee232e196ceca728da993795572ffd4 -->
<!-- inspected drive_optical 24 dark 62b39769ed264322d7d413d7605990349fca57f45b87fa2baa7bff4330da1084 -->
<!-- inspected drive_removable 20 light 4b8f60571984803b212c3eca38e559869bd91bcec86762b6e7d66d122be26dbe -->
<!-- inspected drive_removable 20 dark 9847c2a98fb755386c7c6165b97e5fe99e0b2e3a2031b65b88a29473a3c23bc8 -->
<!-- inspected drive_removable 24 light 0c9d0c1482e85813f08d919974cdc294b34d133b75c43a4e464ca9a1cb0a24ff -->
<!-- inspected drive_removable 24 dark 72856f766876d7c67f5a618c63e06d5f235ee5125b6955f43fbe1bf6edf13576 -->
<!-- inspected drive_system 20 light 5d693e88d27d60c5fb1428dc8818bfa7e4a3c3ecd36b84e3461a16a7e311b640 -->
<!-- inspected drive_system 20 dark 51e0df099e3be9b964dda5a4326b8405c2208ae428d3d16163f58bf8f9a073f4 -->
<!-- inspected drive_system 24 light ace3c017ea0ae380bf8418b5dddba4a62744268b6d78c55f32b27c01a332b0d7 -->
<!-- inspected drive_system 24 dark 527b03039aa62b1b810e88d79f94334c240ca6eaa15add05ccdd906700563793 -->
<!-- inspected event_viewer 20 light 1bc9936884fe2db1d7ab5004f58efbd5e0c2c5b5866d65503e06543a2e3cfa95 -->
<!-- inspected event_viewer 20 dark d53b87ac2eddc1d5903eb339b0caeb9eb6e8e87185fda7cfe8515b99b29a98f3 -->
<!-- inspected event_viewer 24 light dc31987d596496f8ce28c3be78c53128bce9bbb6ad9c68dbaf4180752b2ac313 -->
<!-- inspected event_viewer 24 dark c872787257bffef0f1d5a71a08a7b6a072713a396555693eb7579820cba4ecd6 -->
<!-- inspected exe_default 20 light 72cad2f6f5858cb9a0b2c5fe131fc4632ebedb0eedd2b59e3cd4d0b859151644 -->
<!-- inspected exe_default 20 dark 1042ab6bf22a04bddf140a404b99466b2ef94ec3c8724fca680ddd52b7a4a9ad -->
<!-- inspected exe_default 24 light 337520f43e75f9a750c9271bbce02d955db81d22fd12231074f15eaf89b0eb25 -->
<!-- inspected exe_default 24 dark b10533eb3a571d626cb6b09488828eb3f22abe76a9b039bb3b5ca8688cbb2081 -->
<!-- inspected file_archive 20 light 88c473f5b2af1e61e0485a3a1583259cdfb389fa251b2fccaea5f724251920af -->
<!-- inspected file_archive 20 dark 6336b3321847b599210910303e03c6abf7c942ab18ad8f5a1b0e63a746feae4c -->
<!-- inspected file_archive 24 light b2c942f029543cc1bfb5adb29cec12f567fb91de11965cc2a669c1fad1f9ddcf -->
<!-- inspected file_archive 24 dark ef790e00470c9fc8f20f93bcee2e6bc9a02c9d88178881e92bc3d08ad2651603 -->
<!-- inspected file_audio 20 light f21e86d15d523d247ce9f29aabe870d257d944fcb34b3b3d34ffe8555f5c3d04 -->
<!-- inspected file_audio 20 dark 4db4ee2aea61a160a29e1006cfdc2f36b86fb1f04956ce055911365c4d7d12f2 -->
<!-- inspected file_audio 24 light cbc52fea2ea68299e1fc13b6fb38b5564a562089e7aac62c9b5cffc58f0bc8a9 -->
<!-- inspected file_audio 24 dark 35850ac139783e05fd5567e06ab5b4ddca13da59dd593b999cda96d9871bf95e -->
<!-- inspected file_calendar 20 light 27881d572dd3e37e520a3ce111998c78be7a78b145a35a082c95720fa9e778c8 -->
<!-- inspected file_calendar 20 dark 26dfbd93d494db45582067102c54067a69e3959a6c9c1b2606705c501aa3936b -->
<!-- inspected file_calendar 24 light 363fceff291ff6faa6f320c8ecbafe5592f61300115995336d69404a51d31d13 -->
<!-- inspected file_calendar 24 dark cba1ed193ac8c2595d3d17b676a28ffcf0ef2a2a814bcbc2aa8f5560f7e2bd1f -->
<!-- inspected file_code 20 light 7a22f8a8ef9dd755fdb743187fdf3b5908d27de87d10af0068f6f48be8e1c96d -->
<!-- inspected file_code 20 dark 31d09d26e14ca1cd319df116ab9632c4cc1f6b2dd7857af9613be3e5616a1876 -->
<!-- inspected file_code 24 light c956540aa83dfdb7b24ed49627517f8e8a654144dccef2ccd3de030277e7a490 -->
<!-- inspected file_code 24 dark fba4b4ab9f648ba73ecc69f5ccec65c87efac85f309b119bf8db7366d4cec357 -->
<!-- inspected file_default 20 light f18d81fa9b4a0ba103a274bad9443dba0303f11d75ea7a7da4ea8a3c7db5e439 -->
<!-- inspected file_default 20 dark 6261e081be68122681d0b956260f8820b8e7efff84857c19b5cd29a724d1f617 -->
<!-- inspected file_default 24 light c980fd6a6d8ae6ae8c7ea3afa087e42e99e37b656f374e55a9d53154736293a9 -->
<!-- inspected file_default 24 dark 0f84fa90b8d04f0435f74bb6937343cfb6372c754548c58812c80c41e1100261 -->
<!-- inspected file_disk_image 20 light e10a5645632dcfcdbc61db05d81551e752f26bef4c88a50cd6f0fe70be2106b7 -->
<!-- inspected file_disk_image 20 dark 72ee5f09ded2c808a24d71548d9a89019b3089916c6cce36b32db234431a0888 -->
<!-- inspected file_disk_image 24 light d592f0f1947d85e89aba76702f428575bfd3aa41a4a134ec33a68b8e4f1033d7 -->
<!-- inspected file_disk_image 24 dark 794f0a36aa44cf9b018110bdc28b0f0cda30fc8a98bec0fa5f825b47096e2cb3 -->
<!-- inspected file_document 20 light 76f46c7cc50190c7666ba542c523be7db2136c10b9ede7ce19de4bf88292ce2c -->
<!-- inspected file_document 20 dark 84fc5dd92a53ce80f59f7bc443fa8551665c11fdcf177beaecd4be26a3baf49a -->
<!-- inspected file_document 24 light c12bcf0b30a51195aff8eb1b02af2e6237217ccc3020d801aab76ba8f9f5ab31 -->
<!-- inspected file_document 24 dark 18dc747b8707273a35edcc045c8230b2ef94dc2641d2deb950a5216ea672df16 -->
<!-- inspected file_email 20 light f25be2e99b42bc8ea635c5e45baf111ce35d6b5f0c8a7b3c6f8a4c9447d93672 -->
<!-- inspected file_email 20 dark 4b62c581332fc88f9986d113e4c694a5761a175222364970eef59a86a3c9358f -->
<!-- inspected file_email 24 light 323789647f49ed213c0a150b0005d1ff03d4ad06266fee4d26ec370b4ffe07fe -->
<!-- inspected file_email 24 dark 434df814a7a800740d1a14861bcb56b788880e1ec481f8ca44068aa77e7a663f -->
<!-- inspected file_explorer 20 light e7e42d844ef9de90e757ecb38df17aa76b8822a36f6fe7814abd97ed8d6771e9 -->
<!-- inspected file_explorer 20 dark 7d75425f19c95f543a43d30aec620a5fc28be52a5306887cad15642458823ada -->
<!-- inspected file_explorer 24 light 860a3f1e16a083fba07f70b6cf529b32b541af76b764c33416f017b8e420d2d5 -->
<!-- inspected file_explorer 24 dark d4e6e8729ab35d2375ce8521818ea07f52f0a7233673b824953430c79d1cfc61 -->
<!-- inspected file_font 20 light 4096c5fc418aa78fa12b631d9e1e35c69ef55b30582d506951d0f26ba5674ddb -->
<!-- inspected file_font 20 dark f75c9ae6dde15098485e378a765988ac0fac603f66ba7667a7ed60ff8fad3b7b -->
<!-- inspected file_font 24 light 021a75d03f97463a304f7c52da810d4eec8b0e0c44c7c24e2c36d1127152a66a -->
<!-- inspected file_font 24 dark 1b344ef0cbf736e7e453bfb0cd1c504263aa7d03dbe9189c989bd0bd9b9e9408 -->
<!-- inspected file_image 20 light 856c021d8070bbefe6de2ce0acf79ee863fb45114e34524a442d61b6e745ad72 -->
<!-- inspected file_image 20 dark c4d6a106eecc50649a49cdd1aaa38ae47aba89441a11c204901561ac013213e1 -->
<!-- inspected file_image 24 light bb69c3008bb37ba19aa7595f43ae202a078d3e9cfce2e2f32136b96692847448 -->
<!-- inspected file_image 24 dark cf5d1611fb741c0a89050b08b78a806830f4311c2a2c37be005e6416a5d79a76 -->
<!-- inspected file_package 20 light b78b86cce71ee8978f01c68951228aefb8b00230098c36b8d276d4bdb8e6b598 -->
<!-- inspected file_package 20 dark 53557fa7d969294a3695bb07d61dab7ee142a22be2c7f8c78ee3e886111df9ea -->
<!-- inspected file_package 24 light bdd575d0e1436c282b7b54c29b62c69a625bc1ba964475e3591f5e1afa37c417 -->
<!-- inspected file_package 24 dark 696552254a007636359f57f4e0e77815e6c7134a48284a34f0b3d05d2837e6c3 -->
<!-- inspected file_pdf 20 light 932b5ce1ffb3a124e6482bb184b331c46974693219502a506cd9c0028a9680bd -->
<!-- inspected file_pdf 20 dark 9e88e3de8e5fafe4ca916c57be8f9f8fbfaf7a8ff289d9930a7b1d9f7d4ca729 -->
<!-- inspected file_pdf 24 light 293b729c1c65e91653ad1cb7c88e4bb17c2f151e618310661c724774961fec5d -->
<!-- inspected file_pdf 24 dark a529db8d57e51294d34b70c12dc4f20c412b5d8eba3aa1fe10369c37bbe77bf8 -->
<!-- inspected file_recovery 20 light 3dba101e49510d873845b9ecb6ca7a20ddb18d4cbadcc70660aa15dd14b0e046 -->
<!-- inspected file_recovery 20 dark 88ee48a77e5a9662e04f33a75209a00b439b62aa90dfb63a0ecd4adea8e31b62 -->
<!-- inspected file_recovery 24 light b4bd36c684a7691559b37e4de6d4946a1e9dfddbd83490963c21c30bcc391daf -->
<!-- inspected file_recovery 24 dark d559b9f2f91cede4850e4dd6773f272755f243aa74d0737924e47ebd6d172240 -->
<!-- inspected file_video 20 light 270f92dfdd1f60201306ee8061f99c6463160f5b847380f6588dd3b873006c2d -->
<!-- inspected file_video 20 dark a14e3964786fa672f97403eb8fe6309a60f5697b3596b582d66559c91811aacd -->
<!-- inspected file_video 24 light 129d90052f413519611b43df81ab019c2c1e10da15f51452737c475cbc637dd1 -->
<!-- inspected file_video 24 dark 405883436aa2d981f0201ad4e55518970afe1ba1d5691f0c64aad845084ef549 -->
<!-- inspected folder_closed 20 light d14aa05988659f8a90ec33ee44d24e8b9ea606e33afac3c5dee2f81351218e6b -->
<!-- inspected folder_closed 20 dark aa3d0b731ce2b34cd6161617830edcd33a73c4a3591330d05071592aeab5fd76 -->
<!-- inspected folder_closed 24 light fd7c5215d98dea525f80591572c5a73162314f644e92fa254f3f1e3bc9a4ffa6 -->
<!-- inspected folder_closed 24 dark 961e198bfa9fde6dc1054bbcdf4d0754d0d0a17e44870eb2dc45f03f0ccc518c -->
<!-- inspected folder_desktop 20 light 727e89deccc67a51866b1ddd8e4585a942dae5839e0e7f5ce5c7446adfe0dafe -->
<!-- inspected folder_desktop 20 dark 955a1652c68ccc3d9412369a780d0b086bf170535412222a5831c2753a1e1685 -->
<!-- inspected folder_desktop 24 light ac4fdd5e2612bff9dc6edcbbf63a39dc0a474e92b03e0ade9709c76ccd370a87 -->
<!-- inspected folder_desktop 24 dark 00dfe49291f779bfe2ec1f2a81d6cf9665a7d2d712cad35e0dd3c316b408b496 -->
<!-- inspected folder_documents 20 light a6eb74b82df8287a4e0ac25f92570704c3c305a7a20254cb3788b0db11412a3b -->
<!-- inspected folder_documents 20 dark 032d73fcb0ba9c6b8d31b7c03b3e649bf2dcd73743cf1cad03773dea8b9a928f -->
<!-- inspected folder_documents 24 light 2082e269ba264092d49dda701f2b84fd5f41b5567554d655277159ec9eb434e4 -->
<!-- inspected folder_documents 24 dark c6f063ee8aaa1c119e4fd97e1ab1c15816f9fe0cfe3390773d0445dbcec3ca79 -->
<!-- inspected folder_downloads 20 light 5b9262c4799f36bcf9269f5b3a58eca49d3e90f2e6f1db7d8c319a05efae4745 -->
<!-- inspected folder_downloads 20 dark 536839ae7a28b5dd1ea92dfbefd07577aac49d1d1f11a597f91c2a00e492eed5 -->
<!-- inspected folder_downloads 24 light 26a9b89d60aa3f1e85c315daf183e020062b63970189fdafa453438c17d05e97 -->
<!-- inspected folder_downloads 24 dark 9cfaa8f3ef0cff601e47979f25e27a5ce70520742e79400ee94cc21162c11348 -->
<!-- inspected folder_libraries 20 light 73d020e8d42705e4548b375ac12a3b3585da350cbb0bb3ca5fbe4e32cc9b920c -->
<!-- inspected folder_libraries 20 dark 11959d371daab3162e3135b5afe7b204bd9953d5790fbde3bad37a5e888efe49 -->
<!-- inspected folder_libraries 24 light 8b74539f598b990a46ec5514b13f04b9490816146f5669fe304b5b66df1fdcfc -->
<!-- inspected folder_libraries 24 dark de8d274672a44bf4dee44699bd1b78632571a1700037ce8d99b2a34c029334b2 -->
<!-- inspected folder_music 20 light 76d09aa548358f7ae5b1e61c265d4a0eb91dcb3f2f0889ac26be9403a8726c2a -->
<!-- inspected folder_music 20 dark dbaf42890909ad21e493458b83da23187c6b6059438615f851cc26fe39b0baab -->
<!-- inspected folder_music 24 light fcf71c66115387c317aa8b5832e97fd2840fab3f7ea405363c4709a2fee517ec -->
<!-- inspected folder_music 24 dark b3c3eb9c5a0d2d3e0b46f330f7828bcc9c57cb210848f2c55b5d945a92c27eb1 -->
<!-- inspected folder_open 20 light 10ba3d56f1bc1bd8fd437c46f6a5ca59f159142e95533249e1f331bbc9692f9c -->
<!-- inspected folder_open 20 dark 36ea8ab502a728a202df59618613ef18439852647d63ca072e80fbd6480e48cd -->
<!-- inspected folder_open 24 light 75af655b81e08a62ccf72171ec9376528ac9ac2d49c0c69f1fafc58d475a95fe -->
<!-- inspected folder_open 24 dark e805b3ee512d2313e9933bfab115a2680771b396827874a3590584d14fadd468 -->
<!-- inspected folder_pictures 20 light f2c6587f5ec18a613a720ee36e0397d32534d6c708dbb0020b0f83d1d9ee93a0 -->
<!-- inspected folder_pictures 20 dark 1b8c861856d2653d014e83735a57391c7e6c9e131846e2886c845e8176f47f81 -->
<!-- inspected folder_pictures 24 light d37ea906caea3f91535036cf9714ab0d8ae5cfb4ae104a5530f51329b568abf8 -->
<!-- inspected folder_pictures 24 dark 7a079161fd6bdc3813ba2ce77812082ff6a052ee1b36f1c17139266aff6898e0 -->
<!-- inspected folder_screenshots 20 light 01b00f3801b88ee9cdfdb42a4b8e3f01e11db3b1febf50be855c708fda44b3cf -->
<!-- inspected folder_screenshots 20 dark 79e51b5fe67dcfafcaa19309c910d98a4c244a3836a578e20bf872d251c1ab48 -->
<!-- inspected folder_screenshots 24 light 343946963c688ad45262af2ce7a3a3c6b1d02a869746dca87e59a6f6ff527084 -->
<!-- inspected folder_screenshots 24 dark 583f7d49adfea12e00da7443630cd4ea38dddecce3dfda613ce560e177c61eaa -->
<!-- inspected folder_videos 20 light 50dd71fea3ff519e595bb2e6b9b082acbcfd3cdba38348c507f76bf5278be789 -->
<!-- inspected folder_videos 20 dark 97a6a676dcc9eb37f0da848e83e446cd6b414f36b2399de43a58ca8cbc5c5dd6 -->
<!-- inspected folder_videos 24 light eeada15ec7f13c679c1784e7842315dde016c72fc13516821a12dc01129ee1f2 -->
<!-- inspected folder_videos 24 dark 814cc63bc4a41637c1e414f1a7331671af7fd1c6c0746ed05263e658debe74e3 -->
<!-- inspected gallery 20 light 9de8d0f5d0a999eeaa202f857b838f3f9b8ee574f0a714396d4eb15d08baf963 -->
<!-- inspected gallery 20 dark 99673b486c297e793660b6f2e4cf15c07d4a2a5a60bb77f0751422f7b183fcdc -->
<!-- inspected gallery 24 light d232df064c60a141c6a257d0e10c66c89a0371cc1266276bb2cc0ec25f0d26b4 -->
<!-- inspected gallery 24 dark 4964dac8e884df15ef4b120e139527845009ace0a1d0705aa82980dd709c376b -->
<!-- inspected home 20 light ba0fc0312b6be6caf5419d20014ce92204163b41ce5c12a2356403eccbd1d1d3 -->
<!-- inspected home 20 dark 8442e47ded4a6a102c2a22266456c5560de068182974dba226b345f91a63ab6e -->
<!-- inspected home 24 light 856186bf15d55239175b1f55698ff3a245d8ab0c4b6e9ca547290964be25737f -->
<!-- inspected home 24 dark 02483e9a0070e67c0d938f94d3b0254575eda11fcef5dd24a62644b131087996 -->
<!-- inspected installer 20 light 257da8f29ae077270bfa07655d89d7e1363e9c4a4014d89f1f58deec26ef1d39 -->
<!-- inspected installer 20 dark f156263214662d00dac730062702f24bd59dacec3f1b500899921539f9815af7 -->
<!-- inspected installer 24 light fa63c7775393dc769188a16c96f845bee2d4c24fa1e8e4a9a357b4c173a85ce1 -->
<!-- inspected installer 24 dark 0195eed6e85f4bfd41ef567a01d36e6762d7d77f8a1edf95a1284ff0ce85f1c1 -->
<!-- inspected live_captions 20 light d013e8f3ba8684dbe8f3ef43b8ae1739a99d6d5b333e21affa17b50b6ba61c96 -->
<!-- inspected live_captions 20 dark ed143635db0cda3b20385e2be2298855c90362a87c572b45dfd4270fa4c87f45 -->
<!-- inspected live_captions 24 light 86a25baac2b38cb3c97ad51b28dd1c8dfcaf5c9edb16a09264c868eaebe2f00d -->
<!-- inspected live_captions 24 dark 82dee474ec08aaebb59ffc9571857b2912051e2ff426ad76dc6ab796f2a2ea39 -->
<!-- inspected narrator 20 light 817bca94e2d150b0234a651550febddebe9ae30d599bf140ce254040068ea491 -->
<!-- inspected narrator 20 dark c84289de540838f42f5f72b9b3e96ab9196bb403367bbd3cbdcd28b419775193 -->
<!-- inspected narrator 24 light 7804c9bac9f95db57ece2187325a1c04aceca56a754401d07846f4d556c0b71d -->
<!-- inspected narrator 24 dark 0ac8824d621c88d27e6ed768ce00ed1d6d15b1bd5a7a1775e68ec4c54a421f40 -->
<!-- inspected network 20 light cf36fc26f0fbe09e996c0e546c0959d2ed5cf5315ce2c8a32f75eeaa9f785fd6 -->
<!-- inspected network 20 dark f4e514d8b3ff9676a81cb666d66492526dadd465670039c7cd3dc2633825b223 -->
<!-- inspected network 24 light aecba47d30496de70b3e15c5b8d1556c6d81183b36c875636989a40bf2a33753 -->
<!-- inspected network 24 dark fe265af886637c1d5f2ab241f8c5aa72c5f508b8bc35e32b183756fcc1f5b37e -->
<!-- inspected network_computer 20 light 1082167ba28396eead0dd180df63887c5b000b0b820d7b369cce823b58af7ba8 -->
<!-- inspected network_computer 20 dark 970b13ba68240cca784e543187cb7a9775bd9dfe97054b2439960b3b59e3ccdf -->
<!-- inspected network_computer 24 light 76b4ebd696eb1253beb02cc49122f85a7b61ca1e6e3233b8f1d6866096beac00 -->
<!-- inspected network_computer 24 dark 2f2d6ac014dd917ae3e610b7f75bee84f6ad91a2a3ab6f050f7fad20e007997a -->
<!-- inspected network_share 20 light 4773b9eb14ab771003925808a24e601a98c75fd0195e97a6a70d4c781d4f536d -->
<!-- inspected network_share 20 dark 08ad834e72d1893984401389c891d9c1e7abd8ac9cb058e37968ab0f73031039 -->
<!-- inspected network_share 24 light 37523799dc6696922d65ddcd777323f10b8c88327797a4ed8ef6ce07d23822f5 -->
<!-- inspected network_share 24 dark e849ac6154aba5d9efe446c8955058a0a876a7576ec08e23be633ffe9b18e13f -->
<!-- inspected obbrowse 20 light 4018351342a887478f8d51e1b9d753fb3b003f312d945015be2bec4e21ee4dee -->
<!-- inspected obbrowse 20 dark a2bd83cfa2d3a9393bc96604290ad173fbd4e8d5f1c19fcb539cebf4161213b0 -->
<!-- inspected obbrowse 24 light 3718494b19481e81964c7ed8caeb249a89b9732b929951214e39beda86a74d91 -->
<!-- inspected obbrowse 24 dark 11e5b8cc8c68fe5439b35854c39777a217fd9f82f7d5ea73a35a08147a4624d4 -->
<!-- inspected optimize_drives 20 light a880fcfceef9480749b8920ae74ebae91328942de82eb948bd8f8d2379f57a8f -->
<!-- inspected optimize_drives 20 dark ae75853fd94397d7dd0035ab6d96757a5278787bc7a8d4ba0248020641fb2581 -->
<!-- inspected optimize_drives 24 light 59f3293d60cce261be9a46007f914a4f41a6316749d78d6a26a50c9b3481e56a -->
<!-- inspected optimize_drives 24 dark 3d3396759b548849e5c18a023a466d6db33313b02194927f2b9e28759e40d8ee -->
<!-- inspected recycle_bin_empty 20 light ae7f7e9cee44aec31388dda0bc7dfccc6d02c6c126ab242ecab061b30669728c -->
<!-- inspected recycle_bin_empty 20 dark c2f082cce7ef43815969958de9b7e8bc289b8533552c28e20611a65014e95adb -->
<!-- inspected recycle_bin_empty 24 light e8ebe57f800474bc8d3df61e26358cd1114c7f51a4ff11f6a135ee6867ced5bd -->
<!-- inspected recycle_bin_empty 24 dark 6238be0483a8fae516a6c083f730bf2872a45682c4e4f21e7fd9088d5d82f4a5 -->
<!-- inspected recycle_bin_full 20 light 6e7ca24ec4b7229ace0de90f950f6f8db093b413fdcddc765e4f2303e8775e6f -->
<!-- inspected recycle_bin_full 20 dark 9e1d2596b4778783ba43076acb7f83a6e29052b1f19233e5a4631e36346449cd -->
<!-- inspected recycle_bin_full 24 light 369d9fcd9f8f6b774144b51b709315f45710c444dec29c01b7aaabf4dde677ad -->
<!-- inspected recycle_bin_full 24 dark 826040c9f7dde0c9965a6a096ce2356d9286fb3aecd9c991178c0345692a8054 -->
<!-- inspected registry_editor 20 light 0937dc372c1a7cbbb22b89f630d4baae709dbafe210c7a0130d522cc47036f9b -->
<!-- inspected registry_editor 20 dark 8771bbd8ab2744ca7f3d84a572723b4cde334e163f9f558da41fd07c8b34ab41 -->
<!-- inspected registry_editor 24 light 5a4493bd42dea22a6b8f860fd56661be322a5de7502596b4cfb483e6c2cb29ee -->
<!-- inspected registry_editor 24 dark 333f4dc5d1072b1680d0fe7567f43b7d6b2da9ea2e08c161757ec890d567536e -->
<!-- inspected resource_monitor 20 light a692b1c6c67e1e5b6440de682243d0d8a884ee34dad24334babd876dc1ca690a -->
<!-- inspected resource_monitor 20 dark 23f78f2d63be46fb11e52e128e43e0bcab4f7862a5afb4c1754715870b72c1f0 -->
<!-- inspected resource_monitor 24 light 0fb69fe5de7a9aa14fcc3f762857fe74071848caa84ae7a9463989dc9d662cfe -->
<!-- inspected resource_monitor 24 dark 4b2533ad83b6a80ca069ba772877693abf959d3471dc4c76f316f69e739822ec -->
<!-- inspected security 20 light 1c14c4d6e4d856931650c2072f0a9776945abf5d7bc07d4f08f42ac792fba0bf -->
<!-- inspected security 20 dark d2d44a1dffe4407a8326cebcb5593ea0605898a6fe086bbaf1315d50835b11df -->
<!-- inspected security 24 light 38987fa37a2f13c764d1d59c19eed2e1467eea9ceccdffebd00f0b654a0df836 -->
<!-- inspected security 24 dark 4a38d5d60dbc95fae7bd9d79941bea4fd0890a96c04a073884b7d9920aa76503 -->
<!-- inspected services 20 light f737d1eb3b1af4941f0b82df68713e1251a14490d22055151e2f002ec7fb8c8d -->
<!-- inspected services 20 dark abfb610fc94322031d5dae6f10b3e6e73dd5a65a319db33bcd92f07576ff3e34 -->
<!-- inspected services 24 light f9294977ccaee27bb094406c483a83c5f5465858bb0ebfc0ba49a159d87f18ff -->
<!-- inspected services 24 dark ee69f0de43e1b9cdbe1a985abc53938f68b40fb7b095ac25810b8290ae594011 -->
<!-- inspected settings 20 light b5df383c280ed5ceab150aa3d56df615dd65c879de3d4cae6d4f3b6f97c01403 -->
<!-- inspected settings 20 dark a258106ede6ac3dbe1dbb2aa2d670b25c101bd9a1c49ea6dffa67ec59d19805b -->
<!-- inspected settings 24 light f7855857bf373813a36b6c71879430894230737638b78840d78496b103489417 -->
<!-- inspected settings 24 dark 00e200df8b69aa7749923c74c8462c310ac7a54ec705f69d38981219947ec781 -->
<!-- inspected settings_accessibility 20 light 803e32740cb25149fa4a2b0da2afa5d6150921627513229bea3d38b3e0c9aa72 -->
<!-- inspected settings_accessibility 20 dark 07df1a41288f4638a701713eb1b304c490bba635eeab60bb1a94acefb171fd88 -->
<!-- inspected settings_accessibility 24 light 5b93d7c5139440936f93bb90eb5afd9ad476291367e69b5351b8f30e0dcde282 -->
<!-- inspected settings_accessibility 24 dark d9807f8e7005a1fac3b02482b8742141976abf4bf1cb2e626616c0ab86f9e773 -->
<!-- inspected settings_accounts 20 light c3033e16cc9cae350461399e5ca754069f737a5c31d01da70470014ec80aadc9 -->
<!-- inspected settings_accounts 20 dark bd1405dd57513cb5f5c33f8c673658dc11769fdc333dd99cc0c2fefe69c83a08 -->
<!-- inspected settings_accounts 24 light a794b8f37d1c040fd0d711bd58e7adff30e18d54dd1b6a784484e1f98adbe513 -->
<!-- inspected settings_accounts 24 dark ec3d2800cf4f0823eecce2d0094054e4f4de92a10e2d608ae8a77140d10bb55e -->
<!-- inspected settings_apps 20 light b5b0d1abad79fb584fce28bd2d9b2f6619e5cfb7fb930c3eaee19162e3a1a6fe -->
<!-- inspected settings_apps 20 dark 7cd1e946e2b52ac5423c2ecd56ddab94b94a9b2187e99cbfa9b5d1ca2f988aaf -->
<!-- inspected settings_apps 24 light 12fc436fc4c649f5d7e9cb81caf5854c6dca6e87723305867cafa3f42128dda9 -->
<!-- inspected settings_apps 24 dark 333b306b43e6e4017738db641a5ece579e067bc9d88a04f03fdced5b78045cd3 -->
<!-- inspected settings_devices 20 light d445bb9f4ddb25d5d16777e5678e5c8524b74dc47af1cbe97386941bd57b5fd1 -->
<!-- inspected settings_devices 20 dark 9771a729a87336e257c6d7f832677b893524dbe45a69c9aa0a34ab500ef027f0 -->
<!-- inspected settings_devices 24 light 200e78f24a31f93ab068d301aca39228b316f7401ec032407fd92c4f3c3eee01 -->
<!-- inspected settings_devices 24 dark 5319f33cd9523f1883a7964d0ff19fbc20b43b3c89371f576687339df0424862 -->
<!-- inspected settings_gaming 20 light 3c3f1b11c99512fb36875b68cb5d21351d061ac391ba25b1b8850c0ce728392a -->
<!-- inspected settings_gaming 20 dark 05765d3f2eff3a36b3315cc582faa318aa9b9ebc0c4dc30385cc6d97e974936a -->
<!-- inspected settings_gaming 24 light 2c08ccd3738c0924a685361bbacc7888155d9c396a7a532946d53df2afab0ecb -->
<!-- inspected settings_gaming 24 dark 0a82716aa83d52e9e99ab07abb5f431e870ceabfa01bc26a9ff484ffb378b4a5 -->
<!-- inspected settings_network 20 light 3c60ea9fac37f5f2fd7fea00d0c4346a39971b5b2c4b465a735c1d0507582cc8 -->
<!-- inspected settings_network 20 dark 9baa3eb1207cb9ea3e33b76bbd4f5fec71c9fe96ceb5d26007a97c05b0c9d0cd -->
<!-- inspected settings_network 24 light 155da2256b4c0758a9d62f053b8b2098e1060f5038dd867e8432d0090f1665c9 -->
<!-- inspected settings_network 24 dark 8d9cfdb5a8e4f244d9434de538a05538f5676c92eecab24748f1644cfbeb5490 -->
<!-- inspected settings_personalization 20 light 33f7b1f635ce4128dda5e1b174efe3e1a9e55574881a60477a5bf1b5007ab4d5 -->
<!-- inspected settings_personalization 20 dark 7900729a69ba6ec2f35fdc092f9baeb75bae7c3327e433f806068900bf02e079 -->
<!-- inspected settings_personalization 24 light 363ba5e8217c4e32a7f3055836c25eae72d76ef9fc6cc3fca5db63d1c4784914 -->
<!-- inspected settings_personalization 24 dark 287d012b8d556952e8243b1fef6dcf2cec83667fcecaaf00070168fc8f809da7 -->
<!-- inspected settings_privacy_security 20 light 52bed277ced412f6b46b4f014b4083d879ae1ee711ae8c56bd4c8553fcfd3ed7 -->
<!-- inspected settings_privacy_security 20 dark f567d57eaa9114e51e09ff1d955c21d3277fa915d8320339ca2d5ce7895d2bbf -->
<!-- inspected settings_privacy_security 24 light 9aa456eb24ee41060246bff55bbec9bd1c29b819dde66fa36e143438c54185a0 -->
<!-- inspected settings_privacy_security 24 dark a35676a09f75b6764319f916de02292b91d48f50d686f86bdb6c1918f5fe1d48 -->
<!-- inspected settings_system 20 light 59672a7f255d93ff3ecee2a60682223d40b097ec3a352428878d37b229875bc1 -->
<!-- inspected settings_system 20 dark cbdec5be0b3636aa78e2caf5cd11299d9009a9598504fb3aa3efad76e578205b -->
<!-- inspected settings_system 24 light f9acd997734ff694fa7d6e79a992f880f66a8b60fbe2237d50906ba0317a7d3d -->
<!-- inspected settings_system 24 dark 6952d23aeecf21acd0ece42e882330fd601d04788977a658dbbc5551588e826f -->
<!-- inspected settings_time_language 20 light 67b46d068ca0d9929222d04e513ad87274f4cce46c86541e995a8eb1bebee8bd -->
<!-- inspected settings_time_language 20 dark bce11cd9f946421785c3103e4890be9d49f8c26ffd47f98406b3ae3c04a5b990 -->
<!-- inspected settings_time_language 24 light 78f401856991d5283d101e1f2c56a36626dd17a33ca60e8e459d303e7899f2f2 -->
<!-- inspected settings_time_language 24 dark ca8ca28269474d4acb937bf4f6c07bb8ecf53d38334fea5a1b58a6c1d30929f6 -->
<!-- inspected settings_update 20 light 60388d7705e29b1d533b263a2a382a727ab473e0e3ce2e2d27fc04c8f37f118f -->
<!-- inspected settings_update 20 dark 02ba393413c28ba4cf1ad99e41098f34320136ae329135dcfe84da79473410bc -->
<!-- inspected settings_update 24 light c01d85507fbe873e1bc3c435efcec8d9eb6b7cf34b86fe31e9ff5ce5ea497235 -->
<!-- inspected settings_update 24 dark 213eb0718944e4a8b0dac19cb21e7a8893c91d8496549ba7b5b9fe8f6c84dba5 -->
<!-- inspected snapshot_manager 20 light 4f89e6db4c083f63ba7743fded2b69e8fc0d4e85f76d34e381dcad7b3b14fa8d -->
<!-- inspected snapshot_manager 20 dark 46a304b7ff1cdbf10e39dcd9f4b42e46cd074f7f242c05e8fd77bf2cdeeaa86c -->
<!-- inspected snapshot_manager 24 light d1c2550d63c498c748e3f11f22eed4c7f1645858e7172f45ae319f9577a1d2d8 -->
<!-- inspected snapshot_manager 24 dark a86363a21255a067b46b39853756ec8dcdbce6510922862bd9e900cec4827a11 -->
<!-- inspected start 20 light 7e4fdcdfe2c65cea0327862e434401adfd2ea3d13ffc2f88359a40119479dab5 -->
<!-- inspected start 20 dark 55802805ec79427a46d405c90b7cdcfbc5103cb297d6c3ea73379fd88dc3f69d -->
<!-- inspected start 24 light b43dae752607205eef92836a99bfa16f72d1930b89380daab4ce4e5089f0ea6a -->
<!-- inspected start 24 dark c6c47a07610d5b43ba9b2fa59e39867d537f0cf54178d8bece5317a104a1d461 -->
<!-- inspected store 20 light 395defb0df25cd1ccae460532d8ee749fb731a25ead58c42a6e835c0a785d12a -->
<!-- inspected store 20 dark 4c69199610cbd6032c9bfa853aa4cdee48085997daa4fcd07a8c30ddb0651918 -->
<!-- inspected store 24 light 2f7306a7b5a52286ab1d457a5be63adc247643c52229d81004a699585a2ec8cf -->
<!-- inspected store 24 dark d8dc7c466c0c8cbcb77b361c400c60146e74f5b3e95383a4398cdeb6e81c86af -->
<!-- inspected system_information 20 light 1fdd8177996342faa7e3dbe90496a7d29aa2971d2379565ab3ff44650b293188 -->
<!-- inspected system_information 20 dark 48e2b5c4197619688989507598ffa5e88b4aef8ab84c7ecb0f39d22f98aea7d7 -->
<!-- inspected system_information 24 light 01b7fd5a2743fb32516034df3274c9534d4f3711b639ac2c1c47cc98f40b755c -->
<!-- inspected system_information 24 dark f1b9b962c71e89daa04aac96561f513c55c2fa3014635db95f0cb2e97199949f -->
<!-- inspected task_manager 20 light 96477566b63444bcb0ac22851cf749aac854f813c3558e3fd4eee895b7b47000 -->
<!-- inspected task_manager 20 dark 0c34d29bb03d557ccf89a281fe345e5a4bc32ef659f8eda9d4562aa2ad08a546 -->
<!-- inspected task_manager 24 light 9876d36788a514ba32d2b4704ed9f514b157d0dceb1b0c56c59e1f274be4743f -->
<!-- inspected task_manager 24 dark 5bd38d627ea75f047fe62ebc2f1f2b130c03a0f31ed239f619846a12469e8230 -->
<!-- inspected task_scheduler 20 light 68672d367be98e8c39cd3d8e95b608bee275a09572dcc86a5e5e81db704c11b7 -->
<!-- inspected task_scheduler 20 dark fb02f4d0cd215c0c6ec0ba4ef01fa4a3b86c3ade487f247c2d71723bdad1bce5 -->
<!-- inspected task_scheduler 24 light 05bcfa884c6f1fc111d6483ec5425e51adc9c19635e1e726081cfb064a029e5d -->
<!-- inspected task_scheduler 24 dark 9fb78cd95e2e50b5bf74825c6a5b1414f6120ac98f73e94a07a5c1bd713d0ae5 -->
<!-- inspected terminal 20 light 668def86066aecb39d7dbbbcad558e21f0e9afa289f352991d3773c3c2463ef5 -->
<!-- inspected terminal 20 dark c175f7feaf489af1e3046004e8907a4d9b098ac8bd86a080c158217f4de10247 -->
<!-- inspected terminal 24 light 8aa5b8cf44061e60199ae9e59b92e7258e21c844d0e9f240759c761779a40d7d -->
<!-- inspected terminal 24 dark 4be9dcbc39e01e6cdb8842af226f62746831c3ddef478d8befe9aad61a110989 -->
<!-- inspected text_file 20 light 8209d533a1171e965d3d4ae4fde8ab1463cc584cc08913150af7127fcd2e3b18 -->
<!-- inspected text_file 20 dark 7ec8cf82ac5aa9c7441884ce14abe776d8ad61a5bb32597e7fedfc1010e66b32 -->
<!-- inspected text_file 24 light e254420395ea9adabbbc2d618336072e29a1b331eca99f8cd2cb318646826167 -->
<!-- inspected text_file 24 dark 0dea15e91f13b5bd9b2f407e5372d3a84f96a0adca77fa0158df2800d910db22 -->
<!-- inspected user_avatar_default 20 light 6054e2f04cb7d6e78044e5ad242b697a2eceb883fa9f36ed823e33d849bb04a3 -->
<!-- inspected user_avatar_default 20 dark e9b7a73dcb72ac8cac66656ba9c7bea82158b9aa17a402889c18013227453d59 -->
<!-- inspected user_avatar_default 24 light f578f82269df5070070a072ee244ba2b50356d31694459aca88a503e2a53ce2e -->
<!-- inspected user_avatar_default 24 dark b15a456a0ec1c14d8522bf02ed4b21098199468622bf650dfb15903fb5f8b4fc -->
<!-- inspected user_folder 20 light 3f867d55d7e8b37b5c5fb14b928387527f2d6dee13ed29886097aba744c4440f -->
<!-- inspected user_folder 20 dark 0758ce5a9de1fb4a4a6b6d40843c6abb871098358b91b5e4be805ac45d7ab561 -->
<!-- inspected user_folder 24 light a22ef552d1b44fdb5c0ecf03d8e912633967b9c05c8f6551d5b2788949aa9b6e -->
<!-- inspected user_folder 24 dark 253b19b50fd78cf2c3d446416e5cdb5e1a822e6e97cd155c060e7c0b1906495b -->
<!-- inspected voice_access 20 light 1e673378487af9fd3510b34edcd5dd81053185d5a337b2992ae2beca98956ffd -->
<!-- inspected voice_access 20 dark aa0a4d886b68bba2fc72b7470250d705d4c6f9e74eb650d6184f10e944f50bba -->
<!-- inspected voice_access 24 light 65bd505877b3df7dc847c7d67b04d513982dd6a07f529a402f1b3b2108bcf2f9 -->
<!-- inspected voice_access 24 dark 06fc4e6a7faf03560524516dd10b1e688b620b8bf505ae94146ae364cf095991 -->
<!-- inspected widgets 20 light eb28da377d7bf652e70247e7b23ce6283e0553a4344abbe3f8f4d94d138427a1 -->
<!-- inspected widgets 20 dark d469f1ff45f6937c5fb755c31219a2a064a8d852883eed69fbb02cd8e06842f0 -->
<!-- inspected widgets 24 light e9a7c7842af8030421815d4b82da3ed0b2467116b5bdde9aae9c58337f1c05d0 -->
<!-- inspected widgets 24 dark aada7e7d2c166dd8eff40f19b59e9c3a943ef8208b202af81d7eefd0b3590d1f -->
<!-- inspected windows_tools 20 light f9165d5e5003c10bb6b84ce3381d70836ec34f38da586a55e1a535e005f740ec -->
<!-- inspected windows_tools 20 dark 2fd9cb6420642da654276574d6c62c0a5d537b23fce78ca11e005207974f22f0 -->
<!-- inspected windows_tools 24 light bed426f81c60dde431ea59e6a1247e33d8667ead75b8d8db8263913b954e3c35 -->
<!-- inspected windows_tools 24 dark c50d4cf9d9aa5ca1716be0c4b393505ada80f25d9e000c00f1750f4705d535d5 -->
