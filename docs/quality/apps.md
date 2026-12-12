# Application icons at native sizes

The input is Brand `9579a1170406fbd473f6ad392e6b2175a18eec8e`. Its 40 design entries account for 120 sources and 360 exported PNGs. All 360 decoded RGBA images matched fresh renders. The other 40 views are 20 px display samples of the 24 px drawings. There is no exported 20 px file. No app needed a source or export change. OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625` has the system converter and no matching application source tree. There is no OS repair to transfer in phase 4.

Measurement SHA-256 `6fdeaec400a74e667ea58bc9a35008c3dd75aa4ded29c3a655863c8757c727cc`

## Replay

Use Python 3, Pillow 13.0.0 and rsvg-convert 2.61.3. From the root of a Git archive of the reviewed candidate, run `python3 tools/check_icons.py`, `python3 -m pytest -q tests/test_icon_quality.py` and `python3 tools/icon_quality.py apps --check --sheets "$(mktemp -d)"`. To keep the sheet path for inspection, assign the temporary directory to a variable first. Omit `--check` only to regenerate the CSV. Each sheet has four rows in the order below. Columns show 16, 20, 24, 32, 48, 64, 72, 96, 128 and 256 px from left to right. Light uses #F3F3F3 and dark uses #202020. View at 100 percent. The first render with both sets of sheets took 4.141 s. A check without sheet writes took 3.222 s. The CSV digest above binds the visual inspection to the reviewed pixels. Regenerate and reinspect before updating it.

[The measurements](apps.csv) include SHA-256 for the input, the PNG bytes when shipped and the decoded RGBA pixels. The box runs from x,y to the exclusive right and bottom. Clearance is the shortest distance from that box to the canvas edge. Weight is total alpha divided by the area of an opaque canvas. The light and dark columns give the mean absolute difference in 8-bit grayscale from each ground over pixels with nonzero alpha, after compositing. They help select close looks. They do not measure text accessibility.

I checked the 17 zero-clearance cases by doubling both raster dimensions and changing only the inspection viewBox to `-24 -24 96 96`. Subtracting half the native size from each edge of the resulting alpha box put all 17 within the original canvas. No shape was cut off. Weight ranged from 0.19792 for Perihelion to 0.84416 for Minesweeper, both at 20 px. Weather at 32 px on light and Nibble at 20 px on dark had the smallest grayscale differences, 22.09 and 29.54 respectively. The cloud outline and colored cells remained distinct.

## Visual inspection

Each observation covers all ten columns on both grounds. I checked edge definition, silhouette, weight, internal spacing, clipping, contrast and alignment across the three drawings. I checked baseline, counters and overlap wherever lettering or foreground objects occur. The small columns simplify detail, particularly at 16 px. At 20 px the 24 px grid is resampled so fine edges soften.

- browser | The latitude bands meet the globe and the white meridian wraps over both poles. The cap is brighter against dark. The globe remains round and centered.
- calculator | Three key columns stay apart. The orange key anchors the lower right below the cyan display.
- calendar | Both binding posts clear the rim. The grid is faint on light at 20 px but the blue header still separates the page.
- charactermap | The front A keeps a triangular opening and level feet. The rear grid remains visible at upper right.
- chat | The white balloon overlaps the lower right of the blue one. Their tails point apart. The 16 px line replaces the wider three-dot detail.
- chess | Both slots in the crown stay open. The base is wider than the shaft and lies flat.
- clock | The hands meet at the hub and clear the rim. The simplified small dial preserves the same time.
- colophon | The hash opening remains visible over the short text lines. The folded corner does not touch the glyph.
- colorpicker | The eight wedges meet without a background seam. The white ring separates the central blue disc from the wheel.
- command | The handle sits above the red case and the white prompt fits below the seam. The cursor shares the lower baseline of the chevron.
- compare | The foreground page leaves the red change visible. The green row fits the right page with air on both sides.
- diskmap | Colored blocks remain above the drive with a clear gap. The indicator stays inside the right end of the case.
- fonts | Both feet of the A sit above the first rule. The counter stays visible even when the second rule simplifies.
- ftp | Three units remain distinct on dark. Opposite arrows clear the rack and align along a common shaft.
- iconeditor | Four handles surround the smaller image without closing the sky. The sun and mountain remain inside the selection.
- imprint | The arrow points to the center of the plug. The metal neck remains between the arrow and blue body.
- magnifier | The plus stays centered in the lens. Its nearby curved glint is absent at small sizes. The handle joins at lower right.
- mail | The blue flap converges at center. A gray edge keeps the light envelope visible on the light sheet.
- mediaplayer | The triangle stays optically centered with a clear gap to the circular boundary on all three sides.
- minesweeper | The radial marks remain within the raised border. The central dark shape reads against both backgrounds.
- music | The colored label and spindle stay concentric. The fine grooves simplify without losing the outside rim on dark.
- newsreader | The heading clears the inset picture and right column. The lower rules share a left edge with the picture.
- nibble | The dark panel has its least separation at 20 px on dark. Three colored cells and their surrounding grid still read separately.
- notepad | The rings stay on the blue binding. Body lines share a left edge and the last is shortest.
- onscreenkeyboard | Keys stay within the floating lower panel. The screen stand is centered under the panel.
- paint | The thumb hole reveals each ground. The brush crosses the palette without covering a paint spot.
- perihelion | Both ends of the tilted orbit stay distinct. The small marker straddles the upper right arc and clears the sun.
- photos | The right hill overlaps the left within the picture frame. The sun clears both slopes.
- remotedesktop | The small screen stays inside the blue field and both stands remain centered beneath their screens.
- rename | The white caret clears the tag hole. Its stem remains vertical and the entry stroke stays at mid-height.
- screensavers | The crescent retains an open bite at 16 px. Its tips and larger-view stars stay inside the screen.
- solitaire | The front spade remains distinct. The small cards omit the corner letter and the larger ace keeps a small open counter.
- soundrecorder | The red indicator clears the capsule. The cradle continues into the centered foot without a missing joint.
- ssh | The lock overlaps the lower right corner and leaves the prompt clear. Its shackle retains a dark center.
- stickynotes | The lower right fold and descending line lengths read even on the pale ground. Rules share a left margin.
- stillframe | All four corner marks clear the centered image. The capture frame stays open at the sides.
- sudoku | Small cells use marks in place of numerals. At 32 px and above the central nine and four corner digits clear the dividers.
- weather | The cloud covers the bottom of the sun. The outer gray line separates the cloud from light, including the low-difference 32 px case.
- wordpad | The picture sits below the heading. The short right column and full-width rules stay aligned within the page.
- zip | The teeth alternate down the central join and the slider stays above the bottom edge. The tab clears the zipper.
