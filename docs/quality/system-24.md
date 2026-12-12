# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

Measurement SHA-256 `181c19f97fea1a101d1cee9268019a87bdfb60e206523afcbd2d1847b0c7d993`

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

<!-- inspected camera 20 light 5a9537d251fa164791c63f7f213b34b2b96db6d00e33542c133fa43a746a4930 -->
<!-- inspected camera 20 dark 2ea6c55f605f74d6fada69af1c3b21be98360353c8d669d88901bc90f69996a6 -->
<!-- inspected camera 24 light 39a004f4432d1c5ff132526e2c0ed9d5d39356953346bcb84ab15a879fb43641 -->
<!-- inspected camera 24 dark d99e8aaf52927006b7955685c94dcfec0bde3be9c8f3e181dc047ea3b8ef7b94 -->
<!-- inspected cloud_files 20 light aa8ee23a7592b5a8e9dce1eec10552fa3b21564de2e97643a5b0d3a9a872eb45 -->
<!-- inspected cloud_files 20 dark 1232c163ca6c43331b677a743831da4b68042305a4e19742a4cf9d77cf0068bd -->
<!-- inspected cloud_files 24 light 3438d57fef8902ce7bc6b87c119d70cfa7abf3ce745e31e1ff6c2851316e18ea -->
<!-- inspected cloud_files 24 dark e9e9f81c59602200b073a8cba836cf98d89eec809b7f19e75975b9d44090ed4b -->
<!-- inspected computer 20 light 1177b29b665b424aa3e656f6a7c155d06e732f70ea7d32ad72216e8a47b9bae2 -->
<!-- inspected computer 20 dark 937722afa7eb49febbb9b5e2097ff3076e40e8825002c1c2d30f9a48ca7591e0 -->
<!-- inspected computer 24 light 262a8586340ddb03c49cc0d87cc9a34d0ccf953fa358e7b5d0a2d11a5cd1799d -->
<!-- inspected computer 24 dark d6b757f87f5ac2112928fd36ef344a05e388c18c31933a8f68c1e1a0fc09a454 -->
<!-- inspected computer_management 20 light 0dda8bfdcc63e0c7261e151f20af7d3dfca7fde31cc650c663d0823314fb28ae -->
<!-- inspected computer_management 20 dark 33275ea89b65077f74d3aceab55e61aa790b28f477dd2f2b48aea723ec25c72e -->
<!-- inspected computer_management 24 light 7f02f931480a44015c2fd10325cb82f7fa088b0e340fd6cedc02b591d6c9c3e7 -->
<!-- inspected computer_management 24 dark 029413426546846a19df7dc5a4fcff5ad4222465bd8c43294d51063c6ac34490 -->
<!-- inspected control_panel 20 light f197b0b08747013c236aaeebbd39bfc49dc01312b134f357cbba0e5dc48498fa -->
<!-- inspected control_panel 20 dark 1842f4b5762bb62a27f1917002a5bf88efbfad94ef5d82a29bf92bacc46a4eb2 -->
<!-- inspected control_panel 24 light 76bcda70eb90a922262214e784dd9ec7bf3de4e03d7a7a0156e0476acb0c1a0c -->
<!-- inspected control_panel 24 dark d0dcfbfdf9ef955391190bac5bd9da862c88cd05d3c512a43c3314757c6e9690 -->
<!-- inspected device_camera 20 light f4557ad97cdd7210436cd3842dcd67b999c9559d88ada0ccf98aab95bebb6cae -->
<!-- inspected device_camera 20 dark 6e97868768aacd5e67e5a9bea63855d1a6222019b3cf3bd84e3d70f1604c03b2 -->
<!-- inspected device_camera 24 light 4faf245e4e79f80960c9004b532b53fdb90660eeab091082067fb4d213747a36 -->
<!-- inspected device_camera 24 dark b0ce781a562af46919232bb305eb5fb74fe8ee665b708af6b925d54cdedf19a0 -->
<!-- inspected device_generic 20 light 972f24c3a4b415c7f0e4c5cbe998ebe4ad2fde9739a8a5a41df9eac1919c401e -->
<!-- inspected device_generic 20 dark 0447daf1ec9bc922f478984aa6e622e74c159413e08af75db0f5fd939f4ec746 -->
<!-- inspected device_generic 24 light 1609983890d4a756bb7296aa0c937cfb12cc5679373c6a53e096691c767e8870 -->
<!-- inspected device_generic 24 dark d8c7b8ecce294d880416ebacaafb814f0d28e79ea25337d17152340831e5ba64 -->
<!-- inspected device_keyboard 20 light d3dfd3f9187807e00cef6d89e9699412e071750b2034453b710abba340ff79e3 -->
<!-- inspected device_keyboard 20 dark 8afa98bd2bc9bdc023221bcd588115786c119ca103b2e9bf9460005ec842b398 -->
<!-- inspected device_keyboard 24 light 3d9f05e73f5c6380e726cb42ca41bf9d93772c1d751355e4c1c4f5005f4a7179 -->
<!-- inspected device_keyboard 24 dark ded1bc2188ba17b8c3efb43ea1160c2cf7c51ba1e4c6875183dab2445072546a -->
<!-- inspected device_manager 20 light f1de24ed4bf6a6d07b43931aa455f2f5907a9927708efebcb1ae922c5acf8e40 -->
<!-- inspected device_manager 20 dark c7feb9572aedc40e38fdc1fc6eb166f9444359652be331234e579fbfc5867611 -->
<!-- inspected device_manager 24 light 36c9fbbcdc0788f7637adf3b303100bcf3a1ddb92c1fd5d42a190e28e9eccb86 -->
<!-- inspected device_manager 24 dark 4e4cf7a9155c4505369359538018038cfc85913378f532783c45401093bbd0f3 -->
<!-- inspected device_mouse 20 light 4e9b31344b56735e0b74cfa83bf327468dbbfc3699db81411a7268fbbb847978 -->
<!-- inspected device_mouse 20 dark ef0ebf117db4642b68d677c2c8e04d71feccf936f86ca998b49cc44074950e89 -->
<!-- inspected device_mouse 24 light 97eb71df5b9fff0b241896cfaa2e4f201798df9cfaebb5555dfdda34da9b3850 -->
<!-- inspected device_mouse 24 dark a489c63e8168e2aa86f2907e918e4c3587ea019b0484d42212e8ddc201d7d01a -->
<!-- inspected device_printer 20 light 870202395581dc93eab7cfb697ec693b7c907453024cb7655577475713b2919a -->
<!-- inspected device_printer 20 dark 71d44e7ad8fcd7be95ebd615b23e456fc6a7c8b618d34ec3f2d1739419d1f799 -->
<!-- inspected device_printer 24 light 74857c39a2052a5eba610f02c71e23f2ed1a53b6da54fb80430ceed6ee0ab26c -->
<!-- inspected device_printer 24 dark 9668e652de5e20ddc4ff88f201fc10aed7f92e72e9daab4ea7773f18bb800dc4 -->
<!-- inspected device_scanner 20 light bfb1c86d8c824772f99b165bf332b746bd638a4d58b25dcf6d7fccc63a4c7817 -->
<!-- inspected device_scanner 20 dark 864c0331ff1000f0c98277d1650265c11acc29634542d6e618a47fd7b423a205 -->
<!-- inspected device_scanner 24 light b27f623c391ae7ced9e34fdde69fbf8e52de3a163be0a932319c71fcf67028d1 -->
<!-- inspected device_scanner 24 dark 5b6bcb82b8325a9a62d29c19ca213d77fe0fb3dc3d3624481eaa5658817b06a7 -->
<!-- inspected device_speakers 20 light a8b240469c897cce84cf6c550a630587cdf0e00582cfcdec68cddec622d9d8d7 -->
<!-- inspected device_speakers 20 dark 498eaf26d2a9070cafa170b7cb0b85d0f8f0850e0ad974880e5e8ecb0f163d15 -->
<!-- inspected device_speakers 24 light 4da06b29a044fe038ae30679d63e8e49d87d8dbc5ab38285261fa181c771d3eb -->
<!-- inspected device_speakers 24 dark c9edb345deac452a6f6908640275a5f30208d42069d396ac6fd041aae7428629 -->
<!-- inspected disk_management 20 light dd633488fa482dad5d392e4bc65838d146ae78faa1abbdb8ea4df555054c1a0a -->
<!-- inspected disk_management 20 dark 0e70dc837502048e63a31f6bc503324d0e33fe52247703d53e2d84d7be15901e -->
<!-- inspected disk_management 24 light 1978b29d1aed7bf7db90d5a58dc9431b9945f407fe177d62f90c753e3c955f7c -->
<!-- inspected disk_management 24 dark 240b3ee0a80a0b41d79d79563ce9329de5f25c002b737f8c6d2db17e985f11a3 -->
<!-- inspected dll_default 20 light 2584a140083bd0409b019637204df441f3d534305517cd8b16fa0b9c03434b16 -->
<!-- inspected dll_default 20 dark dd96ebee8471452bbad223bb3cd6084eb2f5b5a03fad33e2c340069c3bce7fe2 -->
<!-- inspected dll_default 24 light 6220fed02890aada3d1efe7988918047878ebedd354c7691762aaa5ae41caa58 -->
<!-- inspected dll_default 24 dark 248b52eaaf663abdf0c87b5053e05d3e85ff95cd673b5b186780db0b536d32ab -->
<!-- inspected drive_fixed 20 light 232186f393f984945f3b881f09eb14e1cb53eb537b734c0c07937b40818a055d -->
<!-- inspected drive_fixed 20 dark a9e6562f78680ca0aaf0df62c2c293d3c864a136a504917894323ef1f9318bab -->
<!-- inspected drive_fixed 24 light a3c5a2d61536cd0291adb192a18671d4f6e1dd98c61a83850cb7fdcd3da499c8 -->
<!-- inspected drive_fixed 24 dark 1f167e4d8e3422e3f94edd9226c81a78eb12c0d81639d689b72ded3894c11707 -->
<!-- inspected drive_network 20 light 48d177565b2bd71618a2cb998c5d36a17f9da27ef2e48b3b587206f1ea18c1eb -->
<!-- inspected drive_network 20 dark 3a029c739f441e0af576e0d7ce5b6f193cd5e5fdfec1b9553fed608f89f6f504 -->
<!-- inspected drive_network 24 light be75ff65c47629de3cc1151e130deabc0a2360811925c1f1336c8144db44ee28 -->
<!-- inspected drive_network 24 dark f4d288cf034fb61eeafaa80cb86bbe21aa5ffd4b70d642559a782313f55b9866 -->
<!-- inspected drive_optical 20 light 105b4b91e4c07de65c7fa76ac11a37f59a037c654d1ffc813f998230cb2f3c74 -->
<!-- inspected drive_optical 20 dark 10095ee6d00dd2b0e86eff7dc40ae14fe90cda49bfa53a2844599c767047ff4a -->
<!-- inspected drive_optical 24 light 77b38ddb924cdf244d756c7a1627c9a63da7bc36c77fb9b10f35d237e9062460 -->
<!-- inspected drive_optical 24 dark 73d1e7e81d4cd6d64b6c07ccae34d56d1be59a9258140263a317164ef2c5c138 -->
<!-- inspected drive_removable 20 light 544b520187c9976c5008554d168bc5bb1643f3576b22b17c52ef40431a871661 -->
<!-- inspected drive_removable 20 dark b9b7faabaa50323c0a2be853c3b48360281a35cfa92adce95bbcbb0960df2519 -->
<!-- inspected drive_removable 24 light 88fe1760354a8029106e1e59d42d818f2d69f9da11f0f1a0ede8caebeaf1a64c -->
<!-- inspected drive_removable 24 dark e2836892638d2935d7c4c53b67ff5f8c289d8b6e38064fc2b47120e8ca8c3ace -->
<!-- inspected drive_system 20 light 48a97c10d40773d6877ecb1bb1eb3cc87f35b585df0575e0ed5c9691a62f6651 -->
<!-- inspected drive_system 20 dark b9569840c867a877c633e6d162ee5259a7deb6361823f534b9af00d9909a638a -->
<!-- inspected drive_system 24 light 4fbc59672dfd1f45d5d14422d7ea0aff5d20568530b9bbae650200da3a5e9e05 -->
<!-- inspected drive_system 24 dark 39757875b57ecc978c2f691d8803f146d12cb406fd30ce4e92917a06a667d566 -->
<!-- inspected event_viewer 20 light 105bb3863e371f2c6415d98c563c4c2d613bc5c8ac9182c3eb39f37f683f876d -->
<!-- inspected event_viewer 20 dark f13c1c081b4e3e1fa11ef20bc1933fde04480dc81a23d9585bcdd98373b96ff4 -->
<!-- inspected event_viewer 24 light 392c3e938d75c5a94d610f594c88971a258c04816c576f034fce8d3fbf7158e1 -->
<!-- inspected event_viewer 24 dark a7ca5b29313e3cd4340248ee7464d2ce713fc06e132f67c74dd1ed0060f7036e -->
<!-- inspected exe_default 20 light 56714602308d710f93b6af4a0341761cc56436b2f8b9ee1e145aa8bb144f771d -->
<!-- inspected exe_default 20 dark a34ff7d4080840453f212983fa9de5107bcf84736669a04cbd06f46ac104d763 -->
<!-- inspected exe_default 24 light f6ab48e5b390dcf225b115d29d99e37dde6b629380e651495d459b6c7754a2d9 -->
<!-- inspected exe_default 24 dark e7431df1d9f9c62d26254cf9ed514cae5897571f4c6efb0c512764f4d3b45b64 -->
<!-- inspected file_archive 20 light 071affed2d1740b906f44151638863823a6f7fdb30611770af3fd63bb8dfacfc -->
<!-- inspected file_archive 20 dark 5fa4244ed011bf7a2b696c36fbd4151625df99fe898dda747d2eaf7bbb0129cd -->
<!-- inspected file_archive 24 light 45848f84d39fc65982d8617108ca8bd7b6d447acc2d0c19e2d8c575056784ba9 -->
<!-- inspected file_archive 24 dark b73c4d8526ff63f0b4fb24bfac98a5bab822aa55421aec97c0a213f1a2c1f379 -->
<!-- inspected file_audio 20 light e602b7b9e8cd16b9697d99eb21cce4a4a997d85a440f6d6e38350a8436826950 -->
<!-- inspected file_audio 20 dark a40759f52d311f8c9c5d426158c0a3746af232a5a10c069c52fa2e6c84e6101e -->
<!-- inspected file_audio 24 light 03993971b306139c99e2681ac2b1e143199525625fb93d0610ad22298115a4e9 -->
<!-- inspected file_audio 24 dark 47a9a5bea51b2bdb19ba3144945f29dcdf415fa90721c0e1fde5271ec2d7a4d9 -->
<!-- inspected file_calendar 20 light 9021df699f7a39030d1666f645b7d6308c74e06bdd18c48d99a73ecbe1dd857a -->
<!-- inspected file_calendar 20 dark a4baaa35bf99aa89d9aa97353c2c075621c0f6a8bb3ab0f1501f2a0eee4a776f -->
<!-- inspected file_calendar 24 light 425ce9f0bfbf83c86e3a0b44a4f099cf805e0cb6d2cf7bfa3e28fc0f278beb6b -->
<!-- inspected file_calendar 24 dark 14df17fe71f766947c2bdf20d0a14b7dc83c0227bf3e1975a30e4caa5194c0b4 -->
<!-- inspected file_code 20 light 9192a768b7ac96f8f007f4c9391ca349c672ec1440bd870df11a3496c01bf262 -->
<!-- inspected file_code 20 dark f6968954bfa4aaff17a93c08d06e1880b00c8dc57f7ac1bdf8e966410b040164 -->
<!-- inspected file_code 24 light a5b96de65f6683ed80329b9ab96d5078be659356900e17ef113dce8a05d55e76 -->
<!-- inspected file_code 24 dark e58f89c532229d91db9c5fc51b6c4dbec0588131680cae527f91535efcc34de5 -->
<!-- inspected file_default 20 light f5ec33532c573fa44345e4bdb1edada45de676c2d3affe415a5d81795dcfe391 -->
<!-- inspected file_default 20 dark f59772654b492dc829898560f4be17a4d95e4fb5381ba2b22918cc1f11b1bdca -->
<!-- inspected file_default 24 light 5fc31249769d35f1d7e66d5a1ba2111c864b102ca62a8cd8a881c716eb852d75 -->
<!-- inspected file_default 24 dark 101ebc016b0ba34e9151139c0cb201589de266be6ad0cc63c22a86bbcedea875 -->
<!-- inspected file_disk_image 20 light a1a6e0246bc93d58a61abd8d5e33ee1834d2ddd290d3d19a6a1f7c14f1b432cb -->
<!-- inspected file_disk_image 20 dark 41637ec46070e876c4ae066cc79192b6160d440c62be2408bdd3306506f90ff2 -->
<!-- inspected file_disk_image 24 light b75bc03d5ac1923550105ae614057d3c7e6ee310f2f8b138c8597cee66a48131 -->
<!-- inspected file_disk_image 24 dark 1a8f5e382063eae49c4948326b29268731324f5bc0b991f69700aa3c5f2b2202 -->
<!-- inspected file_document 20 light e9f4decf8706e6ca6a7fb73103d73f01309f7391d6ac67d08ec8aa833e3dde2d -->
<!-- inspected file_document 20 dark 7aa0a8843f0c619e90ba8c80284eaf0d81239bac989f6cbd024efcfb6262d8e1 -->
<!-- inspected file_document 24 light 419d852d83886131a8c27a07257132af066f68d1102973b2cac01e142b30b1b9 -->
<!-- inspected file_document 24 dark 93f0391965d18bc36c60f30032a8d5cb64ff7a8321e0d478566fddf213e83484 -->
<!-- inspected file_email 20 light 17467e1291a6279d402af53c25777dde06b4bb3bf5d237fc42f227d705b6bc10 -->
<!-- inspected file_email 20 dark 9980427d11cfb745d28c3e226fc6c98b4c2fff0ad522f7d3b70bb827cfd28eb7 -->
<!-- inspected file_email 24 light 741db5e53ecbaa513985c3bfe743e665131d5e8dc00e21202b1ea27ef35e9700 -->
<!-- inspected file_email 24 dark c992590f68ddf11e89230204a605ff85dec68a9a4f2631e21faecf2c31189e0e -->
<!-- inspected file_explorer 20 light 10e59cada7084ffbc183d6947f8f5aae7eba92fff941c7560a92f421fa139461 -->
<!-- inspected file_explorer 20 dark b195fe109d87cca0cbbe2df924ef95c58f4e2e2e390ffff40e3f63d69cf4229f -->
<!-- inspected file_explorer 24 light 7ff142257a6c1f22a4e3bb9efe3a979bb0918feeba4574e742bbb8cd6017fb01 -->
<!-- inspected file_explorer 24 dark 83b9addf1f20fe4dff452f1151197905670d26b0cb76b272590eee37f75e4f10 -->
<!-- inspected file_font 20 light fd550b785dff08eb19f223c42be189e3f5016d2155515741d2c0206ba659dda1 -->
<!-- inspected file_font 20 dark 6545d63959f6465988310a71686949dcc02fb855afa66b7d8f4c5ed1a06e5f46 -->
<!-- inspected file_font 24 light e91dec236304f9a4327ccb79b1e4dbf99ed87563d8669ef012b1754bb4c15ae3 -->
<!-- inspected file_font 24 dark 1f3514810755590b224d8d9beb2de66be59bd36e17dcb45ed0f7685d16a8899a -->
<!-- inspected file_image 20 light 97477d3f36770632aa878804ce37ed8c16922cd4fabf869b6b08d0019f603505 -->
<!-- inspected file_image 20 dark 6dce2ee3642545372d6e19a6cd2622973324424a5e2c265b5af52ed3fe04b8dd -->
<!-- inspected file_image 24 light e25e32d9c85fb6c25a3d04785da2e54114a7a6c1b05e853396319de32988bb23 -->
<!-- inspected file_image 24 dark 26440ed4a08d2ae97b8d3eadff0438852c02e9985d6492401de1f2c708ab767d -->
<!-- inspected file_package 20 light 0391ea5bd0128aac922995823cb559feddca8da5aff7564514d1ff8433ec99e0 -->
<!-- inspected file_package 20 dark 1a14831478d1b50e628dfb6a9ff882c23b1b0d7f490fa9ae50973470a08171ab -->
<!-- inspected file_package 24 light 2bd865a10c9c5b96464bf5643b22b17cdb80726e09ef7542a1dbece353dc417b -->
<!-- inspected file_package 24 dark 0c665f84200e82ae0ea8564d50651f79979c8077a8fcfa046badcc2d9ff2819a -->
<!-- inspected file_pdf 20 light 9b4967d0633de300b520ac94dd9cc877a338ea3103cf5cbd67d344e16f94165a -->
<!-- inspected file_pdf 20 dark e3fb4363053e8b3738a53c3304e4c5ad5e20a6a1ec782f1c9bbbd961b9f52f68 -->
<!-- inspected file_pdf 24 light aa8038eb6755fadfcf2ec4d4c8c1eca4e540bf7d9726d6ffe4d6eb5d513a68ab -->
<!-- inspected file_pdf 24 dark 5c464314ee410c28176e0c5b2c1c769c6e3f9f9fe37a5191f7565eba3548a74b -->
<!-- inspected file_recovery 20 light bef57b74b94dc93d7adecdcd4f34226838338f419d896f75cb732fb60687320a -->
<!-- inspected file_recovery 20 dark bfc48b13ce25e90c1db7b6323d4e86fd7a9afc73c3b58ad76a10ef44a584a939 -->
<!-- inspected file_recovery 24 light a44f7e5975d78d4795e099e21eb83feeabce93198927816d943f1c732a7d9965 -->
<!-- inspected file_recovery 24 dark bba423628d969a928c6967d365d92f800c621e018fecc15e75694e7aa2980f45 -->
<!-- inspected file_video 20 light fef80576186f05a5e5c8978eb60330a1817dc962481e8e72439263c3489f4859 -->
<!-- inspected file_video 20 dark 4fa9fba2eebe07323a9d6da974e975125d6e3eaed7fa43d4f1c169ca0138b919 -->
<!-- inspected file_video 24 light 631620e6eb62cdcfa4134ec127fc42e51f7435ea652bb8847e52eb1f7c338df6 -->
<!-- inspected file_video 24 dark 11128646a38c19e903c95a29bc1cc78eabad5d9197bbef542896dac205bdb02b -->
<!-- inspected folder_closed 20 light 9c5b83f133e5d0ee3ab19a2ceb40c70c2c96c62469f057ce75ea79cfa41dc138 -->
<!-- inspected folder_closed 20 dark def8aa5abf4f2753033cf268c8521a16bd6d41f42fd23a1c152b5aff9266f3b3 -->
<!-- inspected folder_closed 24 light 489b62c76a4a89177442822df65bbdef50e1acb76147bd8d302f4c0e869b1aa1 -->
<!-- inspected folder_closed 24 dark af50e01f33f450cecbf3165abb261c404a302dd80e3e4671a8feae07688fc602 -->
<!-- inspected folder_desktop 20 light 7cfaca8ebefd4d6040bd42ef3496122d3d3f86e62aa7ccbdd2f25b36a2136323 -->
<!-- inspected folder_desktop 20 dark 2c9468f46dae1d64cf5fb8478c96ab728549ff054bc5ff4d569e0c33cb8a4dee -->
<!-- inspected folder_desktop 24 light c3deeb0f5572fbe6494aeaeb9eacc4d8d8e195e34033a508e4b0c72f9251fd22 -->
<!-- inspected folder_desktop 24 dark 013d1abd5e2405b2acbd6fd80f73c8000ca23691a14bd4da6bbfb1f323157af6 -->
<!-- inspected folder_documents 20 light 8ae242591eb02132854c05a049a3405db1f4e51de80ae1f2700f66ee414a3031 -->
<!-- inspected folder_documents 20 dark 19767bc5511891030411d38d772bda00f8c24dc019373620ed45b154aed8d3ff -->
<!-- inspected folder_documents 24 light b25969b824b91ccf463d4f79d4433cdaf982f59d8f3d163b46dcc9d3d631aa07 -->
<!-- inspected folder_documents 24 dark f8b7ee536ad097d6112097871b588fc5761674af9f1e689f49e10f51f0e14927 -->
<!-- inspected folder_downloads 20 light cc86a9b85db2777aa788bb3420cf5e0aeab951323716ad062dae5aecedd9a40e -->
<!-- inspected folder_downloads 20 dark 332ead4a036bf379d1a2cca1cc5432d1741f7304fce91b6e68d672c98bebcc55 -->
<!-- inspected folder_downloads 24 light 0076d758163029501afee32b3daf8836647083eed3472ef2b5a7160d13e1fe4c -->
<!-- inspected folder_downloads 24 dark 2d2a2f8f4e979a5712d7092a19bd47ed40ec1ee6c47a7daad29aebed514524a5 -->
<!-- inspected folder_libraries 20 light c4f5a419ea4e86af0d68e5ec8262a8ac1b538bedcf247df113db4ba55bafaf20 -->
<!-- inspected folder_libraries 20 dark 7b8cff72ca44f89585f762c9ec479d8a1bef6928649f7907413149c068fe7b1f -->
<!-- inspected folder_libraries 24 light ba7b0f92aa746f13d69491aa887f01b196ec2d76ece0a2d4412d542f9c24aab7 -->
<!-- inspected folder_libraries 24 dark 81555c7c9700e0df53488baa39864382e85ef905b1e1a0eaeadb1875c4b34289 -->
<!-- inspected folder_music 20 light 3bca4f8e4b993c34aebbd61538a128535cffa09b6650ed92118f433ddfd06def -->
<!-- inspected folder_music 20 dark 54f7536001c70dcc42588095e3bd155b9120340228c10f3c700b9c2a2778e9e1 -->
<!-- inspected folder_music 24 light 5fc14c7bd6f76d9de0f6b3d237645fb26318d8c1b056f5f21a678379ed7c672f -->
<!-- inspected folder_music 24 dark 836554683cfbd5f577bc8be009de65dfec2dcecf7cae480879a59446825eccd6 -->
<!-- inspected folder_open 20 light acb807a05c4b6cd1f461c83a7a3a302fa3977281365dd9c4b66c8d631795aef8 -->
<!-- inspected folder_open 20 dark f213ce50b283afdbbe8192aa1eb1f3afe76ef6f9db5b14b262cb1dd9bd9c2b27 -->
<!-- inspected folder_open 24 light e26d489d334ccc68fda3f9a8532fe0fa264a524f2887dcfa789257c055993498 -->
<!-- inspected folder_open 24 dark 435c5b0e0288cec7626e597a8e755fde91f76ca729e1fbcdc690e677ccc185ac -->
<!-- inspected folder_pictures 20 light ea850f0fccfcd1cd6d997f91a9fb7522d58c65b2fd57d3b5232d2d321b8629ff -->
<!-- inspected folder_pictures 20 dark aed32d61e4390a9ff1ce237aa96766a6d4d491065802e174f8c0f1f375685624 -->
<!-- inspected folder_pictures 24 light 4dbf329b55fcfeddf4f9a61ce337fd50a6621ba184a6408808eb8e2227c0582f -->
<!-- inspected folder_pictures 24 dark 6b74bcf06ebcfc7acc499e985410b5093835a695593c3c55c1626de4f45e5474 -->
<!-- inspected folder_screenshots 20 light 02dfc0c65bc70375626e602d6c2e37f41ddc7ea973b0c3d2f65b6615c56e0194 -->
<!-- inspected folder_screenshots 20 dark 4dec23a2f547ba50dbda723ea2568d6ad16380b7564172cb0125784799d856e9 -->
<!-- inspected folder_screenshots 24 light 629cfe6c5660e9111fa94a449f85a5def5aa2821232b4ada4b8eb6b6f5daf659 -->
<!-- inspected folder_screenshots 24 dark 8046cfe9c158f53ecfa4877e8bdeb78ae30b3381839a16b97bf355476ffe3d38 -->
<!-- inspected folder_videos 20 light 53d4e1dd94eb8b89329df0e3045dcee7a9fb42f60c57da9db4d95fee222cb920 -->
<!-- inspected folder_videos 20 dark ceac21512e2087fd5fc074eac090e9f1051e135bb7d738ffa90da95f502dfc4b -->
<!-- inspected folder_videos 24 light e0934c18e2f4ae2fe032adc209d5ef419d15da411f8bbf07e30c796267f5c866 -->
<!-- inspected folder_videos 24 dark d67f6d37f8e97694977c206b1a256880bbf46b602f825a88fee00279ee088276 -->
<!-- inspected gallery 20 light 8cd7b25a4b4e71ede4fa76df2e34621481c45ad472ac9e75e2163483c7d0451a -->
<!-- inspected gallery 20 dark 05b38611c923741361aea6b8165a7f754dfe2171d4367761f0624af89b3a7976 -->
<!-- inspected gallery 24 light 9796583fb7ddbb0b10a1abd85088561332ed98ce2fb6ae28dc4fa5c838f85707 -->
<!-- inspected gallery 24 dark ae1c8a62c0d0268ec745f664c025b82116d1c377b392e13233a920a29e870b40 -->
<!-- inspected home 20 light 660864b462c8f5dd57ae946ffbfc659876605eb3507a0ebe269c709799260b6f -->
<!-- inspected home 20 dark e13e70edd60875b10a220389c079fdbefadb7bcdeebc91870921abe5ea5f1df1 -->
<!-- inspected home 24 light 88e4c7eba81c9293c24a7845dd55d7fd85a785c8a9d398ae75e3e4b13e240a17 -->
<!-- inspected home 24 dark 531fd7eea7b4df1b877eea9236c722e9342bbd839f672cab1b7917d66d0cba92 -->
<!-- inspected installer 20 light d6061797223154ad6d45f09c14a853c74fedd8221be270175b2b25dcf11c31fb -->
<!-- inspected installer 20 dark 48850c3f39b3bdec251d22640cda37e0d192232adeffb2f094bacc848a01c20d -->
<!-- inspected installer 24 light af7249e5276f4dd13f50120499988296a473d218f5104444f1ce3d505c2040cd -->
<!-- inspected installer 24 dark fd456333dc7fa941e7e5e82ad5db944962a52ed8124543acf9d25ca88e24d158 -->
<!-- inspected live_captions 20 light d08c27711ada4a4367d6e8653a2b4dda8414b8cd63e5b5c09985962b831f921c -->
<!-- inspected live_captions 20 dark 2c3e5bb9c3226d67ed6366ce25fe404db2a0f18f28159385b5a8f4358ee379be -->
<!-- inspected live_captions 24 light 826de13214f3ce308d61038d068eee74901b1616ce9f34054c60fd9ca5d90207 -->
<!-- inspected live_captions 24 dark e2d1fdc204c6d0b484861779a079765547faee398fb25a9200177bf857503a9a -->
<!-- inspected narrator 20 light e1824830ec69a60b928090594173144926e27ec70e4cffb8e32953665bcd0d6f -->
<!-- inspected narrator 20 dark 51a5b6fe323258f95466130b6a46c2d1b934be87ce699c18901890eb13b34666 -->
<!-- inspected narrator 24 light aeeb5623e1d9ba195f137b33ed3ae09cbfde2fe48e4c8822779f2f256f32553f -->
<!-- inspected narrator 24 dark c22a0a7d50dc6f0468cf178c81fca26f85b8f78538dcfd743fdba21cc79f64cf -->
<!-- inspected network 20 light 3d1048455be8a9f16a1363788a573f24609bb25a075fa536e1f3c435efcbce14 -->
<!-- inspected network 20 dark ffcee95473af338ef114b2638531fc9760358c42304bb2bc2f72fdb602d5b224 -->
<!-- inspected network 24 light fce88315a75bbfa752d4d60a3193b53abd0e115e3f00e08111c8040e1a77a90e -->
<!-- inspected network 24 dark e249e30c9214c04098c6ae5eaf964ddaf687728fb0e19e5537b43d15bbc4182e -->
<!-- inspected network_computer 20 light 30fbaec759a9335e8c69e87348dd604ac22aea31b6a3d17a4581bdbdf6f91eb5 -->
<!-- inspected network_computer 20 dark fe69c173463ab3adbe2318f8f847fead82cb5261b1f4ec82a59b5c1e8e3e168f -->
<!-- inspected network_computer 24 light fcd600b77958257285b664d87954ff440e79e28c20323dd1451399c1bf183ec9 -->
<!-- inspected network_computer 24 dark e99d76bacfcdf44abf9517219438990b7b686f5b08c500523f2701b5bf9a393f -->
<!-- inspected network_share 20 light 195dabab3b6f6ee9e2ca24aca18aa0890bad52e4b3020259c1534e3dbe46abd4 -->
<!-- inspected network_share 20 dark a6533a793061f2dfa34f184b4828d9b71efc9e9651556e5579da3fd156e5c3c9 -->
<!-- inspected network_share 24 light 5da8b4a6f977762102edb13893337e76ce89a4b9ef748a9b8df2173187c9c5b8 -->
<!-- inspected network_share 24 dark b7280a8c476b9b260bdc17b2c7126059fcbe654fdf6a737d5680401fd1ec51e3 -->
<!-- inspected obbrowse 20 light de77c894ab6beadc65c72b42832ed52b1135da8ee4ef7ca8164d777eb4409e3c -->
<!-- inspected obbrowse 20 dark 62dfc954fb608fa583693ffc049ff1da16528f51f30695038100f0d25de86346 -->
<!-- inspected obbrowse 24 light 1269ed41ea8e7e71b398578082cd7ae93048af678e7eb89c5c0ca14ef585bfb2 -->
<!-- inspected obbrowse 24 dark 59453a4c83388f501ddb9006188ff3b45c24429cc2063f87c355f3cc70596b26 -->
<!-- inspected optimize_drives 20 light 83957d36f75a6779e6034c9b7e308ca4450e359efa7c074c66269d0b10a9d4bd -->
<!-- inspected optimize_drives 20 dark 02d7c225454ae478ea30b18286b0ba410393cb0427178ae4f5e85d6d834b2f41 -->
<!-- inspected optimize_drives 24 light 7d962eabec4142c82a8aa89253b792e52b4b9be867a80dbc34e15ccc48a45d15 -->
<!-- inspected optimize_drives 24 dark 977b098095bb4c9957379b1973b4a0dc2e218d6f564ee75c90a85c58653464e3 -->
<!-- inspected recycle_bin_empty 20 light 9db4aed51c17172b9075db7d0b3ce684f094c42120d4d1294763ec5e66f63626 -->
<!-- inspected recycle_bin_empty 20 dark 08cbbc8d773ba2c05ef6c0a5e7cf4fc9b185349ad42d890e89b6466f4085a4a8 -->
<!-- inspected recycle_bin_empty 24 light 46fa042cb247805390547712384dc63402c5f6bfa4124bbea2f143122c6ce5fc -->
<!-- inspected recycle_bin_empty 24 dark 38f30bcdac1b6c562d9e325c83e35a475a548903a91c06a28e5c5457ab0498e2 -->
<!-- inspected recycle_bin_full 20 light 8a014f739aa67258affcd96eb8be4aaa6c6cd155c11b43c605cdb8cc899da4a0 -->
<!-- inspected recycle_bin_full 20 dark b0508f49b5fab302bfad10c5e7622779d00297b35bd2f6302e532785eb418f9e -->
<!-- inspected recycle_bin_full 24 light 9ce6f07e85604a9d77ba71019df9b2dbead4e5cc42cb78abbef6431ecb2d725c -->
<!-- inspected recycle_bin_full 24 dark 810c5d5ce41906b9d172588b9515211fb7e5627fefe7098558b50dacc88b0645 -->
<!-- inspected registry_editor 20 light f81d82f8adbed166266267001c48b5920e5e61b07420bfedcbc47c46a4dbbda5 -->
<!-- inspected registry_editor 20 dark 13f8258ad6d43f34a2e62b8a53c431049afcbc3a020b3065caa8f2103e12b3c9 -->
<!-- inspected registry_editor 24 light 104e0a529274b74cd808eef846a44393d301fd446a7a94e5629cffa695afaa68 -->
<!-- inspected registry_editor 24 dark 9fe2772cc7339ad13eeb6d669978bdfbd6f45a800990229a6a296ca5c088b8d6 -->
<!-- inspected resource_monitor 20 light b0fd137639a1b8792184fe23754270f45e4f470891e9ae71f6e99dec1f2ea879 -->
<!-- inspected resource_monitor 20 dark 88204a82933d4323e0dc0b7208c5f41a7afd7b3c41be45b0885ba88d84a5537c -->
<!-- inspected resource_monitor 24 light 6a6c527e77a91befd0f445326d89549f1b68c0d4dc8f340f5a278fa063399f3e -->
<!-- inspected resource_monitor 24 dark 03e567a6881bbad71ae26d3fa3a5b77e64d214370559928815e54ab6e877385d -->
<!-- inspected security 20 light 8f63f6dbd6085d4809642e35e50626a8fe49228fd430452d2c8f0f1b17e6cc3a -->
<!-- inspected security 20 dark 279896d465b92036a86a9f15f2a4d5fe1d69f040d0775f16ba2f127c2037df1d -->
<!-- inspected security 24 light 1fadca1892e836185d6ccc9e9c03d091936ff8388a9bd706397037b73184696c -->
<!-- inspected security 24 dark d802bbe6c4aa4a08a028ae60ba6ebdd8173b0fd3acf3f22b320edbc850b97150 -->
<!-- inspected services 20 light 7816ecb3b1b8ed42ac4deb1aa13066cb808caa31279d2d03e31587a986086a60 -->
<!-- inspected services 20 dark 07b986ae7d89bf9e82fef925907361ed7c117d41ab7864682e7d12b21cc05fc1 -->
<!-- inspected services 24 light 95121fb34f138568dc76e1e9da637b59ab95210a816ecc5c86bf5b7b459fb606 -->
<!-- inspected services 24 dark dacb34abe868a1744a511dcbbaca619a0a6086de5ba0d25825323b68120a0b57 -->
<!-- inspected settings 20 light 61a9f0bbcf3b62f2410a2271aa499189bd0f8972c2d85f1ccdc0a94ab96b89b6 -->
<!-- inspected settings 20 dark 063c7b17847f35002fa54228db8ccbe96a6a4163acee98d4a8d5b81d972c7648 -->
<!-- inspected settings 24 light 0b6eacdcb41436c1aeeb7b058b23fd1ecbacde29a8f691147c3db70d62a54bdb -->
<!-- inspected settings 24 dark 4e0b63e34fcb88cda1283e50e69079d22e31782e9f674b8c5680092febb0a170 -->
<!-- inspected settings_accessibility 20 light a908aa2c40006fe9d53a59ed25d777fa6b5e14a15aac72a83d3de4f921b5c84a -->
<!-- inspected settings_accessibility 20 dark 7a3dc35fd18b752db532bcebdfcad495928a778e4ff64db49d9a8b769212c8e1 -->
<!-- inspected settings_accessibility 24 light cee7388552a5c46d3c0ea6274b39d9da63c37fef0e1e0bca0fdd718caf026adc -->
<!-- inspected settings_accessibility 24 dark b9fe2f4b4105111b9b4b028d6a0c426450df62e717241f0883b50a45532af28d -->
<!-- inspected settings_accounts 20 light 429419ccd78eb1bdd5bc9fa71f305e859ca9f8063864b15d1699ea4d166052f8 -->
<!-- inspected settings_accounts 20 dark 4614b4e257c2aa258b65bb6ad4260ae1db4dbf5ec3d3fbb0deef26dc0e9a0017 -->
<!-- inspected settings_accounts 24 light 7f5491a8afa5efe371e54e0c50f2b3540f418045180d93431000687e6bbbff6c -->
<!-- inspected settings_accounts 24 dark 178455954b72f8d8e58f94ab466cea1bf0871e2b0167cea5d46e958c0cb552c5 -->
<!-- inspected settings_apps 20 light 303df786b9279528deb355d4582cdecbc7bc1ca337da8a9653b6e7f50c72de6c -->
<!-- inspected settings_apps 20 dark 02f5404fc5de2c457ce7157c1379fa0345b2931a02c9c1c8ddae9e719db2119e -->
<!-- inspected settings_apps 24 light 963ab2db8a54fefa3f23d956a4d94835b2895e8bd65c07fb5a61b4097438b30d -->
<!-- inspected settings_apps 24 dark 549e79f025e6525241cfc98bd5f012d6414b282f9964c6ff54b10f4bf3bd7f1e -->
<!-- inspected settings_devices 20 light b3907b4e480df716bd4b9d1fef6846dd3ab74b770934f2c1d0f36b5593d993e9 -->
<!-- inspected settings_devices 20 dark b82c080d8c2325ca98b9630834365e8d7f5e0ab5b756a55d42fe8a59e8b7a76d -->
<!-- inspected settings_devices 24 light ac92e3cc9f6171358d42498f6b3b216145b0d6b456b83ea4430f7a9dbee2a3c3 -->
<!-- inspected settings_devices 24 dark 53e5a9218ad9c06764c685734138ea0c53daadd1eee53401b17b856f9c30b39e -->
<!-- inspected settings_gaming 20 light 832af1028553fe311fca7e26b38d43adf34e30b003d713dbc27ffb0cd52ff7b6 -->
<!-- inspected settings_gaming 20 dark 295c2811025daf52d24c51d88781be44b41e6a239d4a75817727dafb63b26e9b -->
<!-- inspected settings_gaming 24 light 51ebe9322e5d23e7ff267aed129a3849a07296ab0f9f9361fe1ac16666c675da -->
<!-- inspected settings_gaming 24 dark 2e02e982a24b4e7e22e03519301cab0c551a03c6ca2d508301ff128b2557401c -->
<!-- inspected settings_network 20 light 71558582e2766c7c8efe62c3fb50dfcc6608ea716e08f7bbf4a7e57e20327f8c -->
<!-- inspected settings_network 20 dark efda874880de4fd938697083b179cb5dc0ce3250f5ce3b3ac059eb2e13dae41b -->
<!-- inspected settings_network 24 light b863ae4dc463a3fe7d20871df981efe375d8a4f0649574186b0fbd3a3289c2dd -->
<!-- inspected settings_network 24 dark 512ba8e44bcab199d1874f55c11c4b7cb34a197c3d06c66b731e04507bf4f7d0 -->
<!-- inspected settings_personalization 20 light 38ac0bae17ef6ef61b8686bd0c67d4a2a6c6bcf3ac507900dbef36eda3401817 -->
<!-- inspected settings_personalization 20 dark 17da55249156aa929a76fce60d7e59040082bef52beb70aa08107b0a32f5e44e -->
<!-- inspected settings_personalization 24 light d27e175c923e6fc3c34faffd13209510a695f35031f9b83c7bd6c573876595a4 -->
<!-- inspected settings_personalization 24 dark 145317c6a301721ca4ade15b3ed808b141efb5aa161d3d474f33af429ebc54b8 -->
<!-- inspected settings_privacy_security 20 light bce13e90a1c03649a6ea468fa8fa96d96bde975735ee1bede11ad74471426336 -->
<!-- inspected settings_privacy_security 20 dark 62f5d9df286bfd3d5f91e3854a5017f8f0970190e4a1678fbbc64bfcb73216f5 -->
<!-- inspected settings_privacy_security 24 light 68c8cb58e767e01b24142dba542da6354ae0668bad5142603d04b38752a7c43e -->
<!-- inspected settings_privacy_security 24 dark 917fa4f7fbf2048b656ca2e71fe4427bfb15ad4ddbf468456e87c280d088e16a -->
<!-- inspected settings_system 20 light e161e4ee3fc44eaac17617fde2d8ca3b75454d3eb8feca09ded5b72fe9ab9723 -->
<!-- inspected settings_system 20 dark 7f0e5b3eb1c9288cc5e070f3be861c4bd8a61507690f192963196a630695b232 -->
<!-- inspected settings_system 24 light c365f3a5898b6afb854063830b6e3be7039ba495ca9350846a9555f5f471e8f5 -->
<!-- inspected settings_system 24 dark 74dadb9a46d64184fd2d3b0a54784472cbe2b76f07ad4f1d503dcfe2a3c5b9f1 -->
<!-- inspected settings_time_language 20 light f1b75a398f013dbb04e1ba2f4d947bd74fa802fadb683718671c84a6e4acdc50 -->
<!-- inspected settings_time_language 20 dark 3d301194ec2df5dce60c0e819f730c117e96a4e3e430b8ad0a321eb879710bea -->
<!-- inspected settings_time_language 24 light 26bf14dd79bf009b3fd568d70b8065142452daebfe08680e9a5fc7a149866030 -->
<!-- inspected settings_time_language 24 dark bbbd09c5b6ff442111d1cbb8eeed1c6be171c311ae587bd3e7df6ac4fec55f43 -->
<!-- inspected settings_update 20 light d0c62aa78a79c3a5c9822a230175d7455243889cf211202d252ffb7672b16b6a -->
<!-- inspected settings_update 20 dark 8f5ddb45efb0c093016806b6bb8260cc319a0de93499aa953b3d205df6deb6a6 -->
<!-- inspected settings_update 24 light d31379bbe443cd762178c7c47015e21aff2a80aaaf1e9832079b7b988c41c30c -->
<!-- inspected settings_update 24 dark 3f947475ff0429d1a4490445da75c5d6909a63ba98a39aa0eb3fe9fee9d4ed5c -->
<!-- inspected snapshot_manager 20 light c7d7e2897b7e268687c88c1f9a14bc851a69000f441abe8a6d4eadad217308f3 -->
<!-- inspected snapshot_manager 20 dark 640ba7c275465bee83ca51f3a0832c6ed3f8b31db313f00944192027ffe4313d -->
<!-- inspected snapshot_manager 24 light cbb993713e3ee4702239882e76dbfde0b41f6a6afc236aadc0ab2e399a5fc25b -->
<!-- inspected snapshot_manager 24 dark b6bb80df4bc88d8227b7afd1988e8246b443f354e6b77af9f6da6bed14e89509 -->
<!-- inspected start 20 light 2fd42fe53a319c1d3f30dd4f40a72268a3a6896dbd4e7621eeef31ad561574fc -->
<!-- inspected start 20 dark 850d9cac697d388f1267621aa9642edaa32e11d8bfab22de8538a0a429bf4c81 -->
<!-- inspected start 24 light 9cc38ef7b2eafa43038fab07cbec2b640282ba05d2f1bf94d3d287c70ef7519f -->
<!-- inspected start 24 dark eadc1976135f44447074d773bb5689f5f5d9653b25c2fc9143fe4e26ef05c1e2 -->
<!-- inspected store 20 light 96346042551e85d8ddf6b4095c024d9f217397d0c87fd0ccd47b8e65193e81c3 -->
<!-- inspected store 20 dark 5190554748601788d622d2ff08b51212852ca0fe909a9780acb8099b93d70bc1 -->
<!-- inspected store 24 light 5989d87a968e2199a209931e72a2ed33b1d604a13a5ac8e6b5f2b48b6ac66725 -->
<!-- inspected store 24 dark b1c7be29a6e76510d49f5e116b1d6edfc3ab43fe080df64f0d5d103ab6e1a2e6 -->
<!-- inspected system_information 20 light 2fc7e7e591a8fefb2783a752d4e2b475fea65d8e2ac679fdc1e135d1ebb6316a -->
<!-- inspected system_information 20 dark cfe3b5f5c57b87d6ba0a851b1a9e30b09c3f3938fe4fe6008178573056218302 -->
<!-- inspected system_information 24 light 2266f18789403d0b3b5e5d3beb39c16269d5cde322db5a7d0edefd5d634452d3 -->
<!-- inspected system_information 24 dark bd076e3f28f171c1e5aae0c75d4d5d2867d72c309a441608390712deff3460e8 -->
<!-- inspected task_manager 20 light c4446d2dd448ea03908b7e97c310969c78a7f1393804bc6b6450f6643e144cc8 -->
<!-- inspected task_manager 20 dark 795901cf25819d65aa9582e8c35619b5890449ef7995ed41af1895350cc57dce -->
<!-- inspected task_manager 24 light 089eb6236a2f5b4ba9a7e53e42d26a62e3d22769db976c9a1bf786ab4f786715 -->
<!-- inspected task_manager 24 dark 816654e283764a0ac5dcd29d3e938433f7908097d6bd1e8ce9e4df5331b6aa21 -->
<!-- inspected task_scheduler 20 light 20c86df8b521b99fb5f62066df569c7852cdbbcc0f5fa132dc10e9a6c94e9225 -->
<!-- inspected task_scheduler 20 dark 5becfe1ef72267a163597d58964bba37cc9caa7838b2845b7e445fd274779045 -->
<!-- inspected task_scheduler 24 light 8fe49665cf5f25dc7a8b63334b0430df7a89bcf001dd2f6fe131d674707ec932 -->
<!-- inspected task_scheduler 24 dark 881d8d49b54a3464b0fc20e88ba0fb313442f3cc3a04cac308c2fd3b5073817b -->
<!-- inspected terminal 20 light f8e49f45673b0638c7201fe5a54385527c26e7b70b1156f19c84facc4f68fcb6 -->
<!-- inspected terminal 20 dark 686de009135f35623015097a5efdd281c8f901033ef15c83f6544c2af79b509c -->
<!-- inspected terminal 24 light 92cc1f09311560d4e36b624eed75702ad8f1a8e6d05fead98fec8806e980b3e5 -->
<!-- inspected terminal 24 dark 53df89acc43bb08614cd5c79191e8f4a1288ddb202f9a5f4b5b18710f4ff4c64 -->
<!-- inspected text_file 20 light e31cd54c3b841a398aeecf26d8cfddb4b724afb3919c52a1247c916d453ee367 -->
<!-- inspected text_file 20 dark 25f1fcb83ca2b910cb000e62a874311720f13196ee670ef65d8f96867824adbc -->
<!-- inspected text_file 24 light f9da709d619b95a574f8de7e6b35027d1aac14ef823cfce3adf491eaba53e460 -->
<!-- inspected text_file 24 dark 61bc50892097465ab1fddb3aa83b31f07184a7e643ff2294690a697b21e9ec5d -->
<!-- inspected user_avatar_default 20 light 4f206de932fffdca051ff5d53f44da4bd032523edd7511b000766abf634944e2 -->
<!-- inspected user_avatar_default 20 dark 16fa4ef08f272af734673fb5421c05ddfc122d55839417409c7c17a24bc0cddc -->
<!-- inspected user_avatar_default 24 light bc77c35d06d69ed969e9a63c1bc6e1baf988fb9f1bc2a4d94797485b783decf8 -->
<!-- inspected user_avatar_default 24 dark 6148c1acef86d5c7f1cd83276431fb60d418bb6c5fc9e4544d4070d642974569 -->
<!-- inspected user_folder 20 light d55ca8ac5cd03627704323813855db596232c85b1c3c81c39966be8a342163df -->
<!-- inspected user_folder 20 dark 18277678abaabb15b61e45e876f3fc83b48b4dddfa58f128f1e1b2d8c06fae97 -->
<!-- inspected user_folder 24 light fa4de9706cdfae87de043b98b4029757ab3e65192e5e1741b94557a2d9da4239 -->
<!-- inspected user_folder 24 dark 1cc3dfe7549c71da88bce2f14a02ee51481396eb5f049a9ca93c8f5cbe16f149 -->
<!-- inspected voice_access 20 light 4aea85e14690b209de16428a6936cb7bbb618f4eab903da6cdee99d5e3b8133f -->
<!-- inspected voice_access 20 dark 0ac96d691e887bccd6ad7be6e527b1842ad03ab41a9e5859df46e45c29511e62 -->
<!-- inspected voice_access 24 light e28da7ed36e83282e7bc681e5ab4163a3d78c1536592cd21454a131e960c93a8 -->
<!-- inspected voice_access 24 dark f1fcd8d3066afba710bc1fc1ffce47bc40f0883b2182755fded3fd9f8e9b19e0 -->
<!-- inspected widgets 20 light 9a12fe74a57a7b2c207a16f9aa9459e49fa4673973839a1ebd1f66e4e00aba9e -->
<!-- inspected widgets 20 dark 5f311d6609db20f5c87bc52438751ff4dafb15c88ab08fb53667c414df5f1465 -->
<!-- inspected widgets 24 light e5dc819afeca9dcb4fd1d12abeeb1fe9f97c2c438af07821cdb0f645e138dbd7 -->
<!-- inspected widgets 24 dark 970bf70ada19844519e7209adaccd3aa79d1f730186aa9b291aaf37b570f08df -->
<!-- inspected windows_tools 20 light 6b65e3fce5702889aeed7d8d44448611021330765e31da98805f93985d24a604 -->
<!-- inspected windows_tools 20 dark 26bb1b2b9e0470a576296427b507418360081e3695989b2882a844b1376d1eea -->
<!-- inspected windows_tools 24 light ed5dcbfab0c8dd1224d66518fc2b1d11d3dfab884a1db74da6d5f35aba6f595e -->
<!-- inspected windows_tools 24 dark f14cb2ffa292e3aeec10c500dd7e540ef329551e8f6f80643d7873ce225a3cd6 -->
