"""The identity of Impossible SDK stands here whole, under its own licence, and the pack and the website say so."""
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess

import pytest

from tools import pack, showcase

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'identity/sdk'
IMPORT = 'f07410921dd8fe8d60955595ffa4b7baa87ec09a'  # the commit here that took them in
NOTICE = 'ed99af0449b8eb6a50c9990879188a1abf6010437c1ad907691e4ecf7a0169d6'  # of the whole LICENSE of the SDK
FILES = {'icon.ico', 'social-preview.png', *(f'{name}-{ground}.png' for name in ('badge', 'banner', 'wordmark') for ground in ('dark', 'light')),
         *(f'icon/{name}.svg' for name in ('glyph', 'icon', 'icon-16', 'icon-20', 'icon-24', 'icon-32')),
         *(f'png/icon-{size}.png' for size in (16, 20, 24, 32, 48, 64, 128, 256))}


def test_the_record_tells_what_came_from_the_sdk():
    """It is read against the commit that took the pictures in, so a later redraw leaves it true. What stands here now is in the manifest of the pack."""
    record = json.loads((ROOT / 'docs/quality/sdk-identity.json').read_bytes())
    assert (record['repository'], record['folder'], record['commit']) == ('rizonesoft/ImpossibleSDK', 'brand', 'cc977be4ee4aaee1918fed412086e5616e946d4e')
    assert {p.relative_to(HOME).as_posix() for p in HOME.rglob('*') if p.is_file()} == FILES | {'LICENSE'}
    taken = subprocess.run(['git', 'ls-tree', '-r', IMPORT, 'identity/sdk/'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    assert {line.split()[0] for line in taken} == {'100644'}
    blobs = {line.split('\t')[1].removeprefix('identity/sdk/'): line.split()[2] for line in taken}
    digests = {name: sha256(subprocess.run(['git', 'cat-file', 'blob', blob], cwd=ROOT, capture_output=True, check=True).stdout).hexdigest() for name, blob in blobs.items()}
    assert digests.pop('LICENSE') == NOTICE and digests == record['files']


def test_the_pack_and_the_website_give_them_with_their_licence():
    assert sha256((HOME / 'LICENSE').read_bytes()).hexdigest() == NOTICE
    found = {asset['source']: asset['licence'] for asset in showcase.assets() if asset['kind'] == 'identity'}
    theirs = {source for source in found if source.startswith('identity/sdk/')}
    assert theirs == {f'identity/sdk/{name}' for name in FILES}
    assert {found[source] for source in theirs} == {'identity/sdk/LICENSE'}
    assert {licence for source, licence in found.items() if source not in theirs} == {'LICENSE'}
    page = (ROOT / 'site/assets.html').read_text()
    cards = {file: licence for file, licence in re.findall(r'href="pack/(identity/[^"]+)"(?:(?!href=).)*href="pack/([^"]*LICENSE)"', page, re.S)}
    assert {file: cards.get(file) for file in found} == found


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
