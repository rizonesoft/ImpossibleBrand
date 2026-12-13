"""A checked status badge with a pale separating rim."""
PARAMS = {'corner': {'bottom_left', 'bottom_right'}}


def draw(p, *, corner='bottom_right'):
    x = 35 if corner == 'bottom_right' else 13
    defs = f'''<linearGradient id="{p}-green" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox">
<stop offset="0" stop-color="palette:accent.green.mid"/>
<stop offset="1" stop-color="palette:accent.green.dark"/></linearGradient>'''
    art = f'''<g transform="translate({x} 35)">
<circle r="8.5" cx="0" cy="0" fill="url(#{p}-green)" stroke="palette:paper.white" stroke-width="1"/>
<path d="M-4 0l3 3 5-6" stroke="palette:monitor.screen.dark" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
</g>'''
    return defs, art
