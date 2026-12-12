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

The independent [field notes](system-24-inspections.csv) are the record of the native inspection. They come from the original sheet observations, one decision per measured ground. Write a subject followed by a visible property or relation from `RELATIONS`, such as “Red shutter remains distinct” or “Lens has no clipped edges”. Keep instructions, questions and scheduling outside the observation. Only a new native inspection and review can change those decisions. Never generate field notes from this report. Record a pending repair with the owner and disposition on both rows of that view. Each HTML comment below the list is a consistency check on the corresponding report cell. Refreshing it with `observation_digest` does not update the inspection record. The checker compares every result, description, assignment and measurement with that separate record. Human review determines whether a new description matches the pixels.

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

<!-- inspected camera 20 light f1c2c66dde99dfcb84fdc2b5b6dfa1908f88eac534b5d67cd58ad946c1d710e4 -->
<!-- inspected camera 20 dark 4932365fe6791e38042e875e6046ae818a44c589a334a1cee0e47e5a81b5e31e -->
<!-- inspected camera 24 light cc0285cacc5367d6358ceebb3656fad02a4d532959222e3dc9c292bc777aa617 -->
<!-- inspected camera 24 dark 15a00440b067be7672415a88f5aead54905896c802ca1aac29e2cae6a55a1a2d -->
<!-- inspected cloud_files 20 light 138a39ef07e475006b8db7ee26aefdf3a6846f92cb5229b9c3de0fac8bc1fc74 -->
<!-- inspected cloud_files 20 dark f1ae5eeb356aa8b7208e780562c9d99af0722a5ce917234d32f8a61687389046 -->
<!-- inspected cloud_files 24 light c18154c8a95ecb13c070870d2020d79baebe1b9c577432862977b655310ee904 -->
<!-- inspected cloud_files 24 dark 7a7847bc49b44fa6f6db5f63ea2e9369101e7f556ae1beb5895b219285a705a3 -->
<!-- inspected computer 20 light 6ad76855fd589d9975d123c20079996ba5088b6b4264da1980749bd87c64b82a -->
<!-- inspected computer 20 dark f07f92fab710c7e0288be9021ff16e3fa349411d6270e8d101393b100fde7c14 -->
<!-- inspected computer 24 light 73ec00e0a3598e8354476b81929836932e8e8d7bcb2d7cd78ee590439c1048af -->
<!-- inspected computer 24 dark a3327ef371a4806721575840c5ed275f9fec118399098999fde4a037109268db -->
<!-- inspected computer_management 20 light a4235e1be73e39d8fd291b6e9574da7e96fcfc204b701886911d39c4544feb39 -->
<!-- inspected computer_management 20 dark c0f131131663b9f2576363ee98e723cef4d1f2138cb20bfa7a65cceabba9fe4b -->
<!-- inspected computer_management 24 light 068603110d5c1af3c0f93f2df92127b1bef8a1b0dc33fb1271a617beaae305f7 -->
<!-- inspected computer_management 24 dark e23284cfea4fad5b236a8ee7fa7a3ab12c515aea1a067b2d006222ab5708c49e -->
<!-- inspected control_panel 20 light 175fec09e99d316401f6a79c4c3d7bc54576489457e0018042bad99b10f780ad -->
<!-- inspected control_panel 20 dark 326082aae31f5af86c237d3739f78ac47d00cfcbc6232bf1120026a8d2c9a022 -->
<!-- inspected control_panel 24 light 362d4d9b97fe5b6f66d3352eacc741b95d6042c816ec3626270536aa792d8321 -->
<!-- inspected control_panel 24 dark a9f87ede47a82a09574aeb4d54b0d4f491b081d7caf95d314f108422e5aa83f5 -->
<!-- inspected device_camera 20 light c8ee48224f0d427f304a90b97c7c148186b8cafae59916746740ee840e3518e0 -->
<!-- inspected device_camera 20 dark d8c4bf857c3fee28ed5db6767829bd943ab2b4bae76e8b870f48ef4428a255c5 -->
<!-- inspected device_camera 24 light 10637ff4d163d8c784303169de4cb73ca341e020673a83a3d76d3d754a94d7a4 -->
<!-- inspected device_camera 24 dark e19fbfe5e86ae038933135d5c8f55d75020fdaafe2dbdebb23516a5a21ca5d76 -->
<!-- inspected device_generic 20 light 20dfe062f12148181b2114f96e4b8701a72996f24d4e3a61460558bb0942215b -->
<!-- inspected device_generic 20 dark fca119e785f3f8d7641b4225c8729cfa2f5945799ce495f92d4dbf495c9f4b37 -->
<!-- inspected device_generic 24 light 642ee1f33716522405559ee697ea36fcee1d2fbf4a0f988e6c46f42b2ad54ac3 -->
<!-- inspected device_generic 24 dark 7e5234632f0bdec67d32906682a73f4e55fa123b10f1f0fed253cd30e140c4f2 -->
<!-- inspected device_keyboard 20 light b5dd5c868b1ff43270ea923389a77b21e09d81a9913e2e8e1ee450c36a749bda -->
<!-- inspected device_keyboard 20 dark bd46581b99d8275746291e7db5a9d804b74529b0f70cc45fe560584f3f840844 -->
<!-- inspected device_keyboard 24 light dfb2c01de3eebff1933783b286df936bed1d56d08db74795255c64f50cf3c474 -->
<!-- inspected device_keyboard 24 dark 42127772196ea523c75db8fb4c7debfcb4330148a39b9d995145c8101b8b41a0 -->
<!-- inspected device_manager 20 light 3b915cd8840e00c2ce39005e86e651f981f48e74bfa4fddbb0cf83e3ed7d5988 -->
<!-- inspected device_manager 20 dark 703386254aea81e2525f972d7e48234f57ff35cfe455ab3452ac93de2c4a7114 -->
<!-- inspected device_manager 24 light 0d5763ceaaa0aa9aa2b4356019bce72e3e20944994f7c9873a073515a5c803b4 -->
<!-- inspected device_manager 24 dark e72147aeff2748a9549f9d2895823c19f479da231e56b5a9a8b934e4275c45c7 -->
<!-- inspected device_mouse 20 light e34d46f81cb699e053fb105d17720cfc524026b65b3b44653952dbc3bb8293dd -->
<!-- inspected device_mouse 20 dark 8f0a48ccd577d5b176c3258c4634069d7bc19fc19e541b78c832ff6b4f334f23 -->
<!-- inspected device_mouse 24 light 70d6338f0036f8a04bd0dc31c4bf50009558e7d3dbcf679c618c9938e3960a13 -->
<!-- inspected device_mouse 24 dark f2edc2f7dc95c0fd60721f897a111829c3ef1509dee76b308837eb9df0f0e47d -->
<!-- inspected device_printer 20 light 94af9b8af15b3c730da9c3f1325b677831f2da52f366fd267aab6f7800340648 -->
<!-- inspected device_printer 20 dark 0a3a4cf1a474819de7ddcd59d88b3bcca3964c44d675f91196fca1f31cfe387f -->
<!-- inspected device_printer 24 light c141be62c4eabd3358a68df7e896b61f8694485c7c113c22d00e97eccadd6af9 -->
<!-- inspected device_printer 24 dark e0dfb5741845f4378c6af50dfde7fe1c8882169472b9f965c5377120b61d1022 -->
<!-- inspected device_scanner 20 light 0de1d55120f0e91be38f0388a344af9e0577bf6567494ba73aadff885f8bf8ea -->
<!-- inspected device_scanner 20 dark c1e80241abe72b1862ea91347dae2eb539f3ad2604afff66adc2ebc8e9940db8 -->
<!-- inspected device_scanner 24 light 19190d024b6d39d5b066b2c5c41470957cd976f0497807b37d0d45d937815692 -->
<!-- inspected device_scanner 24 dark e7b58388d9738f06fa1669dcaeea70b59bbaafce099370aac587bea5a8ea8bf1 -->
<!-- inspected device_speakers 20 light ceeebe2a286e357e7a54a4cbbf48b79bbf6e6d9d5b04c792b87cc24edfadf681 -->
<!-- inspected device_speakers 20 dark 91a7d0259e3a9de8daf5f4c84487932f46d0d8ce00781db941e6bb99c9e2bc08 -->
<!-- inspected device_speakers 24 light f6505be4d31d449642bbaaf6fb17bc196ae305eb82f5c2cb1ffb47bedd6928ff -->
<!-- inspected device_speakers 24 dark 04c504d7fe72edab1e24282d27bbb1590b3e6a881b9d263b545841d3078751ad -->
<!-- inspected disk_management 20 light f935963abd73aee77ef94fa14b4faad8db410785e56ad12e5055f8fbf81cbe94 -->
<!-- inspected disk_management 20 dark ba7f6fcf7d2fef73a160e68f75b6d91b4cdf5dbcb3bf14020315c41dd9b681bc -->
<!-- inspected disk_management 24 light 8403b028ae868b5b43cc58b3b80076afb5972a62cfd98b8ac0c8b2aba98130fa -->
<!-- inspected disk_management 24 dark 5e0652891e4ecfd9730b2212083007194b94235ed67d07f6d8b18c56d78b7fed -->
<!-- inspected dll_default 20 light 252819b2b3e51e3c88aa3874c9e7db860d421b4ae83bb371bb2037219b317499 -->
<!-- inspected dll_default 20 dark f040ea0d95f753a3c388b9080fb67e9a0a2a003fc72b00d747cad6f6678a4a3c -->
<!-- inspected dll_default 24 light 55e1688dc241a41cdb2a911b8d37cfce336a8782d35c269a1f83dc93625e5b75 -->
<!-- inspected dll_default 24 dark e1e7232e3cb5d47f49c254cab70a2c1bcce29854af8f0bb561f19713db1d6e8e -->
<!-- inspected drive_fixed 20 light eaa05d629c60c9aeb121979a464329c9dee4524994d667dba6d7c2a3405be223 -->
<!-- inspected drive_fixed 20 dark 1bbd80d39f8083cea4b7f288db7571f6283c8d0ca9b6e25a6867181a8cce5401 -->
<!-- inspected drive_fixed 24 light a3e26323d59af3bfa60629f0832f7001e249763b4ac23797d87b1312574847e7 -->
<!-- inspected drive_fixed 24 dark 6c7a681b41c6acf76286d2f8e78d83c60d5b4e1ca149c08bbfc5e26f2868dd81 -->
<!-- inspected drive_network 20 light 642ee6920952b3976e926b0e93cdc8d1d11bd7e1b2858f3f26e382dbb473aa9e -->
<!-- inspected drive_network 20 dark 565d2e09435e00cb734609028bc84dec033f2df7cbf6d8bceb6a3c693dd37ed9 -->
<!-- inspected drive_network 24 light 9c22cb38c4e4c46ebfba2443a40c1c26151350cf877f67181175d15b3ffe9d08 -->
<!-- inspected drive_network 24 dark 57710a34118235a94bbaa4e617d83836b8a93a934732aed451aa9ab12b1e57ff -->
<!-- inspected drive_optical 20 light 9c86f1cf9e4e2866ed3b9a5796500b044e7c1aca2fdb0195f864110b6c4e0340 -->
<!-- inspected drive_optical 20 dark 8c5bcb2aaa10038143a84728c10500654193e259c504555e384926daa10e24b3 -->
<!-- inspected drive_optical 24 light 1dbf33789265809b0ecdfdd2dac0aa3abeed531184cc28fc7e12ce4e3f872ea5 -->
<!-- inspected drive_optical 24 dark 040f559472a913ecd3540ee2dde259fbfa5465a66bfa462e216ac0e9d2b1ab92 -->
<!-- inspected drive_removable 20 light 339ebceb6e1dad8cc7af98d38e9186e7a1e2bc35516acf813dc0f44643acc4f8 -->
<!-- inspected drive_removable 20 dark 8c59becaba0a999376ef91700f2730c87bf5e09042768ab54f66989352b13db6 -->
<!-- inspected drive_removable 24 light 3e38d8bf3fbda5fa687fe5cbef1905a55d4afbe9ab3a68624ebd3fe9c2f2cf06 -->
<!-- inspected drive_removable 24 dark a602794e33d78bed4da748ed00eef0c911e85f010034e6a30135e3e87aa51ebe -->
<!-- inspected drive_system 20 light 25ad728d78b7fb52247495469614022709a714056e92194fd776e3479224883e -->
<!-- inspected drive_system 20 dark eb0a7326d3ab307fc0b914b5473759719d01618aa6a5f6ec4da206ea23548f32 -->
<!-- inspected drive_system 24 light 7f86b2f20df8cbc91bb7c7fd5c02a5f730d2bd706318164be15637ac654cf9f7 -->
<!-- inspected drive_system 24 dark ecfa19f6c5de03aaf4504499b89444480c0eda9a18e14a3fab4bc475989e288c -->
<!-- inspected event_viewer 20 light 68cff7e89fbda2a284360f4abf871567a360c2bab83a3e82a2f0936ef2b23efc -->
<!-- inspected event_viewer 20 dark 781ddeea602c5d5e8dcca0b00e4055ea845e748b138308c4f1a4d0303db9bc58 -->
<!-- inspected event_viewer 24 light 203770a9e5627f8f33a861be876802eab79851537f627736e653f594b6aedb10 -->
<!-- inspected event_viewer 24 dark 1244a56db244a9f6b09caed826c0226934f18139b80163900524f76ea3a4dc13 -->
<!-- inspected exe_default 20 light b941767e08e2da1e0501367c75fc7db85b569146ff56bfec7bd52ff698618f04 -->
<!-- inspected exe_default 20 dark 2043d2c90617e2720f80bc18bd15f6e482ddaffc14390a82b1cdf05b218edce9 -->
<!-- inspected exe_default 24 light 4b9e7d7f54f5c0997f1a2e32c3d0fcaba1dba10a475f8aa1a8a465f1722b7435 -->
<!-- inspected exe_default 24 dark 5fecae4c125ab8a9f37c825e523549b21094e2db0d465566abca0c78d4440abf -->
<!-- inspected file_archive 20 light 67535af30c5fa1a2f56e45fcbdbb723de4595e6e3c14117f4d401f3a127ad1a9 -->
<!-- inspected file_archive 20 dark df12cc542a361bfc3998e06a38a3e2cccd803e116ddea6addb9f336a2168e933 -->
<!-- inspected file_archive 24 light 1985386392733c94cffbaf7d1f1352b34152a9a219a2e1b568467c27e00add05 -->
<!-- inspected file_archive 24 dark eac33ecd356487cd3358e74675e23ffce033df5414e2847608fe97a2a1cb091e -->
<!-- inspected file_audio 20 light e74a0fbe93c77f004cc86354fbe6402538ad203be637e4584f549b27735f63aa -->
<!-- inspected file_audio 20 dark 9e57c9f53ef54545819aa5fb16cc503840118e6d22ddad62cc51cfc0cee63e88 -->
<!-- inspected file_audio 24 light ae8185927d28eec3a563cb7a6f8fc26efe5c06ad6424bc79e1a16b5a90193a98 -->
<!-- inspected file_audio 24 dark 630b5878d8a241b1b0e0b6d639e16c999c68b8ab089934941ab827d4895d8855 -->
<!-- inspected file_calendar 20 light 9d1ed622cc9316e5921ec6e5b9dc8a82d6c574a161373ce6fdb4850af58c9efe -->
<!-- inspected file_calendar 20 dark 48490b15c7f65dbeab643a60d864c4808868c8e5e7330792f308ae13dd439ecb -->
<!-- inspected file_calendar 24 light 696060b7aa8fbbaf49f56eb0cf9c7c34509e6353a3c15753b6391a04e1ee4bc4 -->
<!-- inspected file_calendar 24 dark a9a754bf81a50a08b710b3b7441b24ffaeb459798950ae9d94fd9dee66e11c45 -->
<!-- inspected file_code 20 light 61eaa3b0f1f5d449d9571b9986f961b4c10096febfdb7c6d3273c4f6ce2d8e2d -->
<!-- inspected file_code 20 dark 21d4524d94765932b16a290dcbba04580e0a0bddd013505b4fb207bd749940a7 -->
<!-- inspected file_code 24 light e3814511fd1d79330dc73e137952c36212bba5f35a30fb6f7d920f60c05ed459 -->
<!-- inspected file_code 24 dark 616d1085516e9744eac2ca72e06a76f1af0d62f7707c3764d49aba24197baa16 -->
<!-- inspected file_default 20 light d8ea9baa8de6b74312bb7a507489e7f224cf6f874d88c7277193ca6d42b8f5c6 -->
<!-- inspected file_default 20 dark 080771f3ddda357c105c7f408b9d5fbf1ef0fd912f26056996f1f6ed771fa4d1 -->
<!-- inspected file_default 24 light 0f50d23ded56d9a61b84b6d7577dfb49bb89745fe76b228a044f89d1c8b13f84 -->
<!-- inspected file_default 24 dark 43d961948db55728e5d5178d90c00d4da2201e3fdb1b758ac8d84b6748004d70 -->
<!-- inspected file_disk_image 20 light 4b543864dfe5b4d4c563ddec3729fa7f720e39792fe5fb4d4b547d1276a1a541 -->
<!-- inspected file_disk_image 20 dark 16a263fe6c3cbaea778f53a9752d3d713c3598422cb1e3218d0faf7ff4f86050 -->
<!-- inspected file_disk_image 24 light 9aa158bc3639b8b2f3b8fa4ef37f33ecf3fd830ab0882941c64d216afb34db5d -->
<!-- inspected file_disk_image 24 dark 6c0e55eca0022c14dfe559a003cf4d6564970cbcf62f5761c8607ef7b22ad1c6 -->
<!-- inspected file_document 20 light 4e1d970121808162ef3c2bf5e77fcd0c4b85c98a9cd03dae60dc585a369bb503 -->
<!-- inspected file_document 20 dark 916ffb67b43f50bbb770aa8cbcda9181f4e52a8bf2af242db969255a8db4f3f2 -->
<!-- inspected file_document 24 light ee2d76cded7bceafb20df9128bec0c1121def27a1bf744dad7dc6d4ef76c33a7 -->
<!-- inspected file_document 24 dark aac490f9ee96b3b9263a28a42f4f2ac47fe3653411f6e4c08d32cae5f3026586 -->
<!-- inspected file_email 20 light 950931deea53c76f369b5120ff7bc9f43f6ab7d1ae5145846e8667fa83218107 -->
<!-- inspected file_email 20 dark a676b7275d101d3efe5ccf3f55c3b4bab5df04dcd1954fe49c9916ca9dea7d6b -->
<!-- inspected file_email 24 light 95b643e70690d1cf65f0f8a59fce5dd5eec1971d2dffb4332c20afc051b6c6e3 -->
<!-- inspected file_email 24 dark ce2cbc9e63e29e309af91136e2bb4b8a72d2b1e9dc2e4b91c4c816afddf04cd8 -->
<!-- inspected file_explorer 20 light 2b877bfcbcdaf6a955923c9670822b1a9b88eab230080b61263cdc16f5e9dd58 -->
<!-- inspected file_explorer 20 dark 2d936241df14fa5d280b712fd0dcf03dcce4b3fba98df34e60a7b785031d8cd8 -->
<!-- inspected file_explorer 24 light 85efd9151c287fe6728312b0f780edc534c73b9d2dfaef03619017a38157c94e -->
<!-- inspected file_explorer 24 dark e24ad6b99a150c788777ebc9bb92fa9104f544391181b7e22b9496f1849ab0b1 -->
<!-- inspected file_font 20 light a60d6007c7a0a1dc7376eb7e5d78f25f6758b2ffb562ea3858393790ccacd954 -->
<!-- inspected file_font 20 dark d5f38efc9f0442dcff0036de03c518435cd0914198ce32c92a30290ee8ad5623 -->
<!-- inspected file_font 24 light 91af5041b1e5ac381dd36b9afa5d8cd3619156c1120b3749c7386baf9a153b9c -->
<!-- inspected file_font 24 dark e72073710b1913ce3a0c41af50ff142532e76b313fb90436d0a6748fc0f171be -->
<!-- inspected file_image 20 light 3ebb97f92041dd87f623578d06ef8b0056834eebffa4c31978a4685a06ebb360 -->
<!-- inspected file_image 20 dark e9a364ed47011c04a6c91c345490b64fb59db659fee280e1ac1af0d02760f10b -->
<!-- inspected file_image 24 light 3f6e5d1dabb11f1f34b8b22d86bea41fa8262dbad73a8cf17130f965a4051ae8 -->
<!-- inspected file_image 24 dark 4bba98fe3c19fcf09c5fb557e188c95954b670b304b94017ac0056012826d0e9 -->
<!-- inspected file_package 20 light 90fcae52ef6ab4ffcccb9c40308ebc5f313e301ab61512ca48f5bb63d40c2530 -->
<!-- inspected file_package 20 dark 0bae4d265389e4d9a1b434997123411cdc478ff7a18ad14b23aa036bce0813d8 -->
<!-- inspected file_package 24 light acb0113638e268cb37eff10dcc1d45f2cd81c2968fc8657748d6bcf8288c316d -->
<!-- inspected file_package 24 dark b224f2a80cdf6c5f485a24a432db873b17fa4f2a045b71d61aa69155ae5fafb2 -->
<!-- inspected file_pdf 20 light 52bfff4b8dee851746435e1cacfd64883ce126dabfd9f6e361e7d8be7d20f8f7 -->
<!-- inspected file_pdf 20 dark 57a61873991845f1d74067d443b54bfbc9c7f875dd47e85c396765f9d1f2e80b -->
<!-- inspected file_pdf 24 light 5802291713283f7a6bced695f0ce29affd1c448857fa322f0a44e3a9d9b86574 -->
<!-- inspected file_pdf 24 dark bca1df8072a5c1bee7a2c69b413bda0e3bd156db98fffd4cd95ebc35e5b26ac4 -->
<!-- inspected file_recovery 20 light 93ec3466eccce5c2fb192237a959b627233a985c2498370506ae9205cb4e1c2f -->
<!-- inspected file_recovery 20 dark 0c8726d4d8d05a2f7af0db47e4ca5d0dac2dd6a54b345b6bd86abf3004d2fe81 -->
<!-- inspected file_recovery 24 light 1ed5d8a8393a65cc6fa1d8acd0f96dbea759e2ac9666f09e4b94443e81b42347 -->
<!-- inspected file_recovery 24 dark 77995d7b7b31adf3af394e9f4db683250b6c811815611457776f57b4d9ae0037 -->
<!-- inspected file_video 20 light 2d991e3a487beb476ec4c53876033498829bb03127a217ad565e9123ab2904bc -->
<!-- inspected file_video 20 dark d968e6852976a7a7a896bb1e45009fc6c8ee9a4ed3efb92414e73e6e7096941a -->
<!-- inspected file_video 24 light 25067a262e3c618b1397dd45c2fe567967c7dd21b5c94bfee374ba9f36d2bbbf -->
<!-- inspected file_video 24 dark 921325fc7bafaebbd3084be922d5319c3d8edb361a1fe8b53fbf24d15b374013 -->
<!-- inspected folder_closed 20 light 93e3de2109b919a0a1cf5c5d14cb8001d67e4a56d1939efda21f33d06d6e3879 -->
<!-- inspected folder_closed 20 dark ca97eeb538bbe2c0550c21ea530f80b4361f6872448187d6317ee3760c0a2056 -->
<!-- inspected folder_closed 24 light fbfff426d51c465b52869f638ca6906f6b538b99b680b62cfcf7f46d02d8d422 -->
<!-- inspected folder_closed 24 dark 1601623ddb31311e17936d641565f305a98be38ac4d2ba115247bb379fedcceb -->
<!-- inspected folder_desktop 20 light 40c192e4c7bbf13583850ea0dcf450ec0675b1ef9fee4bd708fedc1aca1b7c7e -->
<!-- inspected folder_desktop 20 dark 12fba944f6e17ea4346ebb1addff17f6321933d5853cd979c4f13c9fc0f99ff6 -->
<!-- inspected folder_desktop 24 light 93e1a2c5cd63b20949dfafd7fff892b0929b4251351d19d1ebfc67d7eea380cb -->
<!-- inspected folder_desktop 24 dark 457fb381140e3d2b9884da4d99886ddbea5d81cb91f999c57930290c88570e52 -->
<!-- inspected folder_documents 20 light 3ec4e197e9f976a0d23dbe66549280d281fbf4b876473727af39932021928873 -->
<!-- inspected folder_documents 20 dark e489d5ccc9818b2be5b3f2101bb556f783af192fb1227cb04828fd93ecade4c4 -->
<!-- inspected folder_documents 24 light a62f4f026eec36607fbcfa2e60069846b017385ec3502fc4f8fb33ae706e0e10 -->
<!-- inspected folder_documents 24 dark 6eb8faa84341a2367884ca2ffd9b0489193d2bea68f671671e9c0c41e417c973 -->
<!-- inspected folder_downloads 20 light 8bcdc9c087333c373d71bde9d734ebcfb444d734f647be28455a4e87e63a3318 -->
<!-- inspected folder_downloads 20 dark d1aac22a3b3ed1f592f93c093a51712e2585bac42191e6f66644df45edc7ebef -->
<!-- inspected folder_downloads 24 light 21e1d00f440db79a8da83803f589accecbc3a73fe02b05d8365709036b5f0459 -->
<!-- inspected folder_downloads 24 dark a0acfecb99c0acd2bd91196102b3cef25a69535bca68d81344b770e7a854e5f5 -->
<!-- inspected folder_libraries 20 light b75504fe3759391f97038517e48d2f4b7523962480f42e35086805d58152fe94 -->
<!-- inspected folder_libraries 20 dark efeb3892ff1f394c47b350e9e0a09623f7a4de8005d186f1053c6a3bf6f74ac9 -->
<!-- inspected folder_libraries 24 light d477f60437b3ef1f497b4cfd24c9d2a4c6aa0ace2518abebeb8642e7a939ceb1 -->
<!-- inspected folder_libraries 24 dark 679701514610779d7d542d5868f5af024aeeb936f207143ce5645063e9094b2c -->
<!-- inspected folder_music 20 light 9f7e7f18972b74a7e6056ec3eba0431fd911ec8ebe2c648bfa0cd2a1c459cbf4 -->
<!-- inspected folder_music 20 dark 739a5d2ad7a71562f615a0464b2c86351c59a1bb9bf360a51f7d56c5813015a7 -->
<!-- inspected folder_music 24 light ebcc128eca64f3a281ce3338e3c92c43cd953acfa50bebc68ce6386a700caa0b -->
<!-- inspected folder_music 24 dark 07b4af373458eaf3f71ec381748d80123d6745cd79eee12c90448c75f9ff96b7 -->
<!-- inspected folder_open 20 light 4c985c648c92985a9977fa46e8064cac0dbc0d623134d522e8e6628934277cf6 -->
<!-- inspected folder_open 20 dark eb2aafecc0ba9e8e3dd3fa0d3da5a34f6dfd01141874a3beac430876a166ae85 -->
<!-- inspected folder_open 24 light 161f766ee0fbe8b17fdbdff38914ec49b17a7bdd7e942ad424199a242abbd99b -->
<!-- inspected folder_open 24 dark 9a383033a8471c48b72bc2b87a5c63fdca8a6f4f8f0b443293ee0b33053e8e33 -->
<!-- inspected folder_pictures 20 light 3b58c8f941be8df29f7ef1afcbbdc1dd227e456747e51659ec7434900db03c8a -->
<!-- inspected folder_pictures 20 dark 079ee5ebece6c81b18657ae02a7d49f42fd9f8bcd3f5bcb5a680fb92f9d7ab39 -->
<!-- inspected folder_pictures 24 light 2852ca1fe7c021f259f2dfb282ff2642164a41e489dc834bb96c3c8bd4703fb6 -->
<!-- inspected folder_pictures 24 dark bbdf8f0dedea89161cccd585a9921cc9e34240e6ca832a091a543e18f113b80e -->
<!-- inspected folder_screenshots 20 light e37d140d0eef977ddbdb19f9f64bbf69b6821a36ee0c452d967d53653e809ef0 -->
<!-- inspected folder_screenshots 20 dark 6394888779150ca0fb517dab2391244fdab32a3b58cc6f6a3e0413b23c2cc588 -->
<!-- inspected folder_screenshots 24 light 7f0791442a552e8a64c062471564f9bad7bace8d34ca8fdc84a41ed1a34c4241 -->
<!-- inspected folder_screenshots 24 dark 6d6cfac00154d2f4f2a52920fcd6281b302c000aacb2f15c6fcba4fce44e4f96 -->
<!-- inspected folder_videos 20 light 8088cea9294bcc9c36d954049decc9486be47d97f870800a87d82b5eca7413f4 -->
<!-- inspected folder_videos 20 dark c5c6e1f4a606b05c30c81b766800c45b1b1e3f5e38a64d6bfa53a8162eb50c95 -->
<!-- inspected folder_videos 24 light 466af0b000e38d8ab11f8e7d54fe7807f49d1131852045d0e0601e344a1a7a61 -->
<!-- inspected folder_videos 24 dark 3563d6a1559fd45efeb457a42ac250b718ac9dce39e34d9019bdda8eb15edc3c -->
<!-- inspected gallery 20 light a26fd591c770b8424b702e7f7bba1e70b30fd5bc2ce61d959dab071dafa00d8d -->
<!-- inspected gallery 20 dark 9f0035933338a78d6f2daf11a39bf6060238113db61b2d020e4262172f85373e -->
<!-- inspected gallery 24 light 3520a94bc70e1022d471ce5381fffebd77d9842e6329a4e195185c6334c4d4da -->
<!-- inspected gallery 24 dark 21294239d620cee011686827b02b964a4c009a202b33304110c5b8d05da140d5 -->
<!-- inspected home 20 light fae424a40bf98d80b19c808a38e17f0871ff21c2c130bd301b1ece0abba50061 -->
<!-- inspected home 20 dark dc2f007c1d8fb8ae03bca6d78250d3be556a7c96e436dca16dd1f0364c83406e -->
<!-- inspected home 24 light 9f563e71078e12686edac1e9e2dbb00a6ca2119dd991de0a1fb5c91289e45cbf -->
<!-- inspected home 24 dark 76d95628bc0a1e1c117572689f925e1fafeec1e143d0dacc516227d410a6fc9e -->
<!-- inspected installer 20 light a925b8ea5ec484434c9b3f6fcdec025eeff602f9a7db20a11f587dcb6da95b1f -->
<!-- inspected installer 20 dark 014aa194cab9eab6bcb70ccd2ce4c89a77c332c89cff12c405f037a3866982b7 -->
<!-- inspected installer 24 light 3aa6c258cd1320b9b874603a4d4296a8268b342378d5be0de68f17c91f4c2f1b -->
<!-- inspected installer 24 dark d295b305f16dcfbf7abdfe6fe1ae5828a03f165b838a5e6aa65a13e3caaa3e35 -->
<!-- inspected live_captions 20 light 71b7a69943fac3a20e9032ac4f8ea4bb2f670e5dac0889d63fe6f1c019c1f81f -->
<!-- inspected live_captions 20 dark 99f5fe4add31321366b2fb4b3c7498c58211cda07d8ce91aae064b4011e61ebe -->
<!-- inspected live_captions 24 light 29e5eca4939a51ef2aafdd04249b7e20ccd891d2b02020824fba18267d8077d9 -->
<!-- inspected live_captions 24 dark d29453ab022a7e8d1218e024b100af3e4ade8dd3f982dd9f5f3ef777198bb82e -->
<!-- inspected narrator 20 light c3a34cdaacc5032d6d9d0d15f86fbaaa264c308e3a68435925ef72f27c95894f -->
<!-- inspected narrator 20 dark 10a287f68f547638bc5b11d5446f5441e9d8a17d64bba83a61255241712f518b -->
<!-- inspected narrator 24 light 27429a4f950ba71a6a205586aeabdae806f655615480cde70c92cc94b351462c -->
<!-- inspected narrator 24 dark 85726114e41991251503f02d17d3fb3997a6aa22e38728735dd54a00861886b9 -->
<!-- inspected network 20 light 5810c7fb71730761c55d54b12b77c922b3f71cf27a2465b37527b7bc6c404c4a -->
<!-- inspected network 20 dark 09d695c52256b1162f01aff95274bd18f08c3df2a94e8d3ade64091a2af94ee8 -->
<!-- inspected network 24 light 7bf4cd5de8fa55794d9be09ce5f332a1f0bc3cec321f306fdb107779f2e50650 -->
<!-- inspected network 24 dark a6088b37fc1d9a12523d017db2d6d6851249e9d0c039752d8225cca555b83038 -->
<!-- inspected network_computer 20 light 8878493977b27c6d840766748453e1fc291f013e5dd3a843586970aa62694610 -->
<!-- inspected network_computer 20 dark 8322aa7213fd80e7749c474a56fd01790a7c8ecaee4e4e0f5d379a71d78f98ef -->
<!-- inspected network_computer 24 light ae4bb5d091bf72b6bb002fa1bf857089d5284d27cc5d40d0756f442e991bd31b -->
<!-- inspected network_computer 24 dark f2e5ebb33927c6e6a49eb90e000972f0b59c241af334e0af4663176d18827389 -->
<!-- inspected network_share 20 light b3d4752fd1740ab99dadd613a7f9322a578bbea7b3e4ff3ac77aabe4092e5334 -->
<!-- inspected network_share 20 dark db52306c5a9b04f54aee9fcc881e2a3d5d5bb02c2498c5b354efa5bcb7b615bd -->
<!-- inspected network_share 24 light ab30d624c6f3967bb449964cdf1614501367f980b1473e549b6c642d98b13ce1 -->
<!-- inspected network_share 24 dark ec5e15adaa47d5a6299de8737e8d04283e8688f731dd7869b9197fae057ce611 -->
<!-- inspected obbrowse 20 light e3d622ff815f9b9105274c2f8e51c17bf4338a6ff24598b8f47e548f0f7c34eb -->
<!-- inspected obbrowse 20 dark 813ffe99e9583ecc3e759441189d21d65028e65fb819ae25861bbf824788eac9 -->
<!-- inspected obbrowse 24 light c282937d4c8f3cc31d9c4e88137fa0d5691abe189b79428a9c0f4e05c0f6b5a5 -->
<!-- inspected obbrowse 24 dark b1ee611d2b2a13743c3a226378f00421ff1aaedfe4e437214a9665a4300cdd69 -->
<!-- inspected optimize_drives 20 light 05169d7b4561b8a000e87e9cfe18fa651e79055ea9f6bf5881d80935398ada28 -->
<!-- inspected optimize_drives 20 dark 6e35be0e40e6a521660323c51bda2679ba43216664902c7943d42420f75a2226 -->
<!-- inspected optimize_drives 24 light da4d09fd0a650a5af2a23eeda7b82f284ff9a5fadcab505c0d0564d4075b6a66 -->
<!-- inspected optimize_drives 24 dark f6017a19b0bd6b1e2c9b37a09faa0f4f61ad5fa68fb443a1a6683ac1da7850e4 -->
<!-- inspected recycle_bin_empty 20 light 1c16797bf36b97964d6fd7007f587c32905dd7aa4de0129faa1a6071596b3ee9 -->
<!-- inspected recycle_bin_empty 20 dark 42bf28af355c9a4fa3c67396afb9464680273499604bb7518db1f503c974b29c -->
<!-- inspected recycle_bin_empty 24 light 142da25a4375ee02aa68c38bdad6316990bf695e721455c3fb3376609b179557 -->
<!-- inspected recycle_bin_empty 24 dark 283f8b56e8fa723ccde47f30dbdf60967df035c0b124efa16496ea2e19fb737b -->
<!-- inspected recycle_bin_full 20 light e4495c3ad8892f1f33110afd5e6122c7862c5dc8cc312b797c1241f78023318f -->
<!-- inspected recycle_bin_full 20 dark b7fe9e34a113f18eaac497ac3b36bf2821737964e4a63caf3df2d24b7cf8a8d2 -->
<!-- inspected recycle_bin_full 24 light 3734fec6bf7721b4fe55a90370c3158a46780a1f4340cfbe81be0b18228fd0cd -->
<!-- inspected recycle_bin_full 24 dark 287e4b3b2206757521bdd1d23a54d40dc15535e3de3246d21d07d0143c593df3 -->
<!-- inspected registry_editor 20 light cdd6c81734bc4dfa00f67d1bd8f895b459de68485ebcdae886562e3b888401aa -->
<!-- inspected registry_editor 20 dark ffe4c96d2167eed83801ff87533ffd0064b80af1dee7b722dc5b9a129ee5e240 -->
<!-- inspected registry_editor 24 light a5d8b166461f7ed2352341deb0e1498aad0bffa8c9606f780d24441c15fb313a -->
<!-- inspected registry_editor 24 dark 336021c9ec969146a665a0f6dcb5696271df73b00cecb67f3ae925936e285c67 -->
<!-- inspected resource_monitor 20 light f19414706b4012a33a15e73fedb9859bc47f157ac99618b198f8b0f516ea6d9a -->
<!-- inspected resource_monitor 20 dark d414f5bda63b863f29e461ee4771cac61bd8653c535be10acde6410e36cee8cb -->
<!-- inspected resource_monitor 24 light 96002258708988d9754d1b8500621dfa6100fc009713825e04de25838409a577 -->
<!-- inspected resource_monitor 24 dark 0276208c4f376fea5625a333318039bd0a19f0bfaf8c72624f8b7cbe96e26bb3 -->
<!-- inspected security 20 light 426c936bc805bc0df170d317edf9076ac139a49c1cfaaf37db8b90cf4e2a5252 -->
<!-- inspected security 20 dark 1f0892f79fbdfa85e2761627278df3de48c31cebe6cb3b73baa59d13d74b6d93 -->
<!-- inspected security 24 light 661f49f47e5a8fab8a7f8b2925334164806ea24c95e0607ad1d7021d3395ef32 -->
<!-- inspected security 24 dark 5679bba30b68c60c74baa641e689621445efb4aa9c99166d18ba57438ecbb629 -->
<!-- inspected services 20 light 351f8db77a74a0490ed990dd6ea1d372a5fb2180f93ea192762f2f6db9349710 -->
<!-- inspected services 20 dark 24cea4b83465bce08a49afac8b69e11ba64d4873c7257c823016a13b875219cf -->
<!-- inspected services 24 light 35a489bca8e3a4e44876652a48c358c61180e81a92b4c6e2b07a81ce687d92c7 -->
<!-- inspected services 24 dark 122f588f4313d21d8e40eb8fcf08dc10c33e73a99419887f6e6ab484c5207f26 -->
<!-- inspected settings 20 light f2a08a181ee8c6d5bf9262ef60111c32879f1815eec825c2577306cb9ebc82d1 -->
<!-- inspected settings 20 dark 33b2c4fabe177c9e5b0d21563bc599e4a44070a9c0829b93426b178043badf53 -->
<!-- inspected settings 24 light 659377c80e89349a104a7eb7db9799cb943316622898d2ac58319806c5071b34 -->
<!-- inspected settings 24 dark fc68294e09f2eabd2113c15514bb12f6dc11e2bc14df48d9d5fb08f336668669 -->
<!-- inspected settings_accessibility 20 light d5318dd7538487e0f676836bbb7f5dad9bc3a30df068e76910096a4cd0aa291f -->
<!-- inspected settings_accessibility 20 dark 39288e325f9abb2a33375fbdf406d2b3da2aa7962f808f61c54b1f223272aa88 -->
<!-- inspected settings_accessibility 24 light 96f84802c823fae59f05572930e9885315d6729acb1f8a1e38ea16a9d000c070 -->
<!-- inspected settings_accessibility 24 dark 96bcf27d54514b9642d38057ec2d6c2e7ce3d680b49334706e6120230769bc50 -->
<!-- inspected settings_accounts 20 light def91340eb466809d235756311f199febe56145dd5ff11a8487c2dfd4f6a3483 -->
<!-- inspected settings_accounts 20 dark b721008c8255d8257d19e387d01c97f8388a06cb6c4bdebb631ca7a5e485bbf5 -->
<!-- inspected settings_accounts 24 light ee468a503ed25c435c403d5fd76258f36d1d8d81a28b5a23e0c090daa1dbee25 -->
<!-- inspected settings_accounts 24 dark 8cabd686945e8965f9807a6ed5da02029c6ec960baf05344cecf236dfb3baf4b -->
<!-- inspected settings_apps 20 light d9fc0bc356ab3ba6870c5ccb0cf0f6ccfc07346545307f35a32666a85ccc4e61 -->
<!-- inspected settings_apps 20 dark 8a02f4f4609dd054707960b99a21914da6b007f94c07f110b58d40bc36c8604d -->
<!-- inspected settings_apps 24 light c6e2832a7d9c33c122fcddd36c65ff838de0d86ab1db81728e605ee8ea64754a -->
<!-- inspected settings_apps 24 dark 043d77b54df8a6a0fde1506c3cb95e3fa69f45b18d3874a3c8ea4375414ba583 -->
<!-- inspected settings_devices 20 light cbc9239e81910c9d5882c22bb25bfa1c23fceb4ff89fc59adfb0e33acb6e4ad3 -->
<!-- inspected settings_devices 20 dark fa5b79d9fef6e411b7ad34a70e97c6e8162b3f70f5ccfa26285526811d9811f1 -->
<!-- inspected settings_devices 24 light 93407de13296d569459d8ddb212fd22d57408400164479d9cb870df9ce14446c -->
<!-- inspected settings_devices 24 dark 2cdbe8687427fd841a6fcb55e73447327e8afa743668f2a18517c2f77e17c00b -->
<!-- inspected settings_gaming 20 light e6c36faab26f210a8ada38dcbfa1f38135763de3626cb968ac5590d6fb416310 -->
<!-- inspected settings_gaming 20 dark 139152331fca51f013e93d4e767690f1b8117bbbf9ad20660ff74f80a18be9d9 -->
<!-- inspected settings_gaming 24 light 19785fc8fa4168d6de3aef35072ec03891f17640571ff8965ebad54661074cab -->
<!-- inspected settings_gaming 24 dark da9e6b4212f7f6cfff7f314e3141bc08c558fed4156e0b7ab88cf2cd704d87e3 -->
<!-- inspected settings_network 20 light d401073a331d8d90c6850fbdf93bcf8cab0b6b53840438dfee0a2bc58fd67f48 -->
<!-- inspected settings_network 20 dark b448561f8952c9c1f360369bc75534827e7aab17835bce40a5ed475b7ca896fa -->
<!-- inspected settings_network 24 light 461d52f1c8a682cdf310b48719cca04bd3a82d1c16eabf9771407f7d10231214 -->
<!-- inspected settings_network 24 dark bd933f2b5835be90ba835fa53e407e1b41a116531d14209a75aba98f62d0b8a8 -->
<!-- inspected settings_personalization 20 light 88e312da145dd85ae060096f446685f1233c5310cd485cf7e70e0303e6a2d386 -->
<!-- inspected settings_personalization 20 dark 3349bcb956af8151dc69ab02f956680f6fdb5bfacf907fea9e1b1bac8c51c917 -->
<!-- inspected settings_personalization 24 light 49c3f953aa8693792291088377ec2c607ab4e939d9890d1aabc0d40f82693484 -->
<!-- inspected settings_personalization 24 dark b8714f38a109456eb457a44b505049250fe631e519b8d73113fee39209dcc437 -->
<!-- inspected settings_privacy_security 20 light 160696e4bdd441c4bb032b67883923177c26fa5c2192444e856a134929de36a6 -->
<!-- inspected settings_privacy_security 20 dark 1348ce424fcbc429b94151bc8ed838d72a110bec9df42a683611266804ad9452 -->
<!-- inspected settings_privacy_security 24 light d4c8977032d266d2947d48da0f339178b538a6aeb38a664daa2ad98af32ec413 -->
<!-- inspected settings_privacy_security 24 dark 39b6329ec349abe1a23e8e7c88976162dd326b2335c2ec7925774bf4b327d8df -->
<!-- inspected settings_system 20 light cde43368ce2d3992a2093fc6b78b23590b2dd8a4bc2980ebadc5e87fc85dca44 -->
<!-- inspected settings_system 20 dark 28258c44f1b079ced41c420f4f2607345e5d9a21f15e9ff4d5e17fb396291b9b -->
<!-- inspected settings_system 24 light 87cbb9aae4c2470562d7957d7c3f10cd653f00515ce126c83a484f47451c1c32 -->
<!-- inspected settings_system 24 dark 2902e50ad7a0006a26d14efe0ba9eff54a524b42696ba80e31aa4f2c3d4914c5 -->
<!-- inspected settings_time_language 20 light 51526d3f0813a8904fdc901d1cabce7a2c8152ca70d45dcda03f79ea7aabca17 -->
<!-- inspected settings_time_language 20 dark 26b8d0bea9821c2f2c6de9f7d011e0478768c1dcb3bcab0cd5840cf660fa3336 -->
<!-- inspected settings_time_language 24 light 38d72bbe81621901b2aff6137f043357cd2ad21914d5baabc123d4f77c468f7d -->
<!-- inspected settings_time_language 24 dark 664ae279fbd3dd0dc07d2316d7a8a3222eeb8380e657179a926408829d857858 -->
<!-- inspected settings_update 20 light 82fbb5f040f7c59a01c0536603f4112f2b4db30a0bc3429df103babb499164c7 -->
<!-- inspected settings_update 20 dark ae96ed24c197b36b969aab1fdd34f5ef592c592697c7fe3adaeceecf8c658f23 -->
<!-- inspected settings_update 24 light 03a89bccc2e34dccf6a7747687ecaa813e2b0e8834fa435d7250c86a55c6f08d -->
<!-- inspected settings_update 24 dark 74e31f1db9498b8b76cd3a4795815b64c7fd8154462a972cf422d9871f9bd35c -->
<!-- inspected snapshot_manager 20 light eb6b8477a6dbf3ba91463ebfa6684a72eedb245cdd015a6afedaebdcb9e56ac1 -->
<!-- inspected snapshot_manager 20 dark 921155d6a70af36f90e151f7080f84878ea98cb2d9802642b63b6c252df66606 -->
<!-- inspected snapshot_manager 24 light 9b1d79d2af517e7738dab444ac5f7f9f12f70445c68a646b1eb08377a70c6564 -->
<!-- inspected snapshot_manager 24 dark c851202728e655b79e8d6aea7018942aab4370d68fe64dbf54a4fd9f183a3246 -->
<!-- inspected start 20 light 336d49fbac14f6f6e699d4352c65e5e6f89ccecba1ea93add30cca0aedd96184 -->
<!-- inspected start 20 dark 3c22ca34da4ac5f76404ca53752db92c5fa10855c9284c252b3cb5b01ea1ca26 -->
<!-- inspected start 24 light 20e5fb4be6f4706ee9d6950b76dbde0eb2eefccee6cb6bd3c338292a8ea1d4fb -->
<!-- inspected start 24 dark 1bc072d929e0efe63da9fa1b2e832cdb66b525159760b9d539bb709137d03372 -->
<!-- inspected store 20 light eb860a74ec033cf391b1b5cb180da41a178febd1b026a98b183aca6915431e1a -->
<!-- inspected store 20 dark 99406d162ea585e729370b3fff3974c68f4ca7c4f0581504e0811e34a76457e1 -->
<!-- inspected store 24 light d6e15f5d3b3a6719bc621c523d72a5b32fada7b1645a2f058ca6ad7d5675b23d -->
<!-- inspected store 24 dark 5b3779eaee64c57c8ef966f97951cc0a538e8ebd0937705933eccfc4b0526acd -->
<!-- inspected system_information 20 light dec9dce36245eeb60e8386742c8af2356538f508e91356d62e114ec1d2c4133a -->
<!-- inspected system_information 20 dark 4bf73234ea93cb11ef3e90dfc4bc3615f6220f3be0f13e23af7b738eea193578 -->
<!-- inspected system_information 24 light abebbe0276f02a3f82f239ab7e16135acd61bee6f8d3a3614842ac989af5558c -->
<!-- inspected system_information 24 dark 5bcd0463eef7d53f7743cc0d0f730b5fb79b34526d700d087bdec91e6269c673 -->
<!-- inspected task_manager 20 light b3cf300d10091c3244d381287d5d0cda49b5bbb98079c775825eccf7c91597c6 -->
<!-- inspected task_manager 20 dark 5ec4c8cf067e6bb49e962c14ccec2de478a4e30b36552df4edf0ef516b22eb02 -->
<!-- inspected task_manager 24 light 9993c91f37703f279031eb9a21df91b470c9291b71b4dd4ff75f24b9b06e59c6 -->
<!-- inspected task_manager 24 dark 47fc5709d1a046484c98a5465c151d5ee11af7c778d1e9bf5467845a8507cccb -->
<!-- inspected task_scheduler 20 light 034842afc35e82758440b3a60fa0e5e13800d94e4856f5c6c7a4d8a3b8a562ee -->
<!-- inspected task_scheduler 20 dark 7999fdb40777e6f70d9fc05abeae25358e20f87d79aa81c27fc51eaf7d88ec66 -->
<!-- inspected task_scheduler 24 light 4c56ae5087cfd0a613e865d2f46a707fceec837d8b9fd19678125aa0ab8a696c -->
<!-- inspected task_scheduler 24 dark fb694ce4cb57a868bea407a597b7fbbe1fceca19a262cab63a59dc6a1da5f629 -->
<!-- inspected terminal 20 light 7cee0004439563697c7c8b553ea1ea6b5e1f1be25210b78767e690ad2be582f0 -->
<!-- inspected terminal 20 dark 73a4fd480b1720effbd451c9b52d9c3bb75cddf7e0706e35c1c0905562b051bd -->
<!-- inspected terminal 24 light 337ef67da86bc2bf24153e0317ac641b59609290c233a4aa38e40fe9fd6181aa -->
<!-- inspected terminal 24 dark 7bc2509a5a30314d514d32a202879272de1167887bc97b5e55cc24c5406fbce8 -->
<!-- inspected text_file 20 light e18f426f06857c4b0d64385dcce3212981177f55f7417a3fe510812b09dca9dd -->
<!-- inspected text_file 20 dark f5f873db030ee7b000badd2042f9da01709be2f74075665b1d23cc8f7716b29f -->
<!-- inspected text_file 24 light b369776eb03be3636dbc78f593f571ed5333729a154e4479ec23dacea76d8440 -->
<!-- inspected text_file 24 dark 199ed57113201ac7f634283bb47a850291e717bd34d210b067662f2052e3e092 -->
<!-- inspected user_avatar_default 20 light 80bc1a52c62c927f97d6e01a189936313536e4edf4ba4f6ba2053d251fd3f8ac -->
<!-- inspected user_avatar_default 20 dark 53cc1e4fd76d6e751050b9cc8fdbaefb7247f2b5a97978c07e2064eef1cf05b5 -->
<!-- inspected user_avatar_default 24 light 1dace7b731fbc31a69564dd58b90540ef2d4b796fe9cf2719e3a0ff55ce3bee8 -->
<!-- inspected user_avatar_default 24 dark 3c90b5d0be9aab324d55a724673f8fd0ec2904455c4081078a299d142d69fe0a -->
<!-- inspected user_folder 20 light 92287e80ef56c480ebe7dd1ebc451dd8060ac1bb4925e7402927883173c21207 -->
<!-- inspected user_folder 20 dark 91340a31ce0987c01118f2a13d929887318ecbb5605884b05fc0e6d026d9b668 -->
<!-- inspected user_folder 24 light e38cb452532c9df5a32f8aebc8855535074e798f950785a945f1db23737c685b -->
<!-- inspected user_folder 24 dark 18dd83372bbe0f8fc5b2c434a715b51fdaea799d226a36e5da2a8037b10c9900 -->
<!-- inspected voice_access 20 light ee5be135b3bf0f7d3ec532d2487e6bab6837a67d4f54876f9e690df594a449f2 -->
<!-- inspected voice_access 20 dark 7e7c5ce011c9d3828e702e7b1a7ae7f61b7b5f6fb346d3f75b2aa4a9e2f3644c -->
<!-- inspected voice_access 24 light a8849321fd8393addb82d3c19ff477d4a73546f076e2391386714da5e0f0ba13 -->
<!-- inspected voice_access 24 dark ad56a739d94d9eb59b008e65cd1f0e7af8f878320fc741dff63a7de255b828e6 -->
<!-- inspected widgets 20 light 82a039a44b247d6273e9c73a0685a80f9966871279e45ba9d22ed6125f92d957 -->
<!-- inspected widgets 20 dark 6dcea3f35bfc10e4d19e1f6a21f0c17dba37338ecbb53d2987b2e64146f83340 -->
<!-- inspected widgets 24 light 4c1302acb474cc6280d0ea5c063a46090c0d0b16c0133f5e34b0efcbadacbb8d -->
<!-- inspected widgets 24 dark c505e9611fbc79c608943210066043f52c7e190688ac845c67c7e192fdebd8a6 -->
<!-- inspected windows_tools 20 light c37a20ce8fc1bc132babb7caa904aa9648abef5386e7dba6bd09bf927bc2595b -->
<!-- inspected windows_tools 20 dark ad619ba57e4e62caa0b2c4f7b80a442e0ec26defe9f481d29e51268f3934e218 -->
<!-- inspected windows_tools 24 light 792f2a38c3a411119b4420666bcf8e8c0ff76110fb35b44d15dc945b3d458c1f -->
<!-- inspected windows_tools 24 dark 7d2e7f89d7ce521c943f3a20604f6551c334f12edace1ba3548db1fa4fde291d -->
