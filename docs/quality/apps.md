# Application icons at native sizes

The input is Brand `9579a1170406fbd473f6ad392e6b2175a18eec8e`. Its 40 design entries account for 120 sources and 360 exported PNGs. All 360 decoded RGBA images matched fresh renders. The other 40 views are 20 px display samples of the 24 px drawings. There is no exported 20 px file. Color Picker required a repair in all three drawings. OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625` has the system converter and no matching application source tree. Brand introduced this application in 1ab61f3. The OS has no Color Picker copy to regenerate or reconcile. The nine exports and their source and render hashes were regenerated here. All consumer paths are unchanged.

Measurement SHA-256 `d2df3154dd147c2d2a42d6e2f06d6a2a281db52c95578bb3b053384072ae404e`

## Replay

Use Python 3, Pillow 13.0.0 and rsvg-convert 2.61.3. From the root of a Git archive of the reviewed candidate, run `python3 tools/check_icons.py`, `python3 -m pytest -q tests/test_icon_quality.py` and `python3 tools/icon_quality.py apps --check --sheets "$(mktemp -d)"`. To keep the sheet path for inspection, assign the temporary directory to a variable first. Omit `--check` only to regenerate the CSV. Each sheet has four rows in the order below. Columns show 16, 20, 24, 32, 48, 64, 72, 96, 128 and 256 px from left to right. Light uses #F3F3F3 and dark uses #202020. View at 100 percent. The first render with both sets of sheets took 4.141 s. A check without sheet writes took 3.222 s. The CSV digest above binds the visual inspection to the reviewed pixels. Regenerate and reinspect before updating it.

[The measurements](apps.csv) include SHA-256 for the input, the PNG bytes when shipped and the decoded RGBA pixels. The box runs from x,y to the exclusive right and bottom. Clearance is the shortest distance from that box to the canvas edge. Weight is total alpha divided by the area of an opaque canvas. The light and dark columns give the mean absolute difference in 8-bit grayscale from each ground over pixels with nonzero alpha, after compositing. They help select close looks. They do not measure text accessibility.

I checked the 17 zero-clearance cases by doubling both raster dimensions and changing only the inspection viewBox to `-24 -24 96 96`. Subtracting half the native size from each edge of the resulting alpha box put all 17 within the original canvas. No shape was cut off. Weight ranged from 0.19792 for Perihelion to 0.84416 for Minesweeper, both at 20 px. Weather at 32 px on light and Nibble at 20 px on dark had the smallest grayscale differences, 22.09 and 29.54 respectively. The cloud outline and colored cells remained distinct.

## Color Picker repair

[The native comparison](apps-colorpicker.png) shows ten sizes per row. Top to bottom the rows are original and repaired on light, then original and repaired on dark. The first visual inspection missed the partial transparency where the diagonal wedge edges met. Before repair, (4,4) at 16 px had alpha 187 and (64,64) at 256 px had alpha 192. The latter showed RGB (211,128,221) on light and (159,76,169) on dark. Each quadrant now paints continuously under its diagonal subdivision. The two pixels have full alpha and show the same RGB on both grounds, (189,91,220) and (186,91,221) respectively. The regression examines every pixel center at least one pixel inside the wheel at all ten sizes.

The initial checkpoint ran from a Git archive of df804a57a1426f9b52adadbe33fe9ac99d6c669c, with 128 icons checked, 400 views per ground, three tests passing and byte-identical CSV replay. The wheel test then failed at (4,4) on the earlier 16 px PNG. Regenerating just the nine affected PNGs with rsvg-convert and rebuilding the fingerprint list took 0.11 s. Rendering all corrected inspection sheets took 3.731 s. The independent review record gives the final archive revision and result.

## Visual inspection

Each observation covers all ten columns on both grounds. I checked edge definition, silhouette, weight, internal spacing, clipping, contrast and alignment across the three drawings. I checked baseline, counters and overlap wherever lettering or foreground objects occur. The small columns simplify detail, particularly at 16 px. At 20 px the 24 px grid is resampled so fine edges soften.

- browser | 16 20 24 32 48 64 72 96 128 256 | The latitude bands meet the globe and the white meridian wraps over both poles. The cap is brighter against dark. The globe remains round and centered.
- calculator | 16 20 24 32 48 64 72 96 128 256 | Three key columns stay apart. The orange key anchors the lower right below the cyan display.
- calendar | 16 20 24 32 48 64 72 96 128 256 | Both binding posts clear the rim. The grid is faint on light at 20 px but the blue header still separates the page.
- charactermap | 16 20 24 32 48 64 72 96 128 256 | The front A keeps a triangular opening and level feet. The rear grid remains visible at upper right.
- chat | 16 20 24 32 48 64 72 96 128 256 | The white balloon overlaps the lower right of the blue one. Their tails point apart. The 16 px line replaces the wider three-dot detail.
- chess | 16 20 24 32 48 64 72 96 128 256 | Both slots in the crown stay open. The base is wider than the shaft and lies flat.
- clock | 16 20 24 32 48 64 72 96 128 256 | The hands meet at the hub and clear the rim. The simplified small dial preserves the same time.
- colophon | 16 20 24 32 48 64 72 96 128 256 | The hash opening remains visible over the short text lines. The folded corner does not touch the glyph.
- colorpicker | 16 20 24 32 48 64 72 96 128 256 | The repaired wedges meet without the original diagonal seams. The white ring separates the central blue disc from the wheel.
- command | 16 20 24 32 48 64 72 96 128 256 | The handle sits above the red case and the white prompt fits below the seam. The cursor shares the lower baseline of the chevron.
- compare | 16 20 24 32 48 64 72 96 128 256 | The foreground page leaves the red change visible. The green row fits the right page with air on both sides.
- diskmap | 16 20 24 32 48 64 72 96 128 256 | Colored blocks remain above the drive with a clear gap. The indicator stays inside the right end of the case.
- fonts | 16 20 24 32 48 64 72 96 128 256 | Both feet of the A sit above the first rule. The counter stays visible even when the second rule simplifies.
- ftp | 16 20 24 32 48 64 72 96 128 256 | Three units remain distinct on dark. Opposite arrows clear the rack and align along a common shaft.
- iconeditor | 16 20 24 32 48 64 72 96 128 256 | Four handles surround the smaller image without closing the sky. The sun and mountain remain inside the selection.
- imprint | 16 20 24 32 48 64 72 96 128 256 | The arrow points to the center of the plug. The metal neck remains between the arrow and blue body.
- magnifier | 16 20 24 32 48 64 72 96 128 256 | The plus stays centered in the lens. Its nearby curved glint is absent at small sizes. The handle joins at lower right.
- mail | 16 20 24 32 48 64 72 96 128 256 | The blue flap converges at center. A gray edge keeps the light envelope visible on the light sheet.
- mediaplayer | 16 20 24 32 48 64 72 96 128 256 | The triangle stays optically centered with a clear gap to the circular boundary on all three sides.
- minesweeper | 16 20 24 32 48 64 72 96 128 256 | The radial marks remain within the raised border. The central dark shape reads against both backgrounds.
- music | 16 20 24 32 48 64 72 96 128 256 | The colored label and spindle stay concentric. The fine grooves simplify without losing the outside rim on dark.
- newsreader | 16 20 24 32 48 64 72 96 128 256 | The heading clears the inset picture and right column. The lower rules share a left edge with the picture.
- nibble | 16 20 24 32 48 64 72 96 128 256 | The dark panel has its least separation at 20 px on dark. Three colored cells and their surrounding grid still read separately.
- notepad | 16 20 24 32 48 64 72 96 128 256 | The rings stay on the blue binding. Body lines share a left edge and the last is shortest.
- onscreenkeyboard | 16 20 24 32 48 64 72 96 128 256 | Keys stay within the floating lower panel. The screen stand is centered under the panel.
- paint | 16 20 24 32 48 64 72 96 128 256 | The thumb hole reveals each ground. The brush crosses the palette without covering a paint spot.
- perihelion | 16 20 24 32 48 64 72 96 128 256 | Both ends of the tilted orbit stay distinct. The small marker straddles the upper right arc and clears the sun.
- photos | 16 20 24 32 48 64 72 96 128 256 | The right hill overlaps the left within the picture frame. The sun clears both slopes.
- remotedesktop | 16 20 24 32 48 64 72 96 128 256 | The small screen stays inside the blue field and both stands remain centered beneath their screens.
- rename | 16 20 24 32 48 64 72 96 128 256 | The white caret clears the tag hole. Its stem remains vertical and the entry stroke stays at mid-height.
- screensavers | 16 20 24 32 48 64 72 96 128 256 | The crescent retains an open bite at 16 px. Its tips and larger-view stars stay inside the screen.
- solitaire | 16 20 24 32 48 64 72 96 128 256 | The front spade remains distinct. The small cards omit the corner letter and the larger ace keeps a small open counter.
- soundrecorder | 16 20 24 32 48 64 72 96 128 256 | The red indicator clears the capsule. The cradle continues into the centered foot without a missing joint.
- ssh | 16 20 24 32 48 64 72 96 128 256 | The lock overlaps the lower right corner and leaves the prompt clear. Its shackle retains a dark center.
- stickynotes | 16 20 24 32 48 64 72 96 128 256 | The lower right fold and descending line lengths read even on the pale ground. Rules share a left margin.
- stillframe | 16 20 24 32 48 64 72 96 128 256 | All four corner marks clear the centered image. The capture frame stays open at the sides.
- sudoku | 16 20 24 32 48 64 72 96 128 256 | Small cells use marks in place of numerals. At 32 px and above the central nine and four corner digits clear the dividers.
- weather | 16 20 24 32 48 64 72 96 128 256 | The cloud covers the bottom of the sun. The outer gray line separates the cloud from light, including the low-difference 32 px case.
- wordpad | 16 20 24 32 48 64 72 96 128 256 | The picture sits below the heading. The short right column and full-width rules stay aligned within the page.
- zip | 16 20 24 32 48 64 72 96 128 256 | The teeth alternate down the central join and the slider stays above the bottom edge. The tab clears the zipper.
