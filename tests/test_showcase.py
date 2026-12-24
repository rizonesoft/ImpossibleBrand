"""The website: every asset has one card, and the desktop works by mouse, touch and keyboard.

SHOWCASE_BROWSER=firefox or webkit runs the same tests there, once `python3 -m playwright install firefox webkit` has
fetched them."""
import functools
from hashlib import sha256
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
from urllib.parse import quote

from PIL import Image
import pytest
from playwright.sync_api import Error, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import showcase

ROOT = showcase.ROOT
FOUND = showcase.assets()
MANIFEST = json.loads((ROOT / 'pack/manifest.json').read_bytes())['assets']
ONE = {'icon': 'icon-folder_music', 'cursor': 'cursor-mac-wait', 'wallpaper': 'wallpaper-silk-dark', 'identity': 'identity-logo-svg'}
COMMIT = '0123456789abcdef0123456789abcdef01234567'
WIDE = dict(viewport=dict(width=1440, height=900))


# What each picture of the window of sizes is, and how many pixels of the screen it covers
TRUE = '''images => Promise.all(images.map(async i => {
        await i.decode(); return [i.src.split('/').slice(-2).join('/'), i.naturalWidth, Math.round(i.getBoundingClientRect().width * devicePixelRatio * 10) / 10]}))'''


@pytest.fixture(scope='session')
def site(tmp_path_factory):
    """The website as pages.yml makes it, behind a server of this computer."""
    folder = tmp_path_factory.mktemp('site') / 'out'
    showcase.main(['--out', str(folder), '--commit', COMMIT])

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *_):
            pass
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield folder, f'http://127.0.0.1:{server.server_port}/'
    server.shutdown()


@pytest.fixture(scope='module')
def browser():
    with sync_playwright() as api:
        opened = getattr(api, os.environ.get('SHOWCASE_BROWSER', 'chromium')).launch()
        yield opened
        opened.close()


@pytest.fixture
def visit(site, browser):
    """Open a page. A script error, a missing file and a request to another host each fail the test."""
    opened, faults = [], []

    def go(path='', storage='', **options):
        context = browser.new_context(**(WIDE | options))
        if storage:
            context.add_init_script(storage)
        opened.append(context)
        page = context.new_page()
        page.asked = []
        page.on('request', lambda r: page.asked.append(r.url) if not r.url.startswith('data:') else None)
        page.on('pageerror', lambda e: faults.append(str(e)))
        page.on('response', lambda r: faults.append(f'{r.status} {r.url}') if r.status >= 400 else None)
        page.goto(site[1] + path)
        page.wait_for_load_state('networkidle')
        return page
    yield go
    asked = [url for context in opened for page in context.pages for url in page.asked]
    for context in opened:
        context.close()
    assert not faults
    assert all(url.startswith(site[1]) for url in asked)


def test_the_pages_are_made_from_their_sources():
    showcase.main(['--check'])


@pytest.mark.parametrize('name', showcase.PAGES)
def test_each_asset_has_one_card(name):
    cards = re.findall(r'<li id="[^"]+" class="[^"]+" data-kind="([^"]+)" data-group="([^"]+)".*?<code>([^<]+)</code>', (ROOT / 'site' / name).read_text())
    assert sorted((k, g if k == 'cursor' else '', n) for k, g, n in cards) == sorted((a['kind'], a.get('theme', ''), a['name']) for a in MANIFEST)


@pytest.mark.parametrize('change', [lambda found: found[1:], lambda found: [*found, dict(found[0], address='icon-more')]])
def test_a_missing_and_an_extra_card_stop_the_run(change):
    with pytest.raises(ValueError, match='the cards are not the assets'):
        showcase.pages(change(FOUND))


def test_an_old_page_is_named(tmp_path, monkeypatch):
    folder = tmp_path / 'site'
    folder.mkdir()
    for name in showcase.PAGES:
        shutil.copyfile(ROOT / 'site' / name, folder / name)
    (folder / 'assets.html').write_text('old')
    pages = showcase.pages()
    monkeypatch.setattr(showcase, 'pages', lambda *_: pages)
    monkeypatch.setattr(showcase, 'assets', lambda: FOUND)
    monkeypatch.setattr(showcase, 'ROOT', tmp_path)
    with pytest.raises(SystemExit, match='stale website: assets.html;'):
        showcase.main(['--check'])


def test_a_source_that_is_not_the_one_of_the_manifest_stops_the_copy(tmp_path):
    with pytest.raises(ValueError, match='is not the file of the manifest'):
        showcase.copy(tmp_path / 'out', [dict(FOUND[0], sha256='0' * 64)])


def test_a_stopped_copy_leaves_no_website(tmp_path, monkeypatch):
    def full(*_):
        raise OSError(28, 'No space left on device')
    monkeypatch.setattr(showcase, 'copy', full)
    with pytest.raises(OSError):
        showcase.main(['--out', str(tmp_path / 'out')])
    assert not list(tmp_path.iterdir())
    (tmp_path / 'out').mkdir()
    with pytest.raises(SystemExit, match='exists'):
        showcase.main(['--out', str(tmp_path / 'out')])


@pytest.mark.parametrize('when', ['unmarked', 'before', 'cleaning', 'after'])
def test_a_killed_copy_is_taken_away_by_the_next(tmp_path, monkeypatch, when):
    """The process ends before the folder is marked, with half a copy, during its own clean-up, or right after the folder got its name."""
    others = [tmp_path / name for name in ('out.old', '.out', '.other.unfinished-1', '.out.unfinished-backup', '.out.unfinished-somebody')]
    for other in others:
        other.mkdir()
        (other / 'index.html').write_text('of somebody')
    code = f"""import os, sys
from pathlib import Path
sys.path.insert(0, {str(ROOT / 'tools')!r})
import showcase
def copy(folder, _):
    folder.mkdir(parents=True)
    (folder / 'half').write_bytes(b'x' * 9999)
    if {when!r} == 'before': os._exit(9)
    if {when!r} == 'cleaning': raise OSError('full')
showcase.copy = copy
if {when!r} == 'unmarked': Path.touch = lambda *_: os._exit(9)
if {when!r} == 'cleaning': Path.rmdir = lambda *_: os._exit(9)
real = Path.rename
Path.rename = lambda *arguments: (real(*arguments), os._exit(9))
showcase.main(['--out', {str(tmp_path / 'out')!r}])"""
    assert subprocess.run([sys.executable, '-c', code]).returncode == 9
    assert (tmp_path / 'out').exists() == (when == 'after')
    assert len(set(tmp_path.iterdir()) - {*others, tmp_path / 'out'}) == 1
    monkeypatch.setattr(showcase, 'copy', lambda folder, _: folder.mkdir(parents=True))
    if when == 'after':
        with pytest.raises(SystemExit, match='exists'):
            showcase.main(['--out', str(tmp_path / 'out')])
        assert (tmp_path / 'out/pack/half').exists()
    else:
        showcase.main(['--out', str(tmp_path / 'out')])
    assert sorted(tmp_path.iterdir()) == sorted([*others, tmp_path / 'out'])
    assert all((other / 'index.html').read_text() == 'of somebody' for other in others)


@pytest.fixture
def old_site(tmp_path, monkeypatch):
    """A website with old pages, and a tool that makes new ones."""
    (tmp_path / 'site').mkdir()
    for name in (*showcase.PAGES, 'icons.html'):
        (tmp_path / 'site' / name).write_text('old')
    monkeypatch.setattr(showcase, 'assets', lambda: FOUND)
    monkeypatch.setattr(showcase, 'pages', lambda *_: dict.fromkeys(showcase.PAGES, 'new'))
    monkeypatch.setattr(showcase, 'ROOT', tmp_path)
    return lambda: {path.name: path.read_text() for path in (tmp_path / 'site').iterdir()}


def test_the_pages_become_new_together(old_site, tmp_path):
    showcase.main([])
    assert old_site() == dict.fromkeys(showcase.PAGES, 'new') | {'icons.html': 'old'} and not list((tmp_path / 'build').iterdir())


@pytest.mark.parametrize('where', ['Path.write_bytes', 'shutil.copytree', 'ctypes.CDLL'])
@pytest.mark.parametrize('stop', [OSError, KeyboardInterrupt])
def test_a_run_that_stops_leaves_every_page_old(old_site, tmp_path, monkeypatch, where, stop):
    monkeypatch.setattr(f'showcase.{where}', lambda *_, **__: (_ for _ in ()).throw(stop()))
    with pytest.raises(stop):
        showcase.main([])
    assert old_site() == dict.fromkeys((*showcase.PAGES, 'icons.html'), 'old') and not list((tmp_path / 'build').iterdir())


def test_a_killed_run_never_shows_two_versions(old_site, tmp_path):
    """The process ends without any clean-up right before and right after the one step that shows the pages."""
    code = f"""import os, sys
from pathlib import Path
sys.path.insert(0, {str(ROOT / 'tools')!r})
import showcase
showcase.ROOT = Path({str(tmp_path)!r})
real = showcase.ctypes.CDLL(None, use_errno=True)
class Libc:
    def renameat2(self, *arguments):
        if sys.argv[1] == 'after': real.renameat2(*arguments)
        os._exit(9)
showcase.ctypes.CDLL = lambda *_, **__: Libc()
showcase.publish(showcase.ROOT / 'site', dict.fromkeys(showcase.PAGES, b'new'))"""
    for when, text in (('before', 'old'), ('after', 'new')):
        assert subprocess.run([sys.executable, '-c', code, when]).returncode == 9
        assert {old_site()[name] for name in showcase.PAGES} == {text}
        assert len(list((tmp_path / 'build').iterdir())) == 1  # nothing was left to clean up, and each run takes away what the last one left
    showcase.main([])
    assert not list((tmp_path / 'build').iterdir())


def test_a_refused_exchange_is_told(old_site, monkeypatch, tmp_path):
    monkeypatch.setattr(showcase.shutil, 'copytree', lambda *_: Path(_[1]).mkdir())
    monkeypatch.setattr(showcase.os, 'fsencode', lambda _: b'/nowhere')
    with pytest.raises(OSError, match='did not get its new pages'):
        showcase.main([])


def test_an_icon_has_the_name_of_the_catalogue():
    titles = {a['name']: a['title'] for a in FOUND if a['kind'] == 'icon'}
    assert [titles[name] for name in ('folder_closed', 'folder_desktop', 'obbrowse', 'exe_default', 'app_diskmap')] == ['Folder', 'Desktop', 'ObBrowse', 'Application', 'Disk Map']


def test_a_small_picture_opens_its_original():
    for asset in FOUND:
        if asset['kind'] in ('wallpaper', 'identity'):
            whole = asset['source'].replace('/src/', '/').replace('.html', '.png') if asset['source'].endswith('.html') else asset['source']
            assert re.search(rf'<a class="art[^>]*href="pack/{re.escape(whole)}"[^>]*><img', showcase.card(asset)), asset['name']


def test_what_a_preview_opens_asks_no_other_host(visit, site):
    page = visit('assets.html')  # and the fixture reads what every page asked for
    opened = page.locator('.identity a.art').evaluate_all('all => all.map(a => a.getAttribute("href"))')
    assert len(opened) == sum(a['kind'] == 'identity' for a in MANIFEST)
    for path in {path for path in opened if 'wordmark' in path}:
        page.goto(site[1] + path)
        page.wait_for_load_state('networkidle')


@pytest.mark.parametrize('scale', [1, 1.5, 2])
def test_the_picture_of_an_icon_opens_every_size_at_true_pixels(visit, scale):
    page = visit('assets.html?q=folder+music', device_scale_factor=scale)
    page.locator('#icon-folder_music a.art').click()
    page.wait_for_url('**/?icon=folder_music')
    sizes = window(page, 'Icon sizes')
    assert sizes.locator('select').input_value() == 'folder_music' and sizes.evaluate('e => e === document.activeElement')
    assert sizes.locator('figure img').evaluate_all(TRUE) == [[f'{n}/folder_music.png', n, n] for n in (16, 24, 32, 48, 64, 72, 96, 128, 256)]


@pytest.mark.parametrize('row, names', [(0, [f'icons/color/{n}/folder_music.png' for n in (16, 24, 32, 48, 64, 72, 96, 128, 256)]), (1, [f'icons/src/folder_music.{n}.svg' for n in (16, 24)])])
def test_each_size_and_drawing_of_a_card_is_taken(visit, row, names):  # in two pages, for Chromium gives one page ten downloads
    links = visit('assets.html?q=folder+music').locator('#icon-folder_music .links').nth(row).locator('a')
    assert links.count() == len(names)
    for link, name in zip(links.all(), names):
        with link.page.expect_download() as taken:
            link.click()
        assert Path(taken.value.path()).read_bytes() == (ROOT / name).read_bytes()


def test_no_listener_stays_after_a_card_is_reached(visit):
    page = visit('assets.html', storage="""window.kept = new Set(); const add = window.addEventListener
        window.addEventListener = function (kind, act, options) { if (options?.signal) { const id = {}; kept.add(id); options.signal.addEventListener('abort', () => kept.delete(id)) }
            return add.call(this, kind, act, options) }""")
    page.evaluate('location.hash = "icon-folder_music"')
    page.wait_for_function('document.activeElement.id === "icon-folder_music" && kept.size > 0')
    page.wait_for_function('kept.size === 0')


def test_every_link_of_a_card_gives_the_file_of_the_manifest(site):
    text = (site[0] / 'assets.html').read_text()
    cards = dict(re.findall(r'<li id="([^"]+)"(.*?)</li>', text))
    licences = {theme['name']: theme['licence'] for theme in json.loads((ROOT / 'pack/manifest.json').read_bytes())['themes']}
    for asset in FOUND:
        links = re.findall(r'href="(pack/[^"]+)"', cards[asset['address']])
        assert f'pack/{asset["source"]}' in links
        for size, variant in asset.get('variants', {}).items():
            assert re.search(rf'href="pack/{re.escape(variant["source"])}" download aria-label="[^"]+, SVG drawn for {size} pixels"', cards[asset['address']])
            assert sha256((site[0] / 'pack' / variant['source']).read_bytes()).hexdigest() == variant['sha256']
        own = 'identity/sdk/LICENSE' if asset['source'].startswith('identity/sdk/') else 'LICENSE'  # Impossible SDK's identity is MIT
        assert links[-1] == 'pack/' + licences.get(asset.get('theme'), own)
        assert sha256((site[0] / 'pack' / asset['source']).read_bytes()).hexdigest() == asset['sha256']
        for link in links:
            assert (site[0] / link).read_bytes() == (ROOT / link.removeprefix('pack/')).read_bytes()


@pytest.mark.parametrize('path', ['', 'assets.html'])
@pytest.mark.parametrize('kind', ONE)
def test_an_address_opens_its_card(visit, path, kind):
    page = visit(f'{path}#{ONE[kind]}')
    page.wait_for_function('id => document.activeElement.id === id', arg=ONE[kind])
    assert page.locator('#' + ONE[kind]).evaluate('e => { const b = e.getBoundingClientRect(); return b.top >= 0 && b.bottom <= innerHeight }')
    assert page.locator(f'#{ONE[kind]} img').first.evaluate('async i => { await i.decode(); return i.naturalWidth > 0 }')


def test_a_card_stays_in_view_when_the_ones_above_it_get_their_height(visit):
    """Safari does not hold the place of a page whose content grows above it, so the page does it."""
    page = visit('assets.html')
    page.add_style_tag(content='* { overflow-anchor: none }')
    page.evaluate('''() => { location.hash = "identity-logo-svg"
        requestAnimationFrame(() => requestAnimationFrame(() => document.querySelector("#list").style.paddingTop = "900px")) }''')
    page.wait_for_timeout(1000)
    assert page.locator('#identity-logo-svg').evaluate('e => { const b = e.getBoundingClientRect(); return b.top >= 0 && b.bottom <= innerHeight }')
    page.mouse.move(400, 400)
    page.mouse.wheel(0, -4000)
    page.wait_for_function('document.querySelector("#identity-logo-svg").getBoundingClientRect().top > innerHeight')


def test_an_address_behind_a_filter_opens_too(visit):
    page = visit('assets.html?q=silk#icon-folder_music')
    page.wait_for_function('document.activeElement.id === "icon-folder_music"')


def test_a_choice_that_hides_the_card_of_the_address_is_kept(visit):
    page = visit('assets.html#icon-folder_music')
    page.wait_for_function('document.activeElement.id === "icon-folder_music"')
    page.locator('#q').fill('folder')
    assert page.evaluate('location.search + location.hash') == '?q=folder#icon-folder_music'
    page.locator('#q').fill('silk')
    assert page.evaluate('location.search + location.hash') == '?q=silk'
    seen = lambda: (page.locator('li[data-kind]:visible').evaluate_all('all => all.map(e => e.id)'), page.locator('output').text_content(), page.locator('#q').input_value())
    before = seen()
    assert 'wallpaper-silk-dark' in before[0] and len(before[0]) < 9 and before[2] == 'silk'
    page.reload()
    page.wait_for_load_state('networkidle')
    assert seen() == before


@pytest.mark.parametrize('path', ['', 'assets.html'])
def test_what_a_visitor_brings_stays_text(visit, path):
    text = '<img src=x onerror=document.title=1>'
    page = visit(f'{path}?q={quote(text)}#%E0%A4%A')
    assert page.locator('#empty p').text_content().startswith(f'"{text}"') and page.locator('#kind').input_value() == ''
    for saved in (dict(look=text, wallpaper=text, cursors='constructor'), 5, None, [text]):
        page.evaluate('saved => localStorage.setItem("impossible-brand", JSON.stringify(saved))', saved)
        page.reload()
        page.wait_for_load_state('networkidle')
        assert page.locator('#look').get_attribute('aria-pressed') == 'false'
    if not path:
        assert page.locator('.wall').evaluate('i => i.currentSrc').endswith('/silk-light-1600.webp')
        page.locator('[data-start]').click()
        page.keyboard.type(text)
        assert window(page, 'Start').locator('h2').text_content() == 'Nothing has that name'
    assert page.locator('img[src=x]').count() == 0


@pytest.mark.parametrize('saved', ['{', '5', '{"cursors":{"toString":null},"look":{"toString":null},"wallpaper":{"toString":null}}'])
def test_a_choice_replaces_a_saved_text_that_is_none(visit, saved):
    page = visit()
    page.evaluate('saved => localStorage.setItem("impossible-brand", saved)', saved)
    page.reload()
    page.locator('#look').click()
    page.get_by_role('button', name='Personalise').last.click()
    window(page, 'Personalise').get_by_text('Mac', exact=True).click()
    page.reload()
    assert page.locator('html').get_attribute('data-look') == 'dark'
    assert page.evaluate('getComputedStyle(document.querySelector("#desk")).cursor').count('/mac/') == 2


@pytest.mark.parametrize('query', ['kind=wallpaper&theme=unknown', 'kind=unknown&theme=mac', 'kind=unknown', 'theme=unknown', 'q=silk&kind=unknown', 'q=silk&theme=constructor'])
def test_a_wrong_value_in_the_address_shows_the_whole_list(visit, query):
    page = visit(f'assets.html?{query}')
    assert page.locator('li[data-kind]:visible').count() == len(MANIFEST)
    assert page.locator('output').text_content() == f'{len(MANIFEST):,} assets' and page.locator('#q').input_value() == ''


@pytest.mark.parametrize('path', ['', 'assets.html'])
def test_it_works_without_storage(visit, path):
    page = visit(path, storage='Object.defineProperty(window, "localStorage", { get() { throw new DOMException("no", "SecurityError") } })')
    page.locator('#look').click()
    assert page.locator('html').get_attribute('data-look') == 'dark'
    assert page.locator('li[data-kind]').count() == len(MANIFEST)


def test_the_look_goes_back_to_the_system(visit):
    page = visit('assets.html')
    pressed = lambda: page.locator('#look').get_attribute('aria-pressed')
    page.locator('#look').click()
    page.emulate_media(color_scheme='dark')
    page.emulate_media(color_scheme='light')
    assert pressed() == 'true'
    page.locator('#look').click()
    page.reload()
    page.emulate_media(color_scheme='dark')
    page.wait_for_function('document.querySelector("#look").getAttribute("aria-pressed") === "true"')
    page.emulate_media(color_scheme='light')
    page.wait_for_function('document.querySelector("#look").getAttribute("aria-pressed") === "false"')


@pytest.mark.parametrize('path', ['', 'assets.html'])
def test_search_and_filters(visit, path):
    page = visit(path)
    shown = page.locator('li[data-kind]:visible')
    for word, found in (('folder music', ['icon-folder_music']), ('minesweeper', ['icon-app_minesweeper', *sorted(a['address'] for a in FOUND if a['kind'] == 'identity' and 'minesweeper' in a['name'])]),
                        ('zoom in', [f'cursor-{theme}-zoom-in' for theme in showcase.THEMES]), ('tideglass light', ['wallpaper-tideglass-light'])):
        page.locator('#q').fill(word)
        assert sorted(shown.evaluate_all('cards => cards.map(card => card.id)')) == sorted(found), word
    page.locator('#q').fill('')
    page.locator('#theme').select_option('mac')
    mac = sum(a.get('theme') == 'mac' for a in MANIFEST)
    assert (page.locator('#kind').input_value(), shown.count(), page.locator('output').text_content()) == ('cursor', mac, f'{mac} assets')
    assert shown.evaluate_all('cards => [...new Set(cards.map(card => card.dataset.group))]') == ['mac']
    page.reload()
    assert shown.count() == mac and page.url.endswith('?kind=cursor&theme=mac')
    page.locator('#kind').select_option('wallpaper')
    assert (page.locator('#theme').input_value(), shown.count()) == ('', sum(a['kind'] == 'wallpaper' for a in MANIFEST))
    page.locator('#q').fill('no such thing')
    assert shown.count() == 0 and page.locator('#empty p').text_content().startswith('"no such thing" is not in Wallpapers.')
    assert page.locator('#filters [type=reset]').is_enabled()
    page.get_by_role('button', name='Clear the search').click()
    page.wait_for_function(f'document.querySelector("output").textContent === "{len(MANIFEST):,} assets"')
    assert shown.count() == len(MANIFEST) and page.evaluate('document.activeElement.id') == 'q'
    assert page.locator('#filters [type=reset]').is_disabled()


# The contrast of a text as the browser paints it on the first solid ground behind it, whatever the notation or the alpha
# of its colour. What fades or blends the element, or anything that holds it, cannot be judged so and is an error.
CONTRAST = '''e => {
    const layers = []
    let solid = false
    for (let below = e; below; below = below.parentElement) {
        const style = getComputedStyle(below)
        if (style.opacity !== "1" || style.filter !== "none" || style.mixBlendMode !== "normal") throw new Error("a faded or blended text")
        if (!solid && style.backgroundImage !== "none") throw new Error("a text on a picture")
        if (!solid) layers.unshift(style.backgroundColor)
        solid ||= style.backgroundColor.startsWith("rgb(")
    }
    if (!solid) throw new Error("no solid ground")
    const canvas = document.createElement("canvas").getContext("2d", {willReadFrequently: true})
    const paint = colours => {
        for (const colour of colours) { canvas.fillStyle = colour; canvas.fillRect(0, 0, 1, 1) }
        const [r, g, b] = [...canvas.getImageData(0, 0, 1, 1).data].map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)
        return .2126 * r + .7152 * g + .0722 * b
    }
    const [a, b] = [paint(layers), paint([getComputedStyle(e).color])].sort((a, b) => b - a)
    return (a + .05) / (b + .05)}'''


@pytest.mark.parametrize('style, least, most', [
    ('color: #000', 20.9, 21), ('color: rgb(0 0 0 / 10%)', 1.2, 1.3), ('color: color-mix(in srgb, #000 10%, transparent)', 1.2, 1.3),
    ('color: #767676', 4.5, 4.6), ('color: #000; background: rgb(0 0 0 / 50%)', 5.2, 5.4),
    ('color: #000; opacity: .1', None, None), ('color: #000; filter: opacity(10%)', None, None),
    ('color: #000; background: #fff"><section style="opacity: .1"><p style="background: #fff', None, None),
    ('color: #767676; background: linear-gradient(#767676, #767676) #fff', None, None)])
def test_a_contrast_is_that_of_the_painted_colours(browser, style, least, most):
    page = browser.new_page()
    page.set_content(f'<body style="background: #fff"><p style="{style}">Text')
    if least is None:
        with pytest.raises(Error, match='a faded or blended text|a text on a picture'):
            page.locator('p').last.evaluate(CONTRAST)
    else:
        assert least <= page.locator('p').evaluate(CONTRAST) <= most
    page.close()


@pytest.mark.parametrize('path', ['', 'assets.html'])
@pytest.mark.parametrize('theme', ['light', 'dark'])
@pytest.mark.parametrize('width', [320, 768, 1440])
def test_it_fits_and_reads(visit, path, theme, width):
    page = visit(path, viewport=dict(width=width, height=800), color_scheme=theme)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert page.locator('h1').evaluate(CONTRAST) > 7
    background = page.evaluate('getComputedStyle(document.body).backgroundColor')
    page.locator('#look').click()
    assert page.evaluate('getComputedStyle(document.body).backgroundColor') != background
    page.reload()
    assert page.evaluate('getComputedStyle(document.body).backgroundColor') != background


@pytest.mark.parametrize('path', ['', 'assets.html'])
def test_each_control_has_a_name(visit, path):
    page = visit(path)
    unnamed = page.evaluate('''() => [...document.querySelectorAll("a, button, input, select")].filter(e =>
        !(e.getAttribute("aria-label") || (e.matches("input, select") ? [...e.labels].some(label => [...label.childNodes].some(n => n.nodeType === 3 && n.data.trim())) : e.textContent.trim()))).map(e => e.outerHTML)''')
    assert unnamed == []
    assert page.evaluate('[...document.querySelectorAll("img")].every(i => i.hasAttribute("alt"))')


# The cards in full view: those whose links are drawn too, and how many are still to be drawn.
SEEN = '''() => { const near = [...document.querySelectorAll("li[data-kind]")].filter(card => {
        const all = card.getBoundingClientRect(), links = [...card.querySelectorAll(".take a")];
        if (all.top < 0 || all.bottom > innerHeight || all.width < 100 || all.height < 100 || links.length !== 2) return false;
        card.drawn = links.every(link => {
            const box = link.getBoundingClientRect();
            return box.width >= 15 && box.height >= 15 && box.left >= all.left && box.right <= all.right && box.top >= all.top && box.bottom <= all.bottom &&
                link.checkVisibility({visibilityProperty: true, opacityProperty: true, contentVisibilityAuto: true});
        });
        return true;
    }); return [near.filter(card => card.drawn).map(card => card.id), near.filter(card => !card.drawn).length] }'''


@pytest.mark.parametrize('path', ['', 'assets.html'])
def test_the_list_works_without_javascript(visit, path):
    page = visit(path, java_script_enabled=False)
    assert page.locator('li[data-kind]').count() == len(MANIFEST) and not page.locator('#filters').is_visible()
    # The visitor scrolls down. Each card that comes into view has its size and both of its links theirs, inside the card.
    lost, step = {asset['address'] for asset in FOUND}, page.viewport_size['height'] // 2
    for _ in range(200):
        for _ in range(20):
            page.screenshot()  # draws what came into view, as the visitor's browser does, and WebKit a moment later
            drawn, waiting = page.evaluate(SEEN)
            if not waiting:
                break
        lost -= set(drawn)
        if page.evaluate('scrollY + innerHeight >= document.documentElement.scrollHeight - 1'):
            break
        page.evaluate('step => scrollBy({top: step, behavior: "instant"})', step)  # from where the page is now: it grows while cards get their true size
    assert not lost
    if not path:
        assert page.locator('.wall').is_visible() and page.locator('#desk p').is_visible()


@pytest.mark.parametrize('phone', [False, True])
def test_the_first_view_of_the_list_asks_for_no_wallpaper(visit, phone):
    page = visit('assets.html', **(dict(viewport=dict(width=390, height=844), has_touch=True, is_mobile=True) if phone else {}))
    assert not [url for url in page.asked if 'wallpapers/' in url]


def test_the_list_by_keyboard(visit):
    page = visit('assets.html')
    held = lambda: page.evaluate('document.activeElement.id || document.activeElement.textContent.trim()')

    def reach(name):
        for _ in range(40):
            if held() == name:
                return
            page.keyboard.press('Tab')
        raise AssertionError(f'{name} is not reached, {held()} is')
    reach('q')
    page.keyboard.type('silk')
    reach('kind')
    page.keyboard.type('Wall')
    assert page.locator('li[data-kind]:visible').evaluate_all('all => all.map(e => e.id)') == ['wallpaper-silk-dark', 'wallpaper-silk-light']
    reach('JPEG of Silk dark')
    with page.expect_download() as taken:
        page.keyboard.press('Enter')
    assert sha256(Path(taken.value.path()).read_bytes()).hexdigest() == next(a['sha256'] for a in MANIFEST if a['name'] == 'silk-dark')
    page.keyboard.press('Shift+Tab')
    for _ in range(40):
        if held() == 'Reset':
            break
        page.keyboard.press('Shift+Tab')
    page.keyboard.press('Enter')
    page.wait_for_function('document.activeElement.id === "q"')
    assert page.locator('li[data-kind]:visible').count() == len(MANIFEST)


def test_the_list_by_touch(visit):
    page = visit('assets.html', viewport=dict(width=390, height=844), has_touch=True, is_mobile=True)
    # The menu that a phone opens for a select is its own, outside the page: the tap has to open it, and the choice is made in it.
    every = page.locator('li[data-kind]:visible').count()
    for field, value in (('#kind', 'cursor'), ('#theme', 'mac')):
        page.locator(field).tap()
        if page.context.browser.browser_type.name == 'chromium':  # the only one that always tells it
            page.wait_for_selector(f'{field}:open')
        page.keyboard.type(page.locator(f'{field} option[value={value}]').inner_text())
        page.keyboard.press('Enter')
        page.wait_for_function('([field, value]) => document.querySelector(field).value === value', arg=[field, value])
        assert 0 < page.locator('li[data-kind]:visible').count() < every
        every = page.locator('li[data-kind]:visible').count()
    with page.expect_download() as taken:
        page.locator('li[data-kind]:visible .take a').first.tap()
    assert sha256(Path(taken.value.path()).read_bytes()).hexdigest() in {a['sha256'] for a in MANIFEST if a['kind'] == 'cursor' and a['theme'] == 'mac'}
    page.get_by_role('button', name='Reset').tap()
    page.locator('#q').tap()
    page.keyboard.type('folder music')
    card = page.locator('li[data-kind]:visible')
    assert card.count() == 1
    with page.expect_download() as taken:
        card.get_by_role('link', name='SVG of Music', exact=True).tap()
    assert sha256(Path(taken.value.path()).read_bytes()).hexdigest() == next(a['sha256'] for a in MANIFEST if a['name'] == 'folder_music')
    page.get_by_role('button', name='Reset').tap()
    page.wait_for_function(f'document.querySelectorAll("li[data-kind]:not([hidden])").length === {len(MANIFEST)}')


def test_the_first_view_is_light(visit):
    page = visit()
    walls = [url for url in page.asked if re.search('/(pack|previews)/wallpapers/', url) and not re.search(r'-(light|dark)\.webp$', url)]
    assert len(walls) == 1 and walls[0].endswith('silk-light-1600.webp')
    assert len(page.asked) < 120
    pictures = [url.split('/previews/')[1] for url in page.asked if '/previews/' in url]  # one loads when it comes near, its copy too
    assert sorted(pictures) == ['wallpapers/silk-light-1600.webp', *(f'windows-11/{role}.png' for role in ('default', 'move', 'pointer', 'se-resize'))]


def window(page, name):
    return page.get_by_role('dialog', name=name)


def test_each_wallpaper_and_look_can_be_chosen_and_is_kept(visit):
    page = visit()
    page.get_by_role('button', name='Personalise').last.click()
    pairs = sorted({a['name'].rsplit('-', 1)[0] for a in MANIFEST if a['kind'] == 'wallpaper'})
    assert sorted(window(page, 'Personalise').locator('[name=wallpaper]').evaluate_all('all => all.map(i => i.value)')) == pairs
    for look in ('Dark', 'Light'):
        window(page, 'Personalise').get_by_text(look, exact=True).click()
        for pair in pairs:
            window(page, 'Personalise').get_by_text(pair.capitalize(), exact=True).click()
            page.wait_for_function('part => document.querySelector(".wall").currentSrc.includes(part)', arg=f'/{pair}-{look.lower()}')
    page.reload()
    page.wait_for_function('part => document.querySelector(".wall").currentSrc.includes(part)', arg=f'/{pairs[-1]}-light')


@pytest.mark.parametrize('theme', showcase.THEMES)
def test_each_cursor_role_has_a_pad_with_its_own_click_point(visit, site, theme):
    page = visit()
    page.locator('.taskbar').get_by_role('button', name='Cursors').click()
    pads = window(page, 'Cursors')
    pads.get_by_text(showcase.THEMES[theme], exact=True).click()
    found = pads.locator('[data-role]').evaluate_all('all => all.map(e => [e.dataset.role, getComputedStyle(e).cursor, "moves" in e.dataset])')
    roles = {a['name']: showcase.frames(a) for a in FOUND if a.get('theme') == theme}
    assert [role for role, _, _ in found] == sorted(roles)
    for role, cursor, moves in found:
        assert f'/{theme}/{role}.png' in cursor and f'/{theme}/{role}-64.png' in cursor
        assert f' {roles[role][0].x} {roles[role][0].y}, ' in cursor
        assert moves == (len(roles[role]) > 1)
    wait = pads.locator('[data-role=wait]')
    wait.scroll_into_view_if_needed()
    wait.hover()
    assert page.locator('#moving').get_attribute('src').endswith(f'{theme}/wait.webp') and page.locator('#moving').is_visible()
    for role in (role for role in roles if len(roles[role]) > 1):
        assert pads.locator(f'[data-role="{role}"] img').get_attribute('src').endswith(f'{theme}/{role}.webp')
        with Image.open(site[0] / f'pack/previews/{theme}/{role}.webp') as moving:
            assert moving.n_frames == len(roles[role])


def test_the_moving_cursor_goes_with_its_pad(visit):
    """The mouse stands still, and what is under it goes away or is covered."""
    page = visit()
    moving, pads = page.locator('#moving'), window(page, 'Cursors')

    def hover():
        page.locator('.taskbar [data-view=cursors]').click()
        pads.locator('[data-role=wait]').scroll_into_view_if_needed()
        pads.locator('[data-role=wait]').hover()
        moving.wait_for(state='visible')
    hover()
    page.keyboard.press('Escape')
    pads.wait_for(state='detached')
    moving.wait_for(state='hidden', timeout=2000)
    hover()
    page.locator('.taskbar [data-view=look]').evaluate('e => e.click()')
    window(page, 'Personalise').evaluate('e => { e.style.left = e.style.top = 0; e.style.width = e.style.height = "100%" }')
    moving.wait_for(state='hidden', timeout=2000)


def test_a_button_of_the_taskbar_brings_its_window_to_the_front_and_then_closes_it(visit):
    page = visit()
    button = page.locator('.taskbar [data-view=explorer]')
    page.locator('.taskbar [data-view=cursors]').click()
    button.click()
    assert page.locator('.window.active').get_attribute('aria-label') == 'File Explorer'
    button.click()
    assert window(page, 'File Explorer').count() == 0 and window(page, 'Cursors').count() == 1


def test_the_start_menu_stays_above_the_windows(visit):
    page = visit()
    page.locator('.taskbar [data-view=cursors]').click()
    window(page, 'Cursors').evaluate('''cursors => {
        const files = document.querySelector('.window[aria-label="File Explorer"]')
        for (let i = 0; i < 500; i++) for (const win of [cursors, files]) win.dispatchEvent(new PointerEvent("pointerdown"))
        files.querySelector("[data-act=full]").click()}''')
    assert page.locator('.window.active').get_attribute('aria-label') == 'File Explorer'
    page.locator('[data-start]').click(timeout=3000)
    page.locator('#desk input[type=search]').click(timeout=3000)


def test_the_controls_of_the_desktop_wear_the_role_that_they_call_for(visit):
    page = visit()
    for place, role in (('#desk', 'default'), ('.shortcuts button', 'pointer'), ('.window .title', 'move'), ('.window .title button', 'pointer'), ('.window .corner', 'se-resize')):
        assert f'/{role}.png' in page.locator(place).first.evaluate('e => getComputedStyle(e).cursor'), place
    page.locator('[data-start]').click()
    assert '/text.png' in window(page, 'Start').locator('input').evaluate('e => getComputedStyle(e).cursor')


def test_nothing_moves_when_less_motion_is_asked(visit):
    page = visit(reduced_motion='reduce')
    page.locator('.taskbar').get_by_role('button', name='Cursors').click()
    pad = window(page, 'Cursors').locator('[data-role=wait]')
    pad.scroll_into_view_if_needed()
    pad.hover()
    moves = window(page, 'Cursors').locator('[data-moves]')
    assert moves.count() == sum(len(showcase.frames(a)) > 1 for a in FOUND if a.get('theme') == 'windows-11') > 1
    assert moves.locator('img').evaluate_all('all => all.every(i => i.src.endsWith(`/${i.parentNode.dataset.role}.png`))')
    assert not page.locator('#moving').is_visible()


def test_the_desktop_holds_every_asset():
    data = showcase.desktop(FOUND)
    shown = [('icon', '', i[2].removeprefix('icon-')) for group in data['icons'].values() for i in group]
    shown += [('cursor', theme, role) for theme, roles in data['cursors'].items() for role in roles]
    shown += [('wallpaper', '', f'{name}-{look}') for name in data['wallpapers'] for look in ('light', 'dark')]
    shown += [('identity', '', name) for name, _, _ in data['identity']]
    assert sorted(shown) == sorted((a['kind'], a.get('theme', ''), a['name']) for a in MANIFEST)


def test_the_identity_files_lead_to_their_cards(visit):
    page = visit()
    page.locator('.shortcuts').get_by_role('button', name='Identity', exact=True).click()
    links = window(page, 'File Explorer').locator('.files a')
    assert sorted(links.evaluate_all('all => all.map(a => a.textContent)')) == sorted(a['name'] for a in MANIFEST if a['kind'] == 'identity')
    assert dict(links.evaluate_all('all => all.map(a => [a.textContent, a.getAttribute("href")])')) == {a['name']: '#' + a['address'] for a in FOUND if a['kind'] == 'identity'}
    links.filter(has_text='logo.svg').first.click()
    page.wait_for_function('document.activeElement.id === "identity-logo-svg"')


def test_the_folders_hold_every_icon(visit):
    page = visit()
    names = []
    for name in showcase.FOLDERS.values():
        page.locator('.shortcuts').get_by_role('button', name=name, exact=True).click()
        names += window(page, 'File Explorer').locator('[data-icon]').evaluate_all('all => all.map(e => e.dataset.icon)')
    assert sorted(names) == sorted(a['name'].removeprefix('app_') for a in MANIFEST if a['kind'] == 'icon')
    # Each entry opens the sizes of its own icon, and the link there goes to its own card.
    ways = page.evaluate('''folders => folders.flatMap(name => {
        [...document.querySelectorAll(".shortcuts button")].find(b => b.dataset.shortcut === name).click()
        return [...document.querySelectorAll(".files [data-icon]")].map(entry => {
            entry.click()
            const sizes = document.querySelector('[aria-label="Icon sizes"].window')
            return [entry.dataset.icon, entry.textContent, sizes.querySelector("select").value, sizes.querySelector(".choose a").getAttribute("href")] }) })''', list(showcase.FOLDERS.values()))
    assert sorted(ways) == sorted([a['name'].removeprefix('app_'), a['title'], a['name'].removeprefix('app_'), '#' + a['address']] for a in FOUND if a['kind'] == 'icon')
    window(page, 'Icon sizes').get_by_role('button', name='Close Icon sizes').click()
    window(page, 'File Explorer').locator('[data-icon=sudoku]').click()
    window(page, 'Icon sizes').get_by_role('link', name='Show it in the list').click()
    page.wait_for_function('document.activeElement.id === "icon-app_sudoku"')


@pytest.mark.parametrize('scale', [1, 1.5, 2])
def test_each_size_is_its_own_picture_at_true_pixels(visit, scale):
    page = visit(device_scale_factor=scale)
    page.locator('.taskbar').get_by_role('button', name='Icon sizes').click()
    window(page, 'Icon sizes').locator('select').select_option('clock')
    found = window(page, 'Icon sizes').locator('figure img').evaluate_all(TRUE)
    assert found == [[f'{n}/clock.png', n, n] for n in (16, 24, 32, 48, 64, 72, 96, 128, 256)]


def test_the_sizes_on_each_ground_and_their_files(visit):
    page = visit()
    page.locator('.taskbar').get_by_role('button', name='Icon sizes').click()
    sizes = window(page, 'Icon sizes')
    sizes.locator('select').select_option('clock')
    row = lambda: sizes.locator('.sizes-row').evaluate('e => getComputedStyle(e).backgroundColor')
    for ground, colour in (('On dark', 'rgb(32, 32, 32)'), ('On light', 'rgb(243, 243, 243)')):
        sizes.get_by_text(ground, exact=True).click()
        assert row() == colour
    for size in showcase.gallery.SIZES:
        with page.expect_download() as taken:
            sizes.get_by_role('link', name=f'PNG of {size} pixels', exact=True).click()
        assert Path(taken.value.path()).read_bytes() == (ROOT / f'icons/color/{size}/clock.png').read_bytes()


def test_the_focus_goes_back_to_a_pressed_button_that_got_none(visit):
    page = visit()
    # Safari gives a pressed button no focus.
    page.evaluate('document.querySelector("#desk").addEventListener("mousedown", e => { if (e.target.closest("button")) e.preventDefault() })')
    entry = window(page, 'File Explorer').locator('[data-icon]').first
    entry.click()
    assert window(page, 'Icon sizes').count() == 1
    page.keyboard.press('Escape')
    assert entry.evaluate('e => e === document.activeElement')


def test_the_focus_goes_back_to_what_asked_last(visit):
    page = visit()
    window(page, 'File Explorer').locator('[data-icon]').first.press('Enter')
    start = page.locator('[data-start]')
    start.press('Enter')
    page.keyboard.type('sudoku')
    page.keyboard.press('Tab')
    page.keyboard.press('Enter')
    assert window(page, 'Icon sizes').locator('select').input_value() == 'sudoku'
    page.keyboard.press('Escape')
    assert start.evaluate('e => e === document.activeElement')


def test_the_desktop_by_keyboard(visit):
    page = visit(viewport=dict(width=1100, height=800))
    start = page.locator('[data-start]')
    start.focus()
    page.keyboard.press('Enter')
    page.keyboard.type('sudoku')
    page.keyboard.press('Tab')
    page.keyboard.press('Enter')
    sizes = window(page, 'Icon sizes')
    assert sizes.evaluate('e => e.contains(document.activeElement)') and sizes.locator('select').input_value() == 'sudoku'
    page.keyboard.press('Escape')
    assert sizes.count() == 0 and start.evaluate('e => e === document.activeElement')
    page.keyboard.press('Enter')
    page.keyboard.press('Escape')
    assert start.evaluate('e => e === document.activeElement') and window(page, 'Start').count() == 0


def test_a_window_moves_grows_and_stays_in_reach(visit):
    page = visit()
    win = window(page, 'File Explorer')
    box = win.bounding_box()
    page.mouse.move(box['x'] + 300, box['y'] + 20)
    page.mouse.down()
    page.mouse.move(box['x'] + 340, box['y'] + 60)
    page.mouse.up()
    moved = win.bounding_box()
    assert (round(moved['x'] - box['x']), round(moved['y'] - box['y'])) == (40, 40)
    page.mouse.move(moved['x'] + moved['width'] - 5, moved['y'] + moved['height'] - 5)
    page.mouse.down()
    page.mouse.move(moved['x'] + moved['width'] + 45, moved['y'] + moved['height'] + 15)
    page.mouse.up()
    grown = win.bounding_box()
    assert (round(grown['width'] - moved['width']), round(grown['height'] - moved['height'])) == (50, 20)
    page.mouse.move(moved['x'] + 300, moved['y'] + 20)
    page.mouse.down()
    page.mouse.move(5000, 5000)
    page.mouse.up()
    reach = lambda: win.locator('.title').bounding_box()['y'] < page.locator('.taskbar').bounding_box()['y']
    assert reach()
    page.set_viewport_size(dict(width=900, height=620))
    page.wait_for_function('(e => e.offsetLeft + e.offsetWidth <= 900)(document.querySelector(".window"))')
    assert reach()
    title = win.locator('.title').bounding_box()
    page.mouse.move(title['x'] + 200, title['y'] + 20)
    page.mouse.down()
    page.mouse.move(title['x'] + 230, title['y'] - 60)
    page.mouse.up()
    small = win.bounding_box()
    assert small['x'] > 0
    assert 'arrow keys' in win.get_attribute('aria-description')
    win.get_by_role('button', name='Fill the desktop').click()
    desk, bar, full = page.locator('#desk').bounding_box(), page.locator('.taskbar').bounding_box(), win.bounding_box()
    assert [round(full[k] - desk[k]) for k in ('x', 'y', 'width')] == [0, 0, 0] and round(full['y'] + full['height']) == round(bar['y'])
    assert win.get_attribute('aria-description') is None and '/move.png' not in win.locator('.title').evaluate('e => getComputedStyle(e).cursor')
    glyph = lambda: win.locator('[data-act=full] path').get_attribute('d')
    restores = glyph()
    # A browser that changes its size meanwhile leaves the place alone.
    page.set_viewport_size(dict(width=880, height=620))
    page.set_viewport_size(dict(width=900, height=620))
    page.evaluate('() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))')
    win.get_by_role('button', name='Restore the window').click()
    assert glyph() != restores
    assert win.bounding_box() == small and 'arrow keys' in win.get_attribute('aria-description')
    assert win.get_by_role('button', name='Fill the desktop').count() == 1
    win.focus()
    page.keyboard.press('Escape')
    assert win.count() == 0


def test_a_window_moves_and_grows_by_keyboard(visit):
    page = visit()
    page.locator('.taskbar [data-view=cursors]').press('Enter')
    win = window(page, 'Cursors')
    box = win.bounding_box()
    for keys, change in (('ArrowRight', (24, 0, 0, 0)), ('ArrowUp', (24, -24, 0, 0)), ('Shift+ArrowLeft', (24, -24, -24, 0)), ('Shift+ArrowDown', (24, -24, -24, 24))):
        page.keyboard.press(keys)
        now = win.bounding_box()
        assert tuple(round(now[k] - box[k]) for k in ('x', 'y', 'width', 'height')) == change, keys
    now = win.bounding_box()
    win.locator('input:checked').press('ArrowRight')
    assert win.locator('input:checked').input_value() == 'mac' and win.bounding_box() == now


def test_the_focus_brings_its_window_to_the_front(visit):
    page = visit()
    page.locator('.taskbar [data-view=cursors]').click()
    window(page, 'File Explorer').locator('[data-key=drive]').focus()
    assert page.locator('.window.active').get_attribute('aria-label') == 'File Explorer'


def test_two_windows_name_one_cursor_theme(visit):
    page = visit()
    for name in ('Cursors', 'Personalise'):
        page.locator('.taskbar').get_by_role('button', name=name).click()
    window(page, 'Personalise').get_by_text('Adwaita', exact=True).click()
    for name in ('Cursors', 'Personalise'):
        assert window(page, name).locator('[name^=cursors]:checked').input_value() == 'linux'


def test_an_open_window_stops_moving_when_less_motion_is_asked(visit):
    page = visit()
    page.locator('.taskbar [data-view=cursors]').click()
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function('document.querySelector("[data-role=wait] img").src.endsWith("wait.png")')


def test_the_window_in_front_and_its_folder_are_marked(visit):
    page = visit()
    explorer, cursors = window(page, 'File Explorer'), window(page, 'Cursors')
    page.locator('.shortcuts').get_by_role('button', name='Drives').click()
    drives = explorer.locator('[data-icon]').count()
    assert explorer.locator('h2').text_content() == 'Drives - File Explorer' and explorer.locator('.status').text_content() == f'{drives} items'
    page.locator('.taskbar [data-view=cursors]').click()
    front = lambda: page.locator('.window.active').evaluate_all('all => all.map(e => e.ariaLabel || e.getAttribute("aria-label"))')
    assert front() == ['Cursors']
    cursors.get_by_role('button', name='Close Cursors').click()
    assert front() == ['File Explorer']


def test_a_button_that_goes_up_unseen_ends_the_move(visit):
    page = visit()
    win = window(page, 'File Explorer')
    box = win.bounding_box()
    page.mouse.move(box['x'] + 300, box['y'] + 20)
    page.mouse.down()
    win.locator('.title').evaluate('e => e.dispatchEvent(new PointerEvent("pointermove", {bubbles: true, pointerId: 1, clientX: 9, clientY: 9, buttons: 0}))')
    page.mouse.move(box['x'] + 340, box['y'] + 60)
    assert win.bounding_box() == box


@pytest.mark.parametrize('width', [320, 390])
def test_the_desktop_by_touch(visit, width):
    page = visit(viewport=dict(width=width, height=700), has_touch=True, is_mobile=True)
    page.locator('.shortcuts').get_by_role('button', name='Programs').tap()
    chosen = window(page, 'File Explorer').locator('nav [aria-current]')
    assert chosen.text_content().startswith('Programs') and 0 <= chosen.bounding_box()['x'] <= width - 100
    window(page, 'File Explorer').locator('[data-icon=clock]').tap()
    sizes = window(page, 'Icon sizes')
    assert sizes.locator('select').input_value() == 'clock'
    desk, taskbar, filled = page.locator('#desk').bounding_box(), page.locator('.taskbar').bounding_box(), sizes.bounding_box()
    assert [round(filled[k] - desk[k]) for k in ('x', 'y', 'width')] == [0, 0, 0] and round(filled['y'] + filled['height']) == round(taskbar['y'])
    assert sizes.get_attribute('aria-description') is None
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    clock, bar = page.locator('.taskbar time').bounding_box(), page.locator('.taskbar > div').bounding_box()
    assert bar['x'] + bar['width'] <= clock['x'] and clock['x'] + clock['width'] <= width
    for button in sizes.locator('.title button:visible').all():
        assert min(button.bounding_box()['width'], button.bounding_box()['height']) >= 44
    sizes.get_by_role('button', name='Close Icon sizes').tap()
    assert sizes.count() == 0


def test_the_other_controls_by_touch(visit):
    page = visit(viewport=dict(width=390, height=844), has_touch=True, is_mobile=True)
    bar = page.locator('.taskbar')
    bar.get_by_role('button', name='Personalise').tap()
    look = window(page, 'Personalise')
    look.get_by_text('Tideglass', exact=True).tap()
    look.get_by_text('Dark', exact=True).tap()
    page.wait_for_function('document.querySelector(".wall").currentSrc.includes("/tideglass-dark")')
    look.get_by_role('button', name='Close Personalise').tap()
    bar.get_by_role('button', name='Cursors').tap()
    pads = window(page, 'Cursors')
    pads.get_by_text('Mac', exact=True).tap()
    wait = pads.locator('[data-role=wait]')
    wait.scroll_into_view_if_needed()
    wait.tap()
    assert wait.locator('img').evaluate('async i => { await i.decode(); return i.src }').endswith('/mac/wait.webp') and not page.locator('#moving').is_visible()
    pads.get_by_role('button', name='Close Cursors').tap()
    bar.get_by_role('button', name='Start').tap()
    start = window(page, 'Start')
    start.get_by_role('searchbox').tap()
    page.keyboard.type('sudoku')
    start.locator('[data-icon]').tap()
    assert window(page, 'Icon sizes').locator('select').input_value() == 'sudoku'


def test_the_pages_lead_to_each_other(visit, site):
    for name in ('index.html', 'assets.html', 'icons.html'):
        links = set(re.findall(r'href="([^"#?]+)', (site[0] / name).read_text()))
        assert {'./', 'assets.html', 'icons.html'} - {name.replace('index.html', './')} <= links, name
    assert '$' not in re.sub(r'\$\{', '', (ROOT / 'site/index.html').read_text().split('<script type="application/json"')[0])


def family_reads(folder):
    """The website as `live` in tools/family_sync.py of Impossible SDK reads it: the commit that the first page names, and every file against site.json."""
    named = re.search(r'https://github\.com/rizonesoft/ImpossibleBrand/commit/([0-9a-f]{7,40})', (folder / 'index.html').read_text())
    built = json.loads((folder / 'site.json').read_text())
    files = {str(name): str(digest) for name, digest in built['files'].items()}
    there = {path.relative_to(folder).as_posix(): sha256(path.read_bytes()).hexdigest() for path in folder.rglob('*') if path.is_file()}
    del there['site.json']
    return bool(named) and built['commit'] == named[1] and built['repository'] == 'rizonesoft/ImpossibleBrand' and files == there


def test_the_record_names_the_commit_and_every_file(site, tmp_path):
    assert family_reads(site[0]) and json.loads((site[0] / 'site.json').read_text())['commit'] == COMMIT
    assert COMMIT not in (site[0] / 'assets.html').read_text()
    small = tmp_path / 'small'
    small.mkdir()
    page = f'<a href="https://github.com/rizonesoft/ImpossibleBrand/commit/{COMMIT}">'
    for name, text in {'index.html': page, 'assets.html': 'list'}.items():
        (small / name).write_text(text)
    showcase.record(small, COMMIT)
    assert family_reads(small)
    for name, text in {'index.html': page.replace('Brand/', 'Fonts/'), 'assets.html': 'other', 'new.html': 'not in the record'}.items():
        old = (small / name).read_text() if (small / name).exists() else None
        (small / name).write_text(text)
        assert not family_reads(small), name
        (small / name).unlink() if old is None else (small / name).write_text(old)
    (small / 'assets.html').unlink()
    assert not family_reads(small)
    (small / 'assets.html').write_text('list')
    showcase.record(small, COMMIT[::-1])
    assert not family_reads(small)


@pytest.mark.parametrize('words', [['--commit', COMMIT], ['--out', 'OUT', '--commit', COMMIT[:12]], ['--out', 'OUT', '--commit', ''], ['--check', '--commit', COMMIT]])
def test_a_wrong_commit_is_refused_before_anything_is_written(tmp_path, capsys, words):
    with pytest.raises(SystemExit) as stop:
        showcase.main([str(tmp_path / 'out') if word == 'OUT' else word for word in words])
    assert stop.value.code == 2 and '--commit belongs to --out and is a full commit' in capsys.readouterr().err
    assert not list(tmp_path.iterdir())


def test_the_tracked_pages_name_no_commit_and_no_false_owner():
    for name in ('index.html', 'assets.html'):
        text = (ROOT / 'site' / name).read_text()
        assert '/commit/' not in text and 'Drawn in' not in text and 'new ones are drawn in the projects above' in text


def test_each_product_has_its_card(visit):
    family = {entry['name']: entry for entry in json.loads((ROOT / 'design/family.json').read_text())['links']}
    facts = {fact['name']: fact['line'] for fact in json.loads((ROOT / 'design/program-banners.json').read_text()).values()}
    names = [name for name, entry in family.items() if (ROOT / 'identity/programs' / entry['short'].lower() / 'png/icon-48.png').is_file()]
    assert {'Impossible Icons', 'Impossible Cursors', 'Impossible Wallpapers', 'Impossible Sounds'} <= set(names)
    for scale, source in ((1, 48), (2, 128)):
        page = visit(device_scale_factor=scale)
        cards = page.locator('main .family li')
        assert [card.locator('b').inner_text() for card in cards.all()] == names
        for name, card in zip(names, cards.all()):
            assert card.locator('a').count() == 1 and card.locator('a').get_attribute('href') == family[name]['address']
            assert card.locator('span').inner_text() == facts[name.removeprefix('Impossible ')]
            assert card.locator('img').evaluate('async e => { await e.decode(); return [new URL(e.currentSrc).pathname, e.getBoundingClientRect().width] }') == [
                f'/pack/identity/programs/{family[name]["short"].lower()}/png/icon-{source}.png', 48]
    tops = [card.bounding_box() for card in cards.all()]
    assert len({box['y'] for box in tops}) < len(tops) and tops[0]['y'] > page.locator('.counts').bounding_box()['y']
    asked = []
    page.route('https://**', lambda route: (asked.append(route.request.url), route.fulfill(body='there', content_type='text/html')))
    cards.first.locator('a').focus()
    page.keyboard.press('Enter')
    page.wait_for_url(family[names[0]]['address'])
    assert asked[0] == family[names[0]]['address']
    page.asked.clear()  # this one was meant to leave
    phone = visit(viewport=dict(width=390, height=844)).locator('main .family li')
    boxes = [card.bounding_box() for card in phone.all()]
    assert len({box['x'] for box in boxes}) == 1 and all(a['y'] + a['height'] <= b['y'] for a, b in zip(boxes, boxes[1:]))


@pytest.mark.parametrize('theme', ['light', 'dark'])
def test_the_text_of_each_product_can_be_read(visit, theme):
    page = visit(color_scheme=theme)
    texts = page.locator('main .family li :is(b, span)')
    assert texts.count() == 2 * page.locator('main .family li').count() > 0
    assert all(text.evaluate(CONTRAST) >= 4.5 for text in texts.all())


@pytest.mark.parametrize('name', showcase.PAGES)
def test_no_link_breaks_inside_a_word_and_no_logo_touches_its_card(visit, name):
    page = visit(name, viewport=dict(width=390, height=844))
    page.add_style_tag(content='li { content-visibility: visible !important }')
    assert page.locator('.take a').evaluate_all('all => all.filter(a => { return [...a.childNodes].some(n => { const r = document.createRange(); r.selectNodeContents(n); return n.nodeType === 3 && new Set([...r.getClientRects()].map(b => b.top)).size > 1 }) }).map(a => a.textContent)') == []
    close = page.locator('.identity .art').evaluate_all('all => all.filter(art => { const a = art.getBoundingClientRect(), i = art.querySelector("img").getBoundingClientRect(); return i.left - a.left < 13 || a.right - i.right < 13 }).map(art => art.closest("li").id)')
    assert close == []
