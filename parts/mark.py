"""Page markings for text, images, compressed files and libraries."""
PARAMS = {'kind': {'text', 'image', 'archive', 'gear'}}


def draw(p, *, kind='text'):
    if kind == 'text':
        return ('',
                f'''<rect x="15" y="20" width="18" height="2" rx="1" fill="palette:paper.text"/>
<rect x="15" y="25" width="18" height="2" rx="1" fill="palette:paper.text"/>
<rect x="15" y="30" width="18" height="2" rx="1" fill="palette:paper.text"/>
<rect x="15" y="35" width="11" height="2" rx="1" fill="palette:paper.text"/>''')
    if kind == 'image':
        return (f'''<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:image.sky.top"/><stop offset="1" stop-color="palette:image.sky.bottom"/></linearGradient>''',
                f'''<rect x="14" y="19" width="20" height="18" rx="2" fill="url(#{p}-sky)"/>
<path d="M14 33l5.4-5.6 4 3.9 3.1-2.9 7.5 6.6c0 1.1-.9 2-2 2H16c-1.1 0-2-.9-2-2z" fill="palette:image.hill.dark"/>
<path d="M14 32.28L19.39 26.69L23.77 30.96L23.04 31.65L19.41 28.11L14 33.72Z" fill="palette:image.hill.light"/>
<circle cx="28.5" cy="24" r="2.3" fill="palette:manila.front.top"/>''')
    if kind == 'archive':
        return (f'''<linearGradient id="{p}-pull" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.556"/><stop offset="1" stop-color="palette:archive.zipper"/></linearGradient>''',
                f'''<rect x="22" y="6" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="24" y="9" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="22" y="12" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="24" y="15" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="22" y="18" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="24" y="21" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="22" y="24" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="24" y="27" width="2.4" height="2" fill="palette:neutral.772"/>
<rect x="20.5" y="30" width="7" height="9" rx="1.6" fill="url(#{p}-pull)"/>
<rect x="22.5" y="32" width="3" height="3.4" rx=".8" fill="palette:neutral.080"/>''')
    if kind == 'gear':
        return (f'''<linearGradient id="{p}-gear" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="palette:neutral.556"/><stop offset="1" stop-color="palette:neutral.772"/></linearGradient>''',
                f'''<path d="M24.00 22.40 L25.19 22.51 L26.08 20.04 L28.87 21.19 L27.75 23.57 L28.67 24.33 L29.43 25.25 L31.81 24.13 L32.96 26.92 L30.49 27.81 L30.60 29.00 L30.49 30.19 L32.96 31.08 L31.81 33.87 L29.43 32.75 L28.67 33.67 L27.75 34.43 L28.87 36.81 L26.08 37.96 L25.19 35.49 L24.00 35.60 L22.81 35.49 L21.92 37.96 L19.13 36.81 L20.25 34.43 L19.33 33.67 L18.57 32.75 L16.19 33.87 L15.04 31.08 L17.51 30.19 L17.40 29.00 L17.51 27.81 L15.04 26.92 L16.19 24.13 L18.57 25.25 L19.33 24.33 L20.25 23.57 L19.13 21.19 L21.92 20.04 L22.81 22.51ZM26.80 29.00A2.8 2.8 0 1 0 21.20 29.00A2.8 2.8 0 1 0 26.80 29.00Z" fill="url(#{p}-gear)" fill-rule="evenodd"/>''')
