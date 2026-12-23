"""Page and optional folded corner."""
PAGE = 'M12.5 4H31L38 11V41.5a2.5 2.5 0 0 1-2.5 2.5H12.5a2.5 2.5 0 0 1-2.5-2.5V6.5a2.5 2.5 0 0 1 2.5-2.5Z'
PARAMS = {'fold': bool, 'archive': bool, 'strong_edge': bool}


def draw(p, *, fold=True, archive=False, strong_edge=False):
    top, bottom = ('archive.edge', 'archive.shade') if archive else ('paper.white', 'neutral.124')
    defs = f'''<linearGradient id="{p}-page" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:{top}"/><stop offset="1" stop-color="palette:{bottom}"/></linearGradient>'''
    page = f'''<path d="{PAGE}" fill="palette:logo.shadow" fill-opacity=".2" transform="translate(0 1.2)"/>
<path d="{PAGE}" fill="url(#{p}-page)"/>
<path d="{PAGE}" fill="none" stroke="palette:blue.950" stroke-opacity=".28" stroke-width=".8"/>
<path d="M12.5 4.6H30.5" stroke="palette:paper.white" stroke-opacity=".7" stroke-linecap="round"/>'''
    if strong_edge:
        page += '''
<path d="M12.5 5.5h17.9l6.1 6.1V41.5a1 1 0 0 1-1 1H12.5a1 1 0 0 1-1-1V6.5a1 1 0 0 1 1-1z" fill="none" stroke="palette:blue.950" stroke-width="3" stroke-opacity=".45" stroke-linejoin="round"/>'''
    if not fold:
        return defs, page
    paint = 'palette:archive.front' if archive else f'url(#{p}-fold)'
    if not archive:
        defs += f'''<linearGradient id="{p}-fold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="palette:neutral.220"/><stop offset="1" stop-color="palette:neutral.388"/></linearGradient>'''
    return defs, page + f'''
<path d="M31 4V9.5a1.5 1.5 0 0 0 1.5 1.5H38Z" fill="{paint}"/>'''
