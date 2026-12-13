"""Shared bin glass. Paper sits between the back rim and front wall."""
PARAMS = {'layer': {'all', 'back', 'glass', 'rim'}}


def _glass(p, full, layer='all'):
    light, middle, dark = ('.55', '.22', '.6') if full else ('.92', '.62', '.9')
    # Both halves of the full rim sample one gradient across the opening.
    rim_axis = ('y1="8.4" x2="0" y2="16.4" gradientUnits="userSpaceOnUse"' if full else
                'y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"')
    gradients = {
        'back': f'''<linearGradient id="{p}-inside" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:glass.interior.dark"/><stop offset="1" stop-color="palette:glass.interior.light"/></linearGradient>
<linearGradient id="{p}-back" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:glass.wall.shade" stop-opacity=".55"/><stop offset="1" stop-color="palette:glass.rim.reflection" stop-opacity=".35"/></linearGradient>''',
        'glass': f'''<linearGradient id="{p}-glass" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:glass.body.light" stop-opacity="{light}"/><stop offset="0.45" stop-color="palette:glass.wall.reflection" stop-opacity="{middle}"/><stop offset="1" stop-color="palette:glass.body.dark" stop-opacity="{dark}"/></linearGradient>
<linearGradient id="{p}-spec" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:paper.white" stop-opacity=".0"/><stop offset="0.45" stop-color="palette:paper.white" stop-opacity=".55"/><stop offset="1" stop-color="palette:paper.white" stop-opacity="0"/></linearGradient>''',
        'rim': f'''<linearGradient id="{p}-rim" x1="0" {rim_axis}><stop offset="0" stop-color="palette:glass.rim.light"/><stop offset="1" stop-color="palette:glass.rim.dark"/></linearGradient>''',
    }
    defs = '\n'.join(gradients.values()) if layer == 'all' else gradients.get(layer, '')
    back = f'''<path d="M8.4 12.4 13.2 41c.2 1.3 4.9 2.3 10.8 2.3s10.6-1 10.8-2.3l4.8-28.6z" fill="url(#{p}-back)"/>
<ellipse cx="24" cy="12.4" rx="15.6" ry="4" fill="url(#{p}-inside)"/>'''
    glass = f'''<path d="M8.4 12.4C8.4 14.6 15.4 16.4 24 16.4s15.6-1.8 15.6-4L34.8 41c-.2 1.3-4.9 2.3-10.8 2.3s-10.6-1-10.8-2.3z" fill="url(#{p}-glass)"/>
<path d="M11.2 17.2c2.1.8 3.7 1.1 5.4 1.3l2.2 23.8c-1.8-.3-3.5-.7-4.6-1.2z" fill="url(#{p}-spec)"/>
<path d="M8.9 13.6 13.4 40.7C13.6 42.1 18.5 43.2 24 43.2S34.4 42.1 34.6 40.7L39.1 13.6" fill="none" stroke="palette:glass.rim.shadow" stroke-opacity=".75" stroke-width=".9"/>'''
    rim = f'''<ellipse cx="24" cy="12.4" rx="15.6" ry="4" fill="none" stroke="url(#{p}-rim)" stroke-width="1.8"/>'''
    shine = '''<path d="M11.6 10.4C15 9.4 19.3 8.9 24 8.9" fill="none" stroke="palette:paper.white" stroke-opacity=".85" stroke-linecap="round"/>'''
    return defs, back, glass, rim, shine


def draw(p, *, layer='all'):
    defs, back, glass, rim, shine = _glass(p, False, layer)
    layers = {'back': back, 'glass': glass, 'rim': rim + '\n' + shine}
    return defs, '\n'.join(layers.values()) if layer == 'all' else layers[layer]


def filled(p, clips, pile, mouth):
    defs, back, glass, rim, shine = _glass(p, True)
    interior = f'''<clipPath id="{p}-interior"><path d="M8.4 12.4 13.2 41c.2 1.3 4.9 2.3 10.8 2.3s10.6-1 10.8-2.3l4.8-28.6z"/><ellipse cx="24" cy="12.4" rx="15.6" ry="4"/></clipPath>'''
    contents = f'<g clip-path="url(#{p}-interior)">{pile}</g>'
    front = f'''<path d="M8.4 12.4A15.6 4 0 0 0 39.6 12.4" fill="none" stroke="url(#{p}-rim)" stroke-width="1.8"/>'''
    return defs + interior + clips, '\n'.join((back, rim, shine, contents, mouth, glass, front))
