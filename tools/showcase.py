#!/usr/bin/env python3
"""Make the website from the pack: python3 tools/showcase.py

  python3 tools/showcase.py               write site/index.html, the desktop, and site/assets.html, the list of every asset
  python3 tools/showcase.py --check       compare both with their sources and write nothing
  python3 tools/showcase.py --out FOLDER  write the whole website with a copy of the pack, as .github/workflows/pages.yml does

Every asset of pack/manifest.json has one card with one address. Nothing about an asset is typed here. The copies in
pack/ hold the bytes that the manifest names, checked while they are copied; smaller previews are made beside them.
"""
import argparse
import ctypes
import glob
from hashlib import sha256
from html import escape
import json
import os
from pathlib import Path
import re
import shutil
from string import Template
import sys
import tempfile

from PIL import Image

import gallery
import repository
import xcursor

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "tools" / "site"
KINDS = {"icon": "Icons", "cursor": "Cursors", "wallpaper": "Wallpapers", "identity": "Identity"}
THEMES = {"windows-11": "Windows 11", "mac": "Mac", "linux": "Adwaita"}
FOLDERS = {"folder": "Folders", "drive": "Drives", "file": "Files", "system": "System", "app": "Programs"}
PAGES = ("index.html", "assets.html")
TYPES = {".svg": "SVG", ".png": "PNG", ".jpg": "JPEG", ".ico": "Windows icon", ".html": "HTML"}


def words(name):
    text = re.sub(r"[-_/]+", " ", name.removeprefix("app_")).strip()
    return text[:1].upper() + text[1:]


def notice(source):
    """The licence of a file: the notice in the nearest folder above it that has one of its own, or else that of the pack."""
    return next((path.as_posix() for folder in Path(source).parents if (ROOT / (path := folder / "LICENSE")).is_file()), "LICENSE")


def assets():
    """The assets of the manifest in the order of the page, each with its title, address and licence."""
    manifest = json.loads((ROOT / "pack/manifest.json").read_bytes())
    records, _ = gallery.inventory()
    licences = {theme["name"]: theme["licence"] for theme in manifest["themes"]}
    found = []
    for item in manifest["assets"]:
        kind, theme = item["kind"], item.get("theme")
        if kind not in KINDS or (kind == "cursor") != (theme in THEMES):
            raise ValueError(f"{item['name']}: no place on the website for {kind} {theme or ''}")
        group = records[item["name"]]["category"] if kind == "icon" else theme or kind
        found.append(dict(item, group=group, title=records[item["name"]]["label"] if kind == "icon" else words(Path(item["name"].removeprefix("programs/")).with_suffix("").as_posix() if kind == "identity" else item["name"]),
                          address=re.sub(r"[^A-Za-z0-9_-]+", "-", "-".join(filter(None, (kind, theme, item["name"])))),
                          licence=licences.get(theme) or notice(item["source"])))
    order = [*FOLDERS, *THEMES, *KINDS]
    found.sort(key=lambda a: (list(KINDS).index(a["kind"]), order.index(a["group"]), a["name"]))
    if len({a["address"] for a in found}) != len(found):
        raise ValueError("two assets have one address")
    return found


def frames(asset, size=32):
    """The images of a cursor at one nominal size, with its click point and its times."""
    images = [f for f in xcursor.decode((ROOT / asset["source"]).read_bytes(), asset["source"]) if f.nominal == size]
    if not images:
        raise ValueError(f"{asset['source']}: no drawing of {size} pixels")
    return images


def preview(asset, size=48):
    """The path below pack/ of the picture that a card shows, and its width and height."""
    if asset["kind"] == "icon":
        return f"icons/color/{size}/{asset['name'].removeprefix('app_')}.png", size, size
    if asset["kind"] == "cursor":
        return f"previews/{asset['theme']}/{asset['name']}.png", 32, 32
    if asset["kind"] == "wallpaper":
        return f"previews/wallpapers/{asset['name']}.webp", 320, 180
    if asset["source"].endswith(".html"):
        return f"identity/{Path(asset['name']).stem}.png", 160, 25
    if asset["source"].endswith(".svg"):
        return asset["source"], 80, 80
    return f"previews/identity/{asset['name']}.webp", 160, 90


def card(asset):
    shown = preview(asset)
    dark = "dark" in Path(asset["name"]).stem
    ground = f'class="art{" night" if dark else ""}"'
    # loading stands before src: a copy of the picture takes its attributes in order, and would load at once otherwise.
    picture = f'<img loading="lazy" src="pack/{shown[0]}" width="{shown[1]}" height="{shown[2]}" alt="" decoding="async">'
    art = f"<div {ground}>{picture}</div>"
    if asset["kind"] == "icon":  # every size stands on the desktop, at the true pixels of the screen
        art = f'<a {ground} href="./?icon={asset["name"].removeprefix("app_")}" aria-label="Every size of {escape(asset["title"])}">{picture}</a>'
    if asset["kind"] in ("wallpaper", "identity"):  # a small copy opens its original, and an HTML source its picture, for that source asks another host for its font
        whole = shown[0] if asset["source"].endswith(".html") else asset["source"]
        art = f'<a {ground} href="pack/{whole}" aria-label="Open {escape(asset["title"])}">{picture}</a>'
    if asset["kind"] == "icon":
        stem = asset["name"].removeprefix("app_")
        links = [(f"icons/color/{n}/{stem}.png", str(n)) for n in asset["sizes"]]
        sizes = f'<p class="sizes links"><span>PNG</span> {" ".join(f"""<a href="pack/{path}" download aria-label="{escape(asset["title"])}, PNG of {n} pixels">{n}</a>""" for path, n in links)}</p>'
        drawn = [f"""<a href="pack/{variant["source"]}" download aria-label="{escape(asset["title"])}, SVG drawn for {n} pixels">{n}</a>""" for n, variant in asset["variants"].items()]
        if drawn:
            sizes += f'<p class="sizes links"><span>SVG</span> {" ".join(drawn)}</p>'
        kind = "SVG"
    elif asset["kind"] == "cursor":
        spot = frames(asset)
        moves = ", moving" if len(spot) > 1 else ""
        sizes = f'<p class="sizes">{asset["sizes"][0]} to {asset["sizes"][-1]} px{moves}, click at {spot[0].x}, {spot[0].y} of {spot[0].width}</p>'
        kind = "Xcursor"
    else:
        size = asset["sizes"]
        kind = TYPES[Path(asset["source"]).suffix]
        sizes = f'<p class="sizes">{" x ".join(map(str, size)) if kind != "Windows icon" else f"{size[0]} to {size[-1]} px"}{"" if not size else ", "}{kind}</p>'.replace('px, Windows icon', 'px')
    return (f'<li id="{asset["address"]}" class="{asset["kind"]}" data-kind="{asset["kind"]}" data-group="{asset["group"]}" tabindex="-1">'
            f'{art}<h3><a href="#{asset["address"]}">{escape(asset["title"])}</a></h3>'
            f'<code>{escape(asset["name"])}</code>{sizes}<p class="take"><a href="pack/{asset["source"]}" download>{kind}'
            f'<span class="hush"> of {escape(asset["title"])}</span></a> <a href="pack/{asset["licence"]}">Licence<span class="hush"> of {escape(asset["title"])}</span></a></p></li>')


def listing(found):
    parts = []
    for kind, heading in KINDS.items():
        groups = {}
        for asset in found:
            if asset["kind"] == kind:
                groups.setdefault(asset["group"], []).append(asset)
        for group, members in groups.items():
            title = f"{heading}: {(FOLDERS | THEMES)[group]}" if group in FOLDERS | THEMES else heading
            parts.append(f'<section aria-labelledby="{kind}-{group}-title"><h2 id="{kind}-{group}-title">{title} <span>{len(members)}</span></h2>'
                         f'<ul>{"".join(map(card, members))}</ul></section>')
    return "\n".join(parts)


def desktop(found):
    """What tools/site/desktop.js needs: the wallpapers, the icons in their folders and every cursor role with its click point."""
    icons, cursors, identity = {}, {}, []
    for asset in found:
        if asset["kind"] == "icon":
            icons.setdefault(asset["group"], []).append([asset["name"].removeprefix("app_"), asset["title"], asset["address"]])
        elif asset["kind"] == "cursor":
            first = frames(asset)
            cursors.setdefault(asset["theme"], {})[asset["name"]] = [first[0].x, first[0].y, len(first) > 1]
        elif asset["kind"] == "identity":
            identity.append([asset["name"], asset["address"], preview(asset)[0]])
    pairs = {}
    for asset in found:
        if asset["kind"] == "wallpaper":
            name, theme = asset["name"].rsplit("-", 1)
            pairs.setdefault(name, []).append(theme)
    if any(sorted(both) != ["dark", "light"] for both in pairs.values()):
        raise ValueError("a wallpaper has no pair")
    defaults = json.loads((ROOT / "defaults.json").read_bytes())
    first = defaults.get("wallpaper", "silk")
    return dict(wallpapers=sorted(pairs, key=lambda n: (n != first, n)), icons=icons, folders=FOLDERS, identity=identity, cursors=cursors,
                themes={t: THEMES[t] for t in THEMES if t in cursors}, sizes=list(gallery.SIZES))


def products():
    """The projects of the family that have their own icon here, each with the line of its banner."""
    facts = json.loads((ROOT / "design/program-banners.json").read_bytes())
    for project in repository.family(ROOT)[0]:
        name = project["short"].lower()
        if (ROOT / f"identity/programs/{name}/icon/icon.svg").is_file():
            yield project, name, facts[name]["line"]


def product_cards():
    return "\n".join(f'<li><a href="{escape(project["address"])}"><img src="pack/identity/programs/{name}/png/icon-48.png" srcset="pack/identity/programs/{name}/png/icon-128.png 2x" '
                     f'alt="" width="48" height="48"><b>{escape(project["name"])}</b><span>{escape(line)}</span></a></li>' for project, name, line in products())


def pages(found=None, commit=None):
    found = found or assets()
    read = lambda name: (SOURCES / name).read_text(encoding="utf-8")
    projects, programs = repository.family(ROOT)
    links = lambda entries: "\n".join(f'<a href="{e["address"]}">{escape(e["name"])}</a>' for e in entries)
    options = lambda names: "".join(f'<option value="{k}">{v}</option>' for k, v in names.items())
    total = f"{len(found):,}"
    counts = {kind: sum(a["kind"] == kind for a in found) for kind in KINDS}
    common = dict(css=read("site.css"), look=read("look.js").strip(), switch=read("switch.html"), total=total,
        family=links(projects), programs=links(programs), list_css=read("list.css"), list_js=read("list.js"),
        list=Template(read("list.html")).substitute(total=total, kinds=options(KINDS), themes=options(THEMES), sections=listing(found)))
    cards = re.findall(r'<li id="([^"]+)"', common["list"])
    if sorted(cards) != sorted(asset["address"] for asset in assets()):
        raise ValueError("the cards are not the assets of the manifest")
    data = json.dumps(desktop(found), separators=(",", ":")).replace("<", "\\u003c")
    home = f'https://github.com/{json.loads((ROOT / "design/repository.json").read_bytes())["repository"]}'
    common["made"] = f'The logo, the banners and the colours are made in <a href="{home}">rizonesoft/ImpossibleBrand</a>. The icons, cursors and wallpapers here are copies: new ones are drawn in the projects above. Each asset names its own licence.'
    return {
        "assets.html": Template(read("assets.html")).substitute(common),
        "index.html": Template(read("index.html")).substitute(common, desktop_css=read("desktop.css"), desktop_js=read("desktop.js"), data=data, products=product_cards(),
            commit=repository.commit_line(commit) if commit else "",
            counts="".join(f'<li><a href="assets.html?kind={k}"><b>{counts[k]}</b> {"logos and banners" if k == "identity" else v.lower()}</a></li>' for k, v in KINDS.items())),
    }


def still(image):
    b, g, r, a = Image.frombytes("RGBA", (image.width, image.height), image.pixels).split()
    premultiplied = Image.merge("RGBa", (r, g, b, a))
    return premultiplied.convert("RGBA")


def copy(folder, found):
    """The pack beside the pages: each file with the digest of the manifest, and the small previews."""
    def put(path, wanted=None):
        data = (ROOT / path).read_bytes()
        if wanted and sha256(data).hexdigest() != wanted:
            raise ValueError(f"{path} is not the file of the manifest")
        target = folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    def small(path, image, **options):
        target = folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        image.save(target, **options)
    for licence in {asset["licence"] for asset in found}:
        put(licence)
    for asset in found:
        put(asset["source"], asset["sha256"])
        if asset["kind"] == "icon":
            for size in asset["sizes"]:
                put(f"icons/color/{size}/{asset['name'].removeprefix('app_')}.png")
            for variant in asset["variants"].values():
                put(variant["source"], variant["sha256"])
        elif asset["kind"] == "cursor":
            images = [still(f) for f in frames(asset)]
            small(f"previews/{asset['theme']}/{asset['name']}.png", images[0])
            small(f"previews/{asset['theme']}/{asset['name']}-64.png", still(frames(asset, 64)[0]))
            if len(images) > 1:
                small(f"previews/{asset['theme']}/{asset['name']}.webp", images[0], save_all=True, append_images=images[1:],
                      duration=[f.delay for f in frames(asset)], loop=0, lossless=True)
        elif asset["kind"] == "wallpaper":
            with Image.open(ROOT / asset["source"]) as image:
                small(f"previews/wallpapers/{asset['name']}.webp", image.convert("RGB").resize((640, 360), Image.LANCZOS), quality=82)
                small(f"previews/wallpapers/{asset['name']}-1600.webp", image.convert("RGB").resize((1600, 900), Image.LANCZOS), quality=84)
                small(f"previews/wallpapers/{asset['name']}-2560.webp", image.convert("RGB"), quality=84)
        elif preview(asset)[0].startswith("previews/"):
            with Image.open(ROOT / asset["source"]) as image:
                image = image.convert("RGBA")
                image.thumbnail((640, 360), Image.LANCZOS)
                small(preview(asset)[0], image, quality=88)


def record(folder, commit):
    """site.json, in the form that Impossible SDK reads: the commit of the website and the digest of each of its files."""
    files = {path.relative_to(folder).as_posix(): sha256(path.read_bytes()).hexdigest() for path in sorted(folder.rglob("*")) if path.is_file()}
    name = json.loads((ROOT / "design/repository.json").read_bytes())["repository"]
    (folder / "site.json").write_text(json.dumps(dict(repository=name, commit=commit, files=files), separators=(",", ":")) + "\n", encoding="utf-8")


def publish(site, made):
    """Give the folder of the pages its new pages in one step. A whole new folder is written beside it, then both change
    their names at once, so whatever stops a run, the visible pages are all old or all new and each is whole."""
    drafts = site.parent / "build"
    for left in drafts.glob("site.*"):  # by a run that was killed
        shutil.rmtree(left)
    if all((site / name).is_file() and (site / name).read_bytes() == data for name, data in made.items()):
        return
    drafts.mkdir(exist_ok=True)
    site.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="site.", dir=drafts) as draft:
        whole = Path(draft) / "site"
        shutil.copytree(site, whole)
        for name, data in made.items():
            (whole / name).write_bytes(data)
        libc = ctypes.CDLL(None, use_errno=True)
        here, exchange = -100, 2  # AT_FDCWD and RENAME_EXCHANGE of renameat2(2)
        if libc.renameat2(here, os.fsencode(whole), here, os.fsencode(site), exchange):
            raise OSError(ctypes.get_errno(), f"{site} did not get its new pages: {os.strerror(ctypes.get_errno())}")


MARK = ".made-by-showcase"


def discard(draft):
    """Take away an unfinished folder in an order in which a stop at any point leaves it marked or empty, so that the next run knows it."""
    if (draft / "site").exists():
        shutil.rmtree(draft / "site")
    (draft / MARK).unlink(missing_ok=True)
    draft.rmdir()


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--commit", help="with --out: the full commit that the website is made from, for site.json and the first page")
    options = parser.parse_args(arguments)
    if options.commit is not None and (not options.out or not re.fullmatch("[0-9a-f]{40}", options.commit)):
        parser.error("--commit belongs to --out and is a full commit")
    found = assets()
    made = pages(found, options.commit)
    site = ROOT / "site"
    if options.check:
        old = [name for name, text in made.items() if not (site / name).is_file() or (site / name).read_text(encoding="utf-8") != text]
        if old:
            raise SystemExit(f"error: stale website: {', '.join(old)}; run python3 tools/showcase.py")
        return
    if options.out:
        unfinished = f".{options.out.name}.unfinished-"
        for left in options.out.parent.glob(f"{glob.escape(unfinished)}*"):  # by a run that was killed; a folder with files and without the mark is somebody's
            if re.fullmatch("[a-z0-9_]{8}", left.name.removeprefix(unfinished)) and left.is_dir() and not left.is_symlink() and ((left / MARK).is_file() or not any(left.iterdir())):
                discard(left)
        if options.out.exists():
            raise SystemExit(f"error: {options.out} exists")
        options.out.parent.mkdir(parents=True, exist_ok=True)
        draft = Path(tempfile.mkdtemp(prefix=unfinished, dir=options.out.parent))
        try:
            (draft / MARK).touch()
            whole = draft / "site"
            copy(whole / "pack", found)
            for page in site.glob("*.html"):
                shutil.copyfile(page, whole / page.name)
            for name, text in made.items():
                (whole / name).write_text(text, encoding="utf-8")
            if options.commit:
                record(whole, options.commit)
            whole.rename(options.out)  # the folder gets its name when it is whole
        finally:
            discard(draft)
        return
    publish(site, {name: text.encode() for name, text in made.items()})


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        sys.exit(f"error: {error}")
