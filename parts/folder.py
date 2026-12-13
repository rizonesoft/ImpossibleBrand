"""Folder layers in a common coordinate system for inserts between them."""
PARAMS = {'opened': bool, 'layer': {'all', 'back', 'paper', 'front'}}


def draw(p, *, opened=False, layer='all'):
    back = f'''<path d="M6 8h10.6c.8 0 1.5.3 2.1.9L21.6 12H42c1.1 0 2 .9 2 2v24c0 1.1-.9 2-2 2H6c-1.1 0-2-.9-2-2V10c0-1.1.9-2 2-2z" fill="url(#{p}-back)"/>
<path d="M6 8.5h10.6c.7 0 1.3.3 1.8.8L21.4 12.5" fill="none" stroke="palette:manila.highlight" stroke-opacity=".55"/>'''
    if opened:
        paper = '''<path d="M9 12.5h29c.6 0 1 .4 1 1V22H8v-8.5c0-.6.4-1 1-1z" fill="palette:paper.white" fill-opacity=".95"/>
<path d="M11 16h14M11 19h20" stroke="palette:neutral.292" stroke-width="1.4" stroke-linecap="round"/>'''
        front = f'''<path d="M9.6 19.5h34.6c1.3 0 2.2 1.2 1.9 2.5l-3.7 16.4c-.2.9-1 1.6-2 1.6H6.2c-1.3 0-2.2-1.2-1.9-2.5l3.4-16.4c.2-.9 1-1.6 1.9-1.6z" fill="url(#{p}-front)"/>
<path d="M9.6 20.2h34.6" stroke="palette:manila.paper" stroke-opacity=".9"/>'''
    else:
        paper = '''<rect x="8" y="12.5" width="32" height="8" rx="1" fill="palette:paper.white" fill-opacity=".92"/>'''
        front = f'''<path d="M4 17.5c0-1.1.9-2 2-2h36c1.1 0 2 .9 2 2V38c0 1.1-.9 2-2 2H6c-1.1 0-2-.9-2-2z" fill="url(#{p}-front)"/>
<path d="M6 16h36c.8 0 1.5.7 1.5 1.5" fill="none" stroke="palette:manila.paper" stroke-opacity=".9"/>
<path d="M4.5 17.5V38c0 .8.7 1.5 1.5 1.5h36c.8 0 1.5-.7 1.5-1.5" fill="none" stroke="palette:manila.edge" stroke-opacity=".28"/>'''
    bottom = 'palette:manila.open' if opened else 'palette:manila.front.top'
    gradients = {
        'back': f'''<linearGradient id="{p}-back" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:manila.back.top"/><stop offset="1" stop-color="palette:manila.back.bottom"/></linearGradient>''',
        'front': f'''<linearGradient id="{p}-front" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="{bottom}"/><stop offset="1" stop-color="palette:manila.front.bottom"/></linearGradient>''',
    }
    defs = '\n'.join(gradients.values()) if layer == 'all' else gradients.get(layer, '')
    layers = {'back': back, 'paper': paper, 'front': front}
    art = '\n'.join(layers.values()) if layer == 'all' else layers[layer]
    if opened:
        art = f'<g transform="translate(23.168 24.000) scale(0.9384) translate(-24.0 -24.0)">{art}</g>'
    return defs, art
