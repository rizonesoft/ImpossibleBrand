"""This PC monitor with optional Network cable and devices."""
PARAMS = {'network': bool, 'x': (-48, 48), 'y': (-48, 48), 'scale': (.1, 1)}


def draw(p, *, network=False, x=0, y=0, scale=1):
    defs = f'''<linearGradient id="{p}-frame" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.436"/><stop offset="1" stop-color="palette:neutral.700"/></linearGradient><linearGradient id="{p}-screen" x1="0" y1="0" x2="1" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:logo.blue.light"/><stop offset="0.55" stop-color="palette:logo.blue.mid"/><stop offset="1" stop-color="palette:logo.blue.dark"/></linearGradient><linearGradient id="{p}-stand" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.628"/><stop offset="1" stop-color="palette:neutral.772"/></linearGradient>'''
    screen = f'''<path d="M20 32h8v3l1 5v1.5h-10v-1.5l1-5z" fill="url(#{p}-stand)"/>
<rect x="4" y="7" width="40" height="28" rx="2.5" fill="url(#{p}-frame)"/>
<rect x="6.5" y="9.5" width="35" height="23" rx="1" fill="url(#{p}-screen)"/>
<path d="M6.5 27c8-6 17-9.5 35-9v13.5a1 1 0 0 1-1 1H7.5a1 1 0 0 1-1-1z" fill="palette:paper.white" fill-opacity=".14"/>
<path d="M6.5 29.82C15.5 24.82 26.5 22.7 41.5 23.5V24.7C26.5 23.9 15.5 26.18 6.5 31.18Z" fill="palette:blue.050" fill-opacity=".5"/>
<rect x="14" y="39.5" width="20" height="3" rx="1.5" fill="url(#{p}-stand)"/>
<path d="M6.5 7.5h35" stroke="palette:neutral.196" stroke-opacity=".8"/>'''
    if network:
        screen = f'''<g transform="translate(24.000 24.953) scale(0.9612) translate(-24.0 -24.0)"><!-- The monitor is This PC's (computer.svg) at 80 percent: same shapes and gradients, so the two
     desktop icons always agree. Below it, a cable to three networked devices. -->

<!-- The cable is drawn first, so it runs out from under the stand instead of over it. -->
<path d="M24 27V38.6M11 38.6V35h26v3.6" fill="none" stroke="url(#{p}-stand)" stroke-width="1.6" stroke-linejoin="round"/>
<g transform="translate(4.8 -3.4) scale(.8)">
{screen}
</g>
<rect x="7.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<rect x="20.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<rect x="33.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<path d="M7.8 38.6h6.4M20.8 38.6h6.4M33.8 38.6h6.4" stroke="palette:paper.white" stroke-opacity=".35" stroke-width=".6"/></g>'''
    if (x, y, scale) != (0, 0, 1):
        screen = f'<g transform="translate({x} {y}) scale({scale})">{screen}</g>'
    return defs, screen
