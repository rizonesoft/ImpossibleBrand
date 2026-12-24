"""A new look of a saver comes from its website into its scene, the banners, the record and the pack, or nothing changes.

The command runs as a process of its own in a copy of this repository. Its website is a server of this computer."""
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from threading import Thread
import time

from PIL import Image
import pytest

from scripts import children
from tools import program_banners as banners, repo_drift as drift, repository

FACTS = json.loads(banners.FACTS.read_bytes())
SCENES = FACTS['screensavers']['scenes']
HOME = 'https://screensavers.impossibleos.co/'
KEPT = ('identity/programs', 'docs/quality/program-banners.json', 'design/program-banners.json', 'pack')
RUN = """import os, sys
from pathlib import Path
sys.path.insert(0, 'tools')
import program_banners as banners, repository
real, home, kill = repository.fetch, os.environ['SITE'], os.environ.get('KILL')
repository.MOST, repository.SECONDS = 1 << 20, 3
repository.fetch = lambda address: real(address.replace('https://screensavers.impossibleos.co/', home))
if kill == 'pack':
    banners.build_pack = lambda: os._exit(9)
elif kill:
    move, left = Path.replace, [int(kill)]
    def replace(self, target):
        move(self, target)
        if Path(target).parent.name == 'scenes':
            left[0] -= 1
            if not left[0]:
                os._exit(9)
    Path.replace = replace
sys.exit(banners.main(sys.argv[1:]))
"""
GREEN, MAGENTA, YELLOW, BLUE = (0, 200, 0), (200, 0, 200), (240, 240, 0), (0, 0, 220)


def jpeg(ground, corner=None, size=(960, 540), form='JPEG'):
    """A picture of one colour, with another in its left upper quarter."""
    image, out = Image.new('RGB', size, ground), io.BytesIO()
    if corner:
        image.paste(corner, (0, 0, size[0] // 2, size[1] // 2))
    image.save(out, form, quality=95)
    return out.getvalue()


@pytest.fixture(scope='module')
def copy(tmp_path_factory):
    root = tmp_path_factory.mktemp('copy') / 'Brand'
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=banners.art.ROOT, text=True).split('\0')
    for name in filter(None, names):
        source, target = banners.art.ROOT / name, root / name
        if source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    return root


def files(root):
    return {path: path.read_bytes() for name in KEPT for path in ([root / name] if (root / name).is_file() else (root / name).rglob('*')) if path.is_file()}


def written(root):
    """Which file stands at each path and when it was written, so that the same bytes written again are seen too."""
    return {path: (path.stat().st_ino, path.stat().st_mtime_ns) for path in files(root)}


class Site:
    """The website of Screensavers: the pictures of today by their own digest, until a test publishes others."""

    def __init__(self, root):
        self.root, self.asked, self.elsewhere = root, [], []
        self.answers = {}
        self.listed = {'repository': 'rizonesoft/Screensavers', 'commit': 'c' * 40, 'files': {}}
        for name, entry in SCENES.items():
            self.listed['files'][f'stills/{name}.jpg'] = banners.said(root / f'identity/programs/screensavers/scenes/{name}.png').split()[1]

    def publish(self, name, data, digest=None):
        self.answers[f'/stills/{name}.jpg'] = data
        self.listed['files'][f'stills/{name}.jpg'] = digest or sha256(data).hexdigest()

    def run(self, *arguments, kill=None):
        env = dict(os.environ, SITE=self.address) | ({'KILL': str(kill)} if kill else {})
        return children.run([sys.executable, '-c', RUN, *(arguments or ['--scenes'])], cwd=self.root, env=env, timeout=300)

    def checks(self):
        """What the two checks that need no website say, run side by side."""
        return children.run([sys.executable, '-c', """if 1:
            import subprocess, sys
            both = [subprocess.Popen([sys.executable, *command]) for command in (['tools/program_banners.py', '--check'], ['tools/pack.py', 'check'])]
            sys.exit(any([check.wait() for check in both]))"""], cwd=self.root, timeout=300)

    def current(self):
        done = self.checks()
        assert not done.returncode, done.stderr


@pytest.fixture
def site(copy):
    before = files(copy)
    made = Site(copy)

    def serve(log):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                log.append(self.path)
                answer = made.answers.get(self.path, json.dumps(made.listed).encode() if self.path == '/site.json' else 404)
                if isinstance(answer, int):
                    self.send_error(answer)
                    return
                self.send_response(302 if isinstance(answer, str) and answer.startswith('http') else 200)
                if isinstance(answer, str) and answer.startswith('http'):
                    self.send_header('Location', answer)
                self.end_headers()
                try:
                    if answer == 'slow':
                        for _ in range(100):
                            self.wfile.write(b'x')
                            self.wfile.flush()
                            time.sleep(.1)
                    elif answer == 'large':
                        self.wfile.write(b'x' * (2 << 20))
                    elif isinstance(answer, bytes):
                        self.wfile.write(answer)
                except OSError:  # the command hung up
                    pass

            def log_message(self, *_):
                pass
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        Thread(target=server.serve_forever, daemon=True).start()
        return server
    servers = serve(made.asked), serve(made.elsewhere)
    made.address = f'http://127.0.0.1:{servers[0].server_port}/'
    made.other = f'http://localhost:{servers[1].server_port}/'
    yield made
    for server in servers:
        server.shutdown()
        server.server_close()
    for path in set(files(copy)) - set(before):
        path.unlink()
    for path, data in before.items():
        if not path.is_file() or path.read_bytes() != data:
            path.write_bytes(data)


def block(path, colour):
    """Where a picture shows a colour, and how much of that place has it."""
    with Image.open(path) as image:
        channels = [c.point(lambda v, want=want: 255 * (abs(v - want) < 14)) for c, want in zip(image.convert('RGB').split(), colour)]
    both = channels[0]
    for channel in channels[1:]:
        both = Image.composite(channel, Image.new('L', both.size), both)
    box = both.getbbox()
    return box, box and both.crop(box).histogram()[255] / ((box[2] - box[0]) * (box[3] - box[1]))


def covers(path, colour):
    """Whether a scene is all of one colour. JPEG mixes the colours in the row of pixels beside another one."""
    (left, top, right, bottom), share = block(path, colour)
    return left <= 1 and top <= 1 and right >= 191 and bottom >= 107 and share > .98


def test_a_new_look_reaches_every_picture_the_record_and_the_pack(site):
    site.publish('drift', jpeg(GREEN))
    site.publish('glyphfall', jpeg(BLUE, YELLOW))
    before = files(site.root)
    done = site.run()
    assert not done.returncode, done.stderr
    assert done.stdout == 'new: screensavers/drift\nnew: screensavers/glyphfall\n'
    home = site.root / 'identity/programs/screensavers'
    assert {path.relative_to(home).as_posix() for path, data in files(site.root).items() if home in path.parents and before[path] != data} == {
        'banner-light.png', 'banner-dark.png', 'social-preview.png', 'scenes/drift.png', 'scenes/glyphfall.png'}
    assert covers(home / 'scenes/glyphfall.png', YELLOW)  # its left upper quarter alone
    for name, scale in (('banner-light.png', 2), ('banner-dark.png', 2), ('social-preview.png', 1)):
        (left, full), (right, whole) = block(home / name, GREEN), block(home / name, YELLOW)
        for box, share in ((left, full), (right, whole)):
            assert abs(box[2] - box[0] - 78 * scale) <= 2 and abs(box[3] - box[1] - 44 * scale) <= 2 and share > .97, (name, box, share)
        assert abs(right[0] - left[0] - 2 * 92 * scale) <= 2 and right[1] == left[1], name  # two places further on
    record = json.loads((site.root / 'docs/quality/program-banners.json').read_bytes())['screensavers']
    pack = {asset['source']: asset['sha256'] for asset in json.loads((site.root / 'pack/manifest.json').read_bytes())['assets']}
    for name in ('banner-dark.png', 'social-preview.png'):
        digest = sha256((home / name).read_bytes()).hexdigest()
        assert record['pictures'][name] == pack[f'identity/programs/screensavers/{name}'] == digest
    digest = sha256((home / 'scenes/drift.png').read_bytes()).hexdigest()
    assert record['sources']['identity/programs/screensavers/scenes/drift.png'] == digest
    site.current()
    after, asked = written(site.root), len(site.asked)
    assert not site.run().returncode and written(site.root) == after and site.asked[asked:] == ['/site.json']
    # The next publication goes the same way.
    site.publish('drift', jpeg(MAGENTA))
    assert site.run().stdout == 'new: screensavers/drift\n'
    assert block(home / 'banner-dark.png', GREEN)[0] is None and block(home / 'banner-dark.png', MAGENTA)[1] > .97


def test_a_scene_that_cannot_be_read_is_made_again(site):
    """Its text cannot say where it came from, so its picture is fetched, and the new file takes the place of the old one."""
    site.publish('drift', jpeg(GREEN))
    path = site.root / 'identity/programs/screensavers/scenes/drift.png'
    path.chmod(0)
    try:
        done = site.run()
        assert not done.returncode, done.stderr
        assert done.stdout == 'new: screensavers/drift\n' and covers(path, GREEN)
    finally:
        path.chmod(0o644)
    site.current()


@pytest.mark.parametrize('kill, left', [(1, 'one new, one old'), (2, 'both new'), ('pack', 'both new')])
def test_a_killed_run_leaves_whole_files_and_the_next_one_finishes(site, kill, left):
    site.publish('drift', jpeg(GREEN))
    site.publish('glyphfall', jpeg(BLUE, YELLOW))
    home, before = site.root / 'identity/programs/screensavers', files(site.root)
    names = set((site.root / 'identity').rglob('*'))
    assert site.run(kill=kill).returncode == 9
    new = [name for name in SCENES if (home / f'scenes/{name}.png').read_bytes() != before[home / f'scenes/{name}.png']]
    assert len(new) == (1 if left.startswith('one') else 2)
    for name in SCENES:
        assert banners.said(home / f'scenes/{name}.png').split()[1] in (site.listed['files'][f'stills/{name}.jpg'], banners.said(banners.PROGRAMS / f'screensavers/scenes/{name}.png').split()[1])
    assert site.checks().returncode, 'the stopped run was not named'
    assert set((site.root / 'identity').rglob('*')) == names, 'a file that nobody knows stands beside the art'
    done = site.run()
    assert not done.returncode, done.stderr
    site.current()


@pytest.mark.parametrize('answers, reason', [
    ({'/site.json': b'<html>'}, 'site.json: is not the list'),
    ({'/site.json': b'[]'}, 'site.json: is not the list'),
    ({'/site.json': b'{"repository": "rizonesoft/Other", "files": {}}'}, 'site.json: is not the list of rizonesoft/Screensavers'),
    ({'/site.json': b'{"repository": "rizonesoft/Screensavers", "files": {}}'}, 'names no digest for the scene silk'),
    ({'/site.json': 503}, '503'),
    ({'/site.json': 'large'}, 'sends more than'),
    ({'/site.json': 'slow'}, 'not whole after 3 seconds'),
    ({'/stills/glyphfall.jpg': jpeg(MAGENTA)}, 'the scene glyphfall, '),
    ({'/stills/glyphfall.jpg': 404}, 'the scene glyphfall, '),
    ({'/stills/glyphfall.jpg': 'large'}, 'the scene glyphfall, '),
    ({'/stills/glyphfall.jpg': 'slow'}, 'the scene glyphfall, '),
    ({'/stills/glyphfall.jpg': 'elsewhere'}, 'the scene glyphfall, '),
], ids=lambda value: '-'.join(f'{k[1:]}-{v if not isinstance(v, bytes) else len(v)}' for k, v in value.items()) if isinstance(value, dict) else '')
def test_what_is_not_the_published_picture_changes_nothing(site, answers, reason):
    site.publish('drift', jpeg(GREEN))  # the first of the two is right, and still it waits
    site.publish('glyphfall', jpeg(BLUE))
    site.answers |= {path: site.other + 'x' if answer == 'elsewhere' else answer for path, answer in answers.items()}
    before = files(site.root)
    done = site.run()
    assert done.returncode == 1 and reason in done.stderr and len(done.stderr.splitlines()) == 1, done.stderr
    assert files(site.root) == before and not site.elsewhere


@pytest.mark.parametrize('data, reason', [(jpeg(BLUE, size=(961, 540)), 'is 961 x 540, not 960 x 540'), (jpeg(BLUE, form='PNG'), 'cannot identify'), (jpeg(BLUE)[:900], '')])
def test_a_picture_of_another_kind_changes_nothing(site, data, reason):
    site.publish('drift', jpeg(GREEN))
    site.publish('glyphfall', data)
    before = files(site.root)
    done = site.run()
    assert done.returncode == 1 and 'the scene glyphfall, ' in done.stderr and reason in done.stderr, done.stderr
    assert files(site.root) == before


def test_a_changed_part_a_lost_and_a_broken_scene_are_cut_again(site):
    place, home = site.root / 'design/program-banners.json', site.root / 'identity/programs/screensavers/scenes'
    pictures = {name: jpeg(BLUE, YELLOW) for name in ('glyphfall', 'silk', 'aurora')}
    for name, data in pictures.items():
        site.publish(name, data)
    assert not site.run().returncode
    facts = json.loads(place.read_bytes())
    facts['screensavers']['scenes']['glyphfall']['part'] = [480, 270, 480, 270]
    place.write_text(json.dumps(facts))
    (home / 'silk.png').unlink()
    (home / 'aurora.png').write_bytes(b'broken')
    named = site.run('--check')
    assert named.returncode == 1 and 'unknown scene silk' in named.stderr
    (home / 'silk.png').write_bytes(b'')
    named = site.run('--check')
    assert named.returncode == 1 and 'screensavers/silk, screensavers/aurora, screensavers/glyphfall: not cut from' in named.stderr
    assert site.run('screensavers').returncode == 1  # nor are banners drawn from an old part
    (home / 'silk.png').unlink()
    done = site.run()
    assert done.stdout == 'new: screensavers/silk\nnew: screensavers/aurora\nnew: screensavers/glyphfall\n', done.stderr
    assert covers(home / 'glyphfall.png', BLUE)
    assert block(home / 'silk.png', YELLOW)[0] is not None
    site.current()


def broken(change):
    facts = json.loads(json.dumps(FACTS))
    change(facts['screensavers']['scenes'])
    return facts


@pytest.mark.parametrize('change, reason', [
    (lambda s: s.pop('drift'), 'the scene drift has no address'),
    (lambda s: s.clear(), 'screensavers: needs a name'),
    (lambda s: s.update(rain=s['drift']), 'no piece of the strip shows the scene rain'),
    (lambda s: s['drift'].pop('address'), 'the scene drift needs an address'),
    (lambda s: s['drift'].update(sha=1), 'the scene drift needs an address'),
    *[(lambda s, a=a: s['drift'].update(address=a), 'the scene drift is not one of') for a in (
        HOME + 'drift.jpg', HOME + 'stills/../drift.jpg', HOME.replace('https', 'http') + 'stills/drift.jpg', 'https://example.org/stills/drift.jpg', 'https://silk.impossibleos.co/stills/drift.jpg', 7)],
    *[(lambda s, p=p: s['clock'].update(part=p), 'of the scene clock is not inside') for p in (
        [1, 0, 960, 540], [-1, 0, 640, 360], [0, 0, 640, 361], [0, 0, 160, 90], [0, 0, 640], [0, 0, 640, 360.0], None, 7, 'abcd', {})],
])
def test_wrong_facts_of_a_scene_are_named(tmp_path, monkeypatch, change, reason):
    monkeypatch.setattr(banners, 'FACTS', tmp_path / 'facts.json')
    banners.FACTS.write_text(json.dumps(broken(change)))
    with pytest.raises(ValueError, match=reason):
        banners.programs()


def test_no_scene_is_left_out_and_no_name_is_a_path(tmp_path, monkeypatch):
    monkeypatch.setattr(banners, 'FACTS', tmp_path / 'facts.json')
    facts = broken(lambda _: None)
    del facts['screensavers']['scenes']
    banners.FACTS.write_text(json.dumps(facts))
    with pytest.raises(ValueError, match='the scene aurora has no address'):
        banners.programs()
    for name in ('/tmp/drift', '../drift', 'Drift'):
        facts = broken(lambda s, name=name: s.update({name: s.pop('drift')}))
        facts['screensavers']['strip'] = [[name if text == 'drift' else text, look] for text, look in facts['screensavers']['strip']]
        banners.FACTS.write_text(json.dumps(facts))
        with pytest.raises(ValueError, match='a scene has a name of small letters'):
            banners.programs(lost=True)


@pytest.mark.parametrize('case', ['equal', 'changed', 'silent', 'wrong'])
def test_the_drift_check_names_the_saver(monkeypatch, case):
    listed = {'repository': 'rizonesoft/Screensavers', 'files': {f'stills/{name}.jpg': banners.said(banners.PROGRAMS / f'screensavers/scenes/{name}.png').split()[1] for name in SCENES}}
    if case == 'changed':
        listed['files']['stills/drift.jpg'] = 'a' * 64

    def fetch(address):
        if address != HOME + 'site.json':
            raise AssertionError(address)
        if case == 'silent':
            raise repository.Silent('timed out')
        return b'[]' if case == 'wrong' else json.dumps(listed).encode()
    monkeypatch.setattr(repository, 'fetch', fetch)
    for name in ('assets', 'guides', 'made', 'outside', 'borrowed'):
        monkeypatch.setattr(drift, name, lambda: ())
    found = list(drift.everything())
    if case == 'equal':
        assert not found
        return
    (fault,) = found
    assert (fault.place, fault.repair) == {'changed': ('identity/programs/screensavers/scenes/drift.png', 'make'), 'silent': ('the pictures of the savers', 'wait'), 'wrong': (drift.SELF, 'person')}[case]  # a check that stopped closes no issue
    assert case != 'changed' or fault.text.endswith('(python3 tools/program_banners.py --scenes)')
