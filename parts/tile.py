"""Draft floor, a rounded category tile with a primitive line glyph."""
COLORS = {'system': 'logo.blue.mid', 'files': 'accent.amber', 'media': 'accent.purple.dark',
          'tools': 'accent.green.dark'}
PARAMS = {'category': set(COLORS)}


def draw(prefix, *, category='system'):
    ink = 'monitor.screen.dark' if category == 'files' else 'paper.white'
    return '', f'''<rect x="4" y="4" width="40" height="40" rx="9" fill="palette:{COLORS[category]}"/>
<path d="M15 24h18M24 15v18" fill="none" stroke="palette:{ink}" stroke-width="3" stroke-linecap="round"/>'''
