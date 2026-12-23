# System icons at 16 px

Brand input `a6886dc1279a88fce63095d95f13eb90d914f079`. Artwork and inspection tool at `d5faafe`. All 88 names from `design/system-icons.json` have a dedicated 16 px drawing and a matching PNG. Section 5 checks 20 and 24 together.

Run `python3 tools/icon_quality.py system-16 --check --sheets "$scratch"` with an empty scratch directory. Open the two numbered pages per background at 100 percent. Each pair shows the native 16 px drawing and the 48 px reference under its name. I checked silhouette and meaning against the main drawing, edge sharpness, stroke weight, alignment, negative space, badge and counter separation and contrast on #F3F3F3 and #202020. The two bin states differ in their actual pixels. The comparison verifies source and export fingerprints and fresh RGBA equality before composing on either background.

D06 T02 §6 reinspection at 6e80686 covered all sixteen revised main drawings against the small variants on both grounds. Fifteen 48 px references changed. The removable drive keeps its 48 px pixels but gains a continuous silver plug at 16, 20 and 24. Start now has a continuous backing at 20 and 24. The observed identities and verdicts stand. [Main inspection](system-main.md) lists all changes. Each measurement includes the 48 px RGBA digest.

December 2026 inspection after `11cf232`. I compared all 88 small drawings against the current 48 px references on both grounds. The PDF band has equal overhang on each side. The carton has a solid base below its shaded faces. The Wi-Fi arcs sit centrally above the dot and the Update arrows keep a continuous blue gradient.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Eleven 16 px drawings changed: file_archive, folder_downloads, live_captions, narrator, registry_editor, settings, settings_accessibility, settings_gaming, settings_network, store and voice_access. Each reads as its subject on both grounds; on #202020 the narrator waves are dimmer than on light but still visible. The other 77 are unchanged. After the operator pointed out stepped curves on 2026-12-22, the gaming, narrator, network and downloads drawings were redrawn with smooth curves.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer, network, network_computer, settings_personalization, system_information.

23 December 2026 inspection (D06 T03 §3). One drawing of the drive for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_fixed, drive_network, drive_optical, drive_system.

23 December 2026 inspection (D06 T03 §6). One drawing of the USB stick for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: drive_removable.

23 December 2026 inspection (D06 T03 §5). One drawing of the window for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: control_panel, exe_default, terminal.

23 December 2026 inspection (D06 T03 §7). One drawing of the recycle bin for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

23 December 2026 inspection (D06 T03 §8). One drawing of the gear for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, services, windows_tools.

23 December 2026 inspection (D06 T03 §9). One drawing of the picture for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_image.

23 December 2026 inspection (D06 T03 §11). One drawing of the shield for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: security, settings_privacy_security.

23 December 2026 inspection (D06 T03 §4). One drawing of the page for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: dll_default, event_viewer, file_archive, file_audio, file_calendar, file_code, file_default, file_disk_image, file_document, file_email, file_font, file_image, file_package, file_pdf, file_video, text_file.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, drive_removable, drive_system, file_email, services, terminal, text_file.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: computer_management, drive_removable, drive_system, services, terminal.

23 December 2026 inspection (D06 T03 §7, repair after the completion review). The green badge of File Recovery is back in its own place at 16 px, and its white ring now separates it from the bin only. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

23 December 2026 inspection (D06 T03 §7, second repair after the completion review). The green badge of File Recovery and its white ring are the old ones again at 16 px, cut only where the canvas ends. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: file_recovery.

Measurement SHA-256 `b8f27fee8eeb61db14f876ca2788fe85be14bf306e8328d07716fd2c77334042`

The CSV gives nonzero alpha bounds with exclusive right and bottom, minimum edge clearance in pixels, mean alpha divided by 255 for optical weight and mean absolute greyscale difference from each ground over occupied pixels. Weight spans 0.15146 to 0.66219. The lowest means are 19.17 on light for the pale blank page and 43.61 on dark for Terminal. Their contours and the teal prompt remain visible. Clearance spans 0 to 2 px. For all 14 edge contacts I also rendered at 32 px with viewBox `-24 -24 96 96`, preserving scale. All resulting alpha bounds fit [8,24) on both axes. The main grid padding rule applies to the main art. These small drawings use the dedicated pixel grid.

## Corrections and replay

The one-pixel stroke regression failed on four strokes before the repair and passed afterwards. A second regression reads the 7 by 4 pixel letter area and requires two open Cs with a clear column between. It failed on the original SVG from a6886dc and passed on the repair. Run `python3 -m pytest -q tests/test_icon_quality.py -k strokes`. Compare the same files under `icons/color/16/` with `git show a6886dc:icons/color/16/NAME.png` and `git show d5faafe:icons/color/16/NAME.png` redirected to scratch. For each revision composite over both grounds at native size. Reproduce each export with `rsvg-convert -w 16 -h 16 icons/src/NAME.16.svg`. Only these drawings and PNGs changed in the asset tree, with all fingerprints regenerated from disk.

- drive_optical.png had a weak outer curve on light and a dim hub edge on dark. Increasing the ring from 1.25 to 3 grid units yields a one-pixel rim. Increasing the hub radius from 3 to 4.5 leaves a two-pixel opening.
- file_disk_image.png had the same 0.42 px rim against pale paper on both grounds. The same ring and hub correction keeps the hole open and separates the disc from the page.
- live_captions.png had two 0.8 px arcs that read as dots. The 9 by 6 px badge now holds two three-pixel-wide Cs with one-pixel stems, an open right side and a one-pixel gap. The two text rules stay separate. The bar spans 16 px with no spill.

The original inspection including sheets took 1.845 s. The corrected render including sheets took 1.770 s. Archive `6123d6a3060211715b783918ba3e3238d19ab419` checked in 0.613 s and rendered again in 0.747 s. Both CSV hashes match the measurement above and `cmp` against the working copy returned 0. The section review record includes the output. Without `--check`, a repeat measures again and leaves an identical CSV untouched.

## Ownership

At OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625`, `scripts/convert-icons.sh` maps `resources/icons/src/NAME.svg` to `resources/icons/color/16/NAME.png`. The 26 shared basenames are computer, control_panel, dll_default, drive_removable, drive_system, exe_default, file_archive, file_default, file_explorer, file_image, folder_closed, folder_desktop, folder_documents, folder_downloads, folder_music, folder_open, folder_pictures, folder_videos, network, recycle_bin_empty, recycle_bin_full, settings, start, terminal, text_file and user_folder. Brand maps `icons/src/NAME.16.svg` to `icons/color/16/NAME.png`. None of the three repairs has an OS source there. Brand owns all three. The corrected PNGs are available in the Brand Git tree only. The schema 1 pack manifest lists cursors and wallpapers only. Icon pack delivery is pending. No shared drawing required a repair or operator authority. Brand D03 T01 §2 owns reconciliation. OS D08 T01 §12 and §13 own mapping and delivery verification.

## Native observations against the 48 px drawings

- camera | 16 px | light pass | dark pass | Blue lens holds its ring inside the black body, distinct from the webcam on a foot.
- cloud_files | 16 px | light pass | dark pass | Blue cloud retains the raised centre and flat base without the larger shine.
- computer | 16 px | light pass | dark pass | Blue screen sits square above a fine neck and centred foot.
- computer_management | 16 px | light pass | dark pass | Gear with flared teeth stands at the lower right of the blue monitor without covering the screen.
- control_panel | 16 px | light pass | dark pass | Three slider stops keep their stagger across the pale panel.
- device_camera | 16 px | light pass | dark pass | Dark round lens separates from the webcam foot, with blue glass still visible.
- device_generic | 16 px | light pass | dark pass | Upright blue stick leaves the pale USB plug clear at the top.
- device_keyboard | 16 px | light pass | dark pass | Dark keys on the pale deck, as in the main drawing. The rows and the space bar remain distinct.
- device_manager | 16 px | light pass | dark pass | Blue chip core and light pins mark the lower right of the monitor even on charcoal.
- device_mouse | 16 px | light pass | dark pass | Thin cable starts one pixel below the top edge and the blue wheel stays central.
- device_printer | 16 px | light pass | dark pass | Paper projects above and below the case with a blue printed line.
- device_scanner | 16 px | light pass | dark pass | Fine blue scan band separates the flat lid from the base.
- device_speakers | 16 px | light pass | dark pass | Two cones remain vertically spaced inside the narrow dark tower.
- disk_management | 16 px | light pass | dark pass | Partition strip preserves three colour blocks above the drive slot.
- dll_default | 16 px | light pass | dark pass | Cog has a pale central hole inside the folded page.
- drive_fixed | 16 px | light pass | dark pass | Green dot stays apart from the slot on the plain drive.
- drive_network | 16 px | light pass | dark pass | Three blue endpoints hang below the drive on a crisp horizontal rail.
- drive_optical | 16 px | light pass | dark pass | Round disc rises above the case with its dark hub still distinct.
- drive_removable | 16 px | light pass | dark pass | Horizontal blue stick with two contacts on the silver plug at the right.
- drive_system | 16 px | light pass | dark pass | Blue Start badge stands above the left end of the drive slot.
- event_viewer | 16 px | light pass | dark pass | Yellow warning triangle leaves the list bullets visible down the left.
- exe_default | 16 px | light pass | dark pass | Window retains the blue title strip and left pane with space for lines at right.
- file_archive | 16 px | light pass | dark pass | Dark zipper teeth run down the pale yellow page inside a warm gold outline to the pull.
- file_audio | 16 px | light pass | dark pass | Single purple note keeps a curved flag with room below the fold.
- file_calendar | 16 px | light pass | dark pass | Blue header caps a small date grid inside the document edge.
- file_code | 16 px | light pass | dark pass | Opposing angle brackets keep an open gap where the large slash sits.
- file_default | 16 px | light pass | dark pass | Blank page shows a thin grey edge on light and a distinct folded corner on dark.
- file_disk_image | 16 px | light pass | dark pass | Disc hub stays clear of the fold and bottom edge.
- file_document | 16 px | light pass | dark pass | Short blue heading separates from the longer blue rules below.
- file_email | 16 px | light pass | dark pass | Blue envelope flap points down inside a pale frame.
- file_explorer | 16 px | light pass | dark pass | Blue foot runs the full width below the gold folder.
- file_font | 16 px | light pass | dark pass | Blue A keeps an open counter between diagonal legs.
- file_image | 16 px | light pass | dark pass | Green hills and blue sky stay inside the lower part of the page.
- file_package | 16 px | light pass | dark pass | Green arrow points down onto the tan box with its two faces distinct.
- file_pdf | 16 px | light pass | dark pass | White P and D retain counters on the red band across the page.
- file_recovery | 16 px | light pass | dark pass | Green badge stands at the lower right of the glass bin, whole and clear of the edge.
- file_video | 16 px | light pass | dark pass | White play triangle remains centred in the blue film panel.
- folder_closed | 16 px | light pass | dark pass | Flat gold front and pale paper stripe keep the closed profile.
- folder_desktop | 16 px | light pass | dark pass | Blue monitor stands inside the gold front with the tab clear.
- folder_documents | 16 px | light pass | dark pass | Blue sheet holds a white rule and stays below the paper stripe.
- folder_downloads | 16 px | light pass | dark pass | Centred down arrow has a 2 px stem and a smooth pointed head on the folder face.
- folder_libraries | 16 px | light pass | dark pass | Upright coloured spines separate from the slanted last book.
- folder_music | 16 px | light pass | dark pass | One blue note retains a curved flag and distinct foot on gold.
- folder_open | 16 px | light pass | dark pass | Sloping front exposes the paper and ends one pixel before the right edge.
- folder_pictures | 16 px | light pass | dark pass | White peak sits within a blue landscape inset.
- folder_screenshots | 16 px | light pass | dark pass | Blue corner marks stay separated around the centred capture area.
- folder_videos | 16 px | light pass | dark pass | White play wedge points right inside the blue badge.
- gallery | 16 px | light pass | dark pass | Offset grey print peeks out behind the green hill and blue sky.
- home | 16 px | light pass | dark pass | Broad blue roof overhangs both sides of the light wall and blue door.
- installer | 16 px | light pass | dark pass | Green arrow lands on the box with a separate blue corner badge.
- live_captions | 16 px | light pass | dark pass | Yellow CC panel takes most of the 14 px dark bar, as in the main drawing.
- narrator | 16 px | light pass | dark pass | Two smooth blue waves end inside the canvas beside the lined page.
- network | 16 px | light pass | dark pass | Three terminals spread below the blue monitor on a thin bus.
- network_computer | 16 px | light pass | dark pass | Single blue terminal below the monitor distinguishes one machine from the network.
- network_share | 16 px | light pass | dark pass | Gold folder in the proportions of the main sits above a grey rail and three blue nodes.
- obbrowse | 16 px | light pass | dark pass | Blue branch forks across the gold folder leaving the tab free.
- optimize_drives | 16 px | light pass | dark pass | Vertical blue bars remain spaced across the top of the drive.
- recycle_bin_empty | 16 px | light pass | dark pass | Pale tapered bin has a clean interior under the dark oval rim.
- recycle_bin_full | 16 px | light pass | dark pass | White scraps break up the interior of the same taper on both grounds.
- registry_editor | 16 px | light pass | dark pass | One block of teal cubes with two loose cubes at the right, lit from above.
- resource_monitor | 16 px | light pass | dark pass | Cyan and green traces cross on the dark display above its foot.
- security | 16 px | light pass | dark pass | White tick in a green circle overlaps the shield edge without hiding the blue field.
- services | 16 px | light pass | dark pass | Grey gear with flared teeth clears the coloured list markers at left.
- settings | 16 px | light pass | dark pass | Teeth of the main outline surround a round blue hub with a pale gap.
- settings_accessibility | 16 px | light pass | dark pass | White figure keeps its head separate and legs splayed inside a 14 px blue disc.
- settings_accounts | 16 px | light pass | dark pass | Blue head sits above rounded shoulders with a clear gap.
- settings_apps | 16 px | light pass | dark pass | Coloured markers and aligned blue rows fit below the title bar.
- settings_devices | 16 px | light pass | dark pass | Blue ear pads and pale mouse stand apart. The one pixel band is pale at the crown.
- settings_gaming | 16 px | light pass | dark pass | Cross and coloured buttons sit on a slate pad with smooth curved grips inside the canvas.
- settings_network | 16 px | light pass | dark pass | Two arcs of two pixels keep clear gaps above a round dot.
- settings_personalization | 16 px | light pass | dark pass | Diagonal gold brush clears the stand of the pink and blue screen.
- settings_privacy_security | 16 px | light pass | dark pass | White check stays within the shield, distinct from the green security badge.
- settings_system | 16 px | light pass | dark pass | Blue hill fills the framed display over a centred stand.
- settings_time_language | 16 px | light pass | dark pass | Purple A tile sits at the clock edge without covering the hands.
- settings_update | 16 px | light pass | dark pass | Two arrows with arcs of two pixels leave an open centre and separate tips.
- snapshot_manager | 16 px | light pass | dark pass | Stacked diamonds stay separate above the drive slot.
- start | 16 px | light pass | dark pass | Interlocking blue bands preserve the square opening on both backgrounds.
- store | 16 px | light pass | dark pass | Blue bag keeps an open light handle one pixel below the top and a centred pale mark.
- system_information | 16 px | light pass | dark pass | Blue information circle meets the screen corner while the stand stays clear.
- task_manager | 16 px | light pass | dark pass | Green zigzag sits below a green header on the light chart.
- task_scheduler | 16 px | light pass | dark pass | Clock hands remain distinct from the rows on the schedule.
- terminal | 16 px | light pass | dark pass | Cyan chevron and cursor stay apart in the dark window with rounded corners.
- text_file | 16 px | light pass | dark pass | Grey text rules retain the shorter last line inside the pale page.
- user_avatar_default | 16 px | light pass | dark pass | Blue bust remains framed by the circular light field.
- user_folder | 16 px | light pass | dark pass | Blue head and shoulders sit below the paper stripe on gold.
- voice_access | 16 px | light pass | dark pass | White microphone has a visible cradle and foot inside a 14 px blue disc.
- widgets | 16 px | light pass | dark pass | Tall blue panel and two shorter coloured tiles retain their gutters.
- windows_tools | 16 px | light pass | dark pass | Diagonal wrench retains its open jaw on gold with the large companion cog omitted.

Registry Editor, 2026-12-13. Removing unsupported gradient fallbacks changed only the resolved source digest. I checked the stepped cubes on both backgrounds. The pixel hashes, measurements and previous visual judgments match the original records.
