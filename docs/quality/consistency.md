# How alike are the three drawings of an icon?

Measured on 2026-12-22 over all 128 families with `python3 tools/consistency.py --table`. The rules are in [docs/icons.md](../icons.md), under "Do the three drawings look like one icon?". The command prints this table, and a test compares the two.

| Rule | Limit |
| --- | --- |
| margin | alpha 0 |
| outline | at least 0.75 |
| shape | 0.8 to 1.25 |
| colour | at most 30 |
| centre | at most 1 |
| size | at least 0.88 |

| Rule | Outside | Farthest | Nearest outside | Nearest inside |
| --- | --- | --- | --- | --- |
| margin at 16 px | 6 | system_information, bottom 196 | event_viewer, right 28 | windows_tools, top 0 |
| margin at 24 px | 4 | drive_optical, top 113 | settings_personalization, right 30 | windows_tools, top 0 |
| outline at 16 px | 2 | app_diskmap, 0.723 | drive_network, 0.738 | settings_network, 0.751 |
| outline at 24 px | 2 | app_diskmap, 0.725 | app_stillframe, 0.728 | settings_accounts, 0.763 |
| shape at 16 px | 4 | file_pdf, 1.427 | network_computer, 1.284 | drive_system, 0.844 |
| shape at 24 px | 5 | drive_fixed, 1.474 | network, 1.297 | resource_monitor, 1.248 |
| colour at 16 px | 2 | file_pdf, blue -40.024 | file_disk_image, red -32.307 | dll_default, red -27.408 |
| colour at 24 px | 0 | none | none | app_colophon, red -29.721 |
| centre at 16 px | 1 | file_recovery, down 1.5 | file_recovery, down 1.5 | settings_personalization, down -1 |
| centre at 24 px | 5 | settings_personalization, down -2 | event_viewer, across 1.5 | windows_tools, down 1 |
| size | 0 | none | none | settings_accounts, 0.9 |

## How were the limits set?

Each limit sits between drawings that look right and drawings that look wrong on the outline picture (`python3 tools/consistency.py --sheet <key>`).

- **Margin** needs no judgement: a pixel on the edge is cut off or looks cut off.
- **Outline** has a median of 0.94 at 16 px. Below 0.75 a part is missing or merged: settings_network loses an arc at 16 px.
- **Shape** has a median of 1. Beyond the range the small drawing reads as a taller or wider object.
- **Colour** has a median of 12 levels at 16 px. The archive that the operator replaced for its colour measured 56.5, and the approved one measures 16.9.
- **Centre** allows one pixel, because an odd width cannot be centred on an even canvas.
- **Size** follows from the live area: a main of 40 units fills it, and one below 35.2 units looks smaller than its neighbours.

## How is a drawing measured?

On the light palette: the small drawings at 16 and 24 px, and the main one at 256 px. A pixel with an alpha of 64 or more counts for the bounds. For the outline, the alpha inside the bounds is laid on a grid of 32 by 32, and the shared part is divided by the whole. The mean colour weighs each pixel by its alpha. Values are compared unrounded, and a value on its limit passes. An exception holds its value to three decimals, and no part may be worse by the last of them. Only when `rsvg-convert` is not version 2.61.3, which drew the shipped files, does `tools/consistency.py` allow a recorded part a little more, 4 levels of alpha for example. `tools/check.py` still refuses such a renderer, because the shipped files must match byte for byte.

The live area is 40 units for every icon. Start may fill 44, so it passes as well.

## What the rules do not see

- A staircase in a curve or a slope. `tools/check_icons.py` refuses it. The square-legged controller of 1235ec3 shares 0.857 of its outline with its main, and the redrawn one 0.866, so no limit here could tell them apart.
- A wrong detail inside a right outline. That stays with the reviewer.

## Which icons are outside?

[icons/exceptions.json](../../icons/exceptions.json) names each one with the value of each part that is outside, and the section that repairs it. On 2026-12-22 there were 71 records for 36 icons. D06 T02 §17 repaired 40 of them, for 20 icons, and 31 for 16 icons are left. An exception accepts no worse value and no other part, and it must go once the drawing keeps the rule.

## Which cards still read Needs review?

| Icon | Failed point | Owner |
| --- | --- | --- |
| dll_default | light contrast | D06 T03 §4 |
| file_audio | light contrast | D06 T03 §4 |
| file_code | light contrast | D06 T03 §4 |
| file_default | light contrast | D06 T03 §4 |
| file_disk_image | light contrast | D06 T03 §4 |
| file_email | light contrast | D06 T03 §4 |
| file_font | light contrast | D06 T03 §4 |
| text_file | light contrast | D06 T03 §4 |

Registry Editor and Installer kept a cohesion fault for their angled view until 2026-12-22, when the operator decided "Keep both". The view is now an accepted exception, written in both records in `icons/approved/`.
