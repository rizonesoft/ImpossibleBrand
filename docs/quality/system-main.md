# System drawings from 32 to 256 px

Brand input `2dfb7931be1dc04b09457b44deb1a276ace7f01d`. Repairs `b548a55` and `9264a6d`, followed by `6e80686`. All 88 main drawings in `design/system-icons.json` resolve from `icons/src/NAME.svg` to `icons/color/SIZE/NAME.png` at 32, 48, 64, 72, 96, 128 and 256 px. All 616 fresh RGBA arrays match the shipped PNGs and both source and export fingerprints verify.

December 2026 inspection after `11cf232`. I inspected all 88 strips at seven sizes on both grounds. The three silver monitors keep the screen reflection inside the bezel. The System and Personalization wallpapers follow both bottom corners. Device Manager leaves space between the foot and the chip pins. The image file ridge ends at the picture edge and the Gallery hills follow the rounded frame. The package and installer seams stop at the carton tips. The PDF label is centred. Wi-Fi sits higher, Update has continuous colour at the arrowheads and Voice Access has a curved microphone highlight.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. The obbrowse and Windows Tools mains now use the shared folder body of Documents and Downloads, without the grey outline, drop shadow and lower tab; their glyphs are unchanged. Every other main is unchanged.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer, network, network_computer.

23 December 2026 inspection (D06 T03 §3). One drawing of the drive for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_fixed, drive_network, drive_optical, drive_system.

23 December 2026 inspection (D06 T03 §6). One drawing of the USB stick for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_removable.

23 December 2026 inspection (D06 T03 §5). One drawing of the window for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: control_panel, exe_default, terminal.

23 December 2026 inspection (D06 T03 §7). One drawing of the recycle bin for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

23 December 2026 inspection (D06 T03 §8). One drawing of the gear for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, services, windows_tools.

23 December 2026 inspection (D06 T03 §9). One drawing of the picture for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_image.

23 December 2026 inspection (D06 T03 §11). One drawing of the shield for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: settings_privacy_security.

23 December 2026 inspection (D06 T03 §4). One drawing of the page for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: dll_default, file_archive, file_audio, file_calendar, file_code, file_default, file_disk_image, file_document, file_email, file_font, file_image, file_package, file_pdf, file_video, text_file.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_removable, file_email, terminal, text_file.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_removable, terminal.

23 December 2026 inspection (D06 T03 §7, repair after the completion review). The green badge of File Recovery is back in its own place at 16 px, and its white ring now separates it from the bin only. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §7, second repair after the completion review). The green badge of File Recovery and its white ring are the old ones again at 16 px, cut only where the canvas ends. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

Measurement SHA-256 `e3f8869ddb6986c47470b920383b75d530e044f43ed422d1558837b29f0971d1`

Run `python3 tools/icon_quality.py system-main --check --sheets "$scratch"` and open the 22 numbered pages per ground at 100 percent. Sizes increase left to right. I inspected each strip on #F3F3F3 and #202020. Each pass with ok covers definition, alignment, visual weight, spacing, contrast, clipping, identity, gradients, seams, overshoot and silhouette. Pending lists the failed aspects and reserves the repair for the named owner. A source defect can remain visible at only some sizes. I flag all sizes affected by that source pending reinspection, except where exact grid alignment prevents a seam.

The CSV records nonzero alpha bounds with exclusive right and bottom limits, nearest edge distance, mean alpha fraction and mean absolute greyscale difference from each ground over the nonzero mask. Weight ranges from 0.16718 to 0.73195. Minimum differences are 8.20 on light and 32.70 on dark. Clearance spans 1 to 37 pixels. No main export touched an edge to trigger the expanded canvas test. The profile checker also verifies live bounds.

## Corrections

Compare 2dfb793 and 6e80686 by extracting `icons/color/SIZE/NAME.png` with `git show REV:PATH` into scratch. These are the first twelve digits of decoded RGBA SHA-256 at 256. The CSV records every final size. The complete asset diff is 19 SVGs, 112 PNGs and 131 changed fingerprint entries. The three drive exports at 48, 72 and 96 were already aligned and retain their bytes. Names, licences and schema 1 manifest are unchanged.

| Drawing | Before | After |
| --- | --- | --- |
| computer | 957b26293a65 | 778fb5c47543 |
| computer_management | cfc6c240be21 | 3bc17148e30a |
| device_manager | 7ab2131fa372 | bb81d6a72c11 |
| drive_removable | 6b098f4c97a9 | 27fa29ffe574 |
| live_captions | 1bae1df27666 | 6bbf8afe52c8 |
| network | 323d50f8b041 | 15cf7adb050a |
| network_computer | df040238bdfe | 55c29bf22880 |
| recycle_bin_empty | 09281f44c615 | 1a2e159909b8 |
| recycle_bin_full | afd03c168e71 | 0319bf959318 |
| registry_editor | 15e3d0eeba27 | 543f4aea8d48 |
| resource_monitor | b4d8825d5ea0 | 669f3038538c |
| settings_personalization | 1db99a4d4b9d | 4e27813066d9 |
| settings_system | 095d50531646 | a42d6eccb5a5 |
| start | d3168dd225d8 | c7a2f2311cf8 |
| store | 8a4d5a63a09e | 115ba5553a2c |
| system_information | f7af5740e299 | e596e61e1a8a |

Abutting antialiased paths leaked the ground through opaque objects. Stand centres at 32 px measured alpha 223 on both management monitors and system_information, 230 on settings_system, 228 on settings_personalization and 198 on network_computer. Network measured 192 at 48. Store handle ends measured 206 at 32. Stands and handle now extend behind the adjoining surfaces. Three stand feet still measured 247, 238 and 244 in the second regression and now overlap the foot as well. The cube faces now share a teal base inside the existing silhouette clip. The first failing three-face junction was alpha 254 at (45,50) at 96. All sampled joins now reach 255. Run `python3 -m pytest -q tests/test_icon_quality.py -k 'opaque_joins or registry_cube'`. I compared corrected strips and the nine changed references on both grounds in the 16 and 20/24 sheets. The 48 px sample is now bound to both records.

The first sheet run took 10.140 s. Two incremental export passes took 0.522 and 0.574 s, writing only changed bytes. Review corrections took another 0.493 s for the first export pass, followed by targeted plug, backing and stand adjustments. Final sheet times were 8.110 s for main, 2.057 s for 16 and 4.017 s for 20/24. The [section record](../reviews/06-art/D06-T02-s6.md) records archive check time and identical SHA-256 on replay.

## OS selections and ownership

I extracted `resources/icons/color/SIZE/NAME.png` from OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625` and compared all 70 native selections on both grounds. Makefile:1195, tools/irespack.c:76 and :96, src/kernel/icon_store.c:109 and :465 select the exact request for each of 32, 48, 64, 72, 96, 128 and 256 for computer, control_panel, dll_default, exe_default, file_default, folder_closed, folder_open, recycle_bin_empty, recycle_bin_full and text_file. All seven open folders differ from Brand with a wider leaning flap. Both versions expose the ruled page while closed shows only a thin pale strip. The remaining 63 arrays match the Brand input, before repairs. Paper shows in the full mouth and the empty mouth stays dark on both grounds. The other sixteen names listed as skipped in [the 24 px record](system-24.md#os-bitmap-comparison) are storage only through this route. OS D08 T01 §12 and §13 own mapping and verification. Brand corrections ship in Git while schema 1 imports cursors and wallpapers.

The OS confirmed Brand owns these sources in replies 1797112161907761-d72346 and 1797112161917748-9f9e50. The following measurements refer to the original exports. At 256 the bin wall strokes end at grid y40.7 before the bottom starts at 41.1, leaving breaks near (71,218) and (184,218). The full rim restarts its gradient on the second arc near y66. See Heliograph 1797111923186632-fefbd3 for the OS generator and empty SVG. At 256 the Computer stand leaks at y186, the removable drive at x181 and Start along the four folds. Between opaque neighbours their minimum alpha values are 198, 205 and 191. See 1797112027780777-ce3f0b. The joins have no such dip at 48 and 96 for Computer and at 48, 72 and 96 for the removable drive. The network variant here diverged at 2faea92. Brand D03 T01 §2 owns reconciliation. I compared all repairs again on both grounds. No drawing remains pending.

## Review corrections

OS 75c468c32 supplied the deterministic generator. Its unchanged run in scratch with SciPy 1.18.1 reproduced the input full bin SVG byte for byte. Brand now runs `uv run --no-project --with scipy==1.18.1 tools/generators/recycle_bin_full.py`. Both bins have a continuous side and bottom stroke. The full bin uses one gradient in user coordinates and an unbroken rear ellipse behind the front arc. At 256, x44, the rim red channel jumped from 128 to 224 in successive rows. Both ends now pass the opaque and smooth rim test. The paper still sits behind the front lip.

Computer and Resource Monitor have overlapping stands. The latter had alpha 226 at (36,49) at 72 and now reads 255. The removable plug extends under the case, including its dedicated small variants. Start retains the four original ribbons over continuous blue with a square opening. The regression checks for alpha below 255 between opaque neighbours in both directions at all ten sizes, including display 20. For small monitors only the neck is solid between bezel and foot. The caption bars at 32 used to read seven dark pixels across. Two groups of three now leave a full clear column. Run `python3 -m pytest -q tests/test_icon_quality.py -k 'solid_material or glass_outline or full_rim or main_caption'` for the eight regressions. The main disk image uses a painted white hub. At 16, 20 and 24 the hole reveals the page.

## Rechecking an observation

The separate `system-main-inspections.csv` records SHA-256 of the measurement digest in lowercase hex, a line feed and the exact UTF-8 strip line including its bullet without a trailing newline. Reinspect the strips on both grounds before recording new digests. Neither measurement nor check updates this ledger. The review record ties the independent inspection to the candidate.

## Native strips

- camera | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue lens stays round inside the silver rim, with the dot clear at right
- camera | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Body edge and upper lip separate the dark housing from the ground
- cloud_files | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale reflection follows the upper lobe without interrupting the blue fill
- cloud_files | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Rounded shoulders lead into a flat deep blue base
- computer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Silver neck keeps the blue display centred over its foot
- computer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Curved highlight crosses the screen cleanly inside the bezel
- computer_management | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gear sits in front of the lower corner with a clear centre
- computer_management | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Open hub shows the ground and teeth remain distinct from the stand
- control_panel | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three hollow stops sit at different points along the rails
- control_panel | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale panel separates blue rings from the surrounding dark
- device_camera | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green dot clears the lens and the short neck meets the foot
- device_camera | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Thin rim follows the round head above a bright base
- device_generic | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two dark contact holes stay apart in the silver plug
- device_generic | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue rounded body retains its short pale stripe
- device_keyboard | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark keys stay in rows with a wider space bar below
- device_keyboard | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark keys stand out from the pale deck
- device_manager | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Left chip pins clear the monitor foot
- device_manager | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan core stays framed by a dark border inside the silver pins
- device_mouse | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cable curves right above the pale body on the wheel axis
- device_mouse | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey lead remains visible and blue wheel sits between the button divisions
- device_printer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two blue lines sit below the mouth with the lower one shorter
- device_printer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White feed and output sheets stay distinct against the silver case
- device_scanner | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan slot sits below the lid with a green indicator beneath its right end
- device_scanner | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Lid seam stays visible between the two pale parts
- device_speakers | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two circular cones aligned down the narrow cabinet with room between
- device_speakers | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Lower rings stay legible inside the thin steel edge
- disk_management | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three coloured volumes sit above a separate slot and green lamp
- disk_management | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Purple segment stays between blue and green as the case brightens upward
- dll_default | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gear teeth clear both sides of the page below the fold
- dll_default | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | The pale page shows through the circular hub
- drive_fixed | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey slot at the left and green light at the right of the lower face
- drive_fixed | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Bright casing retains even rounded corners and a darker lower face
- drive_network | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three blue nodes hang below a single grey rail
- drive_network | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green light stays visible at the right of the slot
- drive_optical | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Silver disc rises above the case with a clear white hub
- drive_optical | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan arc clears the slim second slot
- drive_removable | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two square contacts stay apart on the silver tip at right
- drive_removable | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale line reads against the rounded blue body
- drive_system | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Folded mark sits over the left of the slot
- drive_system | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey centre shows between the coloured faces
- event_viewer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Five bullets remain separate left of the warning
- event_viewer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark exclamation stands out from the gold triangle at lower right
- exe_default | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three light dots line up in the header
- exe_default | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue panel clears the four grey rules with the last shorter
- file_archive | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark teeth alternate down the yellow page
- file_archive | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale inset remains open on the silver pull
- file_audio | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Purple note heads step up to the right
- file_audio | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Sloping beam joins two distinct stems
- file_calendar | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue third square stands out in two rows of four
- file_calendar | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue band sits cleanly above the pale grid
- file_code | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue brackets clear the purple diagonal
- file_code | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Slash leans right at top between distinct chevrons
- file_default | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Thin grey outline retains the pale page edge
- file_default | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Upper right fold stays distinct from the bright sheet
- file_disk_image | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Painted white hub sits below the page fold
- file_disk_image | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan arc separates from the silver disc
- file_document | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue heading clears five narrow rules
- file_document | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Short final line leaves white space at right
- file_email | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue triangular flap sits centred on the envelope
- file_email | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale inset remains distinct beneath the flap
- file_explorer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Paper tab projects from the yellow folder
- file_explorer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue strip spans the foot below the yellow face
- file_font | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue A keeps an open triangle above the bar
- file_font | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two level feet separate below the crossbar
- file_image | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Yellow sun clears both green hills
- file_image | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Darker hill stands before the paler one against blue
- file_package | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Arrow tip aligns with the carton centre
- file_package | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark central edge separates the two brown faces
- file_pdf | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White PDF letters sit centrally in the red band
- file_pdf | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | P and D keep open counters above the deep red edge
- file_recovery | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White arrow curves down-left to a single point inside the green badge
- file_recovery | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green gap separates the pointed head from the rounded tail
- file_video | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White triangle points right inside blue panel
- file_video | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue gradient deepens evenly toward the bottom
- folder_closed | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Upright front covers paper except for one narrow strip
- folder_closed | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Straight sides meet the flat base with no outward lean
- folder_desktop | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Monitor stand sits centred below the blue screen
- folder_desktop | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue foot clears the lower gold rim
- folder_documents | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two white lines align inside the blue page
- folder_documents | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Paler fold holds the upper right corner
- folder_downloads | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue tip above a wider rounded bar
- folder_downloads | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Shaft stays centred over the short baseline
- folder_libraries | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Orange spine leans away from three upright books
- folder_libraries | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three pale labels sit above the aligned book bases
- folder_music | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue note heads hang below the sloping beam
- folder_music | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Right stem reaches higher than left with gold between
- folder_open | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Sloping front exposes ruled paper above the pocket
- folder_open | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Front leans beyond the back at right and exposes a darker wedge at left
- folder_pictures | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gold sun sits clear of the two pale peaks
- folder_pictures | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue frame separates the mountain shapes from gold
- folder_screenshots | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Four right angles frame the smaller blue tile
- folder_screenshots | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan centre clears all four blue corners
- folder_videos | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White play mark points right on blue
- folder_videos | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gold margin surrounds the rounded rectangle
- gallery | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Rear print tilts left behind the level frame
- gallery | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green hills overlap beneath a gold sun
- home | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Roof apex aligns with blue door
- home | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Knob stays visible on the right of the door
- installer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green arrow points down to the carton top
- installer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White ring frames the lower right blue badge
- live_captions | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two open Cs on a wide yellow badge
- live_captions | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Steel rim traces dark case and two short lines clear the badge
- narrator | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two concentric arcs clear the four rules
- narrator | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue waves separate from the white page
- network | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three endpoints line up under the monitor
- network | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey branches connect all blue nodes
- network_computer | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Single blue node sits under the stand
- network_computer | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Stem meets the midpoint beneath the screen
- network_share | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three blue nodes stand under the width of the folder
- network_share | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Middle branch joins the gold base cleanly
- obbrowse | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Object tree sits on the shared folder face
- obbrowse | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Purple and cyan nodes clear on the gold face
- optimize_drives | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Five blue bars precede two grey ones
- optimize_drives | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Small green lamp sits to the right of the slot
- recycle_bin_empty | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Clear blue opening above uninterrupted tapered glass
- recycle_bin_empty | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | No paper behind the glass and sides meet base
- recycle_bin_full | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White scraps reach the continuous blue rim
- recycle_bin_full | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Paper fills the glass behind a smooth lip and connected base
- registry_editor | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Small teal cubes step out at the right
- registry_editor | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Bright top faces separate from dark fronts
- resource_monitor | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green line reaches highest above the cyan trace
- resource_monitor | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two bright traces clear the dark bezel
- security | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue shield retains a pointed base beside the green badge
- security | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White check stands out inside the round green seal
- services | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Four green bullets align above the lower edge
- services | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gear hub reveals the edge of the list
- settings | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue disc sits inside a pale circular gap
- settings | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark ring separates the hub from evenly spaced teeth
- settings_accessibility | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White head clears the curved arms
- settings_accessibility | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two legs remain separate within the blue circle
- settings_accounts | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gap separates head and shoulders
- settings_accounts | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Upper circle stays centred above a straight base
- settings_apps | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Four coloured tiles align with pairs of rules
- settings_apps | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale list remains distinct from blue header
- settings_devices | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | A clear gap lies between the right ear cup and the mouse
- settings_devices | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue wheel reads against pale mouse beside the slate arch
- settings_gaming | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Slate case in the tone of the small drawings with a white cross and four buttons
- settings_gaming | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey outline keeps both grips visible
- settings_network | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two bold arcs radiate above a single blue dot
- settings_network | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | A wide channel separates the two arcs
- settings_personalization | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Brush tip crosses the pink hill towards lower bezel
- settings_personalization | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Handle extends beyond the upper right corner
- settings_privacy_security | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White check clears both shield sides
- settings_privacy_security | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Paler right half meets the centre fold behind the check
- settings_system | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Bright hill curves within the dark frame
- settings_system | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Silver foot is centred beneath the blue screen
- settings_time_language | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Clock hands clear the purple A badge
- settings_time_language | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White A has a triangular opening on purple
- settings_update | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Two bold blue arrows circle a clear centre
- settings_update | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Opposing tips clear the flat tails
- snapshot_manager | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Three diamond layers step down towards the drive
- snapshot_manager | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green lamp stays clear of the slate slot
- start | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Square centre stays open with a clean lower fold
- start | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Continuous blue bands wrap around the dark square
- store | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey arch meets the blue bag above the white mark
- store | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale folded symbol keeps its blue centre
- system_information | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Circular badge overlaps only the right end of the foot
- system_information | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White dot stays separate from stem on blue
- task_manager | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Highest green peak stays below the header
- task_manager | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Green area sits above a level bottom margin
- task_scheduler | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Clock clears all three blue bullets
- task_scheduler | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White circle sits over the upper right of list
- terminal | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Cyan chevron clears the low prompt bar
- terminal | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Thin frame separates dark panel from ground
- text_file | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Last of four rules ends early
- text_file | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Grey lines sit below a clean page fold
- user_avatar_default | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Round head sits clear of curved shoulders
- user_avatar_default | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Pale round field encloses the blue bust
- user_folder | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Blue figure sits centrally below the paper
- user_folder | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Gold margin below the straight shoulder base
- voice_access | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Curved glint follows the microphone capsule
- voice_access | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | White stem remains centred inside the disc
- widgets | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Yellow sun occupies the tall left tile
- widgets | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Dark gap divides purple bar and green chart
- windows_tools | light | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Wrench and gear sit on the shared folder face
- windows_tools | dark | 32 pass ok, 48 pass ok, 64 pass ok, 72 pass ok, 96 pass ok, 128 pass ok, 256 pass ok | Steel tools clear on gold without outline or shadow

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
