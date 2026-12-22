# Brand mark and promotional artwork, D06 T02 §11

Brand 74e04f1052d621eeb59adcd5a5d878cc7be5fb44 is the before state. All eight PNGs and ten ICO frames reproduced. The promotional images still showed the old waves. Since their introduction in 9b475cf, both Silk files and the computer and full bin art have changed. Replayed the selected template with current inputs. Only banner-light.png, banner-dark.png and social-preview.png changed. No new art, text, font files or licences.

## Native inspection

The adjacent JSON identifies each view by asset, size and ground with bounds, RGB digest, luma range and disposition. The following decisions apply to both PNG and ICO where present. Each was inspected on #F3F3F3 and #202020. On light the pale top edge recedes but the paints and lower shadow define the silhouette. On dark the body and transparent thumb hole stand out. No cut paint, dark fringe or collision. Keep both drawings.

| Size | Inspection |
| --- | --- |
| 16 | Three colours distinct. Base reaches the last antialiased row. Thumb hole tiny but open. |
| 20 | Balanced paint weights. The bottom shadow separates from the body. |
| 24 | Cyan and blue separate clearly. Clean notch and centred body. |
| 32 | Clear hole and even three-paint arc. No edge cut. |
| 40 ICO | Round thumb hole, smooth body and distinct amber. |
| 48 | Three simple spots read without highlights. Right notch clear. |
| 64 | Final bold drawing, clean curve under the blue spot. |
| 96 ICO | Fourth paint and highlights appear without closing the gaps. |
| 128 | Even highlights, four paints and distinct shadow under the notch. |
| 256 | Smooth lip, open hole and ample clear area on every side. |

Standalone PNGs render directly. The ICO takes area-averaged 256 px renders of the small drawing through 64 and the main drawing above it. Full replay checks that assignment separately from the campaign builder. No requirement for the direct render to equal the resized frame.

## Promotional views

The two 2560 by 720 banners and 1280 by 640 social card were checked at native and half width. Chromium 159.0.8154.6 reported Plus Jakarta Sans 700 on Impossible and 800 on Brand, with Liberation Sans 400 for the tagline on all three. No split lines, clipped descenders or overlapping badges. Banner CSS boxes leave 110 px outside, 27.35 px between the tagline box and palette box and 14 px between six 44 px icons. At 2x, enlarging 64 px icons to 88 softened the folder tab and terminal edge. Using 96 px inputs sharpened them. Against the fresh 64 px replay only the rectangle [226,455,871,531) changed in either banner. The social card retains 64 px sources and a centred stack with 91 px vertical margins. The palette stays above the title, the wave crosses behind the tagline and all six icons fit. A centre crop to 1.91:1 retains the full stack. The full bin is quieter on light and the terminal on dark. The pale palette edge on light remains distinct by its shadow. Keep both treatments.

The tagline rectangles [220,347,1785,397) in both banners and [213,447,1067,475) in the card span luma 55 to 244, 10 to 216 and 12 to 225 respectively. These are observed ranges, not minimum text contrast ratios. The light banner uses dark text and a white label on blue. Both dark images keep pale text and black on cyan. All remain readable at half size. The README opening selects the matching light and dark banners in Chromium. With sources omitted the fallback selects light. No remote social card upload is implied.

## Desktop and installer

Keep Brand's 1600 by 960 Silk Dark preview from 793a7a6. OS 35688c5f15258083c4db3c31109294e7f51b884b still ships its original 75c468c32 mockup. The decoded difference spans [0,0,1600,913). At native and 860 by 516 the Brand wave is narrower and textured, the OS wave broader and angular. The centred menu, unobscured outer desktop icons and bottom taskbar read in both. Small secondary labels soften at 860. No cropping, no unintended overlap. The frame is opaque, so the host ground does not change its pixels. OS scripts/site/render-brand.sh owns the mockup. Adoption is pending D03 T01 phase 4 reconciliation. Leave both originals intact.

The `scripts/codex-runner.sh` installer enlarges the 16 px export and adds the Codex corner badge without a lane number. Compared with the shipped ICO bearing the same badge, the runner icon differs by 856 pixels at 40 px, 1095 at 48 px and 2035 at 64 px. To reproduce the comparison, follow owner finding 1797119411895094-4aa169 and compare the RGBA frames of `a.ico` and `b.ico` before the numbering step.

## Replay

Use Python Playwright, Pillow 13.0.0, librsvg 2.61.3, the Chromium headless shell above and access to Google Fonts. Run `python3 tools/identity.py` for changed outputs. Missing screenshots, a late renderer failure and a fallback wordmark fail before publication. Each changed file is replaced atomically after generation. To reverse, restore the three promotional files and their generator and evidence together from the previous pin.

Run `python3 tools/brand_quality.py --check` offline or append `--render --previews previews/brand-check` with both histories and a fresh destination. Full replay starts without any generated outputs. It verifies every export byte, browser choices, faces and desktop difference. The initial 44-view replay took 9.123 seconds with preview writes and the second took 7.093 seconds without. Both reproduced the exports. The unchanged writer test compares bytes and modification times. Run `python3 -m pytest -q tests/test_brand_quality.py` for the failure cases.

## Round repairs

Both SVGs were also opened at their declared 48 by 48 size on both grounds. The direct small rendering equals png/icon-48.png. The direct main rendering is recorded in brand-mark-48.png. At 48 the four glossy paints still separate but the three larger flat paints read faster. Keep the small drawing at this size. These four additional views bring the total to 48. Replay with preview writes took 9.168 seconds.

The browser loaded both declared weights from the same variable Plus Jakarta Sans file (SHA-256 153fc85b70298beeb1d61a5f723331649e7f23bb77302a66e61cb3e2fbdb5e79). Require both loaded faces, the custom family on each element and the expected CSS weights. The generator checks ink in the title, palette and icon strip. It prepares all new bytes and recovery links before replacing any file and restores earlier files on a reported publication error. This does not guarantee a simultaneous switch for concurrent readers or recovery from power loss. Use a filesystem with hard links. Evidence creation requires a successful fresh render. Review changed views before replacing the JSON. Plain checking remains offline.

## Completion repairs

The 48 inspected images from fd5880f remain pixel-identical. Three additional Chromium captures reproduce the README image at representative widths with no external margins. The [light](brand-readme-light.png) and [dark](brand-readme-dark.png) versions at 800 by 225 retain six separate icons, clear lettering and space around the thumb hole. The [fallback](brand-readme-fallback.png) at 640 by 180 uses light, keeps the complete tagline and leaves the last icon clear. The small lettering is quieter at 640. These are image widths, independent of any GitHub page furniture. The final inventory covers 51 views.

The separate brand-inspection.json records the reviewed RGB digest and disposition for each view plus the three PNG and selected source digests. Measurement never updates it. For a changed image, inspect the output of inspect() and the byte captures from selections(picture(...)) before updating only its reviewed entry. Keep the two desktop decisions pending until reconciliation. Then generate a fresh record with `python3 tools/brand_quality.py --render` to scratch, inspect it and replace brand.json. The writer checks contrast in eight consecutive spans of the tagline before publication. All three erased-tagline regressions failed before repair.

## Pack icon refresh, 2026-12-17

At d62305e the banners and social card still used earlier computer and image file icons. Regenerated all three with the current 96 and 64 px inputs. Pixel differences stay inside the icon row. At half width and in the light, dark and fallback README captures the monitor and image sheet remain distinct, with clear space below the tagline. The two desktop views still await OS reconciliation.

## One font, 2026-12-23

The tagline asked for Segoe UI and was drawn in whatever this computer has: Liberation Sans in the first record, DejaVu Sans on this machine now. It is now in Plus Jakarta Sans 400 from the same pinned file, and any other font stops the render. The two banners, the social card and the three README captures changed and nothing else did. At full size, at half size and at 640 px the tagline stands on one line, ends before the palette and reads on both grounds.
