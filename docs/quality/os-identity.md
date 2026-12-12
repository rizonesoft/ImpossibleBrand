# Impossible OS identity, D06 T02 §9

Compared Brand 2264d57d6b6b235340fea1db1c7a95027f3f712a with OS 35688c5f15258083c4db3c31109294e7f51b884b. The seven resources/logo PNGs and five resources/brand files matched the corresponding original identity files byte for byte. All twelve paths remain present. The OS still owns its copies pending phase 4 reconciliation. No licence or name change.

## Ribbons

The independent antialiased edges in identity/logo.svg let the background through. The top join at 32 px reached alpha 192. At native size the lines were especially clear against black on the splash. Followed the existing Start drawing and backed the four 64-unit ribbons with one continuous blue path, leaving the square opening clear. The backing also strengthens partially covered contour pixels. No gradient or text changes. The regression failed on all nine PNGs before regeneration. The counts below measure nonopaque pixels between two opaque axial neighbours inside the square symbol. Clear width counts transparent pixels across the centre.

| Size | Before | After | Clear width | Inspection on #F3F3F3 and #202020 |
| --- | --- | --- | --- | --- |
| 16 | 40 | 0 | 4 | Tight folds, square still open, highlight faint |
| 24 | 64 | 0 | 6 | Even turns, top highlight separates |
| 32 | 88 | 0 | 8 | Four clean overlaps on both button states too |
| 48 | 140 | 0 | 14 | Straight edges, distinct shadow under each turn |
| 64 | 188 | 0 | 18 | Smooth slopes, continuous lower blue band |
| 128 | 388 | 0 | 38 | Clear centre, smooth shading against black too |
| 256 | 796 | 0 | 76 | No hairlines on splash or either neutral ground |
| Each HTML symbol at 208 | 643 | 0 | 62 | Centred, same weight and colour in both treatments |

All square canvases retain tight bounds and the same orientation. The pale top is quieter on light and the lower fold quieter on dark. Both retain a clear outline. Keep these drawings. Placement supplies external padding.

## Lettering

Both 1800 by 300 transparent renders have 48, 36, 435 and 56 pixels of left, top, right and bottom space. Trim translates each part by (-48,-36) without scaling. In both 1317 by 208 outputs the symbol occupies [0,0,208,208), Impossible [270,51,1063,196) and OS [1100,50,1317,168). The 62 and 37 px gaps separate the symbol, bold word and lighter gradient suffix. The descender clears the bottom by 12 px. The S reaches the trim boundary intact. All lettering pixels match the originals.

At native size and at 420 by 66 (Lanczos preview), dots, counters and stems stay separate. On light the navy word reads cleanly, with the cyan end of OS softer but distinct. On dark the white word and both gradient endpoints stand out. Peak absolute channel difference converted to luma for Impossible is 222/222 on light and 216/223 on dark at native/README width. The opposite treatments lose the word (15/15 for navy, 5/12 for white). Keep the OS README lines 7 to 9 mapping dark to dark-bg and light and fallback to light-bg. A client ignoring media queries on a dark surface risks unreadable fallback text. No replacement artwork selected.

## Replay

Run `python3 tools/os_identity_quality.py --check` offline with Pillow 13.0.0. The adjacent JSON binds every input and this report to 26 views with RGB hashes, bounds, solid area, peak differences and usage. Run `python3 tools/os_identity_quality.py --check --render --previews previews/identity` with a fresh output directory to inspect corrected views and the original OS views in before/. Omit --previews to check without writing. The full render and comparison took 4.589 seconds here. Repeated checks leave inputs and evidence unchanged.

Use librsvg 2.61.3 (Cairo 1.18.4), rsvg-convert -w at each named size, and Playwright Chromium 159.0.8154.6 (CHROME selects the executable). The wordmarks follow OS scripts/site/render-brand.sh at 2x with transparent alpha trim. Save the RGBA images yielded by tools.os_identity_quality.wordmarks() as identity/<name>.png. Both HTML files still require Google Fonts. The Latin Plus Jakarta Sans resource is https://fonts.gstatic.com/s/plusjakartasans/v12/LDIoaomQNQcsA88c7O9yZ4KMCoOg4Ko20yw.woff2 with SHA-256 153fc85b70298beeb1d61a5f723331649e7f23bb77302a66e61cb3e2fbdb5e79. In light-bg and dark-bg Chromium reported the custom Plus Jakarta Sans face for Impossible (span, weight 800) and OS (b, weight 700). Both weights loaded in each treatment. Missing network or font drift fails full replay.

With both Git histories and cc, replay OS tools/convert_icon.py in scratch and compare the original C and header bytes. Compile both the original and staged replacements separately. Match all seven BGRA arrays and exercise both header selectors at 2159 and 2160 lines (128 and 256 on black, boot_splash.c:154). Inspect 32 on #2D2D2D closed and #3D3D3D open (desktop.c:540). These are host composites at full opacity. No guest or deployed update is claimed. The schema 1 pack imports wallpapers and cursors only. At phase 4 copy identity/logo.svg, both wordmark exports and seven PNGs into the corresponding OS directories and regenerate the compiled resources. Reversal requires restoring the source and nine corresponding renders together.

## Browser check and rollback

Chromium 159.0.8154.6 displayed the pinned README opening against the proposed exports at device scale 1. At 420 CSS pixels it selected resources/brand/wordmark-light-bg.png on [light](os-readme-light.png) and resources/brand/wordmark-dark-bg.png on [dark](os-readme-dark.png). The browser captured 420 by 67 pixels in both cases. The i dot stays distinct, the p and b counters stay open and the last cyan curve stays intact. The cyan S has less contrast on light but remains legible. Full replay compares both captures byte for byte.

For reversal after phase 4, restore the previous OS source and nine corresponding PNGs together. Run python3 tools/convert_icon.py in that OS revision to regenerate both src/kernel/os_logo.c and include/kernel/os_logo.h. Compare both files with the previous verified pair, compile and compare the seven pixel arrays to the restored PNGs, then verify both splash selectors and Start states as above. Keep the update pending if any comparison differs.

## D06 T02 §13 rehearsal

The §9 reviewed asset commit is 75a3967389f3b154742bf9847fe22414596ceeb9. Follow-up 556c435 added the browser evidence and reversal instructions without changing art. Replaying those assets with the §13 checker against the OS pin above took 5.016 seconds. Run `python3 tools/os_identity_quality.py --render --previews previews/reversal` in a fresh location and compare with `python3 tools/os_identity_quality.py --check --render`. The browser printed both selected resource paths at width 420. Both 420 by 67 captures matched 556c435 byte for byte, with distinct dots, open counters and an intact cyan S in both. The lighter S on light stays the weaker pairing. Offline verification checks the two named files and their selected resources, dimensions and hashes separately from the 26 composites.

One temporary OS tree received the original, staged and restored twelve resources, including the two unchanged HTML sources. All ten changed files returned to their pinned bytes. The converter had to create both outputs from absent paths at every step. The C SHA-256 went from e1992951214d5134c836337ecebb3a4736632fbac880a5ad0aec1e0e1145130d to 94df4e89ea469c23d918e456a874a3917ff239ae4eca03e4b0ab611ad1e512e0 and back. The header stayed 0793756977fe0e22d5801ca7687f333e3b80a0880e58c81584f95e1b9e828393 because dimensions and selection rules stayed fixed. Each independently loaded library matched all seven arrays, including Start, and both splash selections. Missing or stale outputs fail by path. Discard the temporary result and repeat from the verified pin on failure. No OS checkout was changed.
