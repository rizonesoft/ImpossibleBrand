"""This PC monitor with optional Network cable and devices."""
PARAMS = {'network': bool, 'x': (-48, 48), 'y': (-48, 48), 'scale': (.1, 1)}


def draw(p, *, network=False, x=0, y=0, scale=1):
    # The dark monitor with the chrome stand that Settings System and the tools show. The wallpaper with its light
    # streak is the one of This PC and Network, and keeps both distinct from Settings System.
    slab = 'M7 5H41a3 3 0 0 1 3 3V31a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V8a3 3 0 0 1 3-3Z'
    foot = 'M15.6 38.5H32.4a1.6 1.6 0 0 1 1.6 1.6V40.4a1.6 1.6 0 0 1-1.6 1.6H15.6a1.6 1.6 0 0 1-1.6-1.6V40.1a1.6 1.6 0 0 1 1.6-1.6Z'
    defs = f'''<linearGradient id="{p}-frame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="palette:terminal.slate.top"/><stop offset="1" stop-color="palette:terminal.slate.bottom"/></linearGradient><linearGradient id="{p}-screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="palette:logo.blue.light"/><stop offset="0.55" stop-color="palette:logo.blue.mid"/><stop offset="1" stop-color="palette:logo.blue.dark"/></linearGradient><linearGradient id="{p}-stand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="palette:neutral.100"/><stop offset="1" stop-color="palette:neutral.460"/></linearGradient>'''
    screen = f'''<path d="M20 34v-2h8v2l1.5 5h-11Z" fill="url(#{p}-stand)"/>
<path d="{slab}" fill="palette:logo.shadow" fill-opacity=".2" transform="translate(0 1.2)"/>
<path d="{slab}" fill="url(#{p}-frame)"/>
<path d="{slab}" fill="none" stroke="palette:blue.950" stroke-opacity=".28" stroke-width=".8"/>
<path d="M7 5.6H41" stroke="palette:paper.white" stroke-opacity=".7" stroke-linecap="round"/>
<rect x="4.6" y="5.6" width="38.8" height="27.8" rx="2.5" fill="none" stroke="palette:neutral.580" stroke-opacity=".6"/>
<rect x="6.5" y="7.5" width="35" height="24" rx="1.4" fill="url(#{p}-screen)"/>
<path d="M6.5 25.5c8-6 17-9.5 35-9v13.6a1.4 1.4 0 0 1-1.4 1.4H7.9a1.4 1.4 0 0 1-1.4-1.4z" fill="palette:paper.white" fill-opacity=".14"/>
<path d="M6.5 28.32C15.5 23.32 26.5 21.2 41.5 22V23.2C26.5 22.4 15.5 24.68 6.5 29.68Z" fill="palette:blue.050" fill-opacity=".5"/>
<path d="{foot}" fill="palette:logo.shadow" fill-opacity=".2" transform="translate(0 1.2)"/>
<path d="{foot}" fill="url(#{p}-stand)"/>
<path d="{foot}" fill="none" stroke="palette:blue.950" stroke-opacity=".28" stroke-width=".8"/>
<path d="M15.6 39.1H32.4" stroke="palette:paper.white" stroke-opacity=".7" stroke-linecap="round"/>'''
    if network:
        screen = f'''<g transform="translate(24.000 24.953) scale(0.9612) translate(-24.0 -24.0)"><!-- The monitor is This PC's (computer.svg) at 80 percent: same shapes and gradients, so the two
     desktop icons always agree. Below it, a cable to three networked devices. -->

<!-- The cable is drawn first, so it runs out from under the stand instead of over it. -->
<path d="M24 27V38.6M11 38.6V35h26v3.6" fill="none" stroke="palette:neutral.724" stroke-width="1.6" stroke-linejoin="round"/>
<g transform="translate(4.8 -1.4) scale(.8)">
{screen}
</g>
<rect x="7.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<rect x="20.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<rect x="33.2" y="38" width="7.6" height="5.4" rx="1.3" fill="url(#{p}-screen)"/>
<path d="M7.8 38.6h6.4M20.8 38.6h6.4M33.8 38.6h6.4" stroke="palette:paper.white" stroke-opacity=".35" stroke-width=".6"/></g>'''
    if (x, y, scale) != (0, 0, 1):
        screen = f'<g transform="translate({x} {y}) scale({scale})">{screen}</g>'
    return defs, screen
