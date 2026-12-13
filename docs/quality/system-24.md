# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

Measurement SHA-256 `120429d061c83e68d96ce74ecb58fb24c2bea2f5e68a55933f9a846522068768`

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

<!-- inspected camera 20 light eb274afd7ebb573438b097c03b67eee59e591b8eb8c7e9a5eeb3a8fe98d51dde -->
<!-- inspected camera 20 dark 7f4f82500f2548a6ca9c0e1ce2546523ab2f336446061682365db320622756fb -->
<!-- inspected camera 24 light 2a119779145a8238cb6177c9c90fb86f173b85c8d97716877084ca396bb80530 -->
<!-- inspected camera 24 dark 6ad473cec73a6ffdf031f026ce2cff8b24f19470f2006065ec732a93d2ec0d73 -->
<!-- inspected cloud_files 20 light d4b354d564e1f60dd82f1bf17fdd68f75daddf88ae8b4b3581fd60ce232d28eb -->
<!-- inspected cloud_files 20 dark c47f7708bf5747f806c7756822f07222f65a6a7499822570958d935259f9e71a -->
<!-- inspected cloud_files 24 light 6e38c6e04359a98b0d57fdf5e85280abc83db409d7d163b0259950ac8eb044d9 -->
<!-- inspected cloud_files 24 dark cf06fd0561f80d19d16de135c6f2a361ffbb8b09228679faa9a9859505e56414 -->
<!-- inspected computer 20 light df834fe9e877989fc4b87c8df862809eb9d01cb06d78e092fe1207dc6c69a85e -->
<!-- inspected computer 20 dark 2b2b9a04b8429e02fa5a2ba8a0917d41f448e6bc269414abfd8965ec1beb8de3 -->
<!-- inspected computer 24 light 99b96b58a5fe3ec32782de6b108164ce9724e8f0d5a522a3ad139c585fe21737 -->
<!-- inspected computer 24 dark 47da9b9df1c7b994ddfd41f592fc79ed7aeba0d89531385f8f4b8c9eab28141a -->
<!-- inspected computer_management 20 light aa6c7ec565d6ab653403050e65d890d7500b947e9fefd2a021b781e4035ee0f7 -->
<!-- inspected computer_management 20 dark a8961d85f21ca91299af7ec279f5611a59859f12b4550442c643f8fc85717b80 -->
<!-- inspected computer_management 24 light 049922da04281de53991de562913d86093c5c0e802588270232c16afea9dcf5b -->
<!-- inspected computer_management 24 dark 4c4309375c947a44e5e875969a96189510d1d0d1b0dca98d1907b676a67b1fa7 -->
<!-- inspected control_panel 20 light b916074cb606a15bb9914267a523334daeea82266b3701379bfd39be0fcfd3e1 -->
<!-- inspected control_panel 20 dark 7f6710cbad320f9f6cc65c86fed3515c22ea5a7ff9b5650d1a77351fcdb050c9 -->
<!-- inspected control_panel 24 light d916b2483ba20b6c5beb0c42f88dc23c8b75d592414226de1ebda72814a0b20a -->
<!-- inspected control_panel 24 dark 889a02ce18fed239cf96e5799abc3d423726d8ff1c25e4fdc3a8a15fddc1da4f -->
<!-- inspected device_camera 20 light ba8841e102157179e88ca1873e1abbbaaf5f67c1d4de7ea5f1c54f8d6469e45b -->
<!-- inspected device_camera 20 dark 7e86171a044888661c26f091ad9a88688edb831c91b6648085054cadf2e8c932 -->
<!-- inspected device_camera 24 light 033c1b145d0b5681b0a62256a589fc6d822e251736a4d0389846ecc0c8a690c3 -->
<!-- inspected device_camera 24 dark 984f1d5e9ceda5d31dafdf4ffa2aecab961a89909261880f43e52d58e70bae5d -->
<!-- inspected device_generic 20 light c854c87c3d957e87de7ceec9fc4c989efbaf9bff7704fe6bea5a7b5abb64b07e -->
<!-- inspected device_generic 20 dark dcb458b6adbc0d29b3ac28d2f83c8dc606f816331da5930c46528baa644527c3 -->
<!-- inspected device_generic 24 light 22e490db25d902121509aa5c547bb950ed90a646c9f952bf8c07338492f0b16c -->
<!-- inspected device_generic 24 dark e79b8ac8bcbbb85f88dad3788dffed394f8f3da7e1b334ad4abd40eb04420126 -->
<!-- inspected device_keyboard 20 light 85e62d8eb36d048707218c34508db3a02294e833b920069d8e08f2806b1091ad -->
<!-- inspected device_keyboard 20 dark 91f32f5ce084b3e80dd974e56f26a58b40e3061e3ae823d32efc17ef116705ae -->
<!-- inspected device_keyboard 24 light 80739d1bfe9ff7a493c93741c3534329f81f2ca33dbd09943d5ea8b80a24e533 -->
<!-- inspected device_keyboard 24 dark 5b09bfa5e82c317ebc62b2a4c2012b00182a13712faf84553eb2f565bd17852b -->
<!-- inspected device_manager 20 light 14df7bf4da50b7b3198a753db438e8dd2871b85d846d4e3f1314ab7825694c74 -->
<!-- inspected device_manager 20 dark 66c28a35aa56158df506e46893e5b4212a7686f3def3cb90214f1dbf66c6e03d -->
<!-- inspected device_manager 24 light aef1cbb9dc6ba25599b4d64a9d9facfedb4f79872e11834f7302874f30529826 -->
<!-- inspected device_manager 24 dark 2261bb024cbecbaec6a6ed24a8a90cd1831f92ddd705625abcefab6059b67ba8 -->
<!-- inspected device_mouse 20 light d3ea8330bb669e4db3f3dc2fa52ce2d14fc175e21daeaccc9735e52f12a286c6 -->
<!-- inspected device_mouse 20 dark c724ab7ef1de5c0d68500f13186edd965b17331b11819526f28ab59990918c12 -->
<!-- inspected device_mouse 24 light 4e7cb892a85150a2f6d614deb920ce58e75cfe7d5f710949dd8ecfc04d6c88d7 -->
<!-- inspected device_mouse 24 dark 94c0fbd7609d2c01ca1653e854556a28a8cc91932e36afb0cb389522b7cd66fe -->
<!-- inspected device_printer 20 light 330bec533fdf14f43cf84b3f971958fc70b777d91126e859eb6fb4354e677661 -->
<!-- inspected device_printer 20 dark 68cddc9a906e1d18cbacebb74c1363cc39b3585193d5398da61178062ed99579 -->
<!-- inspected device_printer 24 light 60023e772662f437db03a3e33072f66c3578e0c58fe9ffa3e3b6e9dfa9be79f1 -->
<!-- inspected device_printer 24 dark 2021a24be537c1a2f9cd6d0ef247b39334f958e3dbcebdd60493f44b2091f18a -->
<!-- inspected device_scanner 20 light 92c270a1feed6ee36e4243a0db0418eecc86b5ce2448a29cb85a95f2a1f32955 -->
<!-- inspected device_scanner 20 dark a2417f8ef09fab0e6d6deab8ebf35f66e7af0d6c4aef818f8d02be60dfa23ca6 -->
<!-- inspected device_scanner 24 light 334f3852436b2cd1e44b782c75e40f52e1124a775c8b4a9ac40bbff8515e7992 -->
<!-- inspected device_scanner 24 dark d741cf78168a4eebb2a65accc05fdf718f329ad8db68753afde4c81256be2bf3 -->
<!-- inspected device_speakers 20 light b67cde7c050f921848050c902a00cd2e4d069efb5f61be67b141fe5eff8c8ade -->
<!-- inspected device_speakers 20 dark a47d6326d3ebd7d12517ca4fbb36511fae4a3dd9e3cd54eb44ce3a50553afdd4 -->
<!-- inspected device_speakers 24 light e428319475d23d2ecf9a51ae7c388204a6610829a2b585a543b52c0b4189cbb0 -->
<!-- inspected device_speakers 24 dark 5ad0dab96fcaf371a75f6d83d7a401dba5f9aaede8efbe741e6b7939f179bc3d -->
<!-- inspected disk_management 20 light d560e5a0f4d049551d5420c2e8e4d4c02a56600f94fc9278803b1188c245eb41 -->
<!-- inspected disk_management 20 dark 538da7e9222168f8e0f7ed425655af2995e175675a48a8e3ee6e165d23282d4e -->
<!-- inspected disk_management 24 light 6552fc8d2293225c423509251e71a35bfa6d40e073e80b756264a3ccd36733bd -->
<!-- inspected disk_management 24 dark aee003f4b86477076703b2d3918f1f47655aefd8e2d07145fadb082bc73e523c -->
<!-- inspected dll_default 20 light 0461dba6dda513eab4bfe627d1018d89e2f5b6cde5ef92d2e360c336f661a21f -->
<!-- inspected dll_default 20 dark 102bf28c0573ee1d97e55cd041547083b02e79e38eece012830538894654aeb1 -->
<!-- inspected dll_default 24 light 15bf5cfb8958c5fc807adce24c3f3b44e587eb8f9f98781ecebeecebd3a1592d -->
<!-- inspected dll_default 24 dark 2cd040e0f0eb3445c1793e1be8da19fc1cdd9b41f7d3b28695b7c8100f110a69 -->
<!-- inspected drive_fixed 20 light f970f7169c9ae540b7cc1b7be20e29de240396d09206bf6a71f28e3daf0264d5 -->
<!-- inspected drive_fixed 20 dark a755de1a86b808ba32f0497768d2550f0b076a146b39afec8234f33a14645d36 -->
<!-- inspected drive_fixed 24 light f5acf907d38d4a84f9df55848851045518090d5629ca7e9636f2fafb73783be3 -->
<!-- inspected drive_fixed 24 dark e8d80bee87509995ef6ae47d375d23280ef44cb2cbaf7901ae46670e4d79448e -->
<!-- inspected drive_network 20 light 092b1076ac397330e23c5143684a042b1e10813c340e25f5e4d30e23ed31f398 -->
<!-- inspected drive_network 20 dark 75f4e0f7d681c2bd6da8e0406a2ed46f0c21e74bbd723ca938210786408c8aaa -->
<!-- inspected drive_network 24 light a11da74615f93ccad0ca174723177156c2ec4816400fd9c428501bbfac87fbc5 -->
<!-- inspected drive_network 24 dark 1728c4ae7589a7c10d9b9571ddfd4c48616860f0f62b2351bbea14f3971ce463 -->
<!-- inspected drive_optical 20 light d2b9b4b76662e2793f8e467a5aa34931f2ec4178c2e843406e6943a6e8d9a369 -->
<!-- inspected drive_optical 20 dark 30cb44b8563e81b791c52cd5392b853392c92b5677e2b90de128a4ca33a42811 -->
<!-- inspected drive_optical 24 light a2f2bfd115cfbd7b7cfde079ef782c09595a96340d69509fa2a6b351390fb894 -->
<!-- inspected drive_optical 24 dark 2a39c1ef8e5fc9e779022789e5a3977c798b93ed51595e0a9e922d0222b21ae0 -->
<!-- inspected drive_removable 20 light 3f30a30791357f90212bea6a6a2ab698575ca79af82c3a8002ecbe75a13e7c7a -->
<!-- inspected drive_removable 20 dark 5df8f97e09c1d0431d74afe4e403bb382b52d4c555b0c1c35159811a01b3724d -->
<!-- inspected drive_removable 24 light 4ede53ebe079a99bbc2959263e7b1081fc98a9d80d679cf65a296eaea1f19fa2 -->
<!-- inspected drive_removable 24 dark 9d77ba811c8e40af6503e097f7e631c08276e1d315b357fd079048856c10a070 -->
<!-- inspected drive_system 20 light 1b142137f0d91599febb767b1ebbd57a278b3e6ee4d7bbeb8f05243740aeec89 -->
<!-- inspected drive_system 20 dark acd4e058f0ff6d664d7f1d56edc4c7698f0e6cc3d247f26cb021ec622ade8bd1 -->
<!-- inspected drive_system 24 light 15869dcfc177966054c15a1f87b1e81fda7c45aa3ef902f083a7fc36d015e9c4 -->
<!-- inspected drive_system 24 dark 757d379e412031922c781f1b29bc372326f3923bc45fb01f18921f36b96e19b8 -->
<!-- inspected event_viewer 20 light 4f7e1aa816b728a3ed0d1d1e9a4e48b80499e8bd4be2aa25e23fcadde8f051e0 -->
<!-- inspected event_viewer 20 dark f4a778388eaf46c357500a07e5700074f0b9a5e76dc859fea1d4b1bdf9b8bd20 -->
<!-- inspected event_viewer 24 light 1c4e2658faff9d9c2e4ecefad1c80a73a092211ba67b3bb3322f9c690d1fe39f -->
<!-- inspected event_viewer 24 dark 575994099e8a82c635a40224cbbd728bb305c9404a4952cc1df026cb24fbea6a -->
<!-- inspected exe_default 20 light 8b7881d7a365c9527dbeb0eea1d863b6a9282ecaff5c47d9bddd4ea6a325fd5a -->
<!-- inspected exe_default 20 dark 18904cd79f5e47990b5de4b6aac7ee4f713121c2bfae4744ba6682ec9ab21df9 -->
<!-- inspected exe_default 24 light 8a8fb79b5b33b8598e2c626f11602e119edfba69e16d4d05617c02dd02e9b874 -->
<!-- inspected exe_default 24 dark 59349145cabe69b144957e88d9fec64c262787122e2066a7c379f940a5bdf689 -->
<!-- inspected file_archive 20 light c424acccc3d8eea81b0c5f22da3688f72d685f3827ff5df24eb138cd480564e8 -->
<!-- inspected file_archive 20 dark 700022d52515d8a9fdf537481f00662625b8cffe4090ddd15caddaa322f7736a -->
<!-- inspected file_archive 24 light 5755d7f29f066e0712a87c4d2ac09327aa84bf8257ff5f8d2f676785f22fdc82 -->
<!-- inspected file_archive 24 dark e9b0e21dbdbfb04e5de329e11dc892d477417b640421316e2f3cfb08f75fe48f -->
<!-- inspected file_audio 20 light 2bde607564e2c8a60a5e1167ea6b953dbe9497e49488f9015b3103b095fb973c -->
<!-- inspected file_audio 20 dark 3377e962304d01b9e34e7411bbefac5d293aade2798dad30fae5473bbec6942b -->
<!-- inspected file_audio 24 light 45a061aac28627dfb7f3bbffdb0bfe4154808c8cbafe56b376c36bf62e670a5c -->
<!-- inspected file_audio 24 dark 43e923e6f4cfefb54465cdebfa8d6dd96a82fe8f81c16f8e9587e8417f36301c -->
<!-- inspected file_calendar 20 light 40949042af4334116746111195801b7a5429f4a75fa1b95bb5664a2fed3f6e96 -->
<!-- inspected file_calendar 20 dark 9dd5738fe1953ea27a43f6cc5bbf01bfa1fbbb43f6e0675aa1186ae0d8e0eb16 -->
<!-- inspected file_calendar 24 light 19919e03370c4da0314ec37bce50e6bc55b4eeaf5a74d05b001a4114bb8c1c2f -->
<!-- inspected file_calendar 24 dark 3dd9c889cc7651dfd7b1a19c1662f5da599ae24ce560ddb78c604b074a865031 -->
<!-- inspected file_code 20 light 084d0f598d2181d87535156444c6fb6601a8673b863fcd67a5c035d28f4b4687 -->
<!-- inspected file_code 20 dark 9c093b6650c7bab2368ab479d9b4d40a2da1490eae33f83fd3707e2ede0f2b39 -->
<!-- inspected file_code 24 light 0d32373024456025269aee9da0adb6f71431831db1b5a2d1dafd179e90ef603d -->
<!-- inspected file_code 24 dark 188186618d8f08489d132bfd11119eec980a9a3316d1623bcf9768ed32107265 -->
<!-- inspected file_default 20 light 29584bc2596df3972dd7e8bad9803f7317af95c4822da9436f58ead79ff685dc -->
<!-- inspected file_default 20 dark a07c499bdea4758663867bfb34d95b7f4d4f13e9242fb2774fdd360df18d4bda -->
<!-- inspected file_default 24 light d799fad7f1b6259746939f5bf2b644d8473eb254a09264722e9bcc8cce90e5d7 -->
<!-- inspected file_default 24 dark 5d8d067f2cddb98c9ee17ac4f773adc25c8c332154f2616c2590df7ac5c7991e -->
<!-- inspected file_disk_image 20 light 8f186d8501dae33df2dc91430d834f497c08cf96a760d7bd46d1cc0be940c6c7 -->
<!-- inspected file_disk_image 20 dark bcc0c64f7207a7cff03641c34bd05af178295731d903b1ced08d958194052a96 -->
<!-- inspected file_disk_image 24 light 89b59c976e3e07c9517a08e4bbbe8828f0bc6d47029dabed4d675ce035104db1 -->
<!-- inspected file_disk_image 24 dark af746e97cd9d4dea3c688a4b8488d963e8dd6100742606af035c607386de3593 -->
<!-- inspected file_document 20 light fd25ad9dcca5a13c931b4868b67a7117dcd24f576730550ffbf2a4f598d3b650 -->
<!-- inspected file_document 20 dark 0f1672964d8c3b7bdc067b360b20d0955dda8e1f280e71febd000072dc6b64a2 -->
<!-- inspected file_document 24 light 115013c9b3b5588f168fff5461a432aace54a7e562eea4efc10393bce182deb6 -->
<!-- inspected file_document 24 dark b7a962a87bb3c40827064611b803d3e17978dcb66ccbd3f2d3aa9470bbe21bbd -->
<!-- inspected file_email 20 light 25c41aa4486a276b3351de6b670aad784d89c6108d59a58ce2f74d3af36747f1 -->
<!-- inspected file_email 20 dark d8ac252c70e2c57873cecda55d8100228874b5d7320134fc635fc318cffb0d4f -->
<!-- inspected file_email 24 light b944cbf7a058b161af7d7d8cdbae423823e9d79bba08d589c7eeb950dd1e1736 -->
<!-- inspected file_email 24 dark 287812570663cd42b9bc0b57fe931f654b6c91fc0c63e57c01272589ef616de5 -->
<!-- inspected file_explorer 20 light d2ed4f6c13eacebca211d57077c1bd71143b65b3479cf203f100e37e36d1a50a -->
<!-- inspected file_explorer 20 dark 4b235e251e4a21a2242dadcce6fc3e9b55755e3e7159f3ca7f34fc283b235670 -->
<!-- inspected file_explorer 24 light 5c7b8f78704533856ca2532bd05659eb09968dfe2ea66d406b063c9db774fdf7 -->
<!-- inspected file_explorer 24 dark 294333085eb8c4176fb44116dcd646d942c64b5cf21d17139209b964cc74e648 -->
<!-- inspected file_font 20 light e878ef9385dc363238564019f02b9808a79c8dd36966a60437ddc6ffa1a44024 -->
<!-- inspected file_font 20 dark 1a75c77c8cfed4d4a5904281d7c27083679f59a684bebb6c707bda82c47cb71d -->
<!-- inspected file_font 24 light f55c2dac7ae62129f1f16030b8be05365daf97d216a47297d19b8b0040b180f3 -->
<!-- inspected file_font 24 dark 068482f62c0d8747441f791b6535e24bcdf97baa1c5e37c795556436911d3660 -->
<!-- inspected file_image 20 light df999aa101273600e51ce5700109e068fc3ef9d1699440a4b6cb8ed0bf6a6483 -->
<!-- inspected file_image 20 dark 1ede6b5a0f0d71adffb1cee95f77f204276a20a1343bda9ae96b34fa374343c1 -->
<!-- inspected file_image 24 light af48faff103bf70e77dea8dbf2d15cf39afcd3640015df2d4683a3e385feef31 -->
<!-- inspected file_image 24 dark cb9480ebcee53f93a3133a61751f8bf6457683a2595fc9f5d4baf55259c32f7c -->
<!-- inspected file_package 20 light 06aa321f819eaf6c9e332a9bbc2bc4aad105d0d95983391d4076b1856fbb727e -->
<!-- inspected file_package 20 dark cd19e9c34e3ba7e36d3b444aa6339a734605d3a08ed7796959443f46a7fe5cf4 -->
<!-- inspected file_package 24 light 72aad4979743c96b961a630fcfdcf5cd82e3b3d3581b618ad602ca7731e1ba8d -->
<!-- inspected file_package 24 dark fe54486bbb2333714a9fda1ea33fdae1ab81c8927a4970538594c869ded2e8d3 -->
<!-- inspected file_pdf 20 light 7111521197a0ae7314637fa56799ef4a67ae53d06409e5db7ada524fcc7a8583 -->
<!-- inspected file_pdf 20 dark 1563a428808ae9e7a92182e8c1a7f6e7155513a0ee5a8858692e1402d29653f2 -->
<!-- inspected file_pdf 24 light e7bd9c02f74da4621567118c4f28cadd0e3351eb14f4a12889de21184ff2b68e -->
<!-- inspected file_pdf 24 dark f780be84ceca933ee1b7d8af95bb1706871c6307405b3b824ccb83aa99082d7f -->
<!-- inspected file_recovery 20 light 3a01af05110e575346e6681fd21c23441c789880983524ff4262cf6d6718b011 -->
<!-- inspected file_recovery 20 dark 6b304e2132030172290e5282f48f705957a2b8f1fa651d4dbcdb6729d17d0f8e -->
<!-- inspected file_recovery 24 light 46c5cfb6494b8152dd454c8da1f6e96b8bb06fade63063fb473a06cd11934af4 -->
<!-- inspected file_recovery 24 dark 884e103fd3009dd291d0361ecbb067e35f4e8c3d301794fa41f5efa109082841 -->
<!-- inspected file_video 20 light b4ca8da6b596e851a8b26bc8c6309ca20ee3f14b76b4f2d29aef07619bb8140e -->
<!-- inspected file_video 20 dark c2a6b4717ef8b9b564ece274b97ddf6ee59255dbcac9abb7dcf5aa7ea53d5a6f -->
<!-- inspected file_video 24 light f0a641339a54ccc948b1dbf6ad7fdb0cea9572a2a5cd06244fa04cf15b747b4b -->
<!-- inspected file_video 24 dark 3d5d17e018e5216d137ba6ae955aafe0fe80f4e8a7856d2334a5483d42513d31 -->
<!-- inspected folder_closed 20 light db934171cc66bd5b57215a05a5547456c893f7d5541b4922918ef1981e24f0d8 -->
<!-- inspected folder_closed 20 dark 14b4aa8f94730c2a6cc25525e9fc557c0f55f99d3a4be1a87c11091818f981dd -->
<!-- inspected folder_closed 24 light 9062ea27a1e882849279c7f92e251a1065d6b98f2f69c8166517a4daeac5340f -->
<!-- inspected folder_closed 24 dark db96e7934e8ece581df5de1f6c8adc6ad779efe8a8566bee7e09c5a481f86f6f -->
<!-- inspected folder_desktop 20 light bd69d8dd85757509e5841c7f2857fc3a20b4ee0298d48cde848e1bed84f601c1 -->
<!-- inspected folder_desktop 20 dark f7099ae173c5cb8de7cb78b94f124e6949335399887339581266a370e8a5635b -->
<!-- inspected folder_desktop 24 light 0227544a37f002190286479f8fcc3808fede5626680e427e9a55eaf1071a90a4 -->
<!-- inspected folder_desktop 24 dark 610d089837568c81dac0f34d429914dafc1090ff28b91f03bc4d9f92dd81f95e -->
<!-- inspected folder_documents 20 light 03eca5735fcf00f422083f35d0474e952a442b2ffc2c6939268c514b05ac8e32 -->
<!-- inspected folder_documents 20 dark 183b04c26a44e2d2865070f5e3232bfa4067f6fb320d380c822684f472e12586 -->
<!-- inspected folder_documents 24 light e82d48eb908cefb1ff39be252f65222eb152b9d22e671f4a3d32582f901d17b8 -->
<!-- inspected folder_documents 24 dark 2ade9e7decc5b10d262b83afbea099b3851581d9838efa17babd337c2bd6a419 -->
<!-- inspected folder_downloads 20 light 5973bda59799d7cac20169d8a57645aafc488dcf4334a4344b26167ea9d0c1ae -->
<!-- inspected folder_downloads 20 dark 9116818478785b9b53289bb00b2b32c13abf52a225cba9bb734302a77548743f -->
<!-- inspected folder_downloads 24 light eb04776f4ef1f03aa6ea9a3f683b1fbb35b7511a0cf680bda2f4d55979c616e8 -->
<!-- inspected folder_downloads 24 dark 67aa0599b1bb4d42ce63585a41214a7e5fc59865596915248d95a6ca3e23f59f -->
<!-- inspected folder_libraries 20 light eb0820807ccd008c13f30e70822a82a1f903ecb8ada38f8cb21e11cdd5f43130 -->
<!-- inspected folder_libraries 20 dark 1a4656e0916d44701fe925ee25c4f828982accbc701776ef346817f9ad50c461 -->
<!-- inspected folder_libraries 24 light 69c9e183775bbebf075357a520d78a1fe4fc29d40eebe3c5ce101cebeda6f5b9 -->
<!-- inspected folder_libraries 24 dark 3e026d8a94091c656d6f3725d2e068839927399db45272d77d95a5dbd3458e25 -->
<!-- inspected folder_music 20 light 7ba757fc1339f7e05a8d85026e90c1340782dfa0fff9b5028d9b82a6a895b234 -->
<!-- inspected folder_music 20 dark 919de7962996ea4da44dbf0d4db2ee1f0022120c4bada4bfd9089403ad332cf9 -->
<!-- inspected folder_music 24 light 35bedffc30238d4aee487984cf1c7e70fb56b82dca17e269862a88905bd1a29b -->
<!-- inspected folder_music 24 dark 6340365f9cac8a81b326a40c702e083e26b7fe741ac673e02beb2bd7b1368658 -->
<!-- inspected folder_open 20 light f8f528bdf5bad6c3dd38271515d0828343c0fd2d0b758916f5a698adb714a01f -->
<!-- inspected folder_open 20 dark dc3ab053a30057f63b773f68e357d8fb3a2da9cd0292d229bea37fe6693b40f1 -->
<!-- inspected folder_open 24 light 8aa04d78037a0c1a78aeeef7a91886a736fda999bee8bc849925b2aade03c0d5 -->
<!-- inspected folder_open 24 dark 879106ca526b5d1b5cc18b24c192ec5521e75487a606549031b730dfc882421a -->
<!-- inspected folder_pictures 20 light 535350a2f2098665cec359668fa9752a50eb265a6f47c5da4eda31305a631776 -->
<!-- inspected folder_pictures 20 dark f012182dd37cf31ef4e4139a9a34bd22e220bf3456979af90c9ef42d713addc2 -->
<!-- inspected folder_pictures 24 light aed3921c1471b453562db13f5e9abaa827a678c005bc27a076326ddecb48d127 -->
<!-- inspected folder_pictures 24 dark 1fde993b1d9f2f9d717632c36069e740291724e197d31a25b021bc7bb330481f -->
<!-- inspected folder_screenshots 20 light d2b887fe2addb8acacecbd1338b71ac61581d46b98c1d7f02bd8a4c97bbfadf1 -->
<!-- inspected folder_screenshots 20 dark 4682253fa9c303b93f5ced6549405bc1f21ec3f506f2e8fd7a4966ba238db2ad -->
<!-- inspected folder_screenshots 24 light dae2527b0ba907a04d54d8dc070c1eecf7efb65a4886c2551f9cba4e77bb6047 -->
<!-- inspected folder_screenshots 24 dark 3d00c4c61dc54519c099772d25eb367ec652ddea8d41f93367ac7b694945fb3a -->
<!-- inspected folder_videos 20 light 05a73083942ada92631fa35b988ab383ed9c9cf7123d2544620086b41158c516 -->
<!-- inspected folder_videos 20 dark 2735f08a01eb03b86fc9f891448f2293f9a97bf62a57ca7a806605cf780e9004 -->
<!-- inspected folder_videos 24 light d3cdd07bfc950ffd2f3d507381d128e401008ab3508433c3d98253e9b17508d7 -->
<!-- inspected folder_videos 24 dark 1975179c19758e920bb532205a796f5adcb4c6c9d722948933310d808ff0802b -->
<!-- inspected gallery 20 light b15fcd6c881734fc5ba8188b3d9bae6f2e43bc92bfe15810f5c333ed189c862b -->
<!-- inspected gallery 20 dark 53756d58eb4e56540e7f61eb0232c894f6c0e20da733d31f2c2a818b5ac40050 -->
<!-- inspected gallery 24 light f450d895e95379d0bc7219dfa93e9c962f9792fbde156752ccdc2ad9846a758f -->
<!-- inspected gallery 24 dark eb7abba1b9ce1bfff36932b3888c9322cc994124b35bc68eebc5632d22d5f8b1 -->
<!-- inspected home 20 light 28d0cc41a7da7fda71b5390a1efb560d6ee21a27dbda0d7488f182a374bce1bd -->
<!-- inspected home 20 dark 0a6a946cda6a63384520ea775fc11b2d9589c92f10b3068143abe74df14a46dd -->
<!-- inspected home 24 light 47de7d56d3acb22cae8e7029100ce06a405f112b78cbfe8bae6b7d9ba008fc44 -->
<!-- inspected home 24 dark f69ccc01e597f937e61a21402542c1b1971099da684bf3cfaf6bf8e3b722c08a -->
<!-- inspected installer 20 light 3a00d434971374371c77227f064bc7236a4a2a45330bf9259038dcc1f03b58a9 -->
<!-- inspected installer 20 dark 861569ee77e237055f35e2e9268b15758e468151e893a70fdc532061bbad2eec -->
<!-- inspected installer 24 light 98d14973f9f679fabb978ee616abfcb7cb07372794b043d31e2aaebd882a184c -->
<!-- inspected installer 24 dark 306783e1f8a1031ac19265aa2b1ff4f8a9c6bc2f1b1e4903c0fb0856e380acac -->
<!-- inspected live_captions 20 light af8d54124e32358b5c68f856a471341414165cdab87fee6da7e0170250eafaa8 -->
<!-- inspected live_captions 20 dark 5a1841224f0043a89316ca034968b933af9da3f3bca45a8f94aa030da2299bcd -->
<!-- inspected live_captions 24 light 7338f085e4e9779e052c41a7a470876effe0c9412708e2224c4356da2adcc290 -->
<!-- inspected live_captions 24 dark 242d02afc66dab8521f7c97cc099c8d3cdd3092ec0240b0afbf34110ed0eab03 -->
<!-- inspected narrator 20 light 8f7a00829c4b39488a8bc787ebf3a68b2839e996d63ef93565973459821104a5 -->
<!-- inspected narrator 20 dark 59e3194bcc206a12972322da509ac0d329d566682eab30cae6c0106f32f5620f -->
<!-- inspected narrator 24 light c6ae2923d41457914abf9f04c60c6bdbd74215e81f4fc385a6796d9edd7d13de -->
<!-- inspected narrator 24 dark 3224acddb158a22216a323c79f1a1a4e494529f27f5e9ae07756ba53f419c065 -->
<!-- inspected network 20 light 120b01d1036f4ea9a875e40d9ccb1bab68d26aac7606207a9f0b4722d0be052d -->
<!-- inspected network 20 dark b6c372456f484d51b79ccfb346edd731afcfcce54b2d3ee52b0c9deaa1dc2e59 -->
<!-- inspected network 24 light 6f7c73bda66118aefe0e6c4faa30e3289df4aa183a57879b6bc2db843680b4a7 -->
<!-- inspected network 24 dark 27b18758443a1f717f8eec60be3d421924cbe6ed6ad4b557f8da58293847638e -->
<!-- inspected network_computer 20 light a81024ce0e24c61e64eaaac4d16f94d277bd5045011e65bc8d807bb274dc4e86 -->
<!-- inspected network_computer 20 dark 2d5e45a74d907769c31f31ccc2fc3ff9abdb59351f1cff4cf90a78a1473bfd82 -->
<!-- inspected network_computer 24 light 8af16f921994eaf02e9fe0819384e054d90ae38457b33d90fcb5b7016890c32d -->
<!-- inspected network_computer 24 dark 5482eae2d6dec20b0a040507fa1d4ffba7377d826867bb5f1b3a7c0fb2a5c62b -->
<!-- inspected network_share 20 light 0b8152c36d75d4661078725b698702a014bf3d5a452f26f15774602408f20c9d -->
<!-- inspected network_share 20 dark 41af663f1595267cf66de4a595cfb2ad771bd60a80932b1df82f8d6e1e59886b -->
<!-- inspected network_share 24 light 37eb36d5495249cf2d82333ea58112b245784ebc27a0cc5bd8a12e0bbc24d6a3 -->
<!-- inspected network_share 24 dark 3c79fbaab5710088606a9615411ababe52e11f99b696dcf8ff265c2b96a77c0e -->
<!-- inspected obbrowse 20 light 2f5ad4c8c800604e4f3c411e8f9c636a88e3376d902ecf244f6054f065c5f9f0 -->
<!-- inspected obbrowse 20 dark 01f2d035b34ac1b85ffeb4d88cc08117554ade88d8aed37ebc209d3b72ac143c -->
<!-- inspected obbrowse 24 light 446c2a0b6bf007eb18a0b53885087d3b793dc292d1ab3ce668db053db47aa566 -->
<!-- inspected obbrowse 24 dark e850156a4e57ac44432abbf72292dd32c94c8eadfe3777cc64c2cba754384fed -->
<!-- inspected optimize_drives 20 light 96f832cf38ffdf2e18fed4886814175469d32be8b540287b17518294bb333a17 -->
<!-- inspected optimize_drives 20 dark 538837c119278afbbd99ac376ff3285fb294061b2c5b7798e286725225c9b86b -->
<!-- inspected optimize_drives 24 light 8ec1d0550b5a388be3fdf3c395d59a9e43565dc2fb18ecc3faf25bd50c30a08d -->
<!-- inspected optimize_drives 24 dark 048f3a78642812b29dcf154ac5a2a340045a0b3fb75f895a5259b0aa1366bc3c -->
<!-- inspected recycle_bin_empty 20 light 5ac90a65f05b7d9494138fcb98491bdc64865bfae8cb852823057e53430218fd -->
<!-- inspected recycle_bin_empty 20 dark 8cc0fd8e445681436269199406ecd7de2045c8e688b760844615132c5600d4f2 -->
<!-- inspected recycle_bin_empty 24 light 10e06c0a3c134d8c47255bfda51bc757298aea18b0fc2da211baea2eff161b81 -->
<!-- inspected recycle_bin_empty 24 dark 62b26004278f279ef68fcb3011d8677a2bb23fb54fe531410d2562b95d17a313 -->
<!-- inspected recycle_bin_full 20 light 02a7da1723087226ad6aafd6e385170afb5bd1f3df192c2a9f6c8548aae40da6 -->
<!-- inspected recycle_bin_full 20 dark eaa961f1702624ab066955528033e77a56678f1455fecfbfcb410b8775f5220c -->
<!-- inspected recycle_bin_full 24 light e4a6dc7bac387646f0928adecdab77451a11228ed59831a1fdc1cd43f5388abf -->
<!-- inspected recycle_bin_full 24 dark 06c7f42d68248004060caa9a5ba0c6cc310d2bebba99261d3cb693b6d6e8509f -->
<!-- inspected registry_editor 20 light 9d1fee80981f0d24dae32fc63bfdd185f11f068c7f8ef92f540c1c884bdf6aa3 -->
<!-- inspected registry_editor 20 dark cacb407f37332a73df2d3940a5365dadd228279f16851408fed80a8a4ad41271 -->
<!-- inspected registry_editor 24 light e10f345bd342b7654b9c6a1fa32f800192f3cf6dc136ff7eb9910ed4f6b43810 -->
<!-- inspected registry_editor 24 dark 2143ec58a2414d4d3f397337c8789256e946cf15f64c5606559741b2d05e2182 -->
<!-- inspected resource_monitor 20 light 34ace9000bad165fddbf300aa0649bfb93396d0bacf902e896658eb100807a2f -->
<!-- inspected resource_monitor 20 dark b096323c0d5813d0745418e6c29a498878c8f148bc3f463ecaf039836fab4f11 -->
<!-- inspected resource_monitor 24 light 33a872e4e0113d316fdb0367e0ea58b4f6bd037f03b7da7685a832eb816a9e8c -->
<!-- inspected resource_monitor 24 dark 4c5a51516deaedda4d7e6cd87be946e594fe4711d699a6e47d878e66cc539bd7 -->
<!-- inspected security 20 light e5e26530c9f10191872bc5d9e3428ef4cd55ae7f83687663f9cf0b1f7bb51354 -->
<!-- inspected security 20 dark 1e3f0c06ba89ee0665f221fd4165e92dd5bed427e9399150bc644a0b93f34bf1 -->
<!-- inspected security 24 light f67db31bb460a4e149cba3a0324cbfc8060809ec07f47ab57aae9246421ed6ff -->
<!-- inspected security 24 dark 4e9935d32940ad4745810acc180449d62d7908fb63aa42c4a75413fa5e9e4652 -->
<!-- inspected services 20 light 39e631206945ddf238bd87db3350c9f0db85d9a1ab83edae4131e9fc49a128cc -->
<!-- inspected services 20 dark 067d18556d128bd34ed74714e9bd500d638f4cb1494c571ced1951a2c5d400f4 -->
<!-- inspected services 24 light 52aa405889b8d60b0cb654d7456c63bcb033bc5f0761084a1fade4abff78bfb7 -->
<!-- inspected services 24 dark 8567248953fa431b7fb2158ecd1755e03064aad53c9cee03c1b0753c96469764 -->
<!-- inspected settings 20 light a9f8b2e0e158763eb190da39ad3f9db47c7474a6fdc0c146a259d86e9c889dcb -->
<!-- inspected settings 20 dark d9a09548a47337c7aac5c3ff7abf6cffae490c293ac8ec6197d6d7219f63943b -->
<!-- inspected settings 24 light 7296c4223179db63770bf259093bca9530b6ef7a06c8d0811d446957c46a8362 -->
<!-- inspected settings 24 dark 1e4958817b49c0e4353356f4de39aab449dfc9d73b3f6c57a0694ef5feb904cb -->
<!-- inspected settings_accessibility 20 light d4d2770c71ac1146b1d9f1483eea0cc5b72e3ccbc20da755e6d52b6336cd8afe -->
<!-- inspected settings_accessibility 20 dark 054a97845ac2d509cb33861c0a987930a7f8d340fd9171b9e13c0fb6df0bcb70 -->
<!-- inspected settings_accessibility 24 light 28242d6317c683f3167d48afd32287f23e04060eaa520b9c66b059a0b139375f -->
<!-- inspected settings_accessibility 24 dark dab47315190cf875a06e0013279fd3c15a7aa6f0660da6b6cb2ad4b35245d584 -->
<!-- inspected settings_accounts 20 light ff050c4b78fce3e31c103eb212a7ade4c91c359d4cefdee3b8aca57304763cfe -->
<!-- inspected settings_accounts 20 dark 9abdf98d21e465b098cd966462ce86373310875a3a2f6126f4a1e5c50f4da998 -->
<!-- inspected settings_accounts 24 light f7c14d87eb10afb81d7c92b8e8371712ae1fe46889703a16a97654c37dac233a -->
<!-- inspected settings_accounts 24 dark e473146fb49a9be38185c50fc4cf7b5acfe8f8ad1318dd74e6cc4a24bfe25dbc -->
<!-- inspected settings_apps 20 light 2980ec5fb8579e0365064cb2cf142b6968689ac6f24e895ea68cd4d6127cac7e -->
<!-- inspected settings_apps 20 dark 020f4e8d065523009906eee4afbcfe45afd5dbb817a80d30ce84da0c4d2ce16f -->
<!-- inspected settings_apps 24 light cd6258da23f7dbdeaecd4392f166b07d1c587337aa8b8a08d38ca7e769eda228 -->
<!-- inspected settings_apps 24 dark 3150beecfa5d95505d4802b19901679165c9d144b65a3ea8b6e3b43fd769ad6d -->
<!-- inspected settings_devices 20 light 0d48a23c152e729882d6e995fa19a7c7a2334deeaa1d3cfa1388f11d1ba4670d -->
<!-- inspected settings_devices 20 dark 0bd9d0df110be6d61291c93f196acb66d4629f45bcb985bd7d92c36164c44cba -->
<!-- inspected settings_devices 24 light 87bf8610f6d40cfe67af961f26617e5417b97d01613e95edc5f170a2c8ea64a9 -->
<!-- inspected settings_devices 24 dark 26dfecc5d7c8866e730fe9e10db18b6095569b673641f08ad7488d19ed43b5eb -->
<!-- inspected settings_gaming 20 light 34d37f6cb01d69c3ceb54570c8475b9c68b9e583c9bc9e2e05d54ae948accdcd -->
<!-- inspected settings_gaming 20 dark dbc6a3db06023c994d47642a57f517c4e774d77c5497cd38e2bc4ae70c846050 -->
<!-- inspected settings_gaming 24 light 214cd1139f70c46d27bce23cc1d2a3ba258b5cc568ca21c5f60221dd00dfa79b -->
<!-- inspected settings_gaming 24 dark 5bbbe3b25a769e7bdc666e0e199210db5858aed378147be5dccc0a6651768977 -->
<!-- inspected settings_network 20 light c91c540443aa168c35821fde28d17684e7270f0a53e753dcf0374b52f14fc535 -->
<!-- inspected settings_network 20 dark fc81039341f047a1d538e919879f6ee72b6a41dc81202ac707430c8877335af8 -->
<!-- inspected settings_network 24 light d41207f41c432a8f4062d1b2b653d7fdf2fc1b58ccca728e7b6947f9ccf593e7 -->
<!-- inspected settings_network 24 dark 75935710fd3d3ccb96d6b54a0e3b7087d6c6dc43e9bac4182b5e2c54545cbc44 -->
<!-- inspected settings_personalization 20 light daf5e5d3dee746da8b1d6f2236b4926a97ea8ef8651a5debb7022f77def4dadb -->
<!-- inspected settings_personalization 20 dark 7933bdb1ecd40ac04d9dedea4980a3dedf550a14fd91211655ae5f08e7a8e264 -->
<!-- inspected settings_personalization 24 light 0a51adabf1a70674d1e5d2543127bf50b77569ce161dd5fe1e733f4b7c759ae9 -->
<!-- inspected settings_personalization 24 dark 5b431c8050e8713846f2206dd53d5897e31b383d7b5310ab357d76cfbf48b952 -->
<!-- inspected settings_privacy_security 20 light 0e9fa7682b9809871407f61fdaab134cca0a69a269b3538b86aba3b6ae589c15 -->
<!-- inspected settings_privacy_security 20 dark 10f25435491d47bb533a86a709a374cbf1df748f62ca4c208152b3ef4a7d6822 -->
<!-- inspected settings_privacy_security 24 light 3686e7f9f96061bee4be15e441c0affb45a360b3ecea9cc84ee67d74483a30d7 -->
<!-- inspected settings_privacy_security 24 dark 5254d4d975a14e5dd6262a4f0c6e14f8cbe8a0b2b17441a8f4ed00be8baefa87 -->
<!-- inspected settings_system 20 light eae834444bcea5b06bc380095bb02fa5fc201a9b230343ba1ee1b6dcb1582abb -->
<!-- inspected settings_system 20 dark 3a1a70a2cd87903161df6befe629a6f1aa57f76e2ad9c264b7f0d29237e8b33e -->
<!-- inspected settings_system 24 light d914b29b7ace2f5550330f4221da02ef716087eeb3b63a7a088667d8686b8447 -->
<!-- inspected settings_system 24 dark ea0fb4436d2cc8d450c4b588f07942bdc26e6fc7440f938f75a2d7e7b74dc561 -->
<!-- inspected settings_time_language 20 light 6a3d4fcbdeaf4c998c22f959a3ca8f0379931eaeda99de9ea011f4f21527131e -->
<!-- inspected settings_time_language 20 dark fec2be34819bee0b1086578df5bcbe6f87cff87c13a1b41d58c3085687650503 -->
<!-- inspected settings_time_language 24 light 525e73b29bd7bd51778254baec32a90015d5acb6432ff3fea67124ee4184144d -->
<!-- inspected settings_time_language 24 dark 62e29486b341cfc94a9d0e7e4487b27edf26bf040f55accb52fee953284d8742 -->
<!-- inspected settings_update 20 light fc5b3c3f6d6b861805ceb0dc08e60021c5233308a6883b6a66a21bcecd8072d6 -->
<!-- inspected settings_update 20 dark ce44eaff0a568f846c808ae12bb20329ef79ccc29860e9b05c3110f9f54def79 -->
<!-- inspected settings_update 24 light ffe1ce12214af818b64c8676eebcc9c4a5f60c50b17d33b25a58217049369f3e -->
<!-- inspected settings_update 24 dark c0720c98f8df40da2f26bb8e7db53acadac3c57a42aea446cb28d6acb804a5e7 -->
<!-- inspected snapshot_manager 20 light bd46b22f3e2069f0ca63ee59a79d43fec86854800493e955379a2ebf05eceeba -->
<!-- inspected snapshot_manager 20 dark 9a75477e5147865f63ebfd27f56814bc3d54dd3b3ddafddcac7d474f19fcec31 -->
<!-- inspected snapshot_manager 24 light cd5d29905dab09c4cfc401c007a8a9d3f1d79744576dcb44ebb6521d77fa27b2 -->
<!-- inspected snapshot_manager 24 dark 8c89f25c87ee72a745635de21113f313fcd9d94968e739a79cd19a251b55ce60 -->
<!-- inspected start 20 light 99d093cf370abe14027eb7a99eb05fb0fc6d93097078e8c308ce32574ed60b38 -->
<!-- inspected start 20 dark ba4874d65e4e18ee1c94088ce93ae65b74f115150251163f73d9bde10c174075 -->
<!-- inspected start 24 light 6cbab28031740af6572dd9ab3981a57abda231f26917e9eda0d94523dc5d29d1 -->
<!-- inspected start 24 dark 529a293304bd8e8f1fca8b2b8bf2ce26e02b5ae6203279dbfad11be6ae13b749 -->
<!-- inspected store 20 light de45e49bdbd7e89cf22b9d91421b7199163390a2faa71bac527dd6a164cfb817 -->
<!-- inspected store 20 dark 0bc5cd85c041283872655f57c0a50a951da3030ea5a2d88801c765f6dd9bdad7 -->
<!-- inspected store 24 light 596ea658a74685608b8db2f4f5f191bdf8dc4e0cb19b507aaf3bf312dc61a5cf -->
<!-- inspected store 24 dark f29efef72b95ca88e7bf02578e277222a25787e600474b01c1b5a686242c9e1f -->
<!-- inspected system_information 20 light e77017f1d6faf8d722cee7ddb2d3cd3c8c9cb6e7345687f6c64880a6cddea30c -->
<!-- inspected system_information 20 dark 0806237acd3e1ac8b99432fcf8a0201384428ba76ceebd4b845567baab261160 -->
<!-- inspected system_information 24 light a7a83acf91e0fbf439dcd7eed469683774d8b9747514c08f7b9c20c887a5834a -->
<!-- inspected system_information 24 dark b65bc1c7dba93c97e7ca5a2492cbcae262e809c1f5ff6767fe8cc32f934461d3 -->
<!-- inspected task_manager 20 light 9d6793165b9ae45685358d3d55ba50d2ad471d7946903a3a36e488af94539e23 -->
<!-- inspected task_manager 20 dark d59d3331fbd443c9803ede0a161e443fcdf95f7abdaba8076b22f3cd48dea6e6 -->
<!-- inspected task_manager 24 light b6fed6d448c2b0de87b949415c80eacf7ed1cfa10bb58907df9bc2b3aeb719c7 -->
<!-- inspected task_manager 24 dark fe6126570318a50a956efb75f7aed00a72cb29b397572e083797abe4c3cc3127 -->
<!-- inspected task_scheduler 20 light fcc4fb73a402036266542b0c536d55484220e702ef9f8e36a838a0ff161ee99f -->
<!-- inspected task_scheduler 20 dark 9cc8126b13b28229eb55e178f44d48a9f78974e0b4f16a9c20077d58b7636820 -->
<!-- inspected task_scheduler 24 light a5ea7ed3baf5e5ea101cab156cb61d24aecb67c5784705735baff38dd29d0542 -->
<!-- inspected task_scheduler 24 dark 8dd0bf29798c1ce39ae1ba3bf24abe06a9bdb065c13617f808bf973cc21203bc -->
<!-- inspected terminal 20 light 392138d4694578e3ba6fb6a0a1717a4c424fe2a5f9d00ed93adec9b756f47fa9 -->
<!-- inspected terminal 20 dark 0b4d1aa5763274f92f98295a9a5578f90558c4d5c89bdccfecf43abab8a48d93 -->
<!-- inspected terminal 24 light a5f7d16e4db6977420ba1ff7d9ecff06cf6c1e3cccdacd94c528f0ba57ef60b7 -->
<!-- inspected terminal 24 dark c4076377eaf7fb767ca70cc99f145635b5c9c115a1240228b9e324486e692369 -->
<!-- inspected text_file 20 light c056bb67d4f741ba862cd283053c71a6d57483d37c4d22beeb6e1b51788c57ee -->
<!-- inspected text_file 20 dark 367803fcb33ed9b96343df54ceaa685bb86cb1f34e15efb019e63d5a78bfa077 -->
<!-- inspected text_file 24 light 2936b055b1e4204e20878caa024e12e35c46f324f02f5f9eaf5baedd143b159d -->
<!-- inspected text_file 24 dark df3347616f23f015ec3b190bb5a5fc1684210e2b7d75d67ae1b2c6c48eb43b8e -->
<!-- inspected user_avatar_default 20 light 557abb3a2e56cf08d7f6328dd8f921b3f2d8daabac70158257bd507f8e74cacd -->
<!-- inspected user_avatar_default 20 dark 4efb725c7dd2ad9dd72f46a531e2a5dce215bbbdf13781dc6cb29b996c8df7b2 -->
<!-- inspected user_avatar_default 24 light e4a35f23ac2c96af1eaff75fe31e3f01b26077797b798a4789ae9cd3f592d3ff -->
<!-- inspected user_avatar_default 24 dark 7fcdf44fb07b0e426d30cfb545ce73fb248e3a7c59d89863d5703510ae7deed3 -->
<!-- inspected user_folder 20 light 013ac7741bf49fc597da8123591b1624beae7205e6d69c2447f65565a70b81f1 -->
<!-- inspected user_folder 20 dark 358ebb2e53c0f99e80e5054f7868e3ce968723e1f5d2eee6e48fefc9bdbacda4 -->
<!-- inspected user_folder 24 light 87e54da2635596d9c0ab0c81ec2da04702e275af633cd01aba65f01d89cc5a11 -->
<!-- inspected user_folder 24 dark f8a5b599344d2af3387cfb6008fd729858763f8b183b222b1704f581d7ae2951 -->
<!-- inspected voice_access 20 light 984e22eaed2d87700ec03e172453e54c55e4faac3aef2c88b055e7cce63148b4 -->
<!-- inspected voice_access 20 dark 79e82ff8647200d903810b4872761efe91b9d6339594107aae5046d35fb64d14 -->
<!-- inspected voice_access 24 light f19b4288e1e7981f79730eb31f3c996e01128659106b4efb774873a263697ac4 -->
<!-- inspected voice_access 24 dark 52da9ef73565c952a5ebd2e73179262bb9ee79eda4814551cb0b9ac6dc592f1f -->
<!-- inspected widgets 20 light 6b3245194256b0bff0dbb8ba0f0aed0d81886472eee23bd4914fe33a75bbf770 -->
<!-- inspected widgets 20 dark 339d53ecfa1eae1253b613697b898c461c8365ee7d50471f7e697e20aecff9b1 -->
<!-- inspected widgets 24 light 3dc0877dd0e851b3de1158c52c1a61b8e1c3b2931e88529189e407ebce2d01be -->
<!-- inspected widgets 24 dark 2fdb069b608e2fc62c6c44f63cfdd1eaf7768de7dae5282ed0e5696b3be75074 -->
<!-- inspected windows_tools 20 light 8180a695ef2098f65688649ee17d4033021f5efb4de8ab4f2da8f4507ae7e8db -->
<!-- inspected windows_tools 20 dark 8ea1cb0f9ef7fe3462841bff696e8090a54f47bece1ebfe9eddcaaead498538e -->
<!-- inspected windows_tools 24 light fee8fd31a88eeca76c117d91a2217ca239b7c5d66e85fdb61ee120dce42db1ea -->
<!-- inspected windows_tools 24 dark 02bcf0ad4088625b4a361161298734d34c925bc5608861af17486ec300d6db83 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
