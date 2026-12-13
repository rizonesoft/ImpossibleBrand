"""Application window with a title bar and content blocks."""
PARAMS = {}


def draw(p):
    return (f'''<linearGradient id="{p}-body" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:paper.white"/><stop offset="1" stop-color="palette:neutral.100"/></linearGradient><linearGradient id="{p}-title" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:folder.glyph.top"/><stop offset="1" stop-color="palette:logo.bottom.end"/></linearGradient><linearGradient id="{p}-block" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:folder.glyph.top"/><stop offset="1" stop-color="palette:folder.glyph.bottom"/></linearGradient>''',
            f'''<rect x="4" y="8" width="40" height="32" rx="3" fill="url(#{p}-body)"/>
<path d="M7 8h34c1.7 0 3 1.3 3 3v4H4v-4c0-1.7 1.3-3 3-3z" fill="url(#{p}-title)"/>
<rect x="4.5" y="8.5" width="39" height="31" rx="2.5" fill="none" stroke="palette:neutral.748" stroke-opacity=".35"/>
<circle cx="31" cy="11.5" r="1.2" fill="palette:paper.white" fill-opacity=".85"/>
<circle cx="35.5" cy="11.5" r="1.2" fill="palette:paper.white" fill-opacity=".85"/>
<circle cx="40" cy="11.5" r="1.2" fill="palette:paper.white" fill-opacity=".85"/>
<rect x="9" y="19" width="12" height="16" rx="1.5" fill="url(#{p}-block)"/>
<rect x="24" y="20" width="15" height="2" rx="1" fill="palette:neutral.484"/>
<rect x="24" y="24" width="15" height="2" rx="1" fill="palette:neutral.484"/>
<rect x="24" y="28" width="15" height="2" rx="1" fill="palette:neutral.484"/>
<rect x="24" y="32" width="9" height="2" rx="1" fill="palette:neutral.484"/>''')
