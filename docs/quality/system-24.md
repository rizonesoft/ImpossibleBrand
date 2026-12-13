# System icons at 20 and 24 px

Input Brand `fdd3139`. Corrected art and renderer `d181956`. All 88 approved `icons/src/NAME.24.svg` drawings supply a display render at 20 px and a shipped `icons/color/24/NAME.png` at 24 px. There is no 20 px PNG. The results below apply to Brand, separately from the OS comparison.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

Measurement SHA-256 `450de746e668596fef0affc6c4d8be91e41ec27eaebc6e0e6a8979aaa8b57dc4`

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

<!-- inspected camera 20 light 6ba9a92e726688667e1f3eba4c7b4756c23ca296c9324ae5f19e2589e1a193f1 -->
<!-- inspected camera 20 dark 37250779407a30e8d166a948ad55ea29a94c8cf2b301dc985e8a4f616a4d04c2 -->
<!-- inspected camera 24 light 9fd8b9370272071d1b3f125a4b10ba3f5f647a3cecb92ff9b2d6d0df174eeae2 -->
<!-- inspected camera 24 dark be40634c3c62573312aa1eea090a57b16f1dcbd7be003af90a0641afd257da2e -->
<!-- inspected cloud_files 20 light 9c45f7f899ab6c8e974a3e64757dde91092c3e5c27ec98cf06c16023e40e776f -->
<!-- inspected cloud_files 20 dark 679a55997d8652569d5e2fbd487762d5ef6c4dca9ab3a97713fd46b6cc518f15 -->
<!-- inspected cloud_files 24 light f17958c04265c98a1086074005ea51614326bd73c2e3e23cb79b63fe8818f4ba -->
<!-- inspected cloud_files 24 dark 7066f1fba2b72c544edfbb0f29b5b2d05920e61e73f9726f3aa70933bb550b8f -->
<!-- inspected computer 20 light 456a8aaeb411390ad4d4526d09ecd6efe902b3533464e4aa6945b4cb3ce9d15c -->
<!-- inspected computer 20 dark 969e72273393c9206b589fe1d6b84b7f7b183da580a1c37c1fe288de4cf910a8 -->
<!-- inspected computer 24 light 8c1dca1b43bfe91bd0146fc35ab15c4be79da8580ecd975cad213e8ee83e0902 -->
<!-- inspected computer 24 dark 826c86b05a1b514f7b8e0c12df78c2f5bdee5bdc22aee49bacdf45e0319787b1 -->
<!-- inspected computer_management 20 light 9b821640d6235a46a22d3e3824c28a98a58db1e573c5477c19ec368c646b8fa1 -->
<!-- inspected computer_management 20 dark 73163911427fe2b959a28c215d1d085a2f0d00fa1e80173a87fae1d8415f2c77 -->
<!-- inspected computer_management 24 light 2a4e30fcc9262e566d678ca1559023bb68671533bf2dccbf250122131aa80e6d -->
<!-- inspected computer_management 24 dark 1f2132fda85a0c2cbbfba26fac89f45871ce39faed407e24553963498c5ce2ff -->
<!-- inspected control_panel 20 light 24cfbb4ff3eda8a4cb85b2b4d4f5d275f8d979b7254e1548cd6792a41e1cbea2 -->
<!-- inspected control_panel 20 dark 233b2d1fabcb73835c7360c6e50d02ed8661e275972d436591fc2e9b98f0f7d8 -->
<!-- inspected control_panel 24 light ddc4ae3a9fba1f22b2020f5e2c804ed739a538dc3e205f237a2cde2b58857e7a -->
<!-- inspected control_panel 24 dark 106526a5ee90ae2f88b413dc33b7a4a7f0f4daa4684e8a9cf743643101de1f7e -->
<!-- inspected device_camera 20 light bccd8cb41ab42871840f676e1beaaed01321893192d5f5ae606ba55eafc9e665 -->
<!-- inspected device_camera 20 dark 7a9723fca02727e78517c307808060f88368570b664f5d1aea0a6ecca592e928 -->
<!-- inspected device_camera 24 light f8e56076318c783bb900e7e432620ec3f4af1b6f710417fbc9f8863f5562af46 -->
<!-- inspected device_camera 24 dark 65049fdfb6efc20fd7145f0900d434c00d110696fa1874ceb00b967a3602407e -->
<!-- inspected device_generic 20 light 1fbb8acd39dda1756f1bff2845e02f7f2944c4e7fc67218f704435300b967488 -->
<!-- inspected device_generic 20 dark 945396d62e907cbc168b0f8dec27e31bd30aa8491e07cee2bcc2a9c2cf86d6c5 -->
<!-- inspected device_generic 24 light 21116c076470a22682de02b71f94dbb4aa648deedfcd9007c5768b815104381a -->
<!-- inspected device_generic 24 dark e68db755d1d5e79bdaccc49a43819dff967029e04aef7717f29ea97073c7ab4a -->
<!-- inspected device_keyboard 20 light abc7c1cd26d390cb66e823a93dfd354a68ea08e8a7b4ad4e3b2af8fe149e108e -->
<!-- inspected device_keyboard 20 dark f51eed2db300cc7cf81252fc47e03bfd14e37dab1fb2cf4e71fd18d690adf6c4 -->
<!-- inspected device_keyboard 24 light 87acee18243bd89a162eb4a1f797734af250d8d897a4d0e4334e68f97ad3ea5a -->
<!-- inspected device_keyboard 24 dark 25345692dc3a6225c542262a8f9fd59ca72841eb58ed37cce98aae06ba961976 -->
<!-- inspected device_manager 20 light e6cb02dbf95af91e493fc3ae20f0dec23a62ad5cccc2cb088180db8264efb461 -->
<!-- inspected device_manager 20 dark daebe67b6f66aa9da769699cd82f425db076a6b880001f2ce91925548403031c -->
<!-- inspected device_manager 24 light 96678420426f6e0a567aba502cc0a26af0e7bb157fe1760a86310b560d025705 -->
<!-- inspected device_manager 24 dark 5aac8236744fe0c2e65dfc208b5ef948c40f15a545c3ffdfc4118c0684e960fd -->
<!-- inspected device_mouse 20 light 04f2ff42b519b3f84bee147d153ad04d3d0d8ad4b85b057b1ab4759e4a97757d -->
<!-- inspected device_mouse 20 dark 7bdcccd62ac22119e6f4dee4352404cf0c66db0c0676028e8742d812eac88c98 -->
<!-- inspected device_mouse 24 light 4acc8577d4f81cf12ceea04f98bebf21173d00b4ddbc6d8afbca6a54cfba5232 -->
<!-- inspected device_mouse 24 dark 69581f322f293172a868d72f97e0a14ac116604c3278df0dbce73f63818b2c10 -->
<!-- inspected device_printer 20 light 1a163479a33a79bd59107fd1391ce48f6694de3544760e5833acbdfb86b6a849 -->
<!-- inspected device_printer 20 dark f7a78e80d45a67eb54499fad4b954b1a983df408cf050c170eee8e091d5d14fa -->
<!-- inspected device_printer 24 light eebf803b82a5f0e89e20674592baf88ebf33b86c668c00cbff4faa130dc49aad -->
<!-- inspected device_printer 24 dark 7b266edae97cd873bf40274b5b9b771b166d233a75201d040d04e7c53535aa01 -->
<!-- inspected device_scanner 20 light 52f3fa127118035224f29f5c1f63e4ecba611fb05df499cd5e0b467b248fb8a6 -->
<!-- inspected device_scanner 20 dark 0825ce05b4332ac05428e6e90296955805bd56b661bcf9cc5910719c4a31dc91 -->
<!-- inspected device_scanner 24 light 960437c687d9cf0c266d96fe7c7ad04abbea307015d0778b05229cd1d5ca5e74 -->
<!-- inspected device_scanner 24 dark a539d51fb3916b24171af6dae02d29b51d6f902c396fb1e551d4587d2a67322a -->
<!-- inspected device_speakers 20 light 73fcebdd1f278ec958988205607bc6fdf2de04d0e5b531d092009538850001c3 -->
<!-- inspected device_speakers 20 dark 5c2851d5227faa1ca1c898685f808bbb1d7251ede499d06d34f88fa5eae16c1a -->
<!-- inspected device_speakers 24 light 5bef01ce2c1e6dceb70482292596233e701e0684522f936742328af9717ab9ce -->
<!-- inspected device_speakers 24 dark 92dedb0143faee7e839b37cbf6ecbf5c429486cd0ab9d5a193f5518c38bb7e17 -->
<!-- inspected disk_management 20 light 9dcbf161face08bccd04fcae72b59388cefe571ef22e57e7c8202e05444f8ee3 -->
<!-- inspected disk_management 20 dark be2759c97556d39092206882d38680fc43c71c4a526094dc740af8c393a6a652 -->
<!-- inspected disk_management 24 light 51ba254382b3516086c7fdd9352157d4ec50a5d249f9b39c7768321478a852c6 -->
<!-- inspected disk_management 24 dark a7bab00d886bafdacb15a5e2e8c4d1a8fab4b20abde797a9dda9a39e37e9befe -->
<!-- inspected dll_default 20 light af0b3b2e8e24be56ca2f0074c0ca5fff4a58923aeae821dc42b5a87dfa095eef -->
<!-- inspected dll_default 20 dark 4757926c96fc72c7c244d8ee6e32519b13534f3720f5e3c5979daf9f0fa8e2cc -->
<!-- inspected dll_default 24 light abbef33c38c890f698851fdd36a6d910a654e8aeaa8e6a6e21dbeeed81657d1e -->
<!-- inspected dll_default 24 dark 601262aea5e38c70cbade70028fd0210ff48ab8e1fd7dd189fb184109643f471 -->
<!-- inspected drive_fixed 20 light f48f0f2e31149b6e4ef574dda51a06a54a20b36fbaeb7dc63c786f72c2142276 -->
<!-- inspected drive_fixed 20 dark d29429d17ebdf030bc2dd2b2cad853036eb5bed4cd4f6735b7ca87b5efed989c -->
<!-- inspected drive_fixed 24 light 6ffde23d2af96147b6f977e166904d1ac1cc438d415a360ea6042f4b9f46446c -->
<!-- inspected drive_fixed 24 dark fde6f43d405732dd6d2027d95b60723a8f3c41b1ea4f6e64ce8fd33b244c9179 -->
<!-- inspected drive_network 20 light 8da9564c7a9945696d1d31865ae25f269644b50ce806e74d7ca0eba203853bd6 -->
<!-- inspected drive_network 20 dark 23e3aa2b3cd3f399726aba4863b3afc51841f4ae95c3131a92991629a733d6c6 -->
<!-- inspected drive_network 24 light c697572ffd22c4a49057815f5ae99fdaffd7c7969ab764e943111b9517b8a12b -->
<!-- inspected drive_network 24 dark 8214448056d371788f857111133896c1b12dad40ef27a226f726c9c52f95b82d -->
<!-- inspected drive_optical 20 light 9935194965b3f3ec68d2052e26a073c717d08c52f77aa8fd368fa5028b3e0053 -->
<!-- inspected drive_optical 20 dark c0202d6c843d4f44d10cd0cd96deabba5a0cb71356961e59fae4b492c70d1b12 -->
<!-- inspected drive_optical 24 light fcb14ea695cafd42739970b2fe0f7be90db2cb120d668157ae9351142b5cc439 -->
<!-- inspected drive_optical 24 dark cae2272e134dc91db45bae2abefea05e864d85ac3665b9e1541ea5c8888192fc -->
<!-- inspected drive_removable 20 light e5658141a67cb662a6fdaa2862949d70600ee7f7af7191ede9987fcb574f2857 -->
<!-- inspected drive_removable 20 dark f2f02fbfd16bbd1afa22a9fdaea1ee4a161820ae2274ab346652d649fd859359 -->
<!-- inspected drive_removable 24 light e38a2e066b02ce74b1a3a8f287313a0274f26e9f8da6768720dd2e1fcb8518c8 -->
<!-- inspected drive_removable 24 dark e9502136ee52e045e9cfaed6e270a34f4b3cb9e159e446b8be44167fc3f31532 -->
<!-- inspected drive_system 20 light a9d535fc2481de4fbccee0e9285881ca8ea35f5adf3424b563dc7fdb12598025 -->
<!-- inspected drive_system 20 dark f161edb24927048bb99a8cb2940660b15c6851cbaa2021dc248147fabddc0b0e -->
<!-- inspected drive_system 24 light bcc790dc4fcddd8ddf9a031103df7a262d8765e0d4208a7b1f974e73922d48eb -->
<!-- inspected drive_system 24 dark 40222164c4562b41a2ee056bb7240ff9a7b804226a3d0c5b1b08ed1991227c29 -->
<!-- inspected event_viewer 20 light caa3b7ef0ea084a66faf8d262a64780033231e1adbe3b329dd59c6e46b9d483e -->
<!-- inspected event_viewer 20 dark fe039020085733c5a321963e2bfe418dbdd95ebdc5f0bf8f3a6f259f510384ff -->
<!-- inspected event_viewer 24 light 43df062d0b432de4650eb21d3afc674f844bc5702d26056a3293e6bf1d325d32 -->
<!-- inspected event_viewer 24 dark 467ff4cda8a757f9255107277e566bc02fc1010818070fa1141599e8566699dd -->
<!-- inspected exe_default 20 light 2b9580e5caad4df24bc882c4d4f96c14476568912d263b6884feae8810e72b55 -->
<!-- inspected exe_default 20 dark 948cd00f0208887dbfea5067bcec9eefeedefb2bc8e08f4d8f19c3adbff6f2d1 -->
<!-- inspected exe_default 24 light 93204cc4767beed69f640bc6eacdb5226da4437e1c9b25e5753c927569a32b1e -->
<!-- inspected exe_default 24 dark 2af38429d5f728dfc6733216f08443441c84e5056df9f50cfd6b8d04592a7538 -->
<!-- inspected file_archive 20 light 124d74665e64154715432c8bad3c74f0403bc50652e06cdd5ce1bd91f84ea73a -->
<!-- inspected file_archive 20 dark b25f161189929e043eb36469f6235fa548aed336f880c4fcee16edc9e71f064d -->
<!-- inspected file_archive 24 light b0c9bfc22768d2d0e83053a36eb136969ba625122053c5148a3142119c3855ad -->
<!-- inspected file_archive 24 dark 4c2eccf396bea79a20014395cca3fdb6e51e3d78974a22313ce4bfc57a53923d -->
<!-- inspected file_audio 20 light 0ed21bb3770b7fa91e0e1dd9069d046b94e19f29ffcbd3e531ec09a13da71ca4 -->
<!-- inspected file_audio 20 dark b9675a50c2e63955e9484eaf2af336655a946fb36bf4910208136008eb488c70 -->
<!-- inspected file_audio 24 light a60a5dc30b4b41c4a7bd1824987cb3d0aa6fa8b29cd8a9eda41255ee55f199f0 -->
<!-- inspected file_audio 24 dark 3831f2270e1219ebf60e5a4d60d4e50c79aab3987ebe329f0f0fcb9d0b5d47b0 -->
<!-- inspected file_calendar 20 light ddbbaad8a5c12ec4414d856fc818386bfc6a0fa2947f98ae01eafeb4d2aa4dbe -->
<!-- inspected file_calendar 20 dark 8aad43019650455513284634909ae9a47ff712b8af064f0294bd28578b29120e -->
<!-- inspected file_calendar 24 light ce9fefe86c49d32c5322d569ec335081df59298a5b411c94e65571836bcb46e3 -->
<!-- inspected file_calendar 24 dark f4e698594d2c1fcb4f6a29bd0e7fe89fce5642b0130ddbdc6f607187b2eb0488 -->
<!-- inspected file_code 20 light 27be0939e02c3622a14598880afb0bc5c0a94d14db18c0e433202a769436e2ac -->
<!-- inspected file_code 20 dark e2cd3c2130308c64eee4ee39db8d398daabf77cfd168afe53bec7c26d4b036ec -->
<!-- inspected file_code 24 light 2a6a3754d0a3313c44f3b2a62389b9c1d11fa87d4359264fc675088f9d12700f -->
<!-- inspected file_code 24 dark dc53e7ba4422f2ff0ba072541bd59d45b9a66c6e1e9192d0fc7860e71e2fc717 -->
<!-- inspected file_default 20 light 25635d6626d727bccf62b130741af2c2ab611b20a97bcad21a29589bb47e2e39 -->
<!-- inspected file_default 20 dark 22eecdb77b97597ba2652a1ffef2e849f544d55c7efd3fa5ad4f026557fd2196 -->
<!-- inspected file_default 24 light af4d777fe3a259e8c4693374e66dc30dc500de8b88f94d8a511dc04cecc55996 -->
<!-- inspected file_default 24 dark e8c3a955e21cacaa6257b6b55a9bcb9505a674f16f855a1fe68b21fe41ca7981 -->
<!-- inspected file_disk_image 20 light bc308f729c9575a4a4e596cb68cd5929fb7817dec317111ef83ecc9278a2c458 -->
<!-- inspected file_disk_image 20 dark aca1b341a8cf4167145884258d63abad3f5a71483ae42282d19958930122245d -->
<!-- inspected file_disk_image 24 light 1e8c8a8ecd0b7e0811753057aa579fdf1bd1d88254481bf2a07b0bc1339b8e4c -->
<!-- inspected file_disk_image 24 dark 109d788159c3099f2e2fdcd1c5d8ee1fef2eac6526fa4b9b8a2d6e86352b4c5d -->
<!-- inspected file_document 20 light ac21c8b45d6ba483a42b4443d0d84dc0c488a446adb4b7e6f66a6fccf75f4a72 -->
<!-- inspected file_document 20 dark d93db190d6234f6c8dc6daf69b9683b9e64cc86f9b5721c754a0db964885fa10 -->
<!-- inspected file_document 24 light db6ba5d0e6f6f8681d6e40b19bb77bb3868d42facbcc65b4635a1d65cab5e29f -->
<!-- inspected file_document 24 dark f90df2c4be7fcec8c7e802716996cfdde0421995c7af1902cf0dad9d12762bfb -->
<!-- inspected file_email 20 light cabfb2eb2c4990ede8fa8b781c6e62643c213490970452659ed529a2c51cfb29 -->
<!-- inspected file_email 20 dark 865ec5b0860a2dab0f3d6b4d8422962614babcd16a2c153ce0c9a81861605a6f -->
<!-- inspected file_email 24 light 8ff6d6612df1a09cd66ead02c998c9944a7838a7a5e0c33a9edc543bcb555d51 -->
<!-- inspected file_email 24 dark 6935effe5e0dbfb7ddefcb5dc5b5c5ba2a72e078bd1a3edf21931117f4ba58e2 -->
<!-- inspected file_explorer 20 light 2436f76f8eb80a27aef5fbb42886611aefde660981cbf4a2b71eff4e73cb2bdf -->
<!-- inspected file_explorer 20 dark 569155df4d9a67f58e1bad92aba3e52cfdb91c0b4a35bbd39036713eb74cd7ad -->
<!-- inspected file_explorer 24 light d61878509011da00a737f2f86334af29fe1d657cca20220febd1913246074c31 -->
<!-- inspected file_explorer 24 dark 9bad058edb570f21238e094069846e37986f0b08fc672b2d9d98943ffbeb3a2a -->
<!-- inspected file_font 20 light 02426fde57bde9cf4fec2b5c293154b5ac0ce0758d2ce1ec17264d1cf82f307f -->
<!-- inspected file_font 20 dark 93dc99fdb9a05c653651216afcf6283133bd18a7a48c433fc06211b67c85c544 -->
<!-- inspected file_font 24 light 71e859e47741dad9f2a1596fd7243e95cb24edfc719cc65422538bddd0d3a657 -->
<!-- inspected file_font 24 dark 5cb1e1a5d199e3f04676fd214c6e97e7de9e461d42ac3d6671a5a22d62761339 -->
<!-- inspected file_image 20 light 0d0ea83d7a3fe3662576fb2c998ee739fad41fd162d1f3b5bf8911db98550419 -->
<!-- inspected file_image 20 dark 17f9157b84dc32101f54fd951d9a49870846cced5ef80c9483d291376e92d2ae -->
<!-- inspected file_image 24 light dc51f985dced1dd3d40545f90abf1033bc74d69289fceefb2d50e5f115044102 -->
<!-- inspected file_image 24 dark 05e80b97a3f871481aba29ecd4517e16aca7ffdef40a5c30ab4701f4c5c3e9b2 -->
<!-- inspected file_package 20 light b2fe097b6c14ff888de1cf51a5a3a328a9804708593f51250972d4a2cb8daed3 -->
<!-- inspected file_package 20 dark c6ecb7792a3a746fb4913eeb56ce88f594ecbf46b6454b2829f0934c9d6b1ee2 -->
<!-- inspected file_package 24 light 7251a5348e61bc4c5c1c1092d1bbdea41ba0fb56b0b388d603fde6da270b5ab3 -->
<!-- inspected file_package 24 dark 6b68e9dc40300b064309336b806a24c2a6a5107453cdac8bf545a3749e7ae6f3 -->
<!-- inspected file_pdf 20 light e4a7b3f91a9d10590bd7a511463e126837369d0eec58f1ed4c9e57dd873f8492 -->
<!-- inspected file_pdf 20 dark 180819efbb4ba93e2897491079ec168740783433c3d8181b5278f9a4262202e6 -->
<!-- inspected file_pdf 24 light 21c26bf4ccebe6188bde1771612d53381182aacbaa0e8e17180d04113fb6c872 -->
<!-- inspected file_pdf 24 dark d272587a472804e29b33d55ddfc1704576282728515e64a351e961a627b71b51 -->
<!-- inspected file_recovery 20 light dd768c5f0a7da20a5a24ebe9825caac265f400c9b5dd240162b859beb62cb87e -->
<!-- inspected file_recovery 20 dark 89f691a149fb707b87594f4383b7080b1289336af229e060118387e9d2dfa915 -->
<!-- inspected file_recovery 24 light 9fa82c8205912657a03f50cfdaabcd5e7939ba43ee54c0cf3c571cbc0dbc45ef -->
<!-- inspected file_recovery 24 dark 8d31380bf3ba2554c61dfd34e2e59a621d21533569356bca0880a99e718b6e7c -->
<!-- inspected file_video 20 light 1024dc25a72d06f03c8a4fa7c2a650ce07a35760e38a60e280f6df4e40b5f527 -->
<!-- inspected file_video 20 dark 91f46c5c93ca0e1d4549bd5b57d8fc0033de71b9c167b01e9a78e0725cb55296 -->
<!-- inspected file_video 24 light 6c5ec6afed954eaa14563397c567dd1bc6291f9f9bdf40f000c6af3216d2ab4f -->
<!-- inspected file_video 24 dark 122e35d5ab9edf2a0579057eb4e09088cccbb64dd9e4474b0f8b0654291e3cdb -->
<!-- inspected folder_closed 20 light 0ccdfb7a11e14436867008161c944180bd8bdaa66bf4db4cf81ae0e3e9238405 -->
<!-- inspected folder_closed 20 dark 4ebb8a4a610e9ed9e932a1b56255a547576ad746c3d41baf2ed3867d38b6ea5a -->
<!-- inspected folder_closed 24 light cc3562c1d43c03b61f44a36d2518f28caa745b6d0747e9e3c0f3c6d47036dd0b -->
<!-- inspected folder_closed 24 dark 03761034920c0e95262a7eee14503ed729fe7c54241a6db804afabe5bbf63416 -->
<!-- inspected folder_desktop 20 light 4aec4225622f479d07daa1980762db17bedc033c09a1e5cf0ae032fcf4999019 -->
<!-- inspected folder_desktop 20 dark e75c76543d06b67b0b6aab4488737efc10460df2f363a060307ad50a277d0fbb -->
<!-- inspected folder_desktop 24 light 43584370147b15122d60ac75d1daba84cb0ff67598d66e8a355c8b2217c13199 -->
<!-- inspected folder_desktop 24 dark 338de14211356cb22c5d1841894bf0a90df741beabfc51a552610c258c5a73a1 -->
<!-- inspected folder_documents 20 light 01b247edb2abff6acc494f9d2d5b2e6d19f4b7c78117472765417abd0b7e4cd8 -->
<!-- inspected folder_documents 20 dark cb869f27dd5d955d8b68400e84c601e9e45f9ff1a80b224a85d27ecb0cc976bd -->
<!-- inspected folder_documents 24 light 58b575e0cf05f79dd632b301f269c92eda0c8e7d814ebdb30d208a13f9f78ac5 -->
<!-- inspected folder_documents 24 dark a00ce4eb82b6a80c7ba58247b2e0203de2ed9b17aa35a5dfb7607767261e972f -->
<!-- inspected folder_downloads 20 light f42f4341d6b44eee5513760e85896025e3e5279dd882ef823aeeb49239d0a735 -->
<!-- inspected folder_downloads 20 dark ce68c7145f9eab8e21e99edafad98c7e5889806bb6132152a6880ef363f23f73 -->
<!-- inspected folder_downloads 24 light 5ed883335f70903e52976b8dbe38b17954f78539aab3eaa72453536b1263d2ab -->
<!-- inspected folder_downloads 24 dark 8d2ee40fc88fc6fb75c0827ff7054792ea30e046f24189417fe8d3449f662419 -->
<!-- inspected folder_libraries 20 light 46bf37b58704b305bb5a742206a00c77dca51a7d175cb2a97018df8436c54eea -->
<!-- inspected folder_libraries 20 dark 9c2afb17505e76d76e83c1a7f56b5b65390939e7ddc9b03401a5954819febf4b -->
<!-- inspected folder_libraries 24 light e5c4319f1c8afdb17ed36e7b29a399c69f06ace461c5f4400e65309ba30d5f2b -->
<!-- inspected folder_libraries 24 dark 0b7abb525b7c3c415dd2a193373d7f2c380116c548d0277324253614c8561174 -->
<!-- inspected folder_music 20 light 2e2afa3d6f93f3926f9fae22d980a43c1c81ce506190416866f869c29c22fac3 -->
<!-- inspected folder_music 20 dark c190245f74dbb88cdc6862963963d65044d4dab1f07105400e757faf2f8c81a7 -->
<!-- inspected folder_music 24 light e0bf95700e4f36632992581f39b802bb68dc24a091a962bbccd7886528088ee9 -->
<!-- inspected folder_music 24 dark c26ba1a41d307b296163636d1c488d3558a9a8441958643d8b8c0736e0420296 -->
<!-- inspected folder_open 20 light ef1e797ca546f6b797ed92c36afc733423a71b29deaa75accc3a11f30dab0283 -->
<!-- inspected folder_open 20 dark 4675e6c3556636a12b41b8ece34653b4736e87a2cd6c684c88e367cdc7fcf711 -->
<!-- inspected folder_open 24 light ed85914bfc2eb93b11c2d34beec8cfda168393501734fc10e30d974e3e4e3c92 -->
<!-- inspected folder_open 24 dark 0a50272f1a7b3b6b1a0bf36ecb85b9561151d2c08b30cc42213fdf466c210a3f -->
<!-- inspected folder_pictures 20 light 7ed8c2a016d109360fbb93916cdd02009610f946ea5b2597f4af6649a05ff7dd -->
<!-- inspected folder_pictures 20 dark 7a987da8e3420c0101f4d0f6757551f8f4a5c3d88580b5e20ead0f0e4baad2d7 -->
<!-- inspected folder_pictures 24 light e7400e30cbab642772500596286298d749e3ef3b8d8ca117d4fb2a240786b09b -->
<!-- inspected folder_pictures 24 dark c10f2fc4ff0978f0849e6274645f74ff3fb31967a221b4102d80e22daaf21021 -->
<!-- inspected folder_screenshots 20 light a362f5000c3d288351edeada44837ac912b2bf697eeddb8ae2151314a7b1444a -->
<!-- inspected folder_screenshots 20 dark e96c09d542aa3d62f069c11de91cbc2193acbe3c3814a679903874d9b6024c75 -->
<!-- inspected folder_screenshots 24 light cbb4e348128673f0c0dab818924b9a2d116870cbb7d885fc8ee8201f5ee96db1 -->
<!-- inspected folder_screenshots 24 dark 0f8b9f00884a9ed39ccd23f8fa15e6a37bb6349cea3b558b2355ab632ba200f9 -->
<!-- inspected folder_videos 20 light c661f056f541b46cf373472d2e4afc82de6c4e65cc72638f1c58298d9ebf2dcd -->
<!-- inspected folder_videos 20 dark 7e8aef0d9b8437db8fa5ba86b46e5694315d91a62d1b266a75013eaa7387f776 -->
<!-- inspected folder_videos 24 light 26d9319106a51a91131adc4316d09560400390633bb341de181a57071086ea9d -->
<!-- inspected folder_videos 24 dark 8a5db148dc674549f633d9fed148c85698cac9b5f4ea6722c3a852bb39d97ff5 -->
<!-- inspected gallery 20 light eaf8bbfe6763b4e9a8748991dd8193bfce69c88e4671d0615eed3542cb0d7ff5 -->
<!-- inspected gallery 20 dark ceca8245a15061c3d2e7829fd8f948be51eebc82af4d5db9015f9820ee808e93 -->
<!-- inspected gallery 24 light d9f4737d45aa697d6f88f79d8085a3310db0e3af905e655793b1f0879faa0753 -->
<!-- inspected gallery 24 dark 50c67bfe5e5af38992128d9e53ad5bdfeb2a1cbc92d21bb223a89eaf57f01310 -->
<!-- inspected home 20 light b23a2c502fa1980b30f0db133ab269ddd5d91ad0cfaa53543ebcc7a3d8f8dde2 -->
<!-- inspected home 20 dark 762c80f29e9bcece73951d754fa046148e2d3bbd2985e9999474b8fa7a5977cd -->
<!-- inspected home 24 light a229f44df70bfe6be1490d4cc5ed2d8f328b2d58d75a4e4526f472c78200dbdc -->
<!-- inspected home 24 dark 7c9a9c43beffe7a2968f9a7d28a8301edb4dd920ba1839f77974c95bb3c2ab6d -->
<!-- inspected installer 20 light cb403a9551a09e54c880a08b015a1a79f9dbcf387829f65dcce01fb46a48ad96 -->
<!-- inspected installer 20 dark 25fdcf0c2d4cce2faeb13a1b13dcbaae4ba79505b675fe933d102373f9386c5e -->
<!-- inspected installer 24 light 50194ec8da04ac9cb1776b25599bd121ecbb3a0dfee70779e7877adb0dfde921 -->
<!-- inspected installer 24 dark 8950bbdb200773b23b3e4ef7fb5b36f65bf33faef292b8662486fc08028e95af -->
<!-- inspected live_captions 20 light 50c09ed20d031990acdbf6cd0765258ed063a31557e56b4eb87557c8d0c07270 -->
<!-- inspected live_captions 20 dark 0bcf87cd3f71000b7a2bdfc87addeb6ba96a64a83478508ff5151a2c3d75acbc -->
<!-- inspected live_captions 24 light 0ddec1e1312b53805aec3c1a22e6255825589e90af070daf7fd06f9d9a4a2894 -->
<!-- inspected live_captions 24 dark 3edacf232bad99cb7698c569e9823c0a3fe20dfba41f7193862ba933d4ffcf8a -->
<!-- inspected narrator 20 light 769482b9a45ea0f347c33b25b143fcf3efe7431840bbed273f693b118bcdc000 -->
<!-- inspected narrator 20 dark 9ed7b1da284d890f2674bcc63d801514d2ced1ea0db20bec0cb167b459a492e7 -->
<!-- inspected narrator 24 light 73a22a77d431e62cbdb67357cabf080bb3b95a6578b86804dcf5fc20033afe2a -->
<!-- inspected narrator 24 dark 58b618ce7a350081eb5dcc756213eaa8bd27d55738cc9b430f7a4faf6364d0a0 -->
<!-- inspected network 20 light f637e309238cebae5a537ff905b4bbc808e24567f507495300d17379f73a942a -->
<!-- inspected network 20 dark 43374e0fe8056d6af2af726e002c937a57bebd3a4428a2a804ab58c86ed571c5 -->
<!-- inspected network 24 light b6c830da40d2b0f17df7d3a81f4e584fdcec0f76ec5c0d58db6f9133989d215f -->
<!-- inspected network 24 dark 2916806bb4b743d491ce12810db36039849c2c622d3d7b6b2d450cc6b69dc95b -->
<!-- inspected network_computer 20 light 198b640a77656fb80ff33dad73fa5a346667909d324a06d3616ab9514488cac9 -->
<!-- inspected network_computer 20 dark 33ffc45e4b426e12e1989a41913571ba32f3a4ac7d55225cc2c6457b31e6b2dc -->
<!-- inspected network_computer 24 light 60e0612db8040e770c18710b8101b85582571141ce0e6ba1be81e79e183bc780 -->
<!-- inspected network_computer 24 dark b6f0ef4ff0cd2f2e9ef7047f54786c9a17540088b6806aa358207a2984c031cd -->
<!-- inspected network_share 20 light 5814653cbf5b3f1ac20556403139d434ab051446600efebdf0f92eb0ad82e6d1 -->
<!-- inspected network_share 20 dark bcf4808dcef5309984260cd18d078891c98f644952bc8385d92a0335c12041e4 -->
<!-- inspected network_share 24 light 82bc4228c6b1b70e088dcb0124e1e3954bac8278a07a4c765e1ae77301e15f1f -->
<!-- inspected network_share 24 dark b5eef1ee4d196fbb766abf1e75fbd6f66f9a909e48ae2e03b8325b844f64d925 -->
<!-- inspected obbrowse 20 light 862bdd594118538fe738d01866054ffb3c5406c3876136f813e0733d631fd7bc -->
<!-- inspected obbrowse 20 dark 396c9fe7d08808061b92b37fad378279efe09608ab244cabf2bd8bdcfad7d5f4 -->
<!-- inspected obbrowse 24 light bf4fc67790a2f4db7743aed3387064bab0878fe5329e96c6bc04b0c0bb6d133b -->
<!-- inspected obbrowse 24 dark 7f3cc201c6e1d0efe60b02acac9fab6f47d4fc0f75e65bf762d1b0473d26dee9 -->
<!-- inspected optimize_drives 20 light d45abca79fabd518917ac0204bed8f8c1ca6169a51705f0ea8f429b92a3b816d -->
<!-- inspected optimize_drives 20 dark 42ffff91e72f1a1b1091489e50fd2a79366aa5f9bd2fac286e41c6a23c007a1a -->
<!-- inspected optimize_drives 24 light 1404494e680376433c75c9f56759ee48b3dcf91d5aa0507846aad3d6d53c51ef -->
<!-- inspected optimize_drives 24 dark 8df8b4f3ce9d2f86d215bf36c53c7a745f30bb707efdcdcdd6e63e2edf9d7e40 -->
<!-- inspected recycle_bin_empty 20 light cb7e5bd40c2006e7b36f22f914d7fd1275011ac15050c833879eb789ca805111 -->
<!-- inspected recycle_bin_empty 20 dark 1bfba3528e5a77c23df086cc555bbb883e851d2e47c6a3199f4501bb6b4db282 -->
<!-- inspected recycle_bin_empty 24 light 9a680199e129609cf458038c91a75712640336640ff62bfa650c9bb8c5312028 -->
<!-- inspected recycle_bin_empty 24 dark 00ae10db1d20107b3e01ab07942dbd75e6549f9f8ef343b512721917d1ff36f4 -->
<!-- inspected recycle_bin_full 20 light 94469ed2549322f104ccba4baf97f27407bdefa8206a7d96245dfced7eca6536 -->
<!-- inspected recycle_bin_full 20 dark 9a42b343967b7225921d124667039ea3586b6abce089fd3162a549622d11ce3a -->
<!-- inspected recycle_bin_full 24 light a936251cfface7b108b44925755e04472b59a70781be1e9a4e99106ca1196e2f -->
<!-- inspected recycle_bin_full 24 dark 376e60acac8a57bc5882e00aed77fd47f471616f84dd1d56d91ab18219ccd767 -->
<!-- inspected registry_editor 20 light eb65224c6bada2642513a573dfbaa2086789cc97ceedf64fc3aed4b8c63147cb -->
<!-- inspected registry_editor 20 dark c44b06574b6daeef03de795eeffc1ce251d5cd2b20b3ce23330a54e1df68763e -->
<!-- inspected registry_editor 24 light 426d6f2e33da8da350eb9042810c0834ba4905c7c68487725205ef621a2524ea -->
<!-- inspected registry_editor 24 dark 96c1af4e1317fceb59110123bf47418f367f16afa91bdf4076de0d600b9443fb -->
<!-- inspected resource_monitor 20 light 070e467c152be41875cc4bb8905e7d7c84d13d916b1310364ba6937d3090787c -->
<!-- inspected resource_monitor 20 dark b1b984b8f51fdf22b5fac720dd7915ec8fa527fdac77247e8f4035b53ca4173d -->
<!-- inspected resource_monitor 24 light 1893e4508eee5486da9e36d6bf07a3669def276ff35a65e5dfb98b1e7e861226 -->
<!-- inspected resource_monitor 24 dark 05ab33f03dbc9e53cffe1a17f4f239de7ead50017524999cc39a9790119da4f1 -->
<!-- inspected security 20 light 2f68a16315f3c7f29d534e65e280b153bfeed7929bd448196cf207f4a4ae7630 -->
<!-- inspected security 20 dark 14ab893349b7c23ca9d93f437b230afeb9d87401deb81a0645ee92a8693d9705 -->
<!-- inspected security 24 light 6cc0022d53a3250f7c87813cab68e009644209397dd12193aba8fdc2e220f3c0 -->
<!-- inspected security 24 dark 077ee8a3035efd3c207b04a4955847a5f4544b1b789abe53a176a213b9225e3e -->
<!-- inspected services 20 light b57a639a8260215059ec68ec903c476874f46403f1cb1353ff83b98e580443af -->
<!-- inspected services 20 dark 47e559da780a406b338f3806ebb701a9edd7101bb53c607a33eeb41301e4b89f -->
<!-- inspected services 24 light 90ec61a46bc24b0f900fb9d907dfb6309026b9a589376020f7044db8b7ae573a -->
<!-- inspected services 24 dark 6d26b4e48be62fd94fc990eefc96cf58060b20809899d6662fc38b2bd6ebaebd -->
<!-- inspected settings 20 light 358b73174573e3c7e3f9c4630c8032c9bd22b4179050f9f9591a31d9059f8cfb -->
<!-- inspected settings 20 dark 47f2c6df276602e4636659135a5f2df440a17e7e1ab0650fa708babd360838cf -->
<!-- inspected settings 24 light f96fc2219b0a1786112405fcf991bbf10a174a7df618111acc1b1a3f25917fcc -->
<!-- inspected settings 24 dark db9be66bf828fc3d8118ddafc2815c572980d8a9040e7fffffc348699ce7d070 -->
<!-- inspected settings_accessibility 20 light ab49ef088d0f5d213acd84537e921518c5f06e563836a515fefc49bb59e790d7 -->
<!-- inspected settings_accessibility 20 dark d08984b2d5cd9180f4d1effd528a2f4a245641bfc6d009f07a72d9cd0c0027c0 -->
<!-- inspected settings_accessibility 24 light 362a2a7cec3d5bb3f190551533e87f48b6e12e0b887714dbc8405eca01e4c519 -->
<!-- inspected settings_accessibility 24 dark 90255dd001719473e6daa2f0e778221951e30f32492bca7c996fae14b26e9675 -->
<!-- inspected settings_accounts 20 light 5445f306061bbe42b8bbc911e9a67a23ac9630c2bebcb3ca32065cbed98fd6ef -->
<!-- inspected settings_accounts 20 dark 5bbd153f6616ba2120ff0461304a33e981ddbb59a27cd38580f1d3984f3f087f -->
<!-- inspected settings_accounts 24 light aae12edfa1de96ec608cad8e8753fd51a5c0fa1918843906357bab3d3e6272f6 -->
<!-- inspected settings_accounts 24 dark 7f04b7509199e6976a3858b10cc12d8329cbfe5477d7f6e00ead32ff10d8b2de -->
<!-- inspected settings_apps 20 light d3df4713e038105fc7b75160730a9786d13f525a8c0928542b5bff7d28e4a02f -->
<!-- inspected settings_apps 20 dark f4aa6004e5f95b30cbf2a024f27dea844f5c5082a8c45d6ede6564864e0136af -->
<!-- inspected settings_apps 24 light 2760ab45b4d34c95af24850fa6a2f1d9bcda9e1b811dd214fe81ef20a60a46e6 -->
<!-- inspected settings_apps 24 dark 2fa6364ac9a33a91d4b708e115e12220cbce218912744da89a907f3708b5a812 -->
<!-- inspected settings_devices 20 light 74b9359b166c30239a2c1c0860de39ef334664ca96477fb2f4c04560128e2ec5 -->
<!-- inspected settings_devices 20 dark 1823ae300a28fff22d05f1ce056249b7c5fc209173be74a03a7f27e37b100a56 -->
<!-- inspected settings_devices 24 light 3590170e642f038be044189e648e05e216989479be4725b2c6227d9efa429498 -->
<!-- inspected settings_devices 24 dark 0c42e57cb3c252bdb3edc80cd40b5e4370fdd56dd7d9ca32625707a45a316752 -->
<!-- inspected settings_gaming 20 light 5f69edb1eb0969b070c65e80359c175eee15bf4512fc0de2b3bb3eed017d33c4 -->
<!-- inspected settings_gaming 20 dark 91549a31fd5ef0cd2a5db3d8ad35eb09cb569dfb82badc66a670cfafeb6bd53b -->
<!-- inspected settings_gaming 24 light eda05123a5e7fa00f6d533787c31c881c309024e345df0e2403c3e808784c2a2 -->
<!-- inspected settings_gaming 24 dark 0407739e10a6947232d9e67df5bd87d67c46d69caaea68396ad523538559a577 -->
<!-- inspected settings_network 20 light 99384103498f59a9cbe2606115b41ddf94fd68e7a22e4172c3914d252c8aa6a6 -->
<!-- inspected settings_network 20 dark 1979043eaf28962f8ba42b4e5019855819968b55033feaead41a49667ddc802e -->
<!-- inspected settings_network 24 light f8441c94c526590ccc04248beb2085e4ef29b7aeb4d6aeed88ce1e7a0d2ae49f -->
<!-- inspected settings_network 24 dark d50659646ffe6a732961a612b5cfbf35db31798c1761be6532d1e71562de9309 -->
<!-- inspected settings_personalization 20 light d6240334565642d44c5a01c218a8f261a9a9ff2fc7549349f1763c430d4a0e0e -->
<!-- inspected settings_personalization 20 dark 7f6fea9cb6904d91aacb05041300807f76c0b577cff3eb90cb126034c8f316ae -->
<!-- inspected settings_personalization 24 light df6db5dec742ef5ed5e00b87a7859eaa09c96935f42f4d148bb2564657edc2a1 -->
<!-- inspected settings_personalization 24 dark 05eb0c39642b2e56ecae6041ff30e56522ba933d06969cd9e7d81cf0e052bf09 -->
<!-- inspected settings_privacy_security 20 light 811ab523aed282c7712598b4011f8fb98447556434ac1bad81b28e15b93e96d2 -->
<!-- inspected settings_privacy_security 20 dark 174e149d2a87e45404c7f1554ae5e316d2af7dabbbae58d8a7e6d0c0b3ae4c87 -->
<!-- inspected settings_privacy_security 24 light 5e61c1e7469b9f268f8acc4c9fa6f6d6515912892157629a0712c97295a48468 -->
<!-- inspected settings_privacy_security 24 dark dd055095485c27a3b3d76dfc681806e6366d9cfc6107b881ced49eae0320497b -->
<!-- inspected settings_system 20 light e0bb0b826ab74d593e4615e6e1fd3728ad021eb35f0aaac843e43cdd522b6c51 -->
<!-- inspected settings_system 20 dark 7b339ead111a00aeaf18a5aa356f11597953075166576ff39013efebfa890de7 -->
<!-- inspected settings_system 24 light 2a559c0e556d3789f8b02b3224db5b7f9286fff7fe8cf5b78a68d9677bb41803 -->
<!-- inspected settings_system 24 dark 4f7d846b3a4baf5ace25d86241eaa78a45229c2bccbc44b2a2ecd3771a185b2c -->
<!-- inspected settings_time_language 20 light fd49b3f4b398cd1c18ced3b8cd393970c61e81c11ce65d07a6e422be2edc9151 -->
<!-- inspected settings_time_language 20 dark 1deca9ba08019a78c4e7f8ab99689d6f75b7b4c1c61349cdfbf58f59b38f85cf -->
<!-- inspected settings_time_language 24 light ee20e6830b19e6196979d6db114a9e69a1af55aed2ef63cab3dd4b0d1ca10f97 -->
<!-- inspected settings_time_language 24 dark 703d2f62cd2b1567bc4091087fdc2355d1fd1e1e3cb61c9eca630ceafcbe5f41 -->
<!-- inspected settings_update 20 light 75caf661331a5c5bda8bad708c0c979b247dba25c10abf94b907f37b54382d6c -->
<!-- inspected settings_update 20 dark 90d84cbd3463c413375e30502360989508157aa469358b0584448eeb6841bd16 -->
<!-- inspected settings_update 24 light ea2a97d97324e35762d7b2f3626e4ddbe9f616e5d2cffd0315cfbb7c1879e750 -->
<!-- inspected settings_update 24 dark 9a955b8e0a25b8bf912f2b70ae8e81c3bfd8e3ca66dcc1e9021d87e24c9b438e -->
<!-- inspected snapshot_manager 20 light bdfb053da7bcc93f5a34a09a7524139f8ed6caa3516acbbbf314bc40aa009069 -->
<!-- inspected snapshot_manager 20 dark db7acbb29f1130548c75e2cd77a61349dc0d2ca5b7398686a36c5247e3b4bd0b -->
<!-- inspected snapshot_manager 24 light c1f6b4a01e2562de8206abac08c904a357b6ff9ce71012b63da8b5c0228820ce -->
<!-- inspected snapshot_manager 24 dark 9de1aa0252dae6c173ef956ee1fead5eaf6d8fa0799d8731b1f1878971d648a6 -->
<!-- inspected start 20 light 218169ea0a404b585bc20689ad4b44c6a03d16d3e393e93eec312ce9c5cbd927 -->
<!-- inspected start 20 dark c32413f1fb487190d4c15ad8aed5635b6983a48ef01e5a30c302cd6e1fd52e2b -->
<!-- inspected start 24 light b9b894c316c359210a26a86b356c634f69e8d2cebf70b00eb8a62c3488c5bda5 -->
<!-- inspected start 24 dark 31b8ca1e3ce160cbd6ceb88a06801edd99d6fb754148128a247d3a9603bc0011 -->
<!-- inspected store 20 light 03804a488ace361c1888122996b1af09b78dcf865373af31200844d6406aea15 -->
<!-- inspected store 20 dark cb7f1b2ab7e1cf10089a5b63b78ecb47b767703397ac33575462d10a27c359a5 -->
<!-- inspected store 24 light 4f3863c72801160a108857b8b00b597f0d0ea8fa015a67ec341ca873d2bb0bfb -->
<!-- inspected store 24 dark b1b1c605dd029cfcb33f47484236ccc63fe84f0418cb6b3edb3ef9e6abc4c354 -->
<!-- inspected system_information 20 light e38d1ee180c64d2045811186143643e79b65fece693494eca58643b7cf444a18 -->
<!-- inspected system_information 20 dark 880c019a85f39a9a19570a8b6c8810c36b3384b4c7fea263992c562e9c14ed2d -->
<!-- inspected system_information 24 light 69cd2f3a5f6db9e81adb73d0dd886cf797ffe0f6448d2fcd1a26214fad669823 -->
<!-- inspected system_information 24 dark f7e5e87e0c4292ae0c124e0d243a7f2083a2baedc927022509d82a649d11b697 -->
<!-- inspected task_manager 20 light 8faaea08ef64543a0d56ab935d34cc913a019e6efa72388a95e10b6c2afb3048 -->
<!-- inspected task_manager 20 dark 1877dc0e5b6f5954c947f3b96fd2617510542abb515b2530e9b30573b50e44e9 -->
<!-- inspected task_manager 24 light 8aca0872269458b0c426fd7e98c2d960c3dccd83cdd6eb5f334ef6b660f663b9 -->
<!-- inspected task_manager 24 dark 743c626ec748c0e7c6b03769057115137ced5734118513f74f8e0dc38e81d91a -->
<!-- inspected task_scheduler 20 light 0edaff41b703c43b5166bc988d49c4a133834e3f546d9313d8bcff695cbf35b4 -->
<!-- inspected task_scheduler 20 dark acc97157ca5720459ccc834574f6a2f9b30ddffdf23410e9e7780d4d011d72fc -->
<!-- inspected task_scheduler 24 light d289931c007a543e0a6dd809f739e62e421ac0462c6a6f1980285b7cb79665bc -->
<!-- inspected task_scheduler 24 dark 752136cad441874f0d0a3b94e7cf54d4cc5600c4a90ae60262fca2262e75f430 -->
<!-- inspected terminal 20 light b9cadeb0135d1c97503090b3fb89dad01a94496208356d4c45bb45fc9a19fbfd -->
<!-- inspected terminal 20 dark a2cdb2be9bbc9b11867c55b32d7e72a83b322eb2aac661ba530d7db2581895f5 -->
<!-- inspected terminal 24 light 80dc1b25bd372cbec2291bc1736d66c5a2ae50ad98a4af942a8e7770e953672d -->
<!-- inspected terminal 24 dark a06d7ab33278b809d55d411301834b4f1a46c96b05836e81a8e5ab9baa16c5b1 -->
<!-- inspected text_file 20 light fb93a4e7fd4ce8a8f8e0e31ae92376b0ed694e1c561e3627ff2239bfcaead1b6 -->
<!-- inspected text_file 20 dark 4e6b259ddbd0e8773b8430f3a5edc2b3aab2aaf30171b5e6b9e145a0734d212b -->
<!-- inspected text_file 24 light 218ddc67c39e4ef961fad2242fbb4443bf01cde3d5dd3e88e0af418838b60375 -->
<!-- inspected text_file 24 dark ad3725b2ac6365de09adf142f1f9f6c3e4800dd78423e99e2f2d8b6ba34ba436 -->
<!-- inspected user_avatar_default 20 light 1d62d5b339630b4c74128c26baa1c79e81124eda71212b6738c9f96ccbb4ad81 -->
<!-- inspected user_avatar_default 20 dark 59a94cfab4b44f1b1d5325a54bc281fda15bd5f2601b4c97f66988c04c6dd448 -->
<!-- inspected user_avatar_default 24 light 8028a07f091ba3f2dd56bc509cde577e5384398446644b4cc613c57a1ba9aacf -->
<!-- inspected user_avatar_default 24 dark a178a22a9e002a27fd7cadd0f8561622e00b78bda61e73b3f8489caf15eef591 -->
<!-- inspected user_folder 20 light a4bad0dcbaa199f37fb655048aded812c3238124ed22cbfc9794b3f94723c5cc -->
<!-- inspected user_folder 20 dark 531d9077723a211d37e8ec338719ebdaea488439f17dfb944eba25ad9b6c0485 -->
<!-- inspected user_folder 24 light 49ab734571b76366c120b57fe6b7f15a1d07a2a8ac285842253345c2f38fdd37 -->
<!-- inspected user_folder 24 dark 4d0a4347c5607384ef4b76858ee5e28a6e0fb8d912496d2a2c0cbdfc3c8f6f24 -->
<!-- inspected voice_access 20 light 658b5363b852f49711e2162d54856e02731bf81fbdea4abdd0e358b94a5d163c -->
<!-- inspected voice_access 20 dark 409bff59161a7e2c3aab2a96ce758236e44c1b234646a5156f8ffa874ca464cb -->
<!-- inspected voice_access 24 light dac385e0b19fe16655e1597ed58516e047563fb75ace4a1c896392b808ae83f2 -->
<!-- inspected voice_access 24 dark 2b69a6f54d65b9afec4beb16eaf1aaf4a1a0e21a8d554a3b44e93be7ae5d9323 -->
<!-- inspected widgets 20 light fd453a3fe6294ab1e977d2049b67d1e778f000a7af496c3c27b2c57408b495d4 -->
<!-- inspected widgets 20 dark fd2901c6c292f58329972878e2652bca26cc54467aef61faf9cf12193d6873d4 -->
<!-- inspected widgets 24 light 2405370291adc85a42cef2083fcea05ca52fe2643a879169122f2dda3efcef32 -->
<!-- inspected widgets 24 dark d4798087c0ea3bc0e5534ea29e2c35c9ea0ac16baf4773475e39f04b7406eef5 -->
<!-- inspected windows_tools 20 light 2ab4c8e619d4ff17dbe47999869664170d50b65ea3f0858571dc73c31592f56f -->
<!-- inspected windows_tools 20 dark e763375c80068f6e0803e0d7cf041359d0a54457dcebdac0cfc08a3d9890a897 -->
<!-- inspected windows_tools 24 light 6304746233d0929d7e474ce13e938999095cc4affe90003c810f27a596b8f95f -->
<!-- inspected windows_tools 24 dark 32b369dc3bc60f28a14efee7daa3e346c83c406cc2ccf488c8636d006e425cc5 -->

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
