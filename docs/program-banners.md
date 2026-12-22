# Banners of the programs

The files are in [`identity/programs/`](../identity/programs/). Each program has `banner-light.png` and `banner-dark.png` (2560 x 720) for its README and `social-preview.png` (1280 x 640) for GitHub.

`python3 tools/program_banners.py` draws them from the facts in [`design/program-banners.json`](../design/program-banners.json) and records what each was drawn from. The test suite runs it with `--check`, which names a program whose pictures are out of date. Iodine is not in the facts yet: its pictures were drawn by the next version of the tool (D04 T02 §4). What was looked at is in [`docs/quality/program-banners.md`](quality/program-banners.md).

| Folder | Icon | Strip |
| --- | --- | --- |
| [`calculator/`](../identity/programs/calculator/) | `icons/apps/calculator.svg` | Six keys of the standard page |
| [`minesweeper/`](../identity/programs/minesweeper/) | `icons/apps/minesweeper.svg` | Four squares and four hexagons of a board |
| [`sudoku/`](../identity/programs/sudoku/) | `icons/apps/sudoku.svg` | One row of a puzzle with the chosen cell |
| [`screensavers/`](../identity/programs/screensavers/) | `icons/apps/screensavers.svg` | The six scenes |
| [`iodine/`](../identity/programs/iodine/) | [`iodine/icon/icon.svg`](../identity/programs/iodine/icon/icon.svg), with its PNG sizes and `icon.ico` | Fifteen cards with a symbol, its name and its code point |

The six scenes are parts of `design/frames/<name>-38.png` of [rizonesoft/Screensavers](https://github.com/rizonesoft/Screensavers) at commit b6cd83f, scaled to 192 x 108. The keys, tiles and cells are drawn in the colours of each program's own design.

| Scene | Part of the frame | SHA-256 of the frame |
| --- | --- | --- |
| silk | whole | `a225a5dbb424fab23f09d1e61a293cb57130c59670de43838b7a1ae984d9c015` |
| aurora | whole | `f10771c10ee8e4e697caea8df5e9a524b28f28535ae15c7a90f39daee5f01e9f` |
| drift | whole | `e20d4ed27fe42eb68aabe558a57fd8db4bf2038d60a76340a9c6d013f973e51a` |
| starfield | whole | `7b833d2c67962a86c824fa29d057df1441c8881a28ff3b04d169393ad06ccb41` |
| glyphfall | left upper quarter | `2013094f0a29775aecd30dca996783a237ee8a87b1e4affabb50f7d38ea3962c` |
| clock | 640 x 360 from 240, 20 | `eca16fa56098b04bc46cb34a4e018700c4d4234fe75040bef8e5de60d30c74d4` |

The symbols in `identity/programs/iodine/symbols/` are copies of the 20 px drawings of [rizonesoft/Iodine](https://github.com/rizonesoft/Iodine) at commit 2229485, but Home, the house with a true point, comes from [rizonesoft/ImpossibleSDK](https://github.com/rizonesoft/ImpossibleSDK) at commit b0392d9d: Filled for Home, Save, Heart and Cloud, Accent for Mail, Camera, Lock, Wifi, Microphone and Download, and Regular for the rest.
