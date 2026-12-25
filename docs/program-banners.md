<!-- page: sources=design/program-banners.json,tools/program_banners.py reviewed=2026-12-25 seen=725df2a726f5 -->
# Banners of the programs

The files are in [`identity/programs/`](../identity/programs/). Each program has `banner-light.png` and `banner-dark.png` (2560 x 720) for its README and `social-preview.png` (1280 x 640) for GitHub.

`python3 tools/program_banners.py`, or `python3 tools/program_banners.py iodine` for one program, draws them from the facts in [`design/program-banners.json`](../design/program-banners.json) and records what each was drawn from. The test suite runs it with `--check`, which names a program whose pictures are out of date. What was looked at is in [`docs/quality/program-banners.md`](quality/program-banners.md).

| Folder | Icon | Strip |
| --- | --- | --- |
| [`calculator/`](../identity/programs/calculator/) | `icons/apps/calculator.svg` | Six keys of the standard page |
| [`minesweeper/`](../identity/programs/minesweeper/) | `icons/apps/minesweeper.svg` | Four squares and four hexagons of a board |
| [`sudoku/`](../identity/programs/sudoku/) | `icons/apps/sudoku.svg` | One row of a puzzle with the chosen cell |
| [`screensavers/`](../identity/programs/screensavers/) | `icons/apps/screensavers.svg` | The six scenes |
| [`iodine/`](../identity/programs/iodine/) | [`iodine/icon/icon.svg`](../identity/programs/iodine/icon/icon.svg), with its PNG sizes and `icon.ico` | Fifteen cards with a symbol, its name and its code point |
| [`icons/`](../identity/programs/icons/) | [`icons/icon/icon.svg`](../identity/programs/icons/icon/icon.svg), with its PNG sizes and `icon.ico` | Eight of the colour icons |
| [`cursors/`](../identity/programs/cursors/) | [`cursors/icon/icon.svg`](../identity/programs/cursors/icon/icon.svg), with its PNG sizes and `icon.ico` | Four Windows cursors and four Mac cursors |
| [`wallpapers/`](../identity/programs/wallpapers/) | [`wallpapers/icon/icon.svg`](../identity/programs/wallpapers/icon/icon.svg), with its PNG sizes and `icon.ico` | Six of the ten wallpapers |
| [`sounds/`](../identity/programs/sounds/) | [`sounds/icon/icon.svg`](../identity/programs/sounds/icon/icon.svg), with its PNG sizes and `icon.ico` | The startup and the notification sound of each set, drawn from the sound itself |

The keys, tiles and cells are drawn in the colours of each program's own design.

## A new look of a saver

The six scenes are the pictures that [the website of Screensavers](https://screensavers.impossibleos.co) publishes as `stills/<name>.jpg`, scaled to 192 x 108. `scenes` in the facts gives each its address, and Glyphfall and Clock a part of the picture, as left, top, width and height. Each scene file says in its text `Source` which picture it was cut from: the address, the SHA-256 of the picture and the part.

When a saver gets a new look, the check of every six hours opens an issue that names it. Then:

1. Run `python3 tools/program_banners.py --scenes`. It compares the scenes with `site.json` of that website, takes the pictures that are new, draws the banners and the social preview, and builds the pack. All pictures are checked before a file changes. When it stops, run it again.
2. Look at both banners and the social preview, and write what you saw in [`docs/quality/program-banners.md`](quality/program-banners.md).
3. Commit and publish as always, and then run `python3 tools/consumers.py behind --ask`, so that Screensavers takes the new banners.

## The symbols of Iodine

The symbols in `identity/programs/iodine/symbols/` are the 20 px drawings of [rizonesoft/ImpossibleSDK](https://github.com/rizonesoft/ImpossibleSDK) at commit 1756caaa, which Iodine shows. The code points are the ones of `icons/index.json` there. The social preview shows the first five.

| Symbol | Style | Code point | SHA-256 of the drawing |
| --- | --- | --- | --- |
| Search | Regular | U+E721 | `74809a84be905ccf415eef6123809420ba388020f0e9e6b10fd9bfd2cefcecc3` |
| Mail | Accent | U+E715 | `695894af4071ecd4b5177f6e11f853132195dce2846620f31b34abcb5b49b951` |
| Home | Filled | U+E80F | `5465fe6cccda88ac3f2abacdcd32e4ab0cd825bc015ee2828dcd611899a3642c` |
| Camera | Accent | U+E722 | `a72f07214d619b6b85cede5ba92db9c1cd73e3fa22b6e0ad922f4210764eb2de` |
| Settings | Regular | U+E713 | `c0047dcc41f8159ade8693c71a89b729a458b2e29e21fe788377d4324c868fe6` |
| Folder | Regular | U+E8B7 | `31b32497555b62f22cad33b2329a936f769cda5c5f9ed998016f4e19117a5f6b` |
| Save | Filled | U+E74E | `0a3c203527c8cf741e0c3c4b569aaa5314ceadd520492f509152d830c8d558bb` |
| Lock | Accent | U+E72E | `bd6fcbc7cdb5444b8989c256bbd3badb8ce0fd20a21dddc284495a0a39d0a3ff` |
| Calendar | Regular | U+E787 | `05b469ce15a56febaacdb65b6b47beee4fbde7ed58153975e3e0be3bb8024f58` |
| Heart | Filled | U+EB51 | `87b8cbccc1d894d13ab8a17db7112f3b72ab3423ecea5bd97411d9869aab175c` |
| Wifi | Accent | U+E701 | `75ca40666c46c8fca0eb4c40ed045f4e74cfbd75316717d884b8cb2e51273925` |
| Microphone | Accent | U+E720 | `9c0c79a27feb451d79e72119fba3d5739212bdc1a701b4dd32101c2f77ff152b` |
| Cloud | Filled | U+E753 | `ed271c39836b8ab91b6482eeaf73c4a2e1ba1767881de7740e3f47e79ea8fda8` |
| Game | Regular | U+E7FC | `53d3c3742a65f7f05667b4e574e8a357afd4a4c2a26100606c9ce37b6b63396c` |
| Download | Accent | U+E896 | `6ce0debaa51e8e1875b340234d88d76e9f7fddbe4fd443f3bdb1c80414a28d4e` |

## The identity of Impossible SDK

The 22 pictures in [`identity/sdk/`](../identity/sdk/) came from `brand/` of [rizonesoft/ImpossibleSDK](https://github.com/rizonesoft/ImpossibleSDK) byte for byte, with their MIT notice. [`docs/quality/sdk-identity.json`](quality/sdk-identity.json) names the commit and the digest of each. They are not drawn by the tool above. To draw them again:

1. Change a drawing in `identity/sdk/icon/`. It may hold shapes and gradients of its own and nothing else.
2. With `rsvg-convert`, ImageMagick and Chromium, and with a built checkout of the SDK and one of Impossible OS beside this one, run `python3 ../SDK/tools/brand.py --os ../OS --brand .` here. It draws all PNGs, the icon file, the wordmarks, the banners and the badges, and puts them here only when each one is ready.
3. Run `python3 tools/pack.py build` and `python3 tools/showcase.py` here, and commit. The manifest of the pack holds the digest of each new picture; the record of 2026-12-24 stays as it is, since it tells what came from the SDK.

The SDK and Impossible OS take the pictures as copies, like every other taker. To go back to an older look, revert the commit here.
