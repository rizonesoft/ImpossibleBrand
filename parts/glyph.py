"""Documents glyph on the folder face. Horizontal scaling preserves line weight."""
PARAMS = {'width': (12, 20), 'stroke': (1.6, 2.5)}


def draw(p, *, width=12, stroke=1.6):
    defs = f'''<linearGradient id="{p}-g" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:folder.glyph.top"/><stop offset="1" stop-color="palette:folder.glyph.bottom"/></linearGradient>'''
    page = f'''<path d="M19 21.5h7.2l3.8 3.8V36c0 .6-.4 1-1 1H19c-.6 0-1-.4-1-1V22.5c0-.6.4-1 1-1z" fill="url(#{p}-g)"/>
<path d="M26 21.5v3.3c0 .3.2.5.5.5H30" fill="palette:folder.documents"/>
<path d="M20.5 29h7M20.5 32.5h7" stroke="palette:paper.white" stroke-width="{stroke}" stroke-linecap="round"/>'''
    if width != 12:
        page = f'<g transform="translate(24 0) scale({width / 12} 1) translate(-24 0)">{page}</g>'
    return defs, page
