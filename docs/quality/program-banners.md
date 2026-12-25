# Banners of the programs: what was looked at

Looked at on 2026-12-22, the banners at 800 px on GitHub's white page (#FFFFFF) and dark page (#0D1117), with three pictures also at full size: the dark banner of Minesweeper, the light banner of Screensavers and the social preview of Sudoku. The social previews were compared side by side at 640 px.

| Picture | Verdict |
| --- | --- |
| Calculator, light | Pass. Name, line and six keys read at 800 px, and the orange key matches the icon |
| Calculator, dark | Pass. The root sign is drawn, because the font has none, and still reads at 800 px |
| Calculator, social | Pass. Icon, name, line and keys stand on one centre line |
| Minesweeper, light | Pass. Squares and hexagons show both boards, and flags and numbers read |
| Minesweeper, dark | Pass. Open cells stay apart from the ground at full size and at 800 px |
| Minesweeper, social | Pass. Same eight cells, none clipped |
| Sudoku, light | Pass. One row of nine cells with the chosen cell in blue |
| Sudoku, dark | Pass. The chosen cell and the entered digit are told apart by colour and ground |
| Sudoku, social | Pass. The box lines of the row stay visible |
| Screensavers, light | Pass. Six scenes in the order of the line, each the picture of the saver |
| Screensavers, dark | Pass. Starfield and Glyphfall are dark scenes, and their pale edge keeps them apart |
| Screensavers, social | Pass. Clock is the smallest scene and its dial still reads |

Every icon is the approved drawing of this repository, drawn from its source file by the tool.

Looked at again on 2026-12-23 after all text moved to Plus Jakarta Sans: every line fits beside its icon, and no picture holds another font.

Looked at again on 2026-12-24, both banners at 1280 px and the social preview at full size, after the six scenes became the pictures that the website of Screensavers publishes. Silk, Aurora, Drift, Starfield, Glyphfall and Clock stand in the order of the line, none is clipped, and each is told apart from its neighbour on the light and on the dark ground. Starfield is the darkest of them now: its stars are small at this size, and its pale edge keeps it apart from the dark ground.

Looked at on 2026-12-26, both banners of Wallpapers at 1280 px and its social preview at full size, after the line lost its number of designs: "Every design made twice: one for the day and one for the night." stands on one line in each, clear of its neighbours, and the six wallpapers of the strip are the same as before.

Read back on 2026-12-23 at 01:38 SAST: the canvas "Impossible Brand" (version 1797982463-f4d9) and the progress page (version 1797982459-12c0) hold ten banners each, light and dark of Calculator, Minesweeper, Sudoku, Screensavers and Iodine. Each file there has the SHA-256 of the picture of commit 9ce2e10, scaled to 1440 x 405 by Pillow 13.0.0.

Read back on 2026-12-23 at 04:35 SAST, the icon of Iodine on the same versions of both pages, against commit 74420225f5a5 by SHA-256. All five are equal:

| Page | File | SHA-256 starts with |
| --- | --- | --- |
| Canvas | `icon/icon.svg` | `f2b7c45f681d0044` |
| Canvas | `icon/icon-small.svg` | `f73d4a17df449d10` |
| Progress page | `png/icon-16.png` | `45e2e76f1afe0530` |
| Progress page | `png/icon-24.png` | `0b8f41ef569b1587` |
| Progress page | `png/icon-48.png` | `e10b9bd5cc44be36` |

## The icon of Iodine beside the icon of Impossible Fonts

Compared on 2026-12-23 with `identity/impossible-fonts/png/` of [rizonesoft/ImpossibleFonts](https://github.com/rizonesoft/ImpossibleFonts) at commit 0fa778d4, at actual size and enlarged on #F3F3F3 and #202020. Both have a rounded square that fills the icon, one colour that runs from light at the top to dark at the bottom, a darker lower edge, and a white sign with one cyan part. The banners share the glass panel, the two fonts and the cards.

| Size | Light | Dark |
| --- | --- | --- |
| 16 px | Pass. The house, its roof and its door read, and purple tells it from the blue Aa | Pass. Same reading, with the edge of the square clear of the ground |
| 24 px | Pass. The point of the roof is on the centre line and the eaves are level | Pass. The white sign is as heavy as the Aa |
| 48 px | Pass. The house has the size of the Aa in its square, and the door stays cyan | Pass. The lower edge stays visible, as on Fonts |

Impossible Iodine was asked to take the set at 74420225f5a580e91412c47cd288c8ae827f2911 (Heliograph 1797992891115568-744a65). A second message, 1797993295259839-a3a9e1, names every file, because the first left out that both SVG files are in `icon/`: `identity/programs/iodine/icon/icon.svg` and `identity/programs/iodine/icon/icon-small.svg`.
