# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

Rechecked the nine changed 48 px references against the small sizes on both grounds at 9264a6d. The monitor feet, handles and cube faces retain the same identities. Small pixels and observations are unchanged. [Main inspection](system-main.md) lists the nine names. Each measurement now includes the 48 px RGBA digest.

Measurement SHA-256 `a89c1a2bc6a928719a80dde81b1341e15d56ea4660f6d5cdba894225704eca3d`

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

<!-- inspected camera 20 light 1ff20cc1659df30a63894b17653449ecc7437e681ef91f23ab29a17177999e46 -->
<!-- inspected camera 20 dark b3bd808e4089c35d89a704a9ce77a11e52e5f96d210f3c8b96f0fd5ff969c815 -->
<!-- inspected camera 24 light 4cfc634c8e896399d34e70c7110564487d61f7bb70ff24be6d3525d6444ab196 -->
<!-- inspected camera 24 dark 9b8fabc10f97deb3a87a33d7d21143ce90339905e0a1b87771c6871181b61323 -->
<!-- inspected cloud_files 20 light 6b3860aa05957f09720a9f91a4c18f43ecfedd3b84bbd3224ffac1d2481a4042 -->
<!-- inspected cloud_files 20 dark facb47b08897733a182ba8e750399ec386aa15db492eb43c733aee809bac6182 -->
<!-- inspected cloud_files 24 light 440b38bfc2d33f2bf20a3f596849a37afccf2e00f4bcb8767ac43bc6e2dfa8e4 -->
<!-- inspected cloud_files 24 dark 6494b22480448b69b639e57f1682cca49c3105562dc3a58ad504c0b94642fc0d -->
<!-- inspected computer 20 light ec87a3a3212b7580277e0fc67b436d18dddb8f075719bd451a4d2deb856f0551 -->
<!-- inspected computer 20 dark 6d4e6d820f2e98d868469fdfabffc1b51afcf162b5ec4f69c25429e2f1dbaf86 -->
<!-- inspected computer 24 light b9e3fd9fe3f2604ac04441e254969fdfc6fa832aecd749f7631ef747166d038e -->
<!-- inspected computer 24 dark 491ec2c7b325c9bd8e8d864241cdeb54faea40b35470e52962ff26b39c04df9b -->
<!-- inspected computer_management 20 light f248847cdb352275d59785ee73e1a595d5e15ce624779d22045fa718c7cb95b9 -->
<!-- inspected computer_management 20 dark c0ec14efed56f9f3558352eabec707a09561f85b008edfa5b42ad45fd085fd53 -->
<!-- inspected computer_management 24 light afb656bde81c917226ae184d613101061779d29eed65da97e30df7fbd9bc5601 -->
<!-- inspected computer_management 24 dark bc21f3dedfe1165d089477375c2144634939f150026d1575e8d6a69dc120d564 -->
<!-- inspected control_panel 20 light d03f29982fb26e91b85b2fa53ae23d53edc92ca727b006ea38340f0b542f6425 -->
<!-- inspected control_panel 20 dark 4c45b6de5bed7540f0d8920852e71bd55239c2a8c5728181a9a0e2b9c31c14b1 -->
<!-- inspected control_panel 24 light 423b7da230fc11629473d896573043f9573ba8a619ad5e098e3ee5a84572d758 -->
<!-- inspected control_panel 24 dark 175c21cd15a6c67fbc7840e1dc82869db8f89c5efde2431983266fd33405da53 -->
<!-- inspected device_camera 20 light 2e9831dade35a3e38a339359ec974b2c77727c397d17bfc547abf67ef962d303 -->
<!-- inspected device_camera 20 dark 3820f12732c544abde5dac6286e494d8d319359965ed722e932ead8dd0f0b996 -->
<!-- inspected device_camera 24 light a44ddf60592152fde5b22fe3800e42f24e755fb10db856ae776e532234005ac7 -->
<!-- inspected device_camera 24 dark 6b4f292f5ba2979b0be075df68fd48287f974d699fed488af975280e5daf3993 -->
<!-- inspected device_generic 20 light 20762d03e8cf04323a0e201fe70cb7566ea1dcfedd5c8c4fb2b35e5ccb557e3d -->
<!-- inspected device_generic 20 dark aeed332f0bd8da34871072a5e032351679d5b2eb4a399c3009f1eb292bcafc4b -->
<!-- inspected device_generic 24 light b9ba9cb8c281016695fbcfd82c7ca0891c5d429b50f7d54eaf56dcecf72b489b -->
<!-- inspected device_generic 24 dark 235c384ea065cff91597876497333e772904c28fa0f4066f9e010fa90a47acb6 -->
<!-- inspected device_keyboard 20 light 836864b2b2ff0eca4c0e6842db73438523410013c08edd83c012379f62ba1e51 -->
<!-- inspected device_keyboard 20 dark 08784c979705056a59cfa46938131648c3fce9f9b40fad88c450436e39ac27cf -->
<!-- inspected device_keyboard 24 light 5a99ae2974370255b124ff3790bab74811c5d085c9be405644847f53a9fba21a -->
<!-- inspected device_keyboard 24 dark 3c02ebb1187cabab7534825cd8555a2086b4989bdc9bfc556be90c2dfe4477fc -->
<!-- inspected device_manager 20 light f8e16abe097b99efc23d7ffb719e415629b681d63dfe8200996634c2db91326a -->
<!-- inspected device_manager 20 dark bf9e946ce720ae1deb7ee0adcc767e90c3f2fdd8640d595a0cfdfb893f5ca964 -->
<!-- inspected device_manager 24 light afc883f51adaa38f5fa065071a208987a20ff8da905d2fa0b1cbc62e06a07c51 -->
<!-- inspected device_manager 24 dark 607384acf77896409a2fb69237c2eb9d6587824006126876eed7307149d7c680 -->
<!-- inspected device_mouse 20 light ce39a1d8860eece05d900713004c3401da07696ad74061bfd0b14785430a9e55 -->
<!-- inspected device_mouse 20 dark d9768afef7672e8f718ea7cb4660138f5c44a11765cb49d8bde7975efea8f717 -->
<!-- inspected device_mouse 24 light 5a96a47198fae0721371fcc577228654c4b37d5cb765708e3c38582712627dd4 -->
<!-- inspected device_mouse 24 dark 91ed7045a8661a73efa4cdc5b2617daf58a1f901f8f72c467c0a0cc3a3b25197 -->
<!-- inspected device_printer 20 light b25740d4ef4b1bf352dcded180aa1863bab70348b31ba6f2a7f4a55a5afc4378 -->
<!-- inspected device_printer 20 dark 5e7106a29f8443f405bc95e6d40d25a089ca9fd8c57b76a06c5ad5f772c5f30b -->
<!-- inspected device_printer 24 light 3939f32d0cce71f33011153150cbe4b0b15f18c1104b393b5f523c0dfd225521 -->
<!-- inspected device_printer 24 dark db5bc9886cde8e93892541a5ff0ee14d3458f9bcc5fe8ffb6c818a4f9a08d402 -->
<!-- inspected device_scanner 20 light b2b7902b67228087ee72cf891773aa1df2734b9d8fecbad963ac5894465fa3ac -->
<!-- inspected device_scanner 20 dark 6fa537b6821755b168428c07e002269abe5b1e472eba4f6b899d67e27fff0579 -->
<!-- inspected device_scanner 24 light d4c04fca830ebdec173c0c036ade5d6f1d0426ae38d9408691017a88fea26fc5 -->
<!-- inspected device_scanner 24 dark 9e333234cf6161b3302a413ec3535d17badeff9dea0e32352365405150f91556 -->
<!-- inspected device_speakers 20 light 9ce8b5eb197ce940c8cff2fed98f505184aeb95beef347e1319f3126e397684c -->
<!-- inspected device_speakers 20 dark 6c4714037d5f1437c5e83a8c5bd472723ea1e163e2f1da34b19bacd9bbf3dfe4 -->
<!-- inspected device_speakers 24 light a04161249971890a44a812e22f924bf67d05ee1f873f12c6b553d4fa7786fb97 -->
<!-- inspected device_speakers 24 dark ba7dfad4bac63407a2e95c8ea61f10bc74c92805eab5497650e336480c85793c -->
<!-- inspected disk_management 20 light 74d53f29ea321ebf8b5352b4c0d32bb442208481e03487011e2ee06476b94867 -->
<!-- inspected disk_management 20 dark da61a2d66c5ca7b17c0bd5a3f283ba278cf9ef7497e4215f9e8f96f406027464 -->
<!-- inspected disk_management 24 light d4eff5aea9ce57883755dd876d2f3e6bad6f9b4add86ecfef55ab7d7b14acf71 -->
<!-- inspected disk_management 24 dark 6afe0d066582c8ac595b29403ba83183d9e5ed85b818c03ca990b7a4746f483c -->
<!-- inspected dll_default 20 light 37569bb453af942c74ece759c123681e5fdb8edc625e10c74d988ae965194bd8 -->
<!-- inspected dll_default 20 dark df37ab0af52dbdc5836f711067e5d00159076b5ca83f36bb8b2c0a4b9ed8cdc2 -->
<!-- inspected dll_default 24 light f7cccf0dcff49dd864597eda6d7a1e5859d422c40b6b6a04763f8b6f6220edf2 -->
<!-- inspected dll_default 24 dark 2f0036c388c815cc117de8efe43478953831ef2d98c42c71b1deb28c6600367d -->
<!-- inspected drive_fixed 20 light ccc2e0ff15d7c5f75ccbe8003495b81da024236fb5e323ff0a9fa51870eca386 -->
<!-- inspected drive_fixed 20 dark dbaa9419413cf0b3d83d23fe3c26c7436ad1c2eb83aea3a8e5e5eb277b553e12 -->
<!-- inspected drive_fixed 24 light 79c829605505b6311c1ae7576c939e03eb8ee6ecc9f9b604ae330bbdca56122c -->
<!-- inspected drive_fixed 24 dark 8724aa849703590e19cba838341f76b6a2e5a5e301661045df0e61d9cfaa0100 -->
<!-- inspected drive_network 20 light 5a542ab32d096a0c139c530a99150ebea8d1b1646dae2136fc8b3a524bbf6043 -->
<!-- inspected drive_network 20 dark 1c5db0fbfaeaadbed92e566e9e232eca85856ccac27537707dd5c5969fe8db3f -->
<!-- inspected drive_network 24 light 26c37c61c4ab84b5b9845b47f44edf5b1629b34e161e635b3db9226e03e1de4b -->
<!-- inspected drive_network 24 dark ad5776af8f46fefa9b181633e5a1facdc34caeaf6a5a8f3438b8f64cc11aaab1 -->
<!-- inspected drive_optical 20 light 24bfcdf051bfe06d9e51209fd18ab75c328bd7a010995429e8c64167c02eebaa -->
<!-- inspected drive_optical 20 dark f0fbfb64e3624a4959b11a6465bcd4978022a13d361b0ba4881d7e99c127f296 -->
<!-- inspected drive_optical 24 light 87ce307f8d2cd693ebb3dce81500517a471213c776b928697f0b7150c7af3304 -->
<!-- inspected drive_optical 24 dark 29ab4faab76d0926761fec5771c829bbe8777a9884d4ef91ba6a5694c2867ad9 -->
<!-- inspected drive_removable 20 light 3d474cb72954f64830a0e6ca69f0bbde6b5ec4c80dbfc4c7be8b2143d065d12e -->
<!-- inspected drive_removable 20 dark b5a90fde4557a19cbe0642f945d8977e4ac493c675372f809c61245d527ca1c2 -->
<!-- inspected drive_removable 24 light e25e21dfabb27a8e0b87c02eb1615a93be26f5cca092645b296a90f67446edc4 -->
<!-- inspected drive_removable 24 dark 0bc91b9a3fe2b3fce49643bf9784e01da0697edfe68a7786b3b148e06303cbea -->
<!-- inspected drive_system 20 light 563166566c4a4d617b945947da8ad22898070e8647a278aa17a40a32b886c564 -->
<!-- inspected drive_system 20 dark 87ecbf19a9c6c63768c38df97a26112fd5fbaead929a66a798139e16a425574c -->
<!-- inspected drive_system 24 light 3d58c99361a946572615e3453af32229d97f12fb862f1d4800933a22a8289cab -->
<!-- inspected drive_system 24 dark d630da2ed02815eb8ca7e786974e0677d597c96b8ef256c5a62cec20cecc129a -->
<!-- inspected event_viewer 20 light cf0755f8245ea3635723c8d951aba1c7e8e2c608cd811610ccbca4993d824cc9 -->
<!-- inspected event_viewer 20 dark f4b4bc8154abdd3451985487be467cc5260733bda7355912de792ab92290e2d3 -->
<!-- inspected event_viewer 24 light 0a8a7f2dc4aa7d3ca207dec634d755b65b85c695e6f750e9fd223a414e6dfe1e -->
<!-- inspected event_viewer 24 dark 0d08e8f074547afe4f7fcc6fa7f5522ce7d910c4ca583819c054239508f77d01 -->
<!-- inspected exe_default 20 light 0a774759d884dd22557129c57af8f491b2be9e727a1aec657820097fdf442883 -->
<!-- inspected exe_default 20 dark bb709a30c4d6dc8febb4d5e869c511bbe231c1c74715923f738ee12df6a4ccc5 -->
<!-- inspected exe_default 24 light 1ac277fdc11dc3ac85c9d9eb72a1f7d2592d943199cd0d57a652fc66a83f6a49 -->
<!-- inspected exe_default 24 dark d5ff6bda0528df76dd76fee5cd983705827afa2da411e7d9d4943459f0b46e13 -->
<!-- inspected file_archive 20 light 92168f8c833dadadb010acf717277a1ff507784739872431d8d0a606b15b680f -->
<!-- inspected file_archive 20 dark 30c30a06424305a4231c47d0b56f92eec02648ef44e7dd5aa89271133ad128c2 -->
<!-- inspected file_archive 24 light 9f88d34816830f947253a2f5b52eb37ddcb20e45a0be717f02252cfad28b963d -->
<!-- inspected file_archive 24 dark 49b1adde676558effba88f4ae4bd00bb22d0cfeead07b0f6817c5b5846b4a22b -->
<!-- inspected file_audio 20 light 9092ea799fe697f86dc568ba74e9ba0274151daded98b21efad0440cf0027b01 -->
<!-- inspected file_audio 20 dark 6a782e542cf3a04b203234e879486860822f94cd5695e66d78e69756658a0151 -->
<!-- inspected file_audio 24 light fd4099d2748d6b6544a1cb37bbd7a4a55a0ba94e9f03a8fb57fbf756d9180ed9 -->
<!-- inspected file_audio 24 dark d6dd8c182df20b03bea7cd73d56195b48fa19e99192957711ea17a4c53bfc611 -->
<!-- inspected file_calendar 20 light 1350f5a7a476da2cea501072c9cba2275973a2f32a0d4464628f47773385d20d -->
<!-- inspected file_calendar 20 dark 484736f0c501bdd19c2a194669c42bec68c799ed62e872359b6fea7a9bb96100 -->
<!-- inspected file_calendar 24 light e8ad1db8dfb2d9a23abd8add97f5d0b5294e32a44bfc1a58c01ab7bc6196c987 -->
<!-- inspected file_calendar 24 dark 1845e80b4b3a2e9621dca976a471d04447894c9a9cbd11341bc343ca2d93db26 -->
<!-- inspected file_code 20 light 43ada31a3427938a2fad042577f3042ca4f53109c4a8afe8becfabe16329a795 -->
<!-- inspected file_code 20 dark 1ff1e43af0eae08670580545307cf0526a5d61eba2166516d9099edd7df27697 -->
<!-- inspected file_code 24 light 9c1e0065503a65bd05f14af643507c69549dc17b7886368b369b9357b1349869 -->
<!-- inspected file_code 24 dark e35a3be4811f07356fc53d16ef1931823e0bc5cead22e2be6a860e6b0b19284e -->
<!-- inspected file_default 20 light 2eb121851f20df3272ca91955404ec04368c62e65ecaf9cb540420b900a658fa -->
<!-- inspected file_default 20 dark c036d2622ac2b38ec8e17e5d54814c0545d6a7d70dc2a21aa3aea565ca65c654 -->
<!-- inspected file_default 24 light c443da9bed0084392c7a0ccf4a244717543c57c9a2e80f8086c35f7e18f5891a -->
<!-- inspected file_default 24 dark 3b78919d3fc72e51ca2393f8a46bfa7715b1b57c6a1f9e46f52c82a7f6f9329b -->
<!-- inspected file_disk_image 20 light 17ac404a5347196faeadb8f72b9fec0ce432475b67fc548aa0a891879976c258 -->
<!-- inspected file_disk_image 20 dark 5dd675a654f7eb0a269c4e74db80de95d5e729d661c15f895778018a8e00bcca -->
<!-- inspected file_disk_image 24 light cdc9fc8e95d39af8e3aca1de2d7b8340f6a793b3e9b1c923483c481f0c6e5672 -->
<!-- inspected file_disk_image 24 dark b3050518b44546b40e11f57f55e5549c9eb2e483d7a06ff1f689d0dc6348aae4 -->
<!-- inspected file_document 20 light 4753549fad83fea781babed5b7787c4d6344c96018b4c90d43efa10629f00013 -->
<!-- inspected file_document 20 dark f1dd412acdaf4d2c2b1a2ede1643855fe27ed37da13fdd990d90ba284b4f77ef -->
<!-- inspected file_document 24 light 1d7198190e723a824f9a7546a8ee65804d1de0abeff5c2a9e2a4addc624b007f -->
<!-- inspected file_document 24 dark e5ef738cc06f7cc991f7956c68e37063c25be3db701a848b33c7fafaf9e8d6c7 -->
<!-- inspected file_email 20 light 9cbe2a34ac0394a3fedb4ce350a4cbf6b327ea1ec99af13cf7221cc0117b27c4 -->
<!-- inspected file_email 20 dark e88b3981ae26c20de000e3411c48a0ebad9c5d1c0dbeed9e84edc1c37ee00390 -->
<!-- inspected file_email 24 light e0645e91d2438aa4dc15c414b7f743b05bdba86040da9f58f0741aa9a665e520 -->
<!-- inspected file_email 24 dark b98cad9a1efe8d7b2fab3024c655690f0697a02004254dc8ae9308a83386ae02 -->
<!-- inspected file_explorer 20 light 182da711ab48220b159dbe77f7e31a791d42e89fda2701af910cd671d46fb667 -->
<!-- inspected file_explorer 20 dark 1957bea472d47fe698c8edbe48fc2fd5fdc7a4c4f5265756b89485f535fb7635 -->
<!-- inspected file_explorer 24 light d1d4219777e45d0cf4560f879f3a38c1ecf351a7b419781d90d4ee858b88ce01 -->
<!-- inspected file_explorer 24 dark bc30a5f23b444fcc992c512e6aeb673add61240f3aedc53fc9f62d6dc95993b4 -->
<!-- inspected file_font 20 light dbbe92e507dbc7da041f6b3f967d80e57c3a7751467789d744fb33be9743983b -->
<!-- inspected file_font 20 dark 904bece1cd99830c8c7b717810d2258bbd59e942a772c0708a25831c30deec85 -->
<!-- inspected file_font 24 light 870109d243934bd56a0de872790c04198d4a64c251eb9562a10642c9d9c06afe -->
<!-- inspected file_font 24 dark 02f2763fd1bed50dca51ca12bf5bc67bfc1531ca7b1e508c51616c9b7c681376 -->
<!-- inspected file_image 20 light 9d043a6a6419ae048b66ea044d9f273f6fceb1d344642eb84979387133c4480a -->
<!-- inspected file_image 20 dark 3ddd0856fed3da7a30fcb023707fb17a573a964edc3a90b389f29af4110ac01b -->
<!-- inspected file_image 24 light b77754c8c8a67059222b22f109f1565026f28b45491dec7d52359bd712e02db2 -->
<!-- inspected file_image 24 dark e6caecd744b7be312da27ac8f5479b27721a28431395f78df94a4e7af15bdba3 -->
<!-- inspected file_package 20 light 35730f3b1ce16bd2a2ff307bdaa83fbb500c68fbe3ebe3f9bcba2daa82cfece6 -->
<!-- inspected file_package 20 dark 71b6fb2f5ac45122514d2989bb32ff391b85670b5ffb891d3431cfea8c6b38cb -->
<!-- inspected file_package 24 light 69db653641af477517f600cd1e8b0953aa3951b424b2e22357606be18d4a4b27 -->
<!-- inspected file_package 24 dark 9e1e68d314bbd17564402458f032cdc90f8856780ef5e2ab04b70d887b123014 -->
<!-- inspected file_pdf 20 light b4bfdcd23473ddfac266214a94ca561b1882a2c91ae61d3bb700f57ca5fc35dd -->
<!-- inspected file_pdf 20 dark cf5ad986a44f64ac4412b2ac4334ca2f02d8d87340c65ac1f43e227539931d83 -->
<!-- inspected file_pdf 24 light 8f8d43652d6839427cc60844bc20f810cb806510a24c88246f52b306afdb68c5 -->
<!-- inspected file_pdf 24 dark 12885c79b830293ba203bd9f84a8eacefca777cf3bfdaf83560c249ceb4581fe -->
<!-- inspected file_recovery 20 light 00cb1c3622ffaef13c348a43af720e0b70f2fad21a232a17ed7492d9b311c42a -->
<!-- inspected file_recovery 20 dark 9b5cae7662c63db25e10ee9a7e85d153836bdc3cdc971c71eb746ccc5e4296f3 -->
<!-- inspected file_recovery 24 light dbeb7da5f121cf4adbbc4d4e3ca1cb66897fd48f0eb0ad7d522a12bb9bee2ad6 -->
<!-- inspected file_recovery 24 dark cd46b768b98b18186cebd7409abb8de9b417574cee88238060a7da8be134a173 -->
<!-- inspected file_video 20 light 78ce93db207430a4347c1ee2ae6ee911e6af9179ea231ad2a70c84074b5a2d49 -->
<!-- inspected file_video 20 dark 79e0b1a0ce965e894c7f4521f7e4423344989c06be07f710b95283ca8031ed42 -->
<!-- inspected file_video 24 light a3cbd83b6ab1588b974ea831f3de577d636ac18f68eed77aa63dbd16258262b5 -->
<!-- inspected file_video 24 dark 20dd12c424ce08bf1a66b6a16e5e1c7c3890a27a95b62ba6322f75032102d44d -->
<!-- inspected folder_closed 20 light 3f3b20b824edb4641c257031bb59808969d7acae8b0b5e66316ef81dc00608da -->
<!-- inspected folder_closed 20 dark e8c0b738e85398bc6a6e32d82438ba61dd60298cca7388d27a712ab8d2dc54ed -->
<!-- inspected folder_closed 24 light 0e5c99ccbacc58a5289d241b2daefc69ae76a5869eaee70f94eb48259b5c68c7 -->
<!-- inspected folder_closed 24 dark cbdc65424bed8814f02bad11facf3b3b4b442620aedc4641a22a1b62a80ade6b -->
<!-- inspected folder_desktop 20 light f04c43b85796f8ab5004e5ba02039f640821bbdb9bec0dcf5cf6e9294d93d5c9 -->
<!-- inspected folder_desktop 20 dark f806e9be4e4df26d1767a08f6ee6c9f25d2c3a4584b4c149397a695fc4136e82 -->
<!-- inspected folder_desktop 24 light 1489b26ac685c5cbe5140243235e3111ae7605e021111a03bac1b8b12bab9d29 -->
<!-- inspected folder_desktop 24 dark e29e5ef3d89a63ca7a38dc116b80d25f552de49536a8a8786ef05ac6ed3d46e1 -->
<!-- inspected folder_documents 20 light 940c5980c7653fc0f829be1afe67fd01201ba532e321b18e9a3fd5000d446145 -->
<!-- inspected folder_documents 20 dark 8593ea7ec572365a884d73a1ebc402b5a6f0d092101eb5ecc971370101f9eb3a -->
<!-- inspected folder_documents 24 light 0c9096660c86e6bf2a75d0db04f3266d369305008cd24b8776d4bec716bed358 -->
<!-- inspected folder_documents 24 dark 3a562552717343009e09d663651b6246cae8d235d0b96cf7cf1df32c0728c598 -->
<!-- inspected folder_downloads 20 light 085d1fe147d2a74de873378e632b9568ee5b6c382d1e1500a260a3cc3baf07a4 -->
<!-- inspected folder_downloads 20 dark 9dcb1875b11efcba9686223e5c3ddfc43971d3625885a203b4116ff2712d48ee -->
<!-- inspected folder_downloads 24 light bab7c9eb8763005b8d64121b51a1cb2db568df4fc6c90db6eb67b9f6181e207c -->
<!-- inspected folder_downloads 24 dark 108595fea93d2a2aceb02a047005a0b9f62d24381f62117c9f9b58f712a5dbb6 -->
<!-- inspected folder_libraries 20 light a3745b14004674824085baebdd7294575a6d06e165e1d178a6802a38102a6162 -->
<!-- inspected folder_libraries 20 dark 7b5baa900a7d5e5ea697eb7611895c2f9d08c73cf00b13dcf7ab85807b2d22db -->
<!-- inspected folder_libraries 24 light 190b073ae5e7755dca2c9e63cdbab05d88afef664d096c2478dd6f97a482ad21 -->
<!-- inspected folder_libraries 24 dark f448bcd67fd734053474e6416e3ae84023e6183d1727dd05ad9eb62dd2202862 -->
<!-- inspected folder_music 20 light 55a25ecfa417747ecf22941a416464a14a29b24b145d22549fcbb509c5830d5b -->
<!-- inspected folder_music 20 dark e0ec6a7fd6d3b7b2cc11ebfa5aed7a4a2d23d3bb82cc8a2e2ca632010e20c76a -->
<!-- inspected folder_music 24 light c1ab0289ac381376ca97f4a9fba1423ffba2484a5228814367b82f6f10b68cbe -->
<!-- inspected folder_music 24 dark 8d747926b9459940c8c10d71663d65f5438d8034a75f23785a87ac844f616329 -->
<!-- inspected folder_open 20 light fe62f2338522a418ebc2b2dd9d7bb0925f27fcd7b6f3d63b1adeed34c90504f8 -->
<!-- inspected folder_open 20 dark ddfa2381d9bcc246f63d6bd9390dec22ef7d056775a9c28f0067fa2c56f904c6 -->
<!-- inspected folder_open 24 light 0ab9f3e42a38630c227e0d20ca93b40ccc688975e589c1b63e933e34ac906bc0 -->
<!-- inspected folder_open 24 dark 141bf46ac1f71f065901603f74de3110f83b21f5c6a3fdbe79020abee5e34f33 -->
<!-- inspected folder_pictures 20 light f99816018bf038c4d6851dd4b8d87534fc74d1f06479deaf9fdae86f7ca474f5 -->
<!-- inspected folder_pictures 20 dark 7537f9740b09d91025fac17788e0ab19d40fbc34fe710a57d9461de08bce5ca8 -->
<!-- inspected folder_pictures 24 light bd17ef9b6b403d8e5f6816a9dc817490835c14e8b552b7e9b3bf1ddb8094f52e -->
<!-- inspected folder_pictures 24 dark 796d0fcd4a07f4baff756620e46f629c8896e3c9930d81a718556be679a64e28 -->
<!-- inspected folder_screenshots 20 light 159579d6cf40780c42a863cf7e86206d95f7a338810d92239a49379d119169a9 -->
<!-- inspected folder_screenshots 20 dark 37e386b123e01486bc06305d3eb6a1ff9c991b3469a4bfb596526e176c142499 -->
<!-- inspected folder_screenshots 24 light 68308b9265d81ec2c08ec76d1f845667a4492e99f4812d8eb216e0dad98fef00 -->
<!-- inspected folder_screenshots 24 dark dda2e8fcf3f5b5e1fc54b53fffa0ac7ee27b7737bbf9ab901bfd374430fff25c -->
<!-- inspected folder_videos 20 light 3d23c2741e50ec9db67e765f6da84851e90e17f740a75ba87064ee81daaaaa88 -->
<!-- inspected folder_videos 20 dark 6d469403f812191f140042ab7e283e198728de1bd804eab86f492dd5c3b8afe7 -->
<!-- inspected folder_videos 24 light ee2bffe818a5c3ff4c547a31244810314e7494e5672c2e488ed9eabda0e09683 -->
<!-- inspected folder_videos 24 dark 8da663d67de75ce1173c49eaa9e01f4895288912b40f3c4c43c9b04a0f472ea3 -->
<!-- inspected gallery 20 light ee45a24cdbe3cfd00e9095c866879a5d7e450d48e54cd365dd0e11a3ebff6e28 -->
<!-- inspected gallery 20 dark 2cf451576e4c6b1a1116896a1a25951ac4c0a9f20f9ccf9e0014340fb563520c -->
<!-- inspected gallery 24 light 6f189a556244d0fd6877db75163e9a9454894673f025250724ba3abe6d0bfdb6 -->
<!-- inspected gallery 24 dark 32238126c4fd1979e6c78f0f13fa7dc293226ef32b8828e9beb4f8ed09252171 -->
<!-- inspected home 20 light 0d601d5c09b13b095409c1f42dc9c1ed1b34759e84333d2af8a467cc263c3cfb -->
<!-- inspected home 20 dark c99470c3d2cc1ef114dde5d9bbba04d586c947b05abe5cd445c3595a870edcf8 -->
<!-- inspected home 24 light 5a922147515d1845f0d0821e9ebdc62ab2a86e43102c8960fdaef837da63f1ed -->
<!-- inspected home 24 dark 9ba0a5a4467c5b155dbbe20b929cba57c196c993ae3518ac120ab40ad0bb9d55 -->
<!-- inspected installer 20 light 46b7436e8c27970f6039380428883964b372916a499520e6d7fe00a9789a1dc3 -->
<!-- inspected installer 20 dark ce93f2e242d3851b79ddf6673eae5944ab14eaa1af2ff99967d8bdb4945fd670 -->
<!-- inspected installer 24 light c4f83eb9fe16e7edf47d2ca986f23e0648027ed95dc77a96f0e55db2ee2196fd -->
<!-- inspected installer 24 dark 72e0cf0d2bb8037d6f49145fddb1ad2c3ba763c40a6df40c84bd6a308244a1e4 -->
<!-- inspected live_captions 20 light 5c545b80c184c719495c5eb94cfa779773444916ee64eab250eb556f34055146 -->
<!-- inspected live_captions 20 dark 4c9c3606434ef557d93241c5df33966b8bd0633ec061d518dbf668ef3e59054b -->
<!-- inspected live_captions 24 light 5bc4f9d8760125dddcdf06849d84c46b350d9bf707cdffc384cfc818b7280f2a -->
<!-- inspected live_captions 24 dark 44eb86648c61b118d79c68bb49a2c380d3862c254d6f156c204f9bd4015fa6ae -->
<!-- inspected narrator 20 light 398f4166abeb104783bb503ad3f68c29a22a3178c86c3fb48feecf20408eee6f -->
<!-- inspected narrator 20 dark 72476acb95780896ebdfa9b8c49a5a14c8d93222630df23e1c70051580fbe8fd -->
<!-- inspected narrator 24 light 93339cfd60a3199ab0934776bc736c8d6f05f6c9c171cf0807572cfccd12da99 -->
<!-- inspected narrator 24 dark 53257ddb652e94f01e528f8a83b662eba1979f59b35d16f085655f65e52e8d4c -->
<!-- inspected network 20 light 62f61e3573030287b5f6eff18fd9171c0989adf98b538756b540304f136db040 -->
<!-- inspected network 20 dark 3c0eb101d81e9c84ffeb6b4e6fb0c843bbcc3eb386a0009181e3bc8b1082a1c5 -->
<!-- inspected network 24 light d5012b1ceba74af952307c220aef7cebf667c5c869ddabeff989e056132ea200 -->
<!-- inspected network 24 dark dbe9264d60048415e1c342057285326636ec71bc33d2df46cfb8c8712ef3f419 -->
<!-- inspected network_computer 20 light 1ce322acc3fea88ff525bd0fe74f488eac924304e9ae946efaa0db31ec7817c7 -->
<!-- inspected network_computer 20 dark f77d5b6c78fd9da5152dadd397e51b414bd53166838c443dc137224bd2f10023 -->
<!-- inspected network_computer 24 light b50866f0e3e538380dc636b8854e9e27955396c1622150a1747079c7e99685ee -->
<!-- inspected network_computer 24 dark 07dc7c811b4e2ad83b4c46cd904039571ce85be157ad61898b001375b9a2ff0d -->
<!-- inspected network_share 20 light 512555fbd22fc6aaab53a152113db1b657bfce717630a7dabec5db423dcf7776 -->
<!-- inspected network_share 20 dark d56eb5aeda35ab2b4a549ae5dd525d2eccde06ae762156120a1a3e4527e85937 -->
<!-- inspected network_share 24 light d582661d6350470c1b8f1382e96fba30e7738d1f6e34cf55002f45f6131f12c0 -->
<!-- inspected network_share 24 dark 4e0e8c43bb227249cb723def5e5eb8aa673865ac1ce1d423bdd6a8109db33330 -->
<!-- inspected obbrowse 20 light 7d77ba01c1fb9a93aefc580e57f972a817e610f1b94b1eb4a48bd1766ba9d468 -->
<!-- inspected obbrowse 20 dark 43ea870aef88bb25b472989f4560020fed51dced8f6ae27ab5f0ede5a07e760a -->
<!-- inspected obbrowse 24 light 563a3523ca7d2f7306617c758da38df5bcd436950f7b553c04bbcaf8464dc835 -->
<!-- inspected obbrowse 24 dark 8854d2f0b744c620e289271f08199196e9ea2c8edf691e1ccdded807ebdfbf9c -->
<!-- inspected optimize_drives 20 light f092915eab31a90a086ca05b9d72f3cbcd1ee1371bfb278d88aba93d756acc14 -->
<!-- inspected optimize_drives 20 dark a2b8f12c1fbb843ab16ebb89780e95c5f4912839fea629cdd679d007d27a1aba -->
<!-- inspected optimize_drives 24 light 75a4359ceea777380525d9137468762eecdd776d634c8ebc09626bf0901710e2 -->
<!-- inspected optimize_drives 24 dark eda5c336661a6f9306c1f28f6dce03e8d6dbcf59888903a7389b2515d31621dd -->
<!-- inspected recycle_bin_empty 20 light 14f6523b07416c8126dd834b1b9249ce5f177eb0ccb33b1149c7fef157f15335 -->
<!-- inspected recycle_bin_empty 20 dark 65fdd3541eed7db493d240dc6126b3cffd64518bbce812c53e35695533dcad95 -->
<!-- inspected recycle_bin_empty 24 light c13bd2ddd2de66d32d58fc8e5d46bc2caa4bfa280ca27fc127db9a7d89a3c8f7 -->
<!-- inspected recycle_bin_empty 24 dark c860df784c95c20f0ea71d609e9da25fdace962fc0f5f8f6e49001ac57034a31 -->
<!-- inspected recycle_bin_full 20 light 1e84c317070251a24e034c4a498be4ca501b5605df2c3f086fa1c5afc4a16422 -->
<!-- inspected recycle_bin_full 20 dark de7410530169a0283c013eaa0a1e6569ca0e9a9ad0b55b2653cc93a46bab9b9f -->
<!-- inspected recycle_bin_full 24 light 5e6b31b6af31b1cfe1dfe7f4a8fd79c45c4b2092f1cd9ad181f5ca6a952dedff -->
<!-- inspected recycle_bin_full 24 dark 0bb27cc8930d139faa9f8e7744e1848c16094e3fd8aa56d741a8dacf10c272a4 -->
<!-- inspected registry_editor 20 light 042b4a37c3dacf45bb814689ef1a2176222de4ae950b0103502121eec137bc30 -->
<!-- inspected registry_editor 20 dark 4cf4f44fea8167bad456bdfcbb4e2dd5a271a05e6887490a3b3b6d55b5b060b8 -->
<!-- inspected registry_editor 24 light 4bee2f5c36b4fb07dbe366cb8fc56acb4fa1ba84dd77bfbf8d277ebf255ac519 -->
<!-- inspected registry_editor 24 dark 39897056fe4bbdf682cff4f699ae66289792df073d23298ce25e3ef698d1e73c -->
<!-- inspected resource_monitor 20 light 17efbeb66e933f918a02ea7e5189ca19a115a292c0a61c0bf70ecdafc9c312c3 -->
<!-- inspected resource_monitor 20 dark b36a7c4742e5ccd2c05c4a629aa9a567ac08c26ec9c6e610b684392ebc9051f1 -->
<!-- inspected resource_monitor 24 light 2dc2f91bd7625336261e6fe0a2004cf8810019ae805c6b01f69a934803fa7707 -->
<!-- inspected resource_monitor 24 dark 8c02ce6169ff7d06728b8c4dd3e1aef7d48f0d89d86ae4161ae931745353dd42 -->
<!-- inspected security 20 light 5df72ec5b9701733531903cd679b8d7ac6e068bc08a6353c3cce2b94bbd10707 -->
<!-- inspected security 20 dark 9745b6bc3ca7a1c578d35066d865422b3e4f5c333d5cdeb83c1ff4d6456d9b4b -->
<!-- inspected security 24 light 6c158faa789e46c3d06f69ad04c8d0da4e42be337c35808f8d9585a932ea0754 -->
<!-- inspected security 24 dark 880e3a51a03aa572b13ef41b2e6a3fd6ac074fc005e96afa0ebd2fd4ef3166a3 -->
<!-- inspected services 20 light e72a87964239010f433dca3795b10457b3b25681a59b2c346781c3293b28c49c -->
<!-- inspected services 20 dark 5e6d48ae2b9dc8b382fed0541c136d86d001e386d7d777d83f401198382322d4 -->
<!-- inspected services 24 light 76938ae3af404cbf5571f1ffdde786a8146c759851b44ad5174b99d2ed3c80af -->
<!-- inspected services 24 dark 5d57bd67774351d46c6c4f6df0a8e817ff7655771e9f879f779357cab0c940cb -->
<!-- inspected settings 20 light 0e333bf0ee578af5accd71e10e5e51c8a5963c1a3c2bb24530cd9752d9fd33b9 -->
<!-- inspected settings 20 dark b220d88fc475bc940e840d3be8d6b333118f0a2f9e416b33c0695b4ba1a0d651 -->
<!-- inspected settings 24 light f855eacae2b932d117e81ba99159620640048b34a297ee12ae8192572171439e -->
<!-- inspected settings 24 dark 6144aa09e9ae66578eb4d6611dd8b5ca9a5524e4d9afa704848afa26a14af6cd -->
<!-- inspected settings_accessibility 20 light e39b2d843390a6d43adb88a6d7617a8bdb88ab4694319dae54f9032217692a9f -->
<!-- inspected settings_accessibility 20 dark b9bbf00f53c118170b20a762a418598942fd61bfd29139718902ac999ddd8c44 -->
<!-- inspected settings_accessibility 24 light b8aca23bf3aafe9203f92dde2c1967944b75096a43ecbe3867739c951a614f15 -->
<!-- inspected settings_accessibility 24 dark eeda31dd450a4f52b0c41cd1df1408e167fa93f8ccb997bfb97e68eac1177150 -->
<!-- inspected settings_accounts 20 light 88a84546098b21e6afabbeaf5f7d865c91e7e75f40c4b9b5ee3d2dcaf6cf70c6 -->
<!-- inspected settings_accounts 20 dark 6b46a3cd2d3178185a07ba69b69679b7b5b3c8069fe366bc6e06d12bd381b5d0 -->
<!-- inspected settings_accounts 24 light aa576db6bb61a4283ca3d7fc36f60ca915bdf5df243f0713db78ce6bdb160c41 -->
<!-- inspected settings_accounts 24 dark 1b87a40f626a20b45ab996487cfb35a80b76fef48cb34eec7b657647f63cb4c9 -->
<!-- inspected settings_apps 20 light a09415294f9e9a42e96a8ebc6ef6aa7cdddc7370be0bb5b588a006feb6cdfa41 -->
<!-- inspected settings_apps 20 dark 06650b75907379e92e31d20dadc530a8d04f08bc5b00443060a7e9c478c4ae95 -->
<!-- inspected settings_apps 24 light 42f6cb67cfde7b700c970bdd7c39b0d6d87c535934a8b47aa3cda290004a8f43 -->
<!-- inspected settings_apps 24 dark bfe14357a095ba42cc3c0cb30fec1be0fdd5a0e896b66f11b501b40a4b6e8338 -->
<!-- inspected settings_devices 20 light 27a5a8f1cecfb9cf24dea764f4e1a5cc85b18025520950a5b5416e3a2176b74a -->
<!-- inspected settings_devices 20 dark ae2d9e672d95c1b1bb674a415e1d63899623ef79f850a3c83d182b7207210fd9 -->
<!-- inspected settings_devices 24 light fa2e596964c052f40ca57cdf6f3b087abb505985b75a2492b6eae76a37296df2 -->
<!-- inspected settings_devices 24 dark 3a1dabc5994fb592e2d242d8997a20186de0b7c326c4482ebd1bbdbc25a7dfb1 -->
<!-- inspected settings_gaming 20 light 5c165c8a76b3034333050f3e0e560c40358124e565e9a183f5c44e9a6d929b0d -->
<!-- inspected settings_gaming 20 dark a544bb4b44664f732c41bbacfb0899807690aaa12ba7d27f6ea13ec42f24c450 -->
<!-- inspected settings_gaming 24 light da68ff733567d917a42e27b7362e920b4214444abcee4c8d61e1bb43ccba8e62 -->
<!-- inspected settings_gaming 24 dark 5a7a1cc12dd9a24119878bd862aee7c045d219ded0dd1cbe68f3ef8a568cd393 -->
<!-- inspected settings_network 20 light 5d9fb7cbd44ba793d1dd9bdcb78a0b5ec29b1e49ee06b7c4080900179ec09a9d -->
<!-- inspected settings_network 20 dark d7915b2b621981b6f3bd1752936b49d4bdd6ceec5bdb478f941f64851aea8ea3 -->
<!-- inspected settings_network 24 light 4b8d2b45b69d114900b07107e66253ed42f36acdeea72bea568124e71aaf885b -->
<!-- inspected settings_network 24 dark d6d28dcb7811068028991eabac9552c18192f7934a3d84ebfe0b1ce6034da2ba -->
<!-- inspected settings_personalization 20 light 66872a0c76bb8aa51b47bef381978a2e40edd32d1cfae54d9e0f50eca6e73286 -->
<!-- inspected settings_personalization 20 dark ab2684f1469cfaa233ec97d46bcfa2aa1e4b64e583b6dd67f2153e4bf5ca23c0 -->
<!-- inspected settings_personalization 24 light 45af9188a0f72ee49ce4d62fdb3291f0a02f244a7b9163fce3e77cef854a1114 -->
<!-- inspected settings_personalization 24 dark 7acf8a78641d5d6c6cc1157116a5a7255f3db9176d66a57ce484f2d8d5c2cf8f -->
<!-- inspected settings_privacy_security 20 light 5456fcab71b3f4c1b1ab77295c616aac8b38d19699d8696a47fd157b440c980d -->
<!-- inspected settings_privacy_security 20 dark 139ea570c9b8b9719dcd0dcec60d16f89ec44bd969b87abed5e1e60301e20075 -->
<!-- inspected settings_privacy_security 24 light 273d23baa494cffb37706b231e2d8f4d0863bd0e4dd3d098157ce97b358108da -->
<!-- inspected settings_privacy_security 24 dark 813f8ad42249fb204cd15639f210036da7287ba6623639b294c778735baa09d8 -->
<!-- inspected settings_system 20 light 90aacd619c77449683470b9c501a925e91669f92bf28c58278b811ba41ebc6d5 -->
<!-- inspected settings_system 20 dark 6fde4b539ae6a1870b94df163fb157a1a4fb270128396c6faf0ed0cd76868e4f -->
<!-- inspected settings_system 24 light 3572df99fb243d505d43165b36ed4bede79f7bf5944d60554f19657127cee3c0 -->
<!-- inspected settings_system 24 dark 1bd845b0be92b22e1d7139de28f5b63bc04124fa441f0fb17522965f7501cd9d -->
<!-- inspected settings_time_language 20 light ab4a44414c772e35784d944e87abfaa31665fe3e08bba6ccfe539d39d18fcc93 -->
<!-- inspected settings_time_language 20 dark 12b67bc70159eb58b5ef3d4030baccaae155ea58828e65b03fa9a2454d5e4e64 -->
<!-- inspected settings_time_language 24 light 5c499ae2b66c7a7060f943f874fa45b124c73770ec8eaea271672a02317a9040 -->
<!-- inspected settings_time_language 24 dark bb622a4a3c97c5b215267c3d40ea4dfdf6ed6b6d1da876fe1e56119ce56cc4c2 -->
<!-- inspected settings_update 20 light aecff9b35772943ed2af148b8c5e9f56f8a6d0d71b5dedc92bd3b0463cad1b9e -->
<!-- inspected settings_update 20 dark c7c623c85271765b421ee6b494ae9df1645b9c7e9af1cc66c980a7dc6b928bf2 -->
<!-- inspected settings_update 24 light 8f239dacba3218368caa8e154596f5ae295ca9b3ba28b3e30a7b81868c46e5e0 -->
<!-- inspected settings_update 24 dark 35cc23e43173186c7c47dfa27385eb4bf06fa34f9ceb6df9a5bbadfa0b5c6b45 -->
<!-- inspected snapshot_manager 20 light cf2da19b38e4d88def196a1afdcb799388b855b294da839293c4bcd4020419d1 -->
<!-- inspected snapshot_manager 20 dark b7e100e4ef71bc061e8132fed4b0a965db1ddae9efdb409f1c7e87d0d2b6b154 -->
<!-- inspected snapshot_manager 24 light 0df37fc038f3c0df2bb3349a16c4673bd3c00a2b45a4bcc6c7df84a639bc93ca -->
<!-- inspected snapshot_manager 24 dark eabfe35c1f2e802bd0738b89e5ff73f8bce0715300f863f7e072cb71f10b6657 -->
<!-- inspected start 20 light 77c3668c9c8fef862816da425d62e190f2f1030c10c408ccaa3dd2a2f98f67c7 -->
<!-- inspected start 20 dark 3ad48496a9612609febff4935c854391a5aa1e96dcd9e1428908bd2d32cb0210 -->
<!-- inspected start 24 light 6096719645b695823aec0c967cab6787a1a8401e06c1b3587a805d9b94c5522f -->
<!-- inspected start 24 dark 07da7003344fe897b7fed69f146921cd00e3916d7aac58b154af70d6cca9ee62 -->
<!-- inspected store 20 light c553d2cf4c82a134077a6c2b3b817d64c940b363142ba9f4d65adaab99e218de -->
<!-- inspected store 20 dark 3f583dc0a252ce3126f3351fa217a1f58ac35f6050c35f604c94a655505c62a5 -->
<!-- inspected store 24 light 6774cee123a2ee1fd38f556cf167aeed57ef07a62b3170598a1404baa8f47769 -->
<!-- inspected store 24 dark 4d1648565cc3e07647697bddb54440b679e4ebdc4db693bff56bc7e9b30296ea -->
<!-- inspected system_information 20 light 7daa0c573c24add4ed291dcb0a15a2e672c6cc63bdb5b57d53e7da4dfbe762a6 -->
<!-- inspected system_information 20 dark 67d20b3fc3ec6032dc868806f1ce626889efb442bdc538695cca6a3d7055e4bb -->
<!-- inspected system_information 24 light 34f458e79bc5484622c306cb4ffbd5b22e6a738ec236ed6ac512f426142203f8 -->
<!-- inspected system_information 24 dark 752852232cf6a2dbbf004380f212e007320f17fdc1e21aef673c9c90028a4ce3 -->
<!-- inspected task_manager 20 light fa3746f9904cd810102ff6da549bad36a71eaedd2b89d89c57d29267304f618d -->
<!-- inspected task_manager 20 dark 929ac1fa6ee6ab9ffd2be4d9e0dc60a48757523ad8ab0f6a80731ddacd6efa51 -->
<!-- inspected task_manager 24 light 67d7d1b3e5f28fc812677756e15822de6bf44554570b1c334271181c98c0a954 -->
<!-- inspected task_manager 24 dark 510284ef39f6923dfb4b67a7fe659e33cc97dcb45233e1547c296c34faffa0ed -->
<!-- inspected task_scheduler 20 light eec100d1be208313c8eb9ae739f32b8777cdc2d3f81792b3a18c5339fb7c9202 -->
<!-- inspected task_scheduler 20 dark 19f4bdc381c6b783dcfbd0ad7bf737be92af2e2b81958f6c49b72c67a3eace39 -->
<!-- inspected task_scheduler 24 light 72cfb3cfa79c2668089e719470484caff8b9f3f3dc5cfc133ac3251f891b36d9 -->
<!-- inspected task_scheduler 24 dark 57a46be6d5be05369e6fdd0314570f16554fda4e02e825401ee5b110fc50c43d -->
<!-- inspected terminal 20 light b1600b39c78690fb9c199f79247b9b62ff3367d3a272c49adc7ddd749333a53d -->
<!-- inspected terminal 20 dark fedf1cd5f7e36cbb3deac4cbdec91c4fd25b063f461ac070091e0adbc2e99c0e -->
<!-- inspected terminal 24 light 88f14265cf466a2370cbb31f4a5214c6ef0fe9102a8472c26435be5d90d12e38 -->
<!-- inspected terminal 24 dark 5f2c6e0371d96b8e58c080fa396bd127f6d6c36a60b3f719d9a475d29993e22c -->
<!-- inspected text_file 20 light e56006a7aecc3475553631aaaaf5c800a2a82f6aef9e527151a0adf03d37e385 -->
<!-- inspected text_file 20 dark 084576e014f2ac70072e8448ccbaa41e1f9c2b07aebe655f856c03bb0b4a2b6a -->
<!-- inspected text_file 24 light fdea336a512841b50b6e2bd19e527557228a6bd1d2d9551c04142374480ae929 -->
<!-- inspected text_file 24 dark 0e4fccca9117dc7fd30f9e043da0a4f68c10e1d84b8886d3dfdc2f48a53e0ac0 -->
<!-- inspected user_avatar_default 20 light 2715bcdd3768a267e1b0d568354ae68e99dce0402e39f99d443da20e60b4d395 -->
<!-- inspected user_avatar_default 20 dark 9d436b144493440ad2f21fcc3d3bc404ef904e9036699496e220bf83635aa4bb -->
<!-- inspected user_avatar_default 24 light fa8bf38af63f3225004b16ec1ae417958d7f87de2c512131397787eb855578a5 -->
<!-- inspected user_avatar_default 24 dark 01b4dbb2093c2976ab0b3e57e08fc8a21b0a20b90663340862fc6f3dfa956357 -->
<!-- inspected user_folder 20 light cd447742e86715ac9dab832499e1eda94f5fc275c76b9db65e9468ab726e0428 -->
<!-- inspected user_folder 20 dark 4f352409886b134a58d275d78bcb3c9a368aa1bf5ad9aeee124393722808d7cc -->
<!-- inspected user_folder 24 light d47dc00f1b33c59749fc30be66e218679e23a95242b3d8568163d2697163a595 -->
<!-- inspected user_folder 24 dark 48b53d1152d3f982ab3f3a5c100d9ffc4afdf1de8e56815a8218b8e50014b52c -->
<!-- inspected voice_access 20 light d87e6be008294a7817ceedb997f90523d63194be725ec9b8da7b9e12b4c3ecd8 -->
<!-- inspected voice_access 20 dark 7a8c0e6ca218ddbe0c85276e42948ed2f8119e2f00f4251072f7f25ac045ef1c -->
<!-- inspected voice_access 24 light 66cad0d6689a6fdf63fa985632a3d94ab9c766485dad984e25985512cd457039 -->
<!-- inspected voice_access 24 dark 3199ad1b9bc943694f32eaa06a00363e19ca05868bd6822aeaa4ef2b4c331066 -->
<!-- inspected widgets 20 light 311e870a2a47a0f3140a8083b4b2b25d7dccf218854f38197149a4ab53a02691 -->
<!-- inspected widgets 20 dark d9ef43ffcbefc81f92351ec08cd14107691a3cac20ffff5eabdfc120016ed91f -->
<!-- inspected widgets 24 light 5e58dfe9b62de1dcfc4b56a8603c8bb8161981a536c5c8156fe965b1cefb25e0 -->
<!-- inspected widgets 24 dark 5c90aec08cab2e79da26a6fc0dfe48a9e73d5f43a32c87f460a58636f17da60f -->
<!-- inspected windows_tools 20 light 55d2ebb50e4efda3d0d89bcdffb11db34016a092d94ef602cc2afbc78257e63d -->
<!-- inspected windows_tools 20 dark 9d174ee9b31691780aa4514f0e111d116074789801dd28cecb9c06897d99f3fc -->
<!-- inspected windows_tools 24 light 5656bac088dfcfbbf69f0c733657856887a65a7039dc0ae7d2c69d2a9bb8bc4c -->
<!-- inspected windows_tools 24 dark 22ee3bd6d14bc8eefb32845d296661f00ea079bb90bc812545347e3309150bf7 -->
