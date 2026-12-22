# How alike are the three drawings of an icon?

Measured on 2026-12-22 over all 128 families with `python3 tools/consistency.py --table`. The rules are in [docs/icons.md](../icons.md), under "Do the three drawings look like one icon?". The command prints this table, and a test compares the two.

| Rule | Limit | Outside | Farthest | Nearest outside | Nearest inside |
| --- | --- | --- | --- | --- | --- |
| margin at 16 px | alpha 0 | 12 | system_information, bottom 196 | app_magnifier, right 6 | windows_tools, top 0 |
| margin at 24 px | alpha 0 | 5 | drive_optical, top 113 | folder_open, right 11 | windows_tools, top 0 |
| outline at 16 px | at least 0.75 | 10 | settings_network, overlap 0.395 | drive_network, overlap 0.738 | app_magnifier, overlap 0.764 |
| outline at 24 px | at least 0.75 | 8 | settings, overlap 0.567 | settings_devices, overlap 0.738 | settings_accounts, overlap 0.763 |
| shape at 16 px | 0.8 to 1.25 | 5 | file_pdf, ratio 1.427 | network_computer, ratio 1.284 | drive_system, ratio 0.844 |
| shape at 24 px | 0.8 to 1.25 | 7 | drive_fixed, ratio 1.474 | network, ratio 1.297 | resource_monitor, ratio 1.248 |
| colour at 16 px | at most 30 | 8 | live_captions, red 47.439 | app_weather, red -30.975 | registry_editor, green 27.790 |
| colour at 24 px | at most 30 | 2 | device_keyboard, red -43.938 | settings_gaming, blue 39.682 | app_colophon, red -29.721 |
| centre at 16 px | at most 1 | 2 | file_recovery, down 1.500 | app_soundrecorder, across 1.500 | settings_personalization, down -1 |
| centre at 24 px | at most 1 | 7 | settings_personalization, down -2 | app_soundrecorder, across 1.500 | windows_tools, down 1 |
| size | at least 0.88 | 5 | app_chess, fill 0.844 | app_soundrecorder, fill 0.867 | settings_update, fill 0.891 |

## How were the limits set?

Each limit sits between drawings that look right and drawings that look wrong on the outline picture (`python3 tools/consistency.py --sheet <key>`).

- **Margin** needs no judgement: a pixel on the edge is cut off or looks cut off.
- **Outline** has a median of 0.94 at 16 px. Below 0.75 a part is missing or merged: settings_network loses an arc at 16 px.
- **Shape** has a median of 1. Beyond the range the small drawing reads as a taller or wider object.
- **Colour** has a median of 12 levels at 16 px. The archive that the operator replaced for its colour measured 56.5, and the approved one measures 16.9.
- **Centre** allows one pixel, because an odd width cannot be centred on an even canvas.
- **Size** follows from the live area: a main of 40 units fills it, and one below 35.2 units looks smaller than its neighbours.

## How is a drawing measured?

On the light palette: the small drawings at 16 and 24 px, and the main one at 256 px. A pixel with an alpha of 64 or more counts for the bounds. For the outline, the alpha inside the bounds is laid on a grid of 32 by 32, and the shared part is divided by the whole. The mean colour weighs each pixel by its alpha. Values are compared unrounded, and a value on its limit passes. A small slack applies only to recorded exceptions, because another version of rsvg-convert may differ in the last digit.

The live area is 40 units for every icon. Start may fill 44, so it passes as well.

## What the rules do not see

- A staircase in a curve or a slope. `tools/check_icons.py` refuses it. The square-legged controller of 1235ec3 shares 0.857 of its outline with its main, and the redrawn one 0.866, so no limit here could tell them apart.
- A wrong detail inside a right outline. That stays with the reviewer.

## Which icons are outside?

[icons/exceptions.json](../../icons/exceptions.json) names each one with the value of each part that is outside, and the section that repairs it. On 2026-12-22 there were 71 records for 36 icons. An exception accepts no worse value and no other part, and it must go once the drawing keeps the rule.
