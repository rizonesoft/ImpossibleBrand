"""Folder glyphs. Horizontal scaling preserves line weight."""
FOLDERS = ('desktop', 'documents', 'downloads', 'fonts', 'music', 'pictures', 'videos')
PARAMS = {'kind': set(FOLDERS), 'width': (12, 20), 'stroke': (1.6, 2.5)}


def draw(p, *, kind='documents', width=12, stroke=1.6):
    if kind != 'documents' and stroke != 1.6:
        raise ValueError('stroke is adjustable only on the Documents glyph')
    defs = f'''<linearGradient id="{p}-g" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:folder.glyph.top"/><stop offset="1" stop-color="palette:folder.glyph.bottom"/></linearGradient>'''
    if kind == 'documents':
        page = f'''<path d="M19 21.5h7.2l3.8 3.8V36c0 .6-.4 1-1 1H19c-.6 0-1-.4-1-1V22.5c0-.6.4-1 1-1z" fill="url(#{p}-g)"/>
<path d="M26 21.5v3.3c0 .3.2.5.5.5H30" fill="palette:folder.documents"/>
<path d="M20.5 29h7M20.5 32.5h7" stroke="palette:paper.white" stroke-width="{stroke}" stroke-linecap="round"/>'''
    elif kind == 'desktop':
        page = f'''<rect x="15" y="21" width="18" height="12" rx="1.6" fill="url(#{p}-g)"/>
<rect x="16.6" y="22.6" width="14.8" height="8.8" rx=".6" fill="palette:folder.desktop" fill-opacity=".55"/>
<path d="M21 36.6h6M24 33v3.6" stroke="palette:folder.glyph.bottom" stroke-width="1.8" stroke-linecap="round"/>'''
    elif kind == 'downloads':
        page = f'''<path d="M22.4 20.5h3.2v8.2h3.8L24 34.6l-5.4-5.9h3.8z" fill="url(#{p}-g)"/>
<rect x="17" y="35.5" width="14" height="2.4" rx="1.2" fill="url(#{p}-g)"/>'''
    elif kind == 'fonts':
        page = f'''<path d="M17.4 20.5h3.9l5.7 16h-3.6l-1.3-3.9h-5.6l-1.3 3.9h-3.5zM17.4 29.8h3.8l-1.9-5.6z" fill="url(#{p}-g)"/>
<path d="M28.6 28.2c1-1 2.4-1.6 4-1.6 2.9 0 4.4 1.5 4.4 4.1v5.8h-3v-1.1c-.8.9-1.8 1.3-3 1.3-2 0-3.4-1.2-3.4-3 0-2 1.5-3.1 4.1-3.1h2.2c0-1.1-.6-1.7-1.9-1.7-.9 0-1.7.3-2.4.9zM33.9 32.7h-1.7c-1.1 0-1.6.3-1.6 1 0 .6.5 1 1.3 1 1.1 0 1.9-.7 2-2z" fill="url(#{p}-g)"/>'''
    elif kind == 'music':
        page = f'''<path d="M22 22.6l9-2.1V33a3 3 0 1 1-2.2-2.9v-6.2l-4.6 1.1v9.5A3 3 0 1 1 22 31.6z" fill="url(#{p}-g)"/>'''
    elif kind == 'pictures':
        page = f'''<rect x="16" y="21" width="16" height="15" rx="2" fill="url(#{p}-g)"/>
<path d="M16 32.5l4.6-4.8 3.4 3.3 2.6-2.4 5.4 5.1V34c0 1.1-.9 2-2 2H18c-1.1 0-2-.9-2-2z" fill="palette:folder.pictures"/>
<circle cx="27.6" cy="25.4" r="1.9" fill="palette:manila.highlight"/>'''
    elif kind == 'videos':
        page = f'''<rect x="15.5" y="21.5" width="17" height="14" rx="2.5" fill="url(#{p}-g)"/>
<path d="M22 25.2v6.6c0 .4.4.6.7.4l5.2-3.3c.3-.2.3-.6 0-.8l-5.2-3.3c-.3-.2-.7 0-.7.4z" fill="palette:paper.white"/>'''
    if width != 12:
        page = f'<g transform="translate(24 0) scale({width / 12} 1) translate(-24 0)">{page}</g>'
    return defs, page
