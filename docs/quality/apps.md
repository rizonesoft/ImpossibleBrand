# Application icons at native sizes

The input is Brand `9579a1170406fbd473f6ad392e6b2175a18eec8e`. Its 40 design entries account for 120 sources and 360 exported PNGs. All 360 decoded RGBA images matched fresh renders. The other 40 views are 20 px display samples of the 24 px drawings. There is no exported 20 px file. Color Picker required a repair in all three drawings. OS `7eb26f01cf220b3c5993ee3eefc18037f16b2625` has the system converter and no matching application source tree. Brand introduced this application in 1ab61f3. The OS has no Color Picker copy to regenerate or reconcile. The nine exports and their source and render hashes were regenerated here. All consumer paths are unchanged.

December 2026 inspection after `11cf232`. I inspected all 40 applications at ten sizes on both grounds. In the main drawings I centred the Chess rook and Sound Recorder vertically, aligned the three rook highlights and curved the microphone reflection. The Compare highlight clears the front page. The Magnifier reflection clears the plus. The Mail shadow follows the flap. The Photos and Stillframe hills reach both bottom corners. The Rename stem ends inside the crossbars and the Solitaire ace has an open A.

21 December 2026 inspection (D06 T02 §15). The operator approved 24 redrawn drawings; I compared each changed view with its approved before and after picture and inspected it at actual size on #F3F3F3 and #202020. Clock: the 16 px face is exactly 14 px with one clear pixel all round, and at 24 px the short hand is a solid smooth diagonal. Weather: the 16 px rays are whole pixels round a 5 px sun and the cloud clears the right edge. Every other application view is unchanged.

22 December 2026 inspection (D06 T02 §17). 24 families were repaired so that their three drawings look like one icon. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. The changed families are listed in docs/quality/consistency.md.

23 December 2026 inspection (D06 T03 §1). One drawing of the folder for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: zip.

23 December 2026 inspection (D06 T03 §2). One drawing of the monitor for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §3). One drawing of the drive for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: diskmap.

23 December 2026 inspection (D06 T03 §6). One drawing of the USB stick for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §5). One drawing of the window for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: ssh.

23 December 2026 inspection (D06 T03 §7). One drawing of the recycle bin for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §8). One drawing of the gear for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §9). One drawing of the picture for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: stillframe, wordpad.

23 December 2026 inspection (D06 T03 §11). One drawing of the shield for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §4). One drawing of the page for every icon that shows it. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03, repairs after the first review). The drives, pages, gears, windows and USB sticks now keep one shape at the small sizes too. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. Changed here: ssh, wordpad, zip.

23 December 2026 inspection (D06 T03 §7, repair after the completion review). The green badge of File Recovery is back in its own place at 16 px, and its white ring now separates it from the bin only. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

23 December 2026 inspection (D06 T03 §7, second repair after the completion review). The green badge of File Recovery and its white ring are the old ones again at 16 px, cut only where the canvas ends. I inspected each changed view at actual size and enlarged on #F3F3F3 and #202020. No view of this group changed.

Measurement SHA-256 `3496fb0dd59f6c1915eb6bd93e6d4fc002b61da051d320cf527db4a73c49c532`

## Replay

Use Python 3, Pillow 13.0.0 and rsvg-convert 2.61.3. From the root of a Git archive of the reviewed candidate, run `python3 tools/check_icons.py`, `python3 -m pytest -q tests/test_icon_quality.py` and `python3 tools/icon_quality.py apps --check --sheets "$(mktemp -d)"`. To keep the sheet path for inspection, assign the temporary directory to a variable first. Omit `--check` only to regenerate the CSV. Each sheet has four rows in the order below. Columns show 16, 20, 24, 32, 48, 64, 72, 96, 128 and 256 px from left to right. Light uses #F3F3F3 and dark uses #202020. View at 100 percent. The first render with both sets of sheets took 4.141 s. A check without sheet writes took 3.222 s. The CSV digest above binds the visual inspection to the reviewed pixels. Regenerate and reinspect before updating it.

[The measurements](apps.csv) include SHA-256 for the input, the PNG bytes when shipped and the decoded RGBA pixels. The box runs from x,y to the exclusive right and bottom. Clearance is the shortest distance from that box to the canvas edge. Weight is total alpha divided by the area of an opaque canvas. The light and dark columns give the mean absolute difference in 8-bit grayscale from each ground over pixels with nonzero alpha, after compositing. Alpha affects the composite. The subsequent Pillow histogram mask includes each nonzero-alpha pixel once. For example two grayscale differences of 10 and 100 with masks 1 and 255 yield 55. They help select close looks. They do not measure text accessibility.

I checked the 17 zero-clearance cases by doubling both raster dimensions and changing only the inspection viewBox to `-24 -24 96 96`. Subtracting half the native size from each edge of the resulting alpha box put all 17 within the original canvas. No shape was cut off. Weight ranged from 0.19792 for Perihelion to 0.84416 for Minesweeper, both at 20 px. Weather at 32 px on light and Nibble at 20 px on dark had the smallest grayscale differences, 22.09 and 29.54 respectively. The cloud outline and colored cells remained distinct.

## Color Picker repair

[The native comparison](apps-colorpicker.png) shows ten sizes per row. Top to bottom the rows are original and repaired on light, then original and repaired on dark. The first visual inspection missed the partial transparency where the diagonal wedge edges met. Before repair, (4,4) at 16 px had alpha 187 and (64,64) at 256 px had alpha 192. The latter showed RGB (211,128,221) on light and (159,76,169) on dark. Each quadrant now paints continuously under its diagonal subdivision. The two pixels have full alpha and show the same RGB on both grounds, (189,91,220) and (186,91,221) respectively. The regression examines every pixel center at least one pixel inside the wheel at all ten sizes.

The initial checkpoint ran from a Git archive of df804a57a1426f9b52adadbe33fe9ac99d6c669c, with 128 icons checked, 400 views per ground, three tests passing and byte-identical CSV replay. The wheel test then failed at (4,4) on the earlier 16 px PNG. Regenerating just the nine affected PNGs with rsvg-convert and rebuilding the fingerprint list took 0.11 s. Rendering all corrected inspection sheets took 3.731 s. The independent review record gives the final archive revision and result.

## Visual inspection

Each observation covers all ten columns on both grounds. I checked edge definition, silhouette, weight, internal spacing, clipping, contrast and alignment across the three drawings. I checked baseline, counters and overlap wherever lettering or foreground objects occur. The small columns simplify detail, particularly at 16 px. At 20 px the 24 px grid is resampled so fine edges soften.

- browser | The grid stays inside the circular rim at both poles and along the sides. The crossings match the brightness of the bands.
- calculator | Three key columns stay apart from each other and from the rim. The orange key anchors the lower right below the cyan display.
- calendar | Both binding posts clear the rim. The grid is faint on light at 20 px but the blue header still separates the page.
- charactermap | The A has a triangular opening, level feet and a crossbar that blends into both legs. The rear grid remains visible at upper right.
- chat | The white balloon overlaps the lower right of the blue one. Their tails point apart. Three dots stay separate at 16 px.
- chess | Both slots in the crown stay open. The base is wider than the shaft and lies flat.
- clock | The hands meet at the hub and clear the rim. The simplified small dial preserves the same time.
- colophon | The hash opening remains visible over the short text lines. The folded corner does not touch the glyph.
- colorpicker | The repaired wedges meet without the original diagonal seams. The white ring separates the central blue disc from the wheel.
- command | The handle sits above the red case and the white prompt fits below the seam. The cursor shares the lower baseline of the chevron.
- compare | The foreground page leaves the red change visible. The green row fits the right page with air on both sides.
- diskmap | Colored blocks remain above the drive with a clear gap. The indicator stays inside the right end of the case.
- fonts | Both feet of the A sit above the first rule. The counter stays visible even when the second rule simplifies.
- ftp | Three units remain distinct on dark. Opposite arrows clear the rack and align along a common shaft.
- iconeditor | Four handles surround the smaller image without closing the sky. The sun and mountain remain inside the selection.
- imprint | The arrow points to the center of the plug. The metal neck remains between the arrow and blue body.
- magnifier | The plus stays centered in the lens. It is navy at every size. Its nearby curved glint is absent at small sizes. The handle joins at lower right.
- mail | The blue flap converges at center. A gray edge keeps the light envelope visible on the light sheet.
- mediaplayer | The triangle stays optically centered with a clear gap to the circular boundary on all three sides.
- minesweeper | The radial marks remain within the raised border. The central dark shape reads against both backgrounds.
- music | The colored label and spindle stay concentric. The fine grooves simplify without losing the outside rim on dark.
- newsreader | The heading clears the inset picture and right column. The lower rules share a left edge with the picture.
- nibble | The dark panel has its least separation at 20 px on dark. Three colored cells and their surrounding grid still read separately.
- notepad | The rings stay on the blue binding. Body lines share a left edge and the last is shortest.
- onscreenkeyboard | Keys stay within the floating lower panel. The screen stand is centered under the panel.
- paint | The thumb hole reveals each ground. The brush crosses the palette without covering a paint spot.
- perihelion | Both ends of the tilted orbit stay distinct. The white probe stands on the navy field and clears the sun.
- photos | The right hill overlaps the left within the picture frame. The sun clears both slopes.
- remotedesktop | The small screen stays inside the blue field and both stands remain centered beneath their screens.
- rename | The white caret clears the tag hole. Its stem remains vertical and the entry stroke stays at mid-height.
- screensavers | The crescent retains an open bite at 16 px. Its tips and larger-view stars stay inside the screen.
- solitaire | The front spade remains distinct. The small cards omit the corner letter and the larger ace keeps a small open counter.
- soundrecorder | The red indicator clears the capsule. The cradle continues into the centered foot without a missing joint.
- ssh | The lock overlaps the lower right corner and leaves the prompt clear. Its shackle retains a dark center.
- stickynotes | The lower right fold and descending line lengths read even on the pale ground. Rules share a left margin.
- stillframe | All four corner marks clear the centered image. The capture frame stays open at the sides.
- sudoku | Three digits read at 16 px and five at 24 px in a slate frame. At 32 px and above the central nine and four corner digits clear the dividers.
- weather | The cloud covers the bottom of the sun. The outer pale gray line separates the cloud from light, including the low-difference 32 px case.
- wordpad | The picture sits below the heading. The short right column and full-width rules stay aligned within the page.
- zip | The teeth alternate down the central join and the slider stays above the bottom edge. The tab clears the zipper.


## Results by size

Each line records an inspected native size, the light and dark verdicts and a detail seen in those views. A soft edge at 20 px reflects the resampled 24 px source. The wheel results describe the corrected sheet.

- browser | 16 px | light pass | dark pass | grid crisp
- browser | 20 px | light pass | dark pass | grid soft
- browser | 24 px | light pass | dark pass | bands clear
- browser | 32 px | light pass | dark pass | rim round
- browser | 48 px | light pass | dark pass | arc clear
- browser | 64 px | light pass | dark pass | bands even
- browser | 72 px | light pass | dark pass | poles contained
- browser | 96 px | light pass | dark pass | grid even
- browser | 128 px | light pass | dark pass | rim thin
- browser | 256 px | light pass | dark pass | crossings even
- calculator | 16 px | light pass | dark pass | keys apart
- calculator | 20 px | light pass | dark pass | case soft
- calculator | 24 px | light pass | dark pass | keys apart
- calculator | 32 px | light pass | dark pass | cyan clear
- calculator | 48 px | light pass | dark pass | rows even
- calculator | 64 px | light pass | dark pass | key bright
- calculator | 72 px | light pass | dark pass | rim holds
- calculator | 96 px | light pass | dark pass | grid even
- calculator | 128 px | light pass | dark pass | dot clear
- calculator | 256 px | light pass | dark pass | equal gaps
- calendar | 16 px | light pass | dark pass | six days clear
- calendar | 20 px | light pass | dark pass | grid soft
- calendar | 24 px | light pass | dark pass | posts clear
- calendar | 32 px | light pass | dark pass | blue date
- calendar | 48 px | light pass | dark pass | tabs clear
- calendar | 64 px | light pass | dark pass | even rows
- calendar | 72 px | light pass | dark pass | low rim
- calendar | 96 px | light pass | dark pass | slots even
- calendar | 128 px | light pass | dark pass | top clear
- calendar | 256 px | light pass | dark pass | tabs aligned
- charactermap | 16 px | light pass | dark pass | A open
- charactermap | 20 px | light pass | dark pass | feet soft
- charactermap | 24 px | light pass | dark pass | A open
- charactermap | 32 px | light pass | dark pass | grid clear
- charactermap | 48 px | light pass | dark pass | feet level
- charactermap | 64 px | light pass | dark pass | A clear
- charactermap | 72 px | light pass | dark pass | grid pale
- charactermap | 96 px | light pass | dark pass | A open
- charactermap | 128 px | light pass | dark pass | gap clear
- charactermap | 256 px | light pass | dark pass | card offset
- chat | 16 px | light pass | dark pass | dots split
- chat | 20 px | light pass | dark pass | dots soft
- chat | 24 px | light pass | dark pass | tail clear
- chat | 32 px | light pass | dark pass | tails clear
- chat | 48 px | light pass | dark pass | tips clear
- chat | 64 px | light pass | dark pass | dots even
- chat | 72 px | light pass | dark pass | rim pale
- chat | 96 px | light pass | dark pass | gap clear
- chat | 128 px | light pass | dark pass | blue clear
- chat | 256 px | light pass | dark pass | tails apart
- chess | 16 px | light pass | dark pass | slots open
- chess | 20 px | light pass | dark pass | edge soft
- chess | 24 px | light pass | dark pass | slots open
- chess | 32 px | light pass | dark pass | tower taller
- chess | 48 px | light pass | dark pass | neck clear
- chess | 64 px | light pass | dark pass | band clear
- chess | 72 px | light pass | dark pass | slots even
- chess | 96 px | light pass | dark pass | top flat
- chess | 128 px | light pass | dark pass | rim clear
- chess | 256 px | light pass | dark pass | foot level
- clock | 16 px | light pass | dark pass | face clear of edges
- clock | 20 px | light pass | dark pass | short hand smooth
- clock | 24 px | light pass | dark pass | short hand solid
- clock | 32 px | light pass | dark pass | rim even
- clock | 48 px | light pass | dark pass | hands split
- clock | 64 px | light pass | dark pass | hub clear
- clock | 72 px | light pass | dark pass | ticks even
- clock | 96 px | light pass | dark pass | face clear
- clock | 128 px | light pass | dark pass | rim smooth
- clock | 256 px | light pass | dark pass | hands aligned
- colophon | 16 px | light pass | dark pass | hash open
- colophon | 20 px | light pass | dark pass | rules soft
- colophon | 24 px | light pass | dark pass | fold clear
- colophon | 32 px | light pass | dark pass | hash open
- colophon | 48 px | light pass | dark pass | lines clear
- colophon | 64 px | light pass | dark pass | fold clear
- colophon | 72 px | light pass | dark pass | hash bold
- colophon | 96 px | light pass | dark pass | rules level
- colophon | 128 px | light pass | dark pass | gap clear
- colophon | 256 px | light pass | dark pass | fold separate
- colorpicker | 16 px | light pass | dark pass | seam gone
- colorpicker | 20 px | light pass | dark pass | hub clear
- colorpicker | 24 px | light pass | dark pass | seam gone
- colorpicker | 32 px | light pass | dark pass | ring clear
- colorpicker | 48 px | light pass | dark pass | rim round
- colorpicker | 64 px | light pass | dark pass | seam gone
- colorpicker | 72 px | light pass | dark pass | hub round
- colorpicker | 96 px | light pass | dark pass | ring even
- colorpicker | 128 px | light pass | dark pass | smooth rim
- colorpicker | 256 px | light pass | dark pass | seam gone
- command | 16 px | light pass | dark pass | prompt fits
- command | 20 px | light pass | dark pass | tip soft
- command | 24 px | light pass | dark pass | bar level
- command | 32 px | light pass | dark pass | handle open
- command | 48 px | light pass | dark pass | seam clear
- command | 64 px | light pass | dark pass | tip clear
- command | 72 px | light pass | dark pass | case clear
- command | 96 px | light pass | dark pass | bar level
- command | 128 px | light pass | dark pass | handle open
- command | 256 px | light pass | dark pass | baseline even
- compare | 16 px | light pass | dark pass | bars split
- compare | 20 px | light pass | dark pass | edges soft
- compare | 24 px | light pass | dark pass | bands clear
- compare | 32 px | light pass | dark pass | offset clear
- compare | 48 px | light pass | dark pass | bars level
- compare | 64 px | light pass | dark pass | red clear
- compare | 72 px | light pass | dark pass | rule clear
- compare | 96 px | light pass | dark pass | green clear
- compare | 128 px | light pass | dark pass | offset clear
- compare | 256 px | light pass | dark pass | bands apart
- diskmap | 16 px | light pass | dark pass | blocks fit
- diskmap | 20 px | light pass | dark pass | bands soft
- diskmap | 24 px | light pass | dark pass | gap clear
- diskmap | 32 px | light pass | dark pass | LED clear
- diskmap | 48 px | light pass | dark pass | case clear
- diskmap | 64 px | light pass | dark pass | gap even
- diskmap | 72 px | light pass | dark pass | rows clear
- diskmap | 96 px | light pass | dark pass | LED round
- diskmap | 128 px | light pass | dark pass | slots even
- diskmap | 256 px | light pass | dark pass | blocks apart
- fonts | 16 px | light pass | dark pass | A open
- fonts | 20 px | light pass | dark pass | rule soft
- fonts | 24 px | light pass | dark pass | A open
- fonts | 32 px | light pass | dark pass | feet clear
- fonts | 48 px | light pass | dark pass | bar level
- fonts | 64 px | light pass | dark pass | A centered
- fonts | 72 px | light pass | dark pass | rules clear
- fonts | 96 px | light pass | dark pass | A open
- fonts | 128 px | light pass | dark pass | gaps even
- fonts | 256 px | light pass | dark pass | margins even
- ftp | 16 px | light pass | dark pass | three units
- ftp | 20 px | light pass | dark pass | rack soft
- ftp | 24 px | light pass | dark pass | units split
- ftp | 32 px | light pass | dark pass | arrows fit
- ftp | 48 px | light pass | dark pass | LED clear
- ftp | 64 px | light pass | dark pass | tips apart
- ftp | 72 px | light pass | dark pass | rack clear
- ftp | 96 px | light pass | dark pass | LED round
- ftp | 128 px | light pass | dark pass | gaps even
- ftp | 256 px | light pass | dark pass | shaft aligned
- iconeditor | 16 px | light pass | dark pass | dots clear
- iconeditor | 20 px | light pass | dark pass | rim soft
- iconeditor | 24 px | light pass | dark pass | hooks clear
- iconeditor | 32 px | light pass | dark pass | grips split
- iconeditor | 48 px | light pass | dark pass | sun clear
- iconeditor | 64 px | light pass | dark pass | grips open
- iconeditor | 72 px | light pass | dark pass | rim clear
- iconeditor | 96 px | light pass | dark pass | sun clear
- iconeditor | 128 px | light pass | dark pass | sky clear
- iconeditor | 256 px | light pass | dark pass | handles square
- imprint | 16 px | light pass | dark pass | tip clear
- imprint | 20 px | light pass | dark pass | plug soft
- imprint | 24 px | light pass | dark pass | body clear
- imprint | 32 px | light pass | dark pass | neck clear
- imprint | 48 px | light pass | dark pass | slots split
- imprint | 64 px | light pass | dark pass | tip centered
- imprint | 72 px | light pass | dark pass | shaft clear
- imprint | 96 px | light pass | dark pass | neck short
- imprint | 128 px | light pass | dark pass | slots even
- imprint | 256 px | light pass | dark pass | arrow aligned
- magnifier | 16 px | light pass | dark pass | plus navy
- magnifier | 20 px | light pass | dark pass | rim soft
- magnifier | 24 px | light pass | dark pass | stem clear
- magnifier | 32 px | light pass | dark pass | lens larger
- magnifier | 48 px | light pass | dark pass | lens larger
- magnifier | 64 px | light pass | dark pass | lens larger
- magnifier | 72 px | light pass | dark pass | lens larger
- magnifier | 96 px | light pass | dark pass | lens larger
- magnifier | 128 px | light pass | dark pass | lens larger
- magnifier | 256 px | light pass | dark pass | lens larger
- mail | 16 px | light pass | dark pass | flap clear
- mail | 20 px | light pass | dark pass | rim soft
- mail | 24 px | light pass | dark pass | base level
- mail | 32 px | light pass | dark pass | tip clear
- mail | 48 px | light pass | dark pass | rim pale
- mail | 64 px | light pass | dark pass | fold clear
- mail | 72 px | light pass | dark pass | flap even
- mail | 96 px | light pass | dark pass | rim even
- mail | 128 px | light pass | dark pass | tip centered
- mail | 256 px | light pass | dark pass | fold aligned
- mediaplayer | 16 px | light pass | dark pass | play clear
- mediaplayer | 20 px | light pass | dark pass | disc soft
- mediaplayer | 24 px | light pass | dark pass | play clear
- mediaplayer | 32 px | light pass | dark pass | arc clear
- mediaplayer | 48 px | light pass | dark pass | play clear
- mediaplayer | 64 px | light pass | dark pass | disc round
- mediaplayer | 72 px | light pass | dark pass | tip clear
- mediaplayer | 96 px | light pass | dark pass | arc smooth
- mediaplayer | 128 px | light pass | dark pass | play centered
- mediaplayer | 256 px | light pass | dark pass | rim smooth
- minesweeper | 16 px | light pass | dark pass | rays dense
- minesweeper | 20 px | light pass | dark pass | edge soft
- minesweeper | 24 px | light pass | dark pass | rays split
- minesweeper | 32 px | light pass | dark pass | glint clear
- minesweeper | 48 px | light pass | dark pass | rim even
- minesweeper | 64 px | light pass | dark pass | gaps clear
- minesweeper | 72 px | light pass | dark pass | rays even
- minesweeper | 96 px | light pass | dark pass | tile clear
- minesweeper | 128 px | light pass | dark pass | hub round
- minesweeper | 256 px | light pass | dark pass | rays inside
- music | 16 px | light pass | dark pass | label clear
- music | 20 px | light pass | dark pass | rim soft
- music | 24 px | light pass | dark pass | dot clear
- music | 32 px | light pass | dark pass | rings clear
- music | 48 px | light pass | dark pass | rim even
- music | 64 px | light pass | dark pass | hub round
- music | 72 px | light pass | dark pass | glint clear
- music | 96 px | light pass | dark pass | rings even
- music | 128 px | light pass | dark pass | dot centered
- music | 256 px | light pass | dark pass | grooves smooth
- newsreader | 16 px | light pass | dark pass | rules tight
- newsreader | 20 px | light pass | dark pass | type soft
- newsreader | 24 px | light pass | dark pass | box clear
- newsreader | 32 px | light pass | dark pass | head clear
- newsreader | 48 px | light pass | dark pass | gap clear
- newsreader | 64 px | light pass | dark pass | lines level
- newsreader | 72 px | light pass | dark pass | inset clear
- newsreader | 96 px | light pass | dark pass | box clear
- newsreader | 128 px | light pass | dark pass | edges even
- newsreader | 256 px | light pass | dark pass | columns aligned
- nibble | 16 px | light pass | dark pass | dots clear
- nibble | 20 px | light pass | dark pass | dark case
- nibble | 24 px | light pass | dark pass | cells clear
- nibble | 32 px | light pass | dark pass | rows split
- nibble | 48 px | light pass | dark pass | grid clear
- nibble | 64 px | light pass | dark pass | case dark
- nibble | 72 px | light pass | dark pass | grid even
- nibble | 96 px | light pass | dark pass | cells split
- nibble | 128 px | light pass | dark pass | glint clear
- nibble | 256 px | light pass | dark pass | panel level
- notepad | 16 px | light pass | dark pass | rings even
- notepad | 20 px | light pass | dark pass | posts soft
- notepad | 24 px | light pass | dark pass | lines clear
- notepad | 32 px | light pass | dark pass | edge clear
- notepad | 48 px | light pass | dark pass | tabs even
- notepad | 64 px | light pass | dark pass | lines level
- notepad | 72 px | light pass | dark pass | rule short
- notepad | 96 px | light pass | dark pass | loops split
- notepad | 128 px | light pass | dark pass | gap clear
- notepad | 256 px | light pass | dark pass | rules aligned
- onscreenkeyboard | 16 px | light pass | dark pass | keys tight
- onscreenkeyboard | 20 px | light pass | dark pass | keys soft
- onscreenkeyboard | 24 px | light pass | dark pass | stand clear
- onscreenkeyboard | 32 px | light pass | dark pass | panel clear
- onscreenkeyboard | 48 px | light pass | dark pass | rows split
- onscreenkeyboard | 64 px | light pass | dark pass | foot level
- onscreenkeyboard | 72 px | light pass | dark pass | keys even
- onscreenkeyboard | 96 px | light pass | dark pass | bar clear
- onscreenkeyboard | 128 px | light pass | dark pass | stand centered
- onscreenkeyboard | 256 px | light pass | dark pass | keys aligned
- paint | 16 px | light pass | dark pass | brush inside
- paint | 20 px | light pass | dark pass | edge soft
- paint | 24 px | light pass | dark pass | brush inside
- paint | 32 px | light pass | dark pass | tip clear
- paint | 48 px | light pass | dark pass | hole open
- paint | 64 px | light pass | dark pass | dots apart
- paint | 72 px | light pass | dark pass | tip clear
- paint | 96 px | light pass | dark pass | brim clear
- paint | 128 px | light pass | dark pass | hole round
- paint | 256 px | light pass | dark pass | brush clear
- perihelion | 16 px | light pass | dark pass | probe clear
- perihelion | 20 px | light pass | dark pass | tip soft
- perihelion | 24 px | light pass | dark pass | ring clear
- perihelion | 32 px | light pass | dark pass | probe on navy
- perihelion | 48 px | light pass | dark pass | probe on navy
- perihelion | 64 px | light pass | dark pass | probe on navy
- perihelion | 72 px | light pass | dark pass | probe on navy
- perihelion | 96 px | light pass | dark pass | probe on navy
- perihelion | 128 px | light pass | dark pass | probe on navy
- perihelion | 256 px | light pass | dark pass | probe on navy
- photos | 16 px | light pass | dark pass | hills clear
- photos | 20 px | light pass | dark pass | rim soft
- photos | 24 px | light pass | dark pass | sun clear
- photos | 32 px | light pass | dark pass | sky clear
- photos | 48 px | light pass | dark pass | gap clear
- photos | 64 px | light pass | dark pass | hill overlap
- photos | 72 px | light pass | dark pass | rim clear
- photos | 96 px | light pass | dark pass | sun round
- photos | 128 px | light pass | dark pass | slopes smooth
- photos | 256 px | light pass | dark pass | frame even
- remotedesktop | 16 px | light pass | dark pass | inset fits
- remotedesktop | 20 px | light pass | dark pass | feet soft
- remotedesktop | 24 px | light pass | dark pass | stand clear
- remotedesktop | 32 px | light pass | dark pass | screen clear
- remotedesktop | 48 px | light pass | dark pass | foot level
- remotedesktop | 64 px | light pass | dark pass | gap clear
- remotedesktop | 72 px | light pass | dark pass | rim even
- remotedesktop | 96 px | light pass | dark pass | feet level
- remotedesktop | 128 px | light pass | dark pass | stand centered
- remotedesktop | 256 px | light pass | dark pass | screens aligned
- rename | 16 px | light pass | dark pass | tag shorter
- rename | 20 px | light pass | dark pass | bar soft
- rename | 24 px | light pass | dark pass | hole clear
- rename | 32 px | light pass | dark pass | stem clear
- rename | 48 px | light pass | dark pass | hole clear
- rename | 64 px | light pass | dark pass | caret even
- rename | 72 px | light pass | dark pass | bar level
- rename | 96 px | light pass | dark pass | hole round
- rename | 128 px | light pass | dark pass | gap clear
- rename | 256 px | light pass | dark pass | caret centered
- screensavers | 16 px | light pass | dark pass | moon clear
- screensavers | 20 px | light pass | dark pass | rim soft
- screensavers | 24 px | light pass | dark pass | tip clear
- screensavers | 32 px | light pass | dark pass | stars clear
- screensavers | 48 px | light pass | dark pass | gap clear
- screensavers | 64 px | light pass | dark pass | foot level
- screensavers | 72 px | light pass | dark pass | stars split
- screensavers | 96 px | light pass | dark pass | moon open
- screensavers | 128 px | light pass | dark pass | rim even
- screensavers | 256 px | light pass | dark pass | stand centered
- solitaire | 16 px | light pass | dark pass | spade clear
- solitaire | 20 px | light pass | dark pass | edge soft
- solitaire | 24 px | light pass | dark pass | cards split
- solitaire | 32 px | light pass | dark pass | ace small
- solitaire | 48 px | light pass | dark pass | spade clear
- solitaire | 64 px | light pass | dark pass | ace open
- solitaire | 72 px | light pass | dark pass | cards split
- solitaire | 96 px | light pass | dark pass | rank clear
- solitaire | 128 px | light pass | dark pass | suit clear
- solitaire | 256 px | light pass | dark pass | counter open
- soundrecorder | 16 px | light pass | dark pass | dot inside
- soundrecorder | 20 px | light pass | dark pass | stem soft
- soundrecorder | 24 px | light pass | dark pass | base clear
- soundrecorder | 32 px | light pass | dark pass | stand joined
- soundrecorder | 48 px | light pass | dark pass | stand joined
- soundrecorder | 64 px | light pass | dark pass | stand joined
- soundrecorder | 72 px | light pass | dark pass | stand joined
- soundrecorder | 96 px | light pass | dark pass | stand joined
- soundrecorder | 128 px | light pass | dark pass | stand joined
- soundrecorder | 256 px | light pass | dark pass | stand joined
- ssh | 16 px | light pass | dark pass | lock clear
- ssh | 20 px | light pass | dark pass | rim soft
- ssh | 24 px | light pass | dark pass | gold clear
- ssh | 32 px | light pass | dark pass | prompt clear
- ssh | 48 px | light pass | dark pass | loop open
- ssh | 64 px | light pass | dark pass | lock clear
- ssh | 72 px | light pass | dark pass | bar level
- ssh | 96 px | light pass | dark pass | gap clear
- ssh | 128 px | light pass | dark pass | loop open
- ssh | 256 px | light pass | dark pass | prompt clear
- stickynotes | 16 px | light pass | dark pass | fold clear
- stickynotes | 20 px | light pass | dark pass | rule soft
- stickynotes | 24 px | light pass | dark pass | fold clear
- stickynotes | 32 px | light pass | dark pass | lines split
- stickynotes | 48 px | light pass | dark pass | edge clear
- stickynotes | 64 px | light pass | dark pass | fold clear
- stickynotes | 72 px | light pass | dark pass | rules even
- stickynotes | 96 px | light pass | dark pass | rim clear
- stickynotes | 128 px | light pass | dark pass | margin even
- stickynotes | 256 px | light pass | dark pass | rules aligned
- stillframe | 16 px | light pass | dark pass | tips split
- stillframe | 20 px | light pass | dark pass | frame soft
- stillframe | 24 px | light pass | dark pass | gaps clear
- stillframe | 32 px | light pass | dark pass | image clear
- stillframe | 48 px | light pass | dark pass | tips apart
- stillframe | 64 px | light pass | dark pass | sun clear
- stillframe | 72 px | light pass | dark pass | frame even
- stillframe | 96 px | light pass | dark pass | image clear
- stillframe | 128 px | light pass | dark pass | gap clear
- stillframe | 256 px | light pass | dark pass | corners aligned
- sudoku | 16 px | light pass | dark pass | three digits
- sudoku | 20 px | light pass | dark pass | digits soft
- sudoku | 24 px | light pass | dark pass | five digits
- sudoku | 32 px | light pass | dark pass | digits fit
- sudoku | 48 px | light pass | dark pass | nine open
- sudoku | 64 px | light pass | dark pass | rules even
- sudoku | 72 px | light pass | dark pass | gaps clear
- sudoku | 96 px | light pass | dark pass | grid even
- sudoku | 128 px | light pass | dark pass | four open
- sudoku | 256 px | light pass | dark pass | digits aligned
- weather | 16 px | light pass | dark pass | pale outline
- weather | 20 px | light pass | dark pass | edge soft
- weather | 24 px | light pass | dark pass | pale outline
- weather | 32 px | light pass | dark pass | pale rim
- weather | 48 px | light pass | dark pass | rays split
- weather | 64 px | light pass | dark pass | arc clear
- weather | 72 px | light pass | dark pass | rim clear
- weather | 96 px | light pass | dark pass | cloud clear
- weather | 128 px | light pass | dark pass | rays even
- weather | 256 px | light pass | dark pass | overlap clean
- wordpad | 16 px | light pass | dark pass | inset fits
- wordpad | 20 px | light pass | dark pass | edge soft
- wordpad | 24 px | light pass | dark pass | box clear
- wordpad | 32 px | light pass | dark pass | fold clear
- wordpad | 48 px | light pass | dark pass | head clear
- wordpad | 64 px | light pass | dark pass | lines level
- wordpad | 72 px | light pass | dark pass | gap clear
- wordpad | 96 px | light pass | dark pass | rim pale
- wordpad | 128 px | light pass | dark pass | inset clear
- wordpad | 256 px | light pass | dark pass | rules aligned
- zip | 16 px | light pass | dark pass | teeth tight
- zip | 20 px | light pass | dark pass | edge soft
- zip | 24 px | light pass | dark pass | teeth split
- zip | 32 px | light pass | dark pass | tab clear
- zip | 48 px | light pass | dark pass | pull clear
- zip | 64 px | light pass | dark pass | row centered
- zip | 72 px | light pass | dark pass | teeth clear
- zip | 96 px | light pass | dark pass | pull clear
- zip | 128 px | light pass | dark pass | join straight
- zip | 256 px | light pass | dark pass | slider centered
