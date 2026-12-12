# Boot shortcuts, D06 T02 §10

All three SVG and ICO pairs at Brand 90078395e50ab8ef0c86edd5ca6c38c9d47d0f2b matched OS 35688c5f15258083c4db3c31109294e7f51b884b under resources/brand/shortcuts. Every original PNG matched its SVG rendered directly at its own size. All 18 original frames failed the ribbon test. The logo copy in each SVG lacked the continuous backing now in identity/logo.svg. Added that path underneath the four ribbons, retaining each named badge from the pin byte for byte.

## Native inspection

Viewed all 18 frames before and after on #F3F3F3 and #202020. The adjacent JSON records each of the 36 comparisons by filename stem, size and ground with RGB hash, bounds, solid area, decision and detail. The count is the number of nonopaque pixels with opaque neighbours on either side horizontally or vertically. The three modes give identical counts.

| Size | Original gaps | Fixed gaps | Detail at native size |
| --- | --- | --- | --- |
| 16 | 32 | 0 | Colour dominates. The chip and cube lose fine detail. |
| 24 | 48 | 0 | The symbols separate but the pins and face joins are tight. |
| 32 | 66 | 0 | Chip core, three faces and bolt notch read separately. |
| 48 | 105 | 0 | Clear outlines, aligned badge rings and crisp folds. |
| 64 | 141 | 0 | Even pin spacing and cube edges, clean bolt taper. |
| 256 | 593 | 0 | Smooth diagonals, no seams or clipped rims. |

The green chip on boot-tcg, violet box on boot-vbox and amber bolt on boot-whpx share a lower right centre at (35,35) on the 48 grid. The outer radius 12.4 leaves 0.6 units on the right and bottom. At 16 px the white rim reaches pixel (8,8) with alpha 31 before and after. Pixel (7,7) stays transparent. The artwork runs to the square bounds by design. The white ring separates each badge from the logo and dark ground. On light it fades into the background but the inner coloured border holds. The chip has the heaviest detail and the bolt the most white space. The dark fold is quieter on dark. The pale highlight is quieter on light. Retain the selected shapes. Simplifying the 16 and 24 px badges would require separate design selection. No licence or path change.

## Reproduction and handoff

Run `python3 tools/shortcut_quality.py --build` to regenerate the three ICOs with librsvg 2.61.3 and Cairo 1.18.4. Only changed outputs are replaced. Six ascending contiguous 32-bit RGBA PNG entries use 0 for 256 in the ICO directory. Run `python3 tools/shortcut_quality.py --check --render --previews previews/boot-check` with a fresh destination to inspect native views and the corresponding before/ files. Use Pillow 13.0.0, both Git histories and the OS checkout located by tools/os_probe.py. The initial full measurement took 0.813 seconds. A repeat matched all 72 view files byte for byte. After inspection, `python3 tools/shortcut_quality.py --measure --render` prints the JSON to compare with the tracked evidence.

The replay stages all six files at their OS paths in scratch, reads them back, rebuilds from absent ICOs, checks each decoded frame and repeats the build for byte stability. Restoring the original six files reproduces the pinned consumer bytes. D03 T01 §1 owns that path map, with reconciliation and switch-over in §2 and §3. Carry all six files together and revert them together if verification fails. These are Git assets outside schema 1. No live Windows shortcut or OS import is claimed.

## Inspection record

The reviewed views have SHA-256 22ce4faea8873a43b7e8257c2a3865064c691ffc2cf70c83faccc95cb3581ba4 over the sorted JSON views object (Python json.dumps with sort_keys=True). The offline command `python3 tools/shortcut_quality.py --check` verifies those decisions, the master logo and all six shipped fingerprints without Git or a renderer. Only shortcuts.json records these hashes. Neither the schema 1 manifest nor icons/color/SOURCES.sha256 covers this family. Preserve the pre-migration source bytes when testing palette reversal in D01 T01 §4.

Measurement prints raw data only. Inspect changed views and explicitly supply fresh observations and verdicts before recording a new digest and report hash. Full replay also compares the isolated badge renders with the pin at every size, retaining document styles. A build skips an existing ICO only when both its SVG and ICO match the recorded pair. Missing outputs always rebuild.

At ff69258 the second build reused the first outputs. The corrected full replay removes all three scratch ICOs before each of two builds. A fresh measurement took 1.529 seconds, including both builds. The first matched the shipped bytes and all 18 decoded frames. The second reproduced all three files byte for byte. The regression observes all three files absent twice and the separate unchanged-build test still requires zero renderer calls.
