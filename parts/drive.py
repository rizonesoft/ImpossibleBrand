"""System disk with its OS mark, or removable USB drive."""
PARAMS = {'kind': {'system', 'removable'}}


def draw(p, *, kind='system'):
    if kind == 'removable':
        return (f'''<linearGradient id="{p}-body" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:folder.glyph.top"/><stop offset="1" stop-color="palette:folder.glyph.bottom"/></linearGradient>
<linearGradient id="{p}-metal" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.100"/><stop offset="1" stop-color="palette:neutral.484"/></linearGradient>''',
                f'''<path d="M32 17.5h10c1.1 0 2 .9 2 2v9c0 1.1-.9 2-2 2H32z" fill="url(#{p}-metal)"/>
<rect x="4" y="14" width="30" height="20" rx="3" fill="url(#{p}-body)"/>
<rect x="4.5" y="14.5" width="29" height="19" rx="2.5" fill="none" stroke="palette:paper.white" stroke-opacity=".35"/>
<rect x="37" y="20.8" width="3" height="2.4" fill="palette:neutral.772"/><rect x="37" y="25" width="3" height="2.4" fill="palette:neutral.772"/>
<circle cx="9.5" cy="24" r="1.8" fill="palette:blue.050"/>''')
    return (f'''<linearGradient id="{p}-body" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.316"/><stop offset="1" stop-color="palette:neutral.604"/></linearGradient>
<linearGradient id="{p}-face" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.772"/><stop offset="1" stop-color="palette:neutral.900"/></linearGradient>
<linearGradient id="{p}-bt" x1="0" y1="0" x2="0" y2="240" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="palette:logo.top.start"/><stop offset="1" stop-color="palette:logo.top.end"/></linearGradient>
<linearGradient id="{p}-br" x1="0" y1="64" x2="0" y2="362" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="palette:logo.right.start"/><stop offset="1" stop-color="palette:logo.right.end"/></linearGradient>
<linearGradient id="{p}-bb" x1="304" y1="0" x2="5" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="palette:logo.bottom.start"/><stop offset="1" stop-color="palette:logo.bottom.end"/></linearGradient>
<linearGradient id="{p}-bl" x1="0" y1="304" x2="0" y2="5" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="palette:logo.left.start"/><stop offset="1" stop-color="palette:logo.left.end"/></linearGradient>''',
            f'''<rect x="4" y="14" width="40" height="24" rx="3" fill="url(#{p}-body)"/>
<rect x="4.5" y="14.5" width="39" height="23" rx="2.5" fill="none" stroke="palette:paper.white" stroke-opacity=".5"/>
<rect x="8" y="31" width="32" height="3.6" rx="1.8" fill="url(#{p}-face)"/>
<circle cx="37" cy="32.8" r="1.1" fill="palette:accent.green.light"/>
<g transform="translate(8 17.5) scale(0.0326087)">
<path d="M96 0H296c11 0 21.3 5.7 27.1 15l39.5 63.2C356.8 69.6 347 64 336 64H128V240H64V32C64 14.3 78.3 0 96 0Z" fill="url(#{p}-bt)"/>
<path d="M368 96V296c0 11-5.7 21.3-15 27.1l-63.1 39.5C298.4 356.8 304 347 304 336V128H128V64H336C353.7 64 368 78.3 368 96Z" fill="url(#{p}-br)"/>
<path d="M304 128V336c0 17.7-14.3 32-32 32H72c-11 0-21.3-5.7-27.1-15L5.4 289.8C11.2 298.4 21 304 32 304H240V128Z" fill="url(#{p}-bb)"/>
<path d="M240 240V304H32C14.3 304 0 289.7 0 272V72c0-11 5.7-21.3 15-27.1L78.2 5.4C69.6 11.2 64 21 64 32V240Z" fill="url(#{p}-bl)"/>
</g>''')
