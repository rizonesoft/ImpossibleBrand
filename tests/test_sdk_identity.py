"""The identity of Impossible SDK stands here whole, under its own licence, and the pack and the website say so."""
from hashlib import sha256
import json
from pathlib import Path
import shutil

import pytest

from tools import pack, showcase

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'identity/sdk'
FILES = {'icon.ico', 'social-preview.png', *(f'{name}-{ground}.png' for name in ('badge', 'banner', 'wordmark') for ground in ('dark', 'light')),
         *(f'icon/{name}.svg' for name in ('glyph', 'icon', 'icon-16', 'icon-20', 'icon-24', 'icon-32')),
         *(f'png/icon-{size}.png' for size in (16, 20, 24, 32, 48, 64, 128, 256))}


def test_the_pictures_are_the_ones_that_came_from_the_sdk():
    """The record names the commit there. A later redraw is a new record."""
    record = json.loads((ROOT / 'docs/quality/sdk-identity.json').read_bytes())
    assert (record['repository'], record['folder'], len(record['commit'])) == ('rizonesoft/ImpossibleSDK', 'brand', 40)
    assert {p.relative_to(HOME).as_posix() for p in HOME.rglob('*') if p.is_file()} == FILES | {'LICENSE'}
    assert record['files'] == {name: sha256((HOME / name).read_bytes()).hexdigest() for name in FILES}


def test_the_pack_and_the_website_give_them_with_their_licence():
    notice = (HOME / 'LICENSE').read_text()
    assert notice.startswith('MIT License\n\nCopyright (c) 2026 Rizonesoft\n') and 'THE SOFTWARE IS PROVIDED "AS IS"' in notice
    found = {asset['source']: asset['licence'] for asset in showcase.assets() if asset['kind'] == 'identity'}
    theirs = {source for source in found if source.startswith('identity/sdk/')}
    assert theirs == {f'identity/sdk/{name}' for name in FILES}
    assert {found[source] for source in theirs} == {'identity/sdk/LICENSE'}
    assert {licence for source, licence in found.items() if source not in theirs} == {'LICENSE'}
    assert 'href="pack/identity/sdk/LICENSE"' in (ROOT / 'site/assets.html').read_text()


@pytest.mark.parametrize('change', ['none', 'changed', 'missing', 'one too many'])
def test_the_pack_knows_each_file(tmp_path, monkeypatch, change):
    """The inventory of the pack on a copy with the identity alone: no other art is read."""
    shutil.copytree(ROOT / 'identity', tmp_path / 'identity')
    shutil.copytree(ROOT / 'pack', tmp_path / 'pack')
    file = tmp_path / 'identity/sdk/badge-dark.png'
    if change == 'changed':
        shutil.copyfile(file.with_name('badge-light.png'), file)
    elif change == 'missing':
        file.unlink()
    elif change == 'one too many':
        shutil.copyfile(file, file.with_name('badge.png'))

    def look():
        wanted = {a['source']: a['sha256'] for a in json.loads((tmp_path / 'pack/manifest.json').read_bytes())['assets'] if a['kind'] == 'identity'}
        return wanted == {a['source']: a['sha256'] for a in pack.identities(tmp_path)}
    if change in ('none', 'changed'):
        assert look() == (change == 'none')
    else:
        with pytest.raises(ValueError, match='identity inventory mismatch'):
            look()
