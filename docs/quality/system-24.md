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

The initial sheet run took 4.281 s. The corrected run including references and expanded bounds took 3.536 s. Archive `915bae4` checked in 3.418 s and measured again in 3.854 s with identical bytes. The section review records both hashes. Against fdd3139 only these three SVGs and matching PNGs changed in the asset trees, with exactly their six recomputed entries in `icons/color/SOURCES.sha256`. No 16 px, main, design, cursor, wallpaper or manifest change. All three corrections belong to Brand alone and are available in Git. Schema 1 contains cursors and wallpapers. Icon delivery and live verification remain with D03 T01 §2. No repair requires operator action.

## OS bitmap comparison

I inspected all 26 shared names listed in [the 16 px ownership record](system-16.md#ownership) on both grounds at OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625`. Extract `resources/icons/color/16` and `resources/icons/color/24` from that revision with git archive. The OS converter takes `resources/icons/src/NAME.svg`.

OS Makefile line 1195 packs the colour directory through `tools/irespack.c`. Its accepted names at line 76 match the kernel table at `src/kernel/icon_store.c:109`. Only computer, control_panel, dll_default, exe_default, file_default, folder_closed, folder_open, recycle_bin_empty, recycle_bin_full and text_file enter this path. For these ten the ascending sizes in `tools/irespack.c:96` and strict improvement in `src/kernel/icon_store.c:465` select 16 on a 20 px tie and 24 for 24. I compared those native selections alongside Brand 20 and 24 respectively, before any compositor scaling.

The packer skips drive_removable, drive_system, file_archive, file_explorer, file_image, folder_desktop, folder_documents, folder_downloads, folder_music, folder_pictures, folder_videos, network, settings, start, terminal and user_folder at line 158. These 16 lack delivery through icons.ires. I compared their stored 16 and 24 px PNGs only. Delivery verification belongs to D03 T01 §2. All 52 OS files differ from their same-size Brand counterparts.

On both grounds the 26 bitmap pairs kept their intended identities. The OS control panel uses rings in place of dots, the settings gear is lighter, the terminal has a heavier chevron, and the filled bin has finer scraps. The OS folders have smaller badges and its paper and monitor edges soften at 16. The empty and full bins stay distinct on dark and show less separation on light. The three repaired drawings have no counterpart in this set.

I also compared the two 24 px Start bitmaps on light and dark balanced taskbar previews. Following OS `docs/design/shell.md` lines 20 and 33, apply three successive Pillow BoxBlur(30) passes and 1.25 colour enhancement to each corresponding Silk wallpaper, crop (1155,1392,1405,1440), blend with #EEEEEE at 161/255 for light or #1C1C1C at 169/255 for dark, and paste the OS and Brand icons with alpha at (60,12) and (170,12). These previews approximate the frost without grain or edge effects. Both have alpha bounds [1,23) in each axis, preserving two grid units of padding. On light the cyan fold stands clear of the pale blue tint. On dark the deepest lower ribbon stays distinct and the central opening shows the backdrop.

## Brand observations

- camera | 20 px | light pass | Dark body frames blue glass | dark pass | Lens rim picks out the centre
- camera | 24 px | light pass | Shutter block clears lens | dark pass | Tiny red dot offsets blue glass
- cloud_files | 20 px | light pass | Low blue bank has two shoulders | dark pass | Light upper lobe stands out
- cloud_files | 24 px | light pass | Raised centre keeps its curve | dark pass | Deep blue base holds a clean line
- computer | 20 px | light pass | Pale foot visible below blue | dark pass | Screen edge separates from black
- computer | 24 px | light pass | Stand stays centred | dark pass | Highlight runs across display
- computer_management | 20 px | light pass | Cog clears the blue centre | dark pass | Steel teeth break monitor edge
- computer_management | 24 px | light pass | Cog hole remains open | dark pass | Lower corner still shows spokes
- control_panel | 20 px | light pass | Staggered blue handles read | dark pass | Pale plate separates rows
- control_panel | 24 px | light pass | Three stops sit on distinct rails | dark pass | Blue stops pop against panel
- device_camera | 20 px | light pass | Dark head surrounds blue | dark pass | Blue iris picks out lens
- device_camera | 24 px | light pass | Lens centred above pedestal | dark pass | Bright foot marks the base
- device_generic | 20 px | light pass | Silver tip above blue body | dark pass | Light slot crosses body
- device_generic | 24 px | light pass | Two plug holes distinct | dark pass | Bright plug reads above blue
- device_keyboard | 20 px | light pass | Dark matrix softer but visible | dark pass | Bar remains darker than deck
- device_keyboard | 24 px | light pass | Dark dots retain light gaps | dark pass | Space key stays continuous
- device_manager | 20 px | light pass | Square chip clears most of screen | dark pass | Bright core survives dark surround
- device_manager | 24 px | light pass | Pins spaced around chip | dark pass | Cyan centre framed by pins
- device_mouse | 20 px | light pass | Cable curves above pale shell | dark pass | Wheel marks the upper centre
- device_mouse | 24 px | light pass | Dark lead keeps its bend | dark pass | Silver sides flank blue wheel
- device_printer | 20 px | light pass | Blue line separates lower page | dark pass | Paper stands proud of case
- device_printer | 24 px | light pass | Two rules on output remain split | dark pass | Green lamp clear of sheet
- device_scanner | 20 px | light pass | Lid edge above blue slit | dark pass | Bright horizontal stack reads
- device_scanner | 24 px | light pass | Pale lid outlined at top | dark pass | Cyan strip clear of bottom edge
- device_speakers | 20 px | light pass | Two cones in slim case | dark pass | Small upper highlight visible
- device_speakers | 24 px | light pass | Lower cone has nested rings | dark pass | Grey edge traces both sides
- disk_management | 20 px | light pass | Three colours across the drive | dark pass | Green partition keeps width
- disk_management | 24 px | light pass | Purple separates green from blue | dark pass | Dark slot below coloured blocks
- dll_default | 20 px | light pass | Gear cuts into bright paper | dark pass | Light hole centred in gear
- dll_default | 24 px | light pass | Cog teeth clear of fold | dark pass | White sheet frames grey teeth
- drive_fixed | 20 px | light pass | Slot follows lower edge | dark pass | Grey case separate from ground
- drive_fixed | 24 px | light pass | Green lamp sits apart | dark pass | Dark slot spans pale face
- drive_network | 20 px | light pass | Three blue nodes below drive | dark pass | Nodes stay separate
- drive_network | 24 px | light pass | Stem meets rail centrally | dark pass | Blue dots visible below slot
- drive_optical | 20 px | light pass | Stronger arc above case | dark pass | Hub shows ground through ring
- drive_optical | 24 px | light pass | One-pixel rim clear on white | dark pass | Open centre contrasts with silver
- drive_removable | 20 px | light pass | Silver contacts face right | dark pass | Blue stick remains horizontal
- drive_removable | 24 px | light pass | Blue body clears metal tip | dark pass | Fine line along plug visible
- drive_system | 20 px | light pass | Blue inset marks left side | dark pass | Green lamp clear at right
- drive_system | 24 px | light pass | Blue square holds open centre | dark pass | Ribbon sits above dark slot
- event_viewer | 20 px | light pass | Warning triangle clears dots | dark pass | Yellow base anchors list
- event_viewer | 24 px | light pass | Exclamation stem visible | dark pass | Orange warning clear of blue bullets
- exe_default | 20 px | light pass | Blue left pane stays square | dark pass | White panel divided into rows
- exe_default | 24 px | light pass | Title stripe clears blue pane | dark pass | Grey lines separate on white
- file_archive | 20 px | light pass | Zipper contrasts with gold | dark pass | Small pull marks foot
- file_archive | 24 px | light pass | Alternating teeth stay aligned | dark pass | Pull opening shows yellow
- file_audio | 20 px | light pass | Single note keeps purple flag | dark pass | Stem distinct against paper
- file_audio | 24 px | light pass | Note head separated from fold | dark pass | Purple curve clear on white
- file_calendar | 20 px | light pass | Blue header above grid | dark pass | Rows of dates discernible
- file_calendar | 24 px | light pass | Calendar sits inside page | dark pass | White margin surrounds blue header
- file_code | 20 px | light pass | Slash sits between brackets | dark pass | Blue angles stay open
- file_code | 24 px | light pass | Left and right chevrons clear | dark pass | Slash descends between separate arms
- file_default | 20 px | light pass | Light edge faint but continuous | dark pass | Blank centre and fold clear
- file_default | 24 px | light pass | Grey border defines empty page | dark pass | Upper fold breaks white outline
- file_disk_image | 20 px | light pass | Hub lighter than ring | dark pass | Grey disc stands off page
- file_disk_image | 24 px | light pass | Outer edge clears page margin | dark pass | Open hub distinct from silver field
- file_document | 20 px | light pass | Blue rules below short heading | dark pass | Lower lines separated
- file_document | 24 px | light pass | Wide strokes keep white gaps | dark pass | Last line stops short
- file_email | 20 px | light pass | Blue flap points down | dark pass | Pale rectangle inside page
- file_email | 24 px | light pass | Envelope corners remain square | dark pass | Dark tip clear of bottom
- file_explorer | 20 px | light pass | Blue band below gold | dark pass | Paper line separates tab
- file_explorer | 24 px | light pass | Blue base spans front | dark pass | Gold silhouette clear above stripe
- file_font | 20 px | light pass | A keeps small pale aperture | dark pass | Legs diverge clearly
- file_font | 24 px | light pass | Counter open over crossbar | dark pass | Blue feet sit above page edge
- file_image | 20 px | light pass | Green peaks on cyan field | dark pass | White frame surrounds scene
- file_image | 24 px | light pass | Two peaks at different heights | dark pass | Blue sky clear below fold
- file_package | 20 px | light pass | Green arrow above tan box | dark pass | Box faces differ in shade
- file_package | 24 px | light pass | Arrow centred over seam | dark pass | Tan parcel stands off page
- file_pdf | 20 px | light pass | Red sash retains white letter shapes | dark pass | White strokes legible in red
- file_pdf | 24 px | light pass | Letter openings survive | dark pass | Band clear of paper fold
- file_recovery | 20 px | light pass | Green arrow overlaps bin foot | dark pass | Pale mouth clear
- file_recovery | 24 px | light pass | Round badge has white arrow | dark pass | Rim and lower edge distinct
- file_video | 20 px | light pass | White wedge in blue | dark pass | Blue inset below page fold
- file_video | 24 px | light pass | Point faces right with clear space | dark pass | Wedge separates from white frame
- folder_closed | 20 px | light pass | Tab and paper strip visible | dark pass | Unmarked gold face continuous
- folder_closed | 24 px | light pass | Flat upper front edge crisp | dark pass | White line separates flap
- folder_desktop | 20 px | light pass | Blue display above short stand | dark pass | Inset clear of corners
- folder_desktop | 24 px | light pass | Screen centred below tab | dark pass | Foot visible on gold
- folder_documents | 20 px | light pass | Small blue sheet retains white line | dark pass | Badge below stripe
- folder_documents | 24 px | light pass | White rules fit inside sheet | dark pass | Blue page stays clear of gold edge
- folder_downloads | 20 px | light pass | Arrow shoulders visible | dark pass | Blue shaft clear on gold
- folder_downloads | 24 px | light pass | Arrow points to horizontal line | dark pass | Shaft stays centred above foot
- folder_libraries | 20 px | light pass | Blue and purple spines spaced | dark pass | Orange volume leans right
- folder_libraries | 24 px | light pass | Tall books bounded by gold | dark pass | Separate spine tops visible
- folder_music | 20 px | light pass | Single note has blue foot | dark pass | Flag projects right
- folder_music | 24 px | light pass | Note head stays above base | dark pass | Blue curve distinct on yellow
- folder_open | 20 px | light pass | Raised front shows paper | dark pass | Sloping edge clear on right
- folder_open | 24 px | light pass | Fold leaves tab visible | dark pass | Pale sheet above angled flap
- folder_pictures | 20 px | light pass | Pale peaks inside blue inset | dark pass | Gold border visible
- folder_pictures | 24 px | light pass | White mountain points distinct | dark pass | Blue field separates peaks from paper
- folder_screenshots | 20 px | light pass | Fine corners keep centre open | dark pass | Four breaks around frame
- folder_screenshots | 24 px | light pass | Blue corner arms evenly spaced | dark pass | Gold gaps interrupt capture frame
- folder_videos | 20 px | light pass | Wedge remains white on blue | dark pass | Gold border around badge
- folder_videos | 24 px | light pass | Play triangle stays inside inset | dark pass | Bright tip points right
- gallery | 20 px | light pass | Pale back print offset left | dark pass | Green ridge defines front print
- gallery | 24 px | light pass | Blue sky above hill | dark pass | Rear frame distinct above front
- home | 20 px | light pass | Roof overhang visible | dark pass | Blue doorway marks base
- home | 24 px | light pass | Roof apex aligns with door | dark pass | Pale walls flank doorway
- installer | 20 px | light pass | Green arrow over box | dark pass | Blue corner badge distinct
- installer | 24 px | light pass | Badge clears upper face | dark pass | Arrow lands above brown seam
- live_captions | 20 px | light pass | Both letters open right | dark pass | Two caption lines stay apart
- live_captions | 24 px | light pass | Twin Cs have clear gutter | dark pass | Dark stems remain distinct on gold
- narrator | 20 px | light pass | Blue curves beyond page | dark pass | Sound arcs stay separate
- narrator | 24 px | light pass | Page rules have equal gaps | dark pass | Two blue arcs clear right margin
- network | 20 px | light pass | Three nodes below screen | dark pass | Grey bus links blue dots
- network | 24 px | light pass | Rail centred on monitor | dark pass | Nodes clear of display
- network_computer | 20 px | light pass | Single node offset right | dark pass | Stepped link under stand
- network_computer | 24 px | light pass | Blue endpoint clear of foot | dark pass | Silver neck above link
- network_share | 20 px | light pass | Yellow tab above rail | dark pass | Blue endpoints stay distinct
- network_share | 24 px | light pass | Three nodes aligned | dark pass | Gold folder floats above blue bus
- obbrowse | 20 px | light pass | Fork contrasts with gold | dark pass | Branch visible below tab
- obbrowse | 24 px | light pass | Connected blue nodes stay apart | dark pass | Separate endpoints sit inside front
- optimize_drives | 20 px | light pass | Blue stripes above drive slot | dark pass | Pale margin frames row
- optimize_drives | 24 px | light pass | Fine vertical gaps remain | dark pass | Green lamp apart from bars
- recycle_bin_empty | 20 px | light pass | Clean pale interior | dark pass | Dark oval rim above taper
- recycle_bin_empty | 24 px | light pass | Smooth front without scraps | dark pass | Pale side walls separate from ground
- recycle_bin_full | 20 px | light pass | White scraps interrupt blue | dark pass | Paper shows below rim
- recycle_bin_full | 24 px | light pass | Faceted scraps fill middle | dark pass | Bright contents distinguish full state
- registry_editor | 20 px | light pass | Teal cluster retains stepped edge | dark pass | Top faces visible
- registry_editor | 24 px | light pass | Cube seams stay legible | dark pass | Small protruding block clear
- resource_monitor | 20 px | light pass | Coloured traces cross in dark panel | dark pass | Frame faint but continuous
- resource_monitor | 24 px | light pass | Two traces remain distinct | dark pass | Pale foot visible below graph
- security | 20 px | light pass | Shield retains pointed base | dark pass | Green circle holds white check
- security | 24 px | light pass | Badge clears left flank | dark pass | White tick separates from green
- services | 20 px | light pass | Cog at end of list | dark pass | Coloured bullets spaced
- services | 24 px | light pass | Gear teeth clear right edge | dark pass | Dark hub contrasts with rows
- settings | 20 px | light pass | Blue centre stays round | dark pass | Upper teeth catch light
- settings | 24 px | light pass | Dark teeth have clear gaps | dark pass | Blue core surrounded by steel
- settings_accessibility | 20 px | light pass | Open arms read across disc | dark pass | White legs visibly split
- settings_accessibility | 24 px | light pass | Head separates from arms | dark pass | Hands clear of blue edge
- settings_accounts | 20 px | light pass | Round head above shoulders | dark pass | Gap beneath chin visible
- settings_accounts | 24 px | light pass | Shoulders curve evenly | dark pass | Blue shape rests on flat base
- settings_apps | 20 px | light pass | Blue rules beside colour blocks | dark pass | White panel separates rows
- settings_apps | 24 px | light pass | Markers stack below header | dark pass | Short last line distinct
- settings_devices | 20 px | light pass | Headband arches above pads | dark pass | Pale mouse separates at right
- settings_devices | 24 px | light pass | Pads sit level | dark pass | Blue wheel visible beside headset
- settings_gaming | 20 px | light pass | Buttons spaced on dark pad | dark pass | Cross visible on left
- settings_gaming | 24 px | light pass | Twin grips retain notch | dark pass | Colour dots remain distinct
- settings_network | 20 px | light pass | Arcs open above dot | dark pass | Cyan band visible
- settings_network | 24 px | light pass | Nested curves keep their gaps | dark pass | Blue dot sits centrally below
- settings_personalization | 20 px | light pass | Gold brush clears monitor edge | dark pass | Pink landscape visible
- settings_personalization | 24 px | light pass | Brush tip meets screen | dark pass | Stand clear beneath blue frame
- settings_privacy_security | 20 px | light pass | White tick centred on blue | dark pass | Shield point visible
- settings_privacy_security | 24 px | light pass | Long arm rises right | dark pass | Check clears rim
- settings_system | 20 px | light pass | Hill curves inside display | dark pass | Foot visible below bezel
- settings_system | 24 px | light pass | Blue arch fills lower half | dark pass | Light neck aligned with stand
- settings_time_language | 20 px | light pass | Purple letter tile below clock | dark pass | Dark hands remain clear
- settings_time_language | 24 px | light pass | Clock face retains angle | dark pass | White A separates from dial
- settings_update | 20 px | light pass | Open centre between arcs | dark pass | Arrowheads face opposite ways
- settings_update | 24 px | light pass | Tips clear opposing strokes | dark pass | Two blue arcs remain distinct
- snapshot_manager | 20 px | light pass | Layer edges above drive | dark pass | Blue diamond separates levels
- snapshot_manager | 24 px | light pass | Stack centred over case | dark pass | Slot visible beneath layers
- start | 20 px | light pass | Top cyan ribbon distinct | dark pass | Dark central opening visible
- start | 24 px | light pass | Four folded bands meet cleanly | dark pass | Blue lower band clears ground
- store | 20 px | light pass | Bag handle remains open | dark pass | White mark on blue
- store | 24 px | light pass | Curved handle clears logo | dark pass | Light loop centred on bag
- system_information | 20 px | light pass | Info badge offset right | dark pass | White stem legible
- system_information | 24 px | light pass | Badge clears stand | dark pass | Light dot above stem
- task_manager | 20 px | light pass | Green trace crosses pale field | dark pass | Header visible above chart
- task_manager | 24 px | light pass | Peaks stay below header | dark pass | Green graph has white margins
- task_scheduler | 20 px | light pass | Clock overlaps upper right | dark pass | Short rules below clock
- task_scheduler | 24 px | light pass | Hands distinct inside dial | dark pass | Blue bullets clear of badge
- terminal | 20 px | light pass | Teal prompt stays open | dark pass | Thin frame encloses prompt
- terminal | 24 px | light pass | Short baseline clear of chevron | dark pass | Cyan elements stay separate
- text_file | 20 px | light pass | Short grey rules retain gaps | dark pass | Fold visible above lines
- text_file | 24 px | light pass | Alternating rule lengths crisp | dark pass | White margin below last line
- user_avatar_default | 20 px | light pass | Blue head inside pale circle | dark pass | Shoulders follow lower arc
- user_avatar_default | 24 px | light pass | Head gap distinct | dark pass | Blue bust framed by light disc
- user_folder | 20 px | light pass | Blue bust sits below paper | dark pass | Gold space above head
- user_folder | 24 px | light pass | Head remains apart from body | dark pass | Shoulders clear bottom edge
- voice_access | 20 px | light pass | White capsule inside disc | dark pass | Cradle visible at base
- voice_access | 24 px | light pass | Stem clear below microphone | dark pass | Blue gap separates cradle sides
- widgets | 20 px | light pass | Tall blue tile at left | dark pass | Green and purple tiles split
- widgets | 24 px | light pass | Yellow spot distinct in blue | dark pass | Right stack clears tall tile
- windows_tools | 20 px | light pass | Dark wrench against yellow | dark pass | Gear beside handle
- windows_tools | 24 px | light pass | Jaw stays open above shaft | dark pass | Cog teeth clear of wrench
