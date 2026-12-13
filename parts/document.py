"""Page and optional folded corner."""
PARAMS = {'fold': bool}


def draw(p, *, fold=True):
    defs = f'''<linearGradient id="{p}-page" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:paper.white"/><stop offset="1" stop-color="palette:neutral.080"/></linearGradient>'''
    page = f'''<path d="M12 4h16.2L38 13.8V42c0 1.1-.9 2-2 2H12c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z" fill="url(#{p}-page)"/>
<path d="M12 4.5h16L37.5 14V42c0 .8-.7 1.5-1.5 1.5H12c-.8 0-1.5-.7-1.5-1.5V6c0-.8.7-1.5 1.5-1.5z" fill="none" stroke="palette:neutral.748" stroke-opacity=".35"/>'''
    corner = '''<path d="M28.2 4v8c0 1 .8 1.8 1.8 1.8h8z" fill="palette:neutral.268"/>'''
    return defs, page + ('\n' + corner if fold else '')
