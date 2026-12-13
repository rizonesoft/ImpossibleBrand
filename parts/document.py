"""Page and optional folded corner."""
PARAMS = {'fold': bool, 'archive': bool, 'strong_edge': bool}


def draw(p, *, fold=True, archive=False, strong_edge=False):
    top, bottom, flap = (('archive.edge', 'archive.shade', 'archive.front') if archive else
                         ('paper.white', 'neutral.080', 'neutral.268'))
    defs = f'''<linearGradient id="{p}-page" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:{top}"/><stop offset="1" stop-color="palette:{bottom}"/></linearGradient>'''
    page = f'''<path d="M12 4h16.2L38 13.8V42c0 1.1-.9 2-2 2H12c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z" fill="url(#{p}-page)"/>
<path d="M12 4.5h16L37.5 14V42c0 .8-.7 1.5-1.5 1.5H12c-.8 0-1.5-.7-1.5-1.5V6c0-.8.7-1.5 1.5-1.5z" fill="none" stroke="palette:neutral.748" stroke-opacity=".35"/>'''
    if strong_edge:
        page += f'''
<path d="M12 5.5h15.6l8.9 8.9V42H11.5V6z" fill="none" stroke="palette:blue.950" stroke-width="3" stroke-opacity=".45" stroke-linejoin="round"/>'''
    corner = f'''<path d="M28.2 4v8c0 1 .8 1.8 1.8 1.8h8z" fill="palette:{flap}"/>'''
    return defs, page + ('\n' + corner if fold else '')
