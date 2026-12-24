"""Regenerate the registry offline from committed refs, then consume it from Brand HEAD."""

import json
import shutil
import sys
import time

import pytest
from gitfixtures import (
    REPO,
    RULE_BRAND,
    RULE_OS,
    commit_files,
    git,
    run_probe,
    run_tree,
    sdk_generator,
)

PROGRAMS = [
    'Browser',
    'Calculator',
    'Calendar',
    'CharacterMap',
    'Chat',
    'Chess',
    'Clock',
    'Colophon',
    'ColorPicker',
    'Command',
    'Compare',
    'DiskMap',
    'FTP',
    'Heliograph',
    'IconEditor',
    'Imprint',
    'Magnifier',
    'Mail',
    'MediaPlayer',
    'Minesweeper',
    'Music',
    'NewsReader',
    'Nibble',
    'Notepad',
    'OnScreenKeyboard',
    'Paint',
    'Perihelion',
    'Photos',
    'RemoteDesktop',
    'Rename',
    'SSH',
    'Screensavers',
    'Solitaire',
    'SoundRecorder',
    'StickyNotes',
    'Stillframe',
    'Sudoku',
    'Weather',
    'WordPad',
    'Zip',
]


LOOKS = ('light', 'dark')


def record(name, kind='program'):
    repo = {'sdk': 'ImpossibleSDK', 'os': 'impossible-os'}.get(kind, name)
    return {
        'name': name,
        'remote': f'rizonesoft/{repo}',
        'kind': kind,
        'requests': 'docs/design/brand-requests.json' if kind == 'os' else 'brand.json',
        'art': {},
    }


def sibling(brand, name, kind='program', prompt=RULE_BRAND, app=None):
    folder = brand.parent / name
    git(brand, 'init', '-q', '-b', 'main', str(folder))
    git(folder, 'remote', 'add', 'origin', 'https://github.com/' + record(name, kind)['remote'] + '.git')
    files = {'docs/unattended-prompt.md': prompt}
    if kind == 'sdk':
        files['tools/new_app.py'] = sdk_generator(prompt)
    if kind == 'program':
        files['app.json'] = (
            json.dumps({'name': name, 'label': name, 'version': '0.0.0', 'tier': 1, 'opens': [], 'needs': []})
            if app is None
            else app
        )
    commit_files(folder, files)
    git(folder, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    return folder


@pytest.fixture
def brand(tmp_path):
    root = tmp_path / 'repos/Brand'
    root.mkdir(parents=True)
    git(root, 'init', '-q', '-b', 'main')
    for name in ('os_probe', 'consumers', 'reconcile', 'reconcile_paths', 'sdk_manifest'):
        (root / 'tools').mkdir(exist_ok=True)
        shutil.copy2(REPO / f'tools/{name}.py', root / 'tools')
    commit_files(root, {'README.md': 'Brand'})
    sibling(root, 'OS', 'os')
    sibling(root, 'SDK', 'sdk')
    return root


def refresh(root, error=None):
    code, out, err = run_tree([sys.executable, '-B', 'tools/consumers.py', 'refresh'], cwd=root)
    assert code == int(bool(error)) and 'Traceback' not in err, (out, err)
    if error:
        assert error in err, err
    return (root / 'consumers.json').read_bytes()


def expected(names):
    entries = [record('OS', 'os'), record('SDK', 'sdk'), *map(record, names)]
    return {'schema': 1, 'consumers': sorted(entries, key=lambda item: item['name'])}


def test_membership(brand):
    assert len(PROGRAMS) == 40
    for name in PROGRAMS:
        sibling(brand, name)
    (brand.parent / 'Browser/app.json').unlink()
    extra = sibling(brand, 'Unpublished', 'other')
    (extra / 'app.json').write_text('{}')
    data = refresh(brand)
    assert json.loads(data) == expected(PROGRAMS)
    assert refresh(brand) == data
    commit_files(brand, {})
    assert run_probe(brand, 'app-pulls')[0] == run_probe(brand, 'sdk-pulls')[0] == 0
    sibling(brand, 'NewApp', prompt=RULE_OS)
    new = refresh(brand)
    assert json.loads(new) == expected([*PROGRAMS, 'NewApp'])
    assert refresh(brand) == new
    assert run_probe(brand, 'app-pulls')[0] == 0
    commit_files(brand, {})
    code, message = run_probe(brand, 'app-pulls')
    assert code == 1 and 'NewApp (' in message
    (brand / 'consumers.json').unlink()
    assert refresh(brand) == new


def test_committed_inventory():
    check_inventory(json.loads((REPO / 'consumers.json').read_bytes()))


def check_inventory(data):
    assert list(data) == ['schema', 'consumers'] and data['schema'] == 1
    names = [entry['name'] for entry in data['consumers']]
    programs = [entry for entry in data['consumers'] if entry['kind'] == 'program']
    assert {'fonts', 'fontmanager'}.isdisjoint(entry['name'].lower() for entry in programs)
    retired = {'rizonesoft/fonts', 'rizonesoft/impossiblefonts', 'rizonesoft/fontmanager'}
    assert retired.isdisjoint(entry['remote'].lower() for entry in data['consumers'])
    assert names == sorted(names) and len(names) == len({name.lower() for name in names})
    assert len({entry['remote'].lower() for entry in data['consumers']}) == len(names)
    for kind in ('os', 'sdk'):
        entry, = [row for row in data['consumers'] if row['kind'] == kind]
        assert entry | {'art': {}} == record(entry['name'], kind)
    assert all(record(name) in [entry | {'art': {}} for entry in programs] for name in PROGRAMS)
    owners = {'rizonesoft/Impossible' + name for name in ('Brand', 'Icons', 'Cursors', 'Wallpapers')}
    assert all(set(entry['art']) <= {'icons', 'cursors', 'wallpapers'} and set(entry['art'].values()) <= owners | {None} for entry in data['consumers'])


@pytest.mark.parametrize('name', ['OS', 'SDK', 'Browser'])
def test_missing(brand, name):
    sibling(brand, 'Browser')
    before = refresh(brand)
    commit_files(brand, {})
    (brand.parent / name).rename(brand.parent.parent / name)
    assert refresh(brand, name) == before


def test_bad_source(brand):
    before = refresh(brand)
    app = sibling(brand, 'Broken', app='{')
    assert refresh(brand, 'Broken') == before
    git(app, 'update-ref', '-d', 'refs/remotes/origin/main')
    assert refresh(brand, 'Broken') == before


def test_duplicate(brand):
    app = sibling(brand, 'Browser')
    before = refresh(brand)
    shutil.copytree(app, brand.parent / 'Copy')
    assert refresh(brand, 'duplicate') == before


def test_replacement(brand, monkeypatch):
    import consumers

    before = refresh(brand)
    sibling(brand, 'Browser')

    def refuse(*args):
        raise OSError('replacement refused')

    monkeypatch.setattr(consumers.reconcile, 'rename_atomic', refuse)
    with pytest.raises(OSError, match='replacement refused'):
        consumers.refresh(brand)
    assert (brand / 'consumers.json').read_bytes() == before


@pytest.mark.parametrize('name', ['OS', 'SDK'])
def test_missing_ref(brand, name):
    before = refresh(brand)
    git(brand.parent / name, 'update-ref', '-d', 'refs/remotes/origin/main')
    assert refresh(brand, name) == before


def test_wrong_host(brand):
    before = refresh(brand)
    git(brand.parent / 'OS', 'remote', 'set-url', 'origin', 'https://example.invalid/rizonesoft/impossible-os')
    assert refresh(brand, 'OS') == before


def test_linked_program(brand):
    app = sibling(brand, 'Browser')
    before = refresh(brand)
    git(app, 'worktree', 'add', '--detach', str(brand.parent / 'lane'))
    try:
        assert refresh(brand) == before
    finally:
        git(app, 'worktree', 'remove', str(brand.parent / 'lane'))


def test_missing_checkout_without_working_registry(brand):
    sibling(brand, 'Browser')
    refresh(brand)
    commit_files(brand, {})
    (brand / 'consumers.json').unlink()
    (brand.parent / 'Browser').rename(brand.parent.parent / 'Browser')
    code, _, err = run_tree([sys.executable, 'tools/consumers.py', 'refresh'], cwd=brand)
    assert code == 1 and 'Browser' in err and not (brand / 'consumers.json').exists()


def test_unrelated(brand):
    before = refresh(brand)
    git(brand, 'init', '-q', str(brand.parent / 'Scratch'))
    assert refresh(brand) == before


def test_case(brand):
    app = sibling(brand, 'Browser')
    before = refresh(brand)
    git(app, 'remote', 'set-url', 'origin', 'git@github.com:rizonesoft/browser.git')
    assert refresh(brand) == before


@pytest.mark.parametrize('existing', [True, False])
def test_os_name(brand, existing):
    if existing:
        for name in PROGRAMS:
            sibling(brand, name)
        assert json.loads(refresh(brand)) == expected(PROGRAMS)
        commit_files(brand, {})
    path = brand.parent / 'impossible-os'
    (brand.parent / 'OS').rename(path)
    (brand / '.conclave').mkdir()
    (brand / '.conclave/local.toml').write_text(f'[paths]\nimpossible_os = "{path}"\n')
    data = refresh(brand)
    entries = json.loads(data)['consumers']
    wanted = expected(PROGRAMS if existing else [])['consumers']
    wanted.remove(record('OS', 'os'))
    wanted.append(record('impossible-os', 'os'))
    assert entries == sorted(wanted, key=lambda row: row['name'])
    if existing:
        check_inventory(json.loads(data))
    assert refresh(brand) == data
    path.rename(brand.parent.parent / 'absent')
    assert refresh(brand, 'impossible_os') == data
    (entry,) = [row for row in entries if row['kind'] == 'os']
    assert entry == record('impossible-os', 'os')


@pytest.mark.parametrize(
    'content,reason',
    [(' ' * 1048577, 'too large'), ('{"name":"Broken","label":"Broken"}', 'invalid app.json')],
    ids=['oversize', 'incomplete'],
)
def test_limits(brand, content, reason):
    before = refresh(brand)
    sibling(brand, 'Broken', app=content)
    assert refresh(brand, reason) == before


@pytest.mark.parametrize('name,repository', [
    ('Fonts', 'Fonts'), ('Fonts', 'ImpossibleFonts'), ('FontManager', 'FontManager'),
    ('OldCheckout', 'Fonts'), ('OldCheckout', 'IMPOSSIBLEFONTS'), ('OldCheckout', 'FontManager'),
    ('Fonts', 'FontsArchive'), ('FontManager', 'OldManager'),
])
def test_retired_programs(brand, name, repository):
    sibling(brand, 'Browser')
    before = refresh(brand)
    commit_files(brand, {})
    stale = sibling(brand, name)
    git(stale, 'remote', 'set-url', 'origin', f'git@github.com:rizonesoft/{repository}.git')
    assert refresh(brand) == before


def owned(root, name, art):
    """The row that has another owner of its art than the fixture gives it."""
    return next(entry['art'] for entry in json.loads(refresh(root))['consumers'] if entry['name'] == name) == art


def on_main(folder, files):
    if files:
        commit_files(folder, files)
    git(folder, 'update-ref', 'refs/remotes/origin/main', 'HEAD')


@pytest.mark.parametrize('text, owner', [
    ("The program's icon, copied from Impossible Brand (`app.png`). Change it there.", 'Brand'),
    ("The program's icon, copied from [Impossible Icons](https://github.com/rizonesoft/ImpossibleIcons) (`icons/color/256/app.png`).", 'Icons'),
    ("The program's icon, `icon-256.png` and `icon-64.png`, copied from [Impossible Icons](https://github.com/rizonesoft/ImpossibleIcons).", 'Icons'),
    ("The program's icon, copied from [rizonesoft/ImpossibleIcons](https://github.com/rizonesoft/ImpossibleIcons).\n\nThe banners are copied from [Impossible Brand](https://a.example).", 'Icons'),
    ('The banners are copied from Impossible Brand.', None),
    ('The icon is local. The banner is copied from Impossible Brand.', None),
    ('The icon is local, and the banner is copied from Impossible Brand.', None),
    ("The program's icon,\ncopied from\nImpossible Icons.", 'Icons'),
    ('The iconic frame is copied from Impossible Brand.', None),
    (None, None),
])
def test_the_owner_of_an_icon_is_the_one_that_its_text_names(brand, text, owner):
    app = sibling(brand, 'Browser')
    files = {} if text is None else {'identity/README.md': '# Identity\n\n' + text}
    on_main(app, files)
    assert owned(brand, 'Browser', {})  # a program without an icon takes none
    on_main(app, {'identity/icon-64.png': 'icon'})
    assert owned(brand, 'Browser', {'icons': owner and f'rizonesoft/Impossible{owner}'})


def test_a_program_that_switches_gets_its_new_owner(brand):
    app = sibling(brand, 'Browser')
    on_main(app, {'identity/icon-256.png': 'icon', 'identity/README.md': 'The icon, copied from Impossible Brand.'})
    assert owned(brand, 'Browser', {'icons': 'rizonesoft/ImpossibleBrand'})
    commit_files(brand, {})
    on_main(app, {'identity/README.md': 'The icon, copied from Impossible Icons.'})
    after = refresh(brand)
    assert owned(brand, 'Browser', {'icons': 'rizonesoft/ImpossibleIcons'}) and refresh(brand) == after
    for key, value in dict(remote='rizonesoft/Another', kind='sdk', requests='elsewhere.json').items():
        rows = json.loads(after)
        next(row for row in rows['consumers'] if row['name'] == 'Browser')[key] = value
        (brand / 'consumers.json').write_text(json.dumps(rows))
        commit_files(brand, {})
        refresh(brand, 'missing or changed consumer')


def test_each_kind_of_the_os_has_its_own_source(brand):
    place = brand.parent / 'OS'
    ours = dict.fromkeys(('icons', 'cursors', 'wallpapers'), 'rizonesoft/ImpossibleBrand')
    on_main(place, {'resources/cursors/arrow': 'x'})
    assert owned(brand, 'OS', {'cursors': 'rizonesoft/ImpossibleBrand'})
    on_main(place, {'resources/icons/color/a.png': 'x', 'resources/backgrounds/a.jpg': 'x'})
    assert owned(brand, 'OS', ours)
    source = lambda name, commit: {'repository': name, 'kind': 'art', 'commit': commit}
    on_main(place, {'todo/imports.json': json.dumps({'sources': {
        'impossible-icons': source('ImpossibleIcons', 'a' * 40), 'impossible-cursors': source('ImpossibleCursors', None), 'impossible-sounds': source('ImpossibleSounds', 'b' * 40)}})})
    assert owned(brand, 'OS', ours | {'icons': 'rizonesoft/ImpossibleIcons'})
    on_main(place, {'todo/imports.json': json.dumps({'sources': {
        f'impossible-{kind}': source('Impossible' + kind.title(), 'a' * 40) for kind in ours}})})
    assert owned(brand, 'OS', {kind: 'rizonesoft/Impossible' + kind.title() for kind in ours})


@pytest.mark.parametrize('name, path, text', [
    ('OS', 'todo/imports.json', '{"sources": []}'), ('OS', 'todo/imports.json', '{"sources": {"impossible-icons": null}}'), ('OS', 'todo/imports.json', '{"sources": {"impossible-icons": {"commit": "main", "repository": "ImpossibleIcons"}}}'),
    ('OS', 'todo/imports.json', json.dumps({'sources': {'impossible-icons': {'commit': 'a' * 40, 'repository': ''}}})), ('Browser', 'identity/icon-64.png', None),
    ('Browser', 'identity/icon-256.png', b'x' * (1024 * 1024 + 1)), ('Browser', 'identity/icon-64.png', b'x' * (1024 * 1024 + 1)), ('Browser', 'identity/icon-256.png', 'lost'),
   
    ('OS', 'resources/icons', None), ('OS', 'todo/imports.json', '{'), ('OS', 'todo/imports.json', '[]'), ('OS', 'todo/imports.json', '{"sources": {"impossible-icons": {"commit": "a"}}}'),
    ('OS', 'todo/imports.json', '{"sources": {}}' + ' ' * 1024 * 1024), ('Browser', 'identity/README.md', b'\xff icon'), ('Browser', 'identity/README.md', None), ('Browser', 'identity/README.md', 'lost'),
], ids=['a-list', 'a-null', 'no-commit', 'no-name', 'a-linked-icon', 'a-large-icon', 'a-large-small-icon', 'a-lost-icon', 'a-linked-folder', 'no-json', 'no-object', 'no-repository', 'too-large', 'no-utf-8', 'a-link', 'lost'])
def test_what_cannot_be_read_is_never_an_absence(brand, name, path, text):
    folder = sibling(brand, 'Browser').parent / name
    on_main(folder, {'identity/icon-64.png': 'icon', 'resources/cursors/a': 'x', path if '.' in path else path + '/a': 'The icon, copied from Impossible Brand.' if name == 'Browser' else '{"sources": {}}'})
    before = refresh(brand)
    if text == 'lost':  # as in a partial clone
        oid = git(folder, 'rev-parse', f'HEAD:{path}').strip()
        (folder / '.git/objects' / oid[:2] / oid[2:]).unlink()
    else:
        shutil.rmtree(folder / path) if (folder / path).is_dir() else (folder / path).unlink()
        if text is None:
            (folder / path).symlink_to('elsewhere')
        else:
            (folder / path).write_bytes(text if isinstance(text, bytes) else text.encode())
        git(folder, 'add', '-A')
        git(folder, 'commit', '-q', '-m', 'broken')
        on_main(folder, {})
    code, _, err = run_tree([sys.executable, '-B', 'tools/consumers.py', 'refresh'], cwd=brand)
    assert code == 1 and name in err and path in err and 'Traceback' not in err, err
    assert (brand / 'consumers.json').read_bytes() == before


def test_refresh_names_who_still_takes_art_from_here(brand):
    def said():
        code, out, err = run_tree([sys.executable, '-B', 'tools/consumers.py', 'refresh'], cwd=brand)
        assert (code, err) == (0, '')
        return out
    text = 'The icon, copied from Impossible {}.'.format
    for name, words in dict(Browser=text('Icons'), Chess=text('Brand'), Mail='', Zip=None).items():
        on_main(sibling(brand, name), {} if words is None else {'identity/icon-64.png': 'icon', 'identity/README.md': words})
    on_main(brand.parent / 'OS', {'resources/cursors/arrow': 'x', 'resources/backgrounds/a.jpg': 'x'})
    lines = 'consumers.json: 6 consumers\nChess: icons still from Impossible Brand\nMail: icons names no source\nOS: cursors, wallpapers still from Impossible Brand\n'
    assert said() == lines and said() == lines
    for name in ('Chess', 'Mail'):
        on_main(brand.parent / name, {'identity/README.md': text('Icons')})
    pins = {f'impossible-{kind}': {'repository': 'Impossible' + kind.title(), 'commit': 'a' * 40} for kind in ('cursors', 'wallpapers')}
    on_main(brand.parent / 'OS', {'todo/imports.json': json.dumps({'sources': pins})})
    done = 'consumers.json: 6 consumers\nnobody takes icons, cursors or wallpapers from Impossible Brand\n'
    assert said() == done and said() == done


def test_a_key_that_is_newer_than_the_rules_here_is_no_fault(brand):
    sibling(brand, 'Browser', app=json.dumps({'name': 'Browser', 'label': 'Browser', 'version': '0.0.0', 'tier': 1, 'opens': [], 'needs': [], 'limits': {}, 'page': {}}))
    assert json.loads(refresh(brand)) == expected(['Browser'])


@pytest.fixture
def art(tmp_path, monkeypatch):
    """Brand and two programs, each with a remote, as real Git repositories."""
    import consumers

    def repository(name, files):
        git(tmp_path, 'init', '-q', '--bare', '-b', 'main', f'{name}.git')
        folder = tmp_path / name
        git(tmp_path, 'init', '-q', '-b', 'main', name)
        git(folder, 'remote', 'add', 'origin', str(tmp_path / f'{name}.git'))
        push(folder, files)
        return folder

    def push(folder, files):
        commit_files(folder, files)
        git(folder, 'push', '-q', 'origin', 'HEAD:main')
        git(folder, 'fetch', '-q', 'origin', '+main:refs/remotes/origin/main')
        return git(folder, 'rev-parse', 'HEAD').strip()
    monkeypatch.setattr(consumers.probe, 'consumer_checkout', lambda root, entry: ((root.parent / entry['name'], ''), None) if (root.parent / entry['name']).is_dir() else (None, 'no checkout'))
    names = ['Chess', 'Sudoku']
    brand = repository('Brand', {'consumers.json': json.dumps(expected(names))} | {f'identity/programs/{name.lower()}/banner-{look}.png': f'old {look} {name}' for look in LOOKS for name in names})
    for name in names:
        repository(name, {f'identity/banner-{look}.png': f'old {look} {name}' for look in LOOKS} | {'helio.conf': f'project: impossible\nlane: {name.lower()}\n'})
    return brand, push, lambda **options: consumers.report(brand, **options)
def test_a_copy_is_in_step_behind_changed_missing_or_not_taken(art, capsys):
    brand, push, report = art
    old = git(brand, 'rev-parse', 'HEAD').strip()
    assert report() == 0 and capsys.readouterr().out == 'every copy that a program took is in step\n'
    push(brand, {'identity/programs/chess/banner-light.png': 'new light Chess', 'identity/programs/sudoku/social-preview.png': 'picture'})
    assert report() == 1
    assert capsys.readouterr().out.splitlines() == [f'behind: Chess identity/banner-light.png from {old[:8]}', 'not taken yet: Sudoku identity/social-preview.png identity/programs/sudoku/social-preview.png']
    push(brand.parent / 'Chess', {'identity/banner-light.png': 'new light Chess'})
    assert report() == 0
    push(brand.parent / 'Chess', {'identity/banner-light.png': 'its own'})
    git(brand.parent / 'Sudoku', 'rm', '-q', 'identity/banner-dark.png')
    push(brand.parent / 'Sudoku', {'other': ''})
    capsys.readouterr()
    assert report() == 1
    said = capsys.readouterr().out
    assert 'changed there: Chess identity/banner-light.png identity/programs/chess/banner-light.png' in said and 'missing: Sudoku identity/banner-dark.png' in said


def test_an_old_main_and_a_missing_program_are_not_called_in_step(art, capsys):
    brand, push, report = art
    chess = brand.parent / 'Chess'
    before = git(chess, 'rev-parse', 'refs/remotes/origin/main').strip()
    push(chess, {'other': ''})
    git(chess, 'update-ref', 'refs/remotes/origin/main', before)
    shutil.rmtree(brand.parent / 'Sudoku')
    assert report() == 3
    assert capsys.readouterr().out.splitlines() == ['unreachable: Chess identity its origin/main is not the newest commit, run git fetch there', 'unreachable: Sudoku identity no checkout']
    assert git(chess, 'rev-parse', 'refs/remotes/origin/main').strip() == before
    push(brand, {'identity/programs/chess/banner-light.png': 'new'})
    git(chess, 'fetch', '-q', 'origin', '+main:refs/remotes/origin/main')
    assert report() == 1


def test_each_program_that_is_behind_is_asked_once_for_one_drawing(art, capsys, monkeypatch, tmp_path):
    brand, push, report = art
    store = tmp_path / 'asked'
    store.mkdir()
    helio = tmp_path / 'bin/helio'
    helio.parent.mkdir()
    # As the real one: a message with a key that was sent before is dropped, and that is no failure.
    helio.write_text(f"""#!{sys.executable}
import pathlib, sys
key = sys.argv[sys.argv.index('--key') + 1]
if (pathlib.Path({str(store)!r}) / 'stop').exists() and 'sudoku' in key: sys.exit('no store')
path = pathlib.Path({str(store)!r}) / key
if not path.exists(): path.write_text(sys.argv[4] + chr(10) + sys.argv[5] + chr(10) + sys.stdin.read())
""")
    helio.chmod(0o755)
    monkeypatch.setenv('PATH', f"{helio.parent}:{__import__('os').environ['PATH']}")
    target = push(brand, {'identity/programs/chess/banner-light.png': 'new', 'identity/programs/sudoku/banner-light.png': 'new'})
    (store / 'stop').touch()
    assert report(asking=True) == 1 and 'Sudoku: not asked: no store' in capsys.readouterr().out
    (store / 'stop').unlink()
    report(asking=True)
    first = {path.name: path.read_text() for path in store.iterdir()}
    assert {key.rsplit('-', 1)[0] for key in first} == {f'art-chess-{target}', f'art-sudoku-{target}'} and len(first) == 2
    for key, text in first.items():
        name = key.split('-')[1]
        assert 'icon' not in text.lower() and text.startswith(f'impossible/{name}\nYour banners were drawn again\n') and f'at {target}' in text and [line for line in text.splitlines() if line.startswith('- ')] == [f'- identity/programs/{name}/banner-light.png to identity/banner-light.png']
    # Another file that falls behind the same commit is a request of its own.
    with monkeypatch.context() as other:
        other.setattr(sys.modules['consumers'], 'behind', lambda root: [(dict(name='Chess'), f'banner-{look}.png', 'behind', target) for look in LOOKS])
        report(asking=True)
    (more,) = {path.name for path in store.iterdir()} - set(first)
    assert more.startswith(f'art-chess-{target}-') and 'identity/banner-dark.png' in (store / more).read_text()
    (store / more).unlink()
    newer = push(brand, {'identity/programs/chess/banner-light.png': 'newer'})
    push(brand.parent / 'Sudoku', {'helio.conf': 'project: impossible\n'})
    report(asking=True)
    (key,) = {path.name for path in store.iterdir()} - set(first)
    assert key.startswith(f'art-chess-{newer}-')
    assert 'Sudoku: no lane in helio.conf' in capsys.readouterr().out


def test_one_program_that_does_not_answer_hides_no_other(art, capsys, monkeypatch):
    brand, push, report = art
    push(brand, {'identity/programs/sudoku/banner-light.png': 'new'})
    probe, real = sys.modules['consumers'].probe, sys.modules['consumers'].probe.run_git

    def slow(args, folder, *rest, **more):
        if args[0] == 'ls-remote' and folder.name == slow.name:
            raise probe.NotMet('git fetch failed: timeout')
        return real(args, folder, *rest, **more)
    monkeypatch.setattr(probe, 'run_git', slow)
    slow.name = 'Chess'
    assert report() == 1
    said = capsys.readouterr().out
    assert 'unreachable: Chess identity its remote does not answer' in said and 'behind: Sudoku identity/banner-light.png' in said
    slow.name = 'Brand'
    assert report() == 3 and capsys.readouterr().out == 'unreachable: Brand origin/main its remote does not answer\n'


def test_an_older_icon_is_the_matter_of_impossible_icons(art, capsys):
    brand, push, report = art
    push(brand, {'icons/color/64/chess.png': 'new'})
    push(brand.parent / 'Chess', {'identity/icon-64.png': 'old'})
    assert report(asking=True) == 0 and capsys.readouterr().out == 'every copy that a program took is in step\n'


def test_a_long_text_takes_no_long_time():
    from consumers import icon_source

    started = time.monotonic()
    assert icon_source('icon ' * 200_000) is None and icon_source('icon copied from ' * 60_000) is None
    assert time.monotonic() - started < 5


def test_a_lane_that_cannot_be_read_hides_no_other(art, capsys, tmp_path, monkeypatch):
    brand, push, report = art
    helio = tmp_path / 'bin/helio'
    helio.parent.mkdir()
    helio.write_text('#!/bin/sh\ncat > /dev/null\n')
    helio.chmod(0o755)
    monkeypatch.setenv('PATH', f"{helio.parent}:{__import__('os').environ['PATH']}")
    push(brand, {f'identity/programs/{name}/banner-light.png': 'new' for name in ('chess', 'sudoku')})
    (brand.parent / 'Chess/helio.conf').write_bytes(b'project: \xff\n')
    git(brand.parent / 'Chess', 'add', '-A')
    push(brand.parent / 'Chess', {'other': ''})
    assert report(asking=True) == 1
    said = capsys.readouterr().out
    assert 'Chess: not asked: helio.conf cannot be read' in said and 'Sudoku: asked' in said
