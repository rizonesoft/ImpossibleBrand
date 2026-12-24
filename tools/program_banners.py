#!/usr/bin/env python3
"""Draw the README banners of the programs: python3 tools/program_banners.py [program ...]

design/program-banners.json holds the facts of each program: its name, one line, its approved icon and a strip of pieces from
its own design. A program without an icon in icons/apps keeps one beside its banners, and its sizes are drawn too.
For each this writes identity/programs/<program>/banner-light.png, banner-dark.png and social-preview.png, in the style and
with the renderer of tools/identity.py. docs/quality/program-banners.json keeps the hash of every picture and of all it was
drawn from; --check compares them and draws nothing.

--scenes first takes the pictures that the website of a program publishes and its facts name, where one is new, and builds the
pack after the banners. All of them are checked before a file changes. Look at the banners before they are published.
"""
import argparse
from hashlib import sha256
from html import escape
import io
import json
import re
from pathlib import Path
import sys
import tempfile
import xml.etree.ElementTree as ET

from PIL import Image, ImageChops, PngImagePlugin

if __package__:
    from . import identity as art, repository
else:
    import identity as art
    import repository

PROGRAMS = art.ROOT / "identity" / "programs"
RECORD = art.ROOT / "docs" / "quality" / "program-banners.json"
FACTS = art.ROOT / "design" / "program-banners.json"
NUMBER = {"1": ("#0063A8", "#60CDFF"), "2": ("#18703A", "#6CDB93"), "3": ("#B3261E", "#FF8A80")}
FLAG = '<svg width="22" height="22" viewBox="0 0 22 22"><path fill="currentColor" d="M4 2h2.4v1h11.6l-3 4.5 3 4.5H6.4v8H4z"/></svg>'
# The pinned font has no root sign.
ROOT = ('<svg width="13" height="19" viewBox="0 0 13 19"><path fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linejoin="round" stroke-linecap="round" d="M1 10.5l2.2-1L6 17.5L10 1.5H12.5"/></svg>')


def picture(fact):
    """The icon of a program: a name in icons/apps, or the path of an icon drawn beside its banners."""
    return art.ROOT / (fact["icon"] if fact["icon"].endswith(".svg") else f"icons/apps/{fact['icon']}.svg")


def own_icon(fact):
    """Whether the icon belongs to these banners, so that its PNG sizes and icon.ico are made here too."""
    return fact["icon"].endswith(".svg")


SVG = "{http://www.w3.org/2000/svg}"
TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "defs", "mask"}
LOOK = {"viewBox", "width", "height", "x", "y", "d", "cx", "cy", "r", "rx", "ry", "x1", "y1", "x2", "y2", "points", "transform", "opacity", "fill", "fill-rule",
        "clip-rule", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin", "id", "mask", "maskUnits", "data-layer"}


def symbol(path):
    """The drawing of a card, 40 pixels wide. It goes into the page of the browser, so only known shapes and looks are written."""
    if not path.is_file():
        raise ValueError(f"unknown symbol {path.name}")
    text = path.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(text) if "<!" not in text and "<?" not in text else None
    except ET.ParseError:
        root = None
    if root is None or root.tag != SVG + "svg" or any(
            part.tag.removeprefix(SVG) not in TAGS or not set(part.attrib) <= LOOK or any("url(" in v.replace("url(#", "") for v in part.attrib.values())
            for part in root.iter()):
        raise ValueError(f"{path.name}: a symbol holds shapes alone")
    root.set("width", "40")
    root.set("height", "40")
    for part in root.iter():
        part.tag = part.tag.removeprefix(SVG)
        if part.attrib.pop("data-layer", None) == "accent":
            part.set("class", "accent")
    return ET.tostring(root, encoding="unicode")


def files(fact):
    return art.outputs() if own_icon(fact) else list(art.PROMOS)


def cards(fact):
    return fact["strip"][0][1].startswith("card")


def published(key, fact):
    """Check the `scenes` of a program: by name the address of its picture on the website of the program, and the part of it."""
    shown = {text for text, look in fact["strip"] if look == "scene"}
    if not isinstance(fact.get("scenes", {}), dict):
        raise ValueError(f"{key}: scenes is no list of names")
    if not all(re.fullmatch("[a-z0-9-]+", name) for name in shown):  # it is the name of a file too
        raise ValueError(f"{key}: a scene has a name of small letters, digits and hyphens")
    if "scenes" not in fact:  # pictures of this repository, unless one of them says that it came from a website
        shown = {name for name in shown if said(PROGRAMS / key / "scenes" / f"{name}.png")}
    for name in sorted(shown ^ set(fact.get("scenes", {}))):
        raise ValueError(f"{key}: the scene {name} has no address" if name in shown else f"{key}: no piece of the strip shows the scene {name}")
    for name, entry in fact.get("scenes", {}).items():
        if not isinstance(entry, dict) or not {"address"} <= set(entry) <= {"address", "part"}:
            raise ValueError(f"{key}: the scene {name} needs an address, and may have a part")
        if not re.fullmatch(rf"https://{key}\.impossibleos\.co/stills/[a-z0-9-]+\.jpg", str(entry["address"])):
            raise ValueError(f"{key}: the scene {name} is not one of https://{key}.impossibleos.co/stills/")
        part = entry.get("part", [0, 0, *STILL])
        x, y, w, h = part = part if isinstance(part, list) and len(part) == 4 and all(type(v) is int for v in part) else [-1] * 4
        if min(x, y) < 0 or x + w > STILL[0] or y + h > STILL[1] or w < SCENE[0] or w * SCENE[1] != h * SCENE[0]:
            raise ValueError(f"{key}: the part {entry['part']} of the scene {name} is not inside {STILL[0]} x {STILL[1]} with the shape of a scene")


def origin(entry, digest):
    """What a scene says of itself: the address and the digest of its picture, and the part of it that it shows."""
    return " ".join([entry["address"], digest, ",".join(map(str, entry.get("part", [0, 0, *STILL])))])


def said(path):
    """The origin that a scene file names, or nothing where the file is lost, broken or without one."""
    try:
        with Image.open(path, formats=["PNG"]) as image:
            image.load()
            return image.text.get("Source", "") if image.size == SCENE else ""
    except (OSError, SyntaxError, ValueError):
        return ""


def scene(data, entry, digest):
    """The PNG of a scene, cut from its picture, with its origin inside: no stopped run can leave the one without the other."""
    with Image.open(io.BytesIO(data), formats=["JPEG"]) as image:
        if image.size != STILL:
            raise ValueError(f"is {image.width} x {image.height}, not {STILL[0]} x {STILL[1]}")
        x, y, w, h = entry.get("part", [0, 0, *STILL])
        small = image.convert("RGB").crop((x, y, x + w, y + h)).resize(SCENE, Image.Resampling.LANCZOS)
    text, out = PngImagePlugin.PngInfo(), io.BytesIO()
    text.add_text("Source", origin(entry, digest))
    small.save(out, "PNG", optimize=True, pnginfo=text)
    return out.getvalue()


def cut_wrong(facts):
    """The scenes that are lost, or that show another picture or part than their facts name. Nobody is asked."""
    return [f"{key}/{name}" for key, fact in facts.items() for name, entry in fact.get("scenes", {}).items()
            if said(PROGRAMS / key / "scenes" / f"{name}.png").split(" ")[::2] != origin(entry, "x").split(" ")[::2]]


def news(facts):
    """Every scene whose picture is another one on the website now: its program, name, entry and published digest."""
    for key, fact in facts.items():
        if "scenes" not in fact:
            continue
        place = f"https://{key}.impossibleos.co/site.json"
        try:
            listed = json.loads(repository.fetch(place))
            files = listed["files"] if listed["repository"] == f"rizonesoft/{fact['name']}" else None
        except repository.Silent:
            raise
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f"{place}: is not the list of a website: {error!r}") from None
        if not isinstance(files, dict):
            raise ValueError(f"{place}: is not the list of rizonesoft/{fact['name']}")
        for name, entry in fact["scenes"].items():
            digest = files.get(entry["address"].split("/", 3)[3])
            if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
                raise ValueError(f"{place}: names no digest for the scene {name}")
            if said(PROGRAMS / key / "scenes" / f"{name}.png") != origin(entry, digest):
                yield key, name, entry, digest


def take(facts):
    """Replace each scene that is new on its website, once all of them are fetched, checked and cut."""
    with tempfile.TemporaryDirectory() as tmp:
        for key, name, entry, digest in list(news(facts)):
            try:
                data = repository.fetch(entry["address"])
                if sha256(data).hexdigest() != digest:
                    raise ValueError("is not the picture that site.json names; a publication may be under way")
                made = scene(data, entry, digest)
            except (OSError, SyntaxError, ValueError) as error:
                raise ValueError(f"{key}: the scene {name}, {entry['address']}: {error}") from None
            file = Path(tmp) / key / "scenes" / f"{name}.png"
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(made)
            print(f"new: {key}/{name}")
        art.publish(Path(tmp), PROGRAMS)


def build_pack():
    if __package__:
        from . import pack
    else:
        import pack
    pack.pack(art.ROOT, True)


def programs(lost=False):
    """The facts of every program banner, checked: a name, a line, an approved icon and a strip of known pieces.
    With LOST a scene may be missing whose address is known."""
    facts = json.loads(FACTS.read_bytes())
    for key, fact in facts.items():
        if not re.fullmatch("[a-z][a-z0-9-]*", key):
            raise ValueError(f"{key}: a program is named in small letters, digits and hyphens")
        if set(fact) - {"symbols", "scenes"} != {"name", "line", "icon", "strip"} or not all(fact.values()):
            raise ValueError(f"{key}: needs a name, a line, an icon and a strip")
        if not picture(fact).is_file():
            raise ValueError(f"{key}: unknown icon {fact['icon']}")
        if own_icon(fact) and picture(fact) != art.ROOT / "identity/programs" / key / "icon/icon.svg":
            raise ValueError(f"{key}: its own icon belongs at identity/programs/{key}/icon/icon.svg")
        if not all(isinstance(piece, list) and len(piece) == 2 and all(isinstance(v, str) for v in piece) for piece in fact["strip"]):
            raise ValueError(f"{key}: every piece of the strip is a text and a look")
        if cards(fact) and len(fact["strip"]) != 15:
            raise ValueError(f"{key}: the cards fill three rows of five, not {len(fact['strip'])} places")
        if not cards(fact) and not 6 <= len(fact["strip"]) <= 9:
            raise ValueError(f"{key}: a strip has six to nine pieces, not {len(fact['strip'])}")
        for text, look in fact["strip"]:
            if not look.split() or not set(look.split()) <= LOOKS:
                raise ValueError(f"{key}: unknown piece {[text, look]}")
            if "card" in look.split():
                if look not in ("card", "card chosen") or not re.fullmatch(r"[A-Z][A-Za-z]+ [0-9A-F]{4}", text):
                    raise ValueError(f"{key}: unknown piece {[text, look]}")
                drawing = PROGRAMS / key / "symbols" / f"{text.split()[0]}.svg"
                symbol(drawing)
                if sha256(drawing.read_bytes()).hexdigest() != fact.get("symbols", {}).get(drawing.stem):
                    raise ValueError(f"{key}: {drawing.name} is not the drawing whose digest the facts name")
            if look in PICTURES and not (lost and text in fact.get("scenes", {})) and not (PROGRAMS / key / "scenes" / f"{text}.png").is_file():
                raise ValueError(f"{key}: unknown scene {text}")
        published(key, fact)
    return facts


STILL, SCENE = (960, 540), (192, 108)  # a picture on the website of a program, and what is made of it
LOOKS = {"key", "function", "operator", "equals", "covered", "open", "hexagon", "cell", "chosen", "filled", "scene", "art", "card"}

# A scene fills its frame like a small screen; a piece of art stands free on the ground, whole.
PICTURES = ("scene", "art")


def pieces(light):
    """The looks of the strip, in the colours of the programs' own designs."""
    pick = lambda day, night: day if light else night
    shade = pick("0 1px 2px rgba(20,40,80,.28)", "0 1px 2px rgba(0,0,0,.5)")
    return f"""
.p>b,.cells>b{{width:44px;height:44px;display:flex;align-items:center;justify-content:center;font:700 21px/1 'Plus Jakarta Sans';
border-radius:6px;color:{pick('#1B1B1B', '#F5F8FF')}}}
.key,.function,.operator{{background:{pick('#FFFFFF', '#323C49')};box-shadow:{shade}}}
.function{{font-size:17px!important}}
.operator{{color:{pick('#006A86', '#60CDFF')}!important;font-size:25px!important}}
.equals{{background:linear-gradient(#FFB057,#FF9A3C);color:#1B1B1B!important;font-size:25px!important;box-shadow:{shade}}}
.covered{{background:{pick('linear-gradient(#C3D3E4,#A9C0D8)', 'linear-gradient(#5A6F88,#48596E)')};color:{pick('#B34700', '#FFA045')}!important;box-shadow:{shade},inset 0 -2px 0 rgba(0,0,0,.16)}}
.open{{background:{pick('#FFFFFF', '#1D2631')};box-shadow:{shade}}}
.hexagon{{width:46px!important;height:52px!important;margin:-4px -3px;border-radius:0!important;box-shadow:none;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)}}
.cells{{display:flex;border-radius:7px;overflow:hidden;box-shadow:{shade}}}
.cell{{border-radius:0!important;background:{pick('#FFFFFF', '#1D2A36')};box-shadow:inset -1px 0 0 {pick('#C9D6E4', '#3A4C5E')}}}
.cell:nth-child(3n+1):not(:first-child){{border-left:2px solid {pick('#6D88A8', '#8FB0CF')}!important}}
.chosen{{background-color:{pick('#0B5CBE', '#60DDFF')};color:{pick('#FFFFFF', '#10202C')}!important}}
.filled{{color:{pick('#006A86', '#60DDFF')}!important}}
.card{{width:104px!important;height:92px!important;border-radius:9px!important;position:relative;font:400 12px 'Plus Jakarta Sans'!important;
text-align:left;background:{pick('rgba(255,255,255,.72)', 'rgba(18,32,70,.72)')};box-shadow:inset 0 0 0 1px {pick('rgba(30,60,120,.16)', 'rgba(255,255,255,.16)')}}}
.card *{{position:absolute}}.card svg{{left:12px;top:12px}}.card svg *{{position:static}}.card i{{right:11px;top:10px;font-size:11px;font-style:normal;opacity:.7}}
.card u{{left:12px;bottom:9px;text-decoration:none;opacity:.86}}.accent{{color:{pick('#0067C0', '#60CDFF')}}}
.card.chosen{{background:linear-gradient(#A66BF2,#5A22B8);color:#FFFFFF!important;box-shadow:none}}.card.chosen *{{opacity:1}}
.p img.art{{width:52px;height:52px;object-fit:contain}}
.p img.scene{{width:78px;height:44px;border-radius:6px;box-shadow:{shade},0 0 0 1px {pick('rgba(20,40,80,.18)', 'rgba(255,255,255,.22)')}}}"""


CARDS = """body{padding:0 70px!important}.p{display:grid!important;grid-template-columns:repeat(5,104px);gap:10px!important}
.w{font-size:52px!important}.w span{font-size:38px!important}.w .i{width:66px;height:66px;margin-right:6px}
p{line-height:1.42;max-width:430px;margin-bottom:0!important}"""


def shown(fact, social):
    """The pieces of one picture: a square picture has room for the first row of cards."""
    return fact["strip"][:5] if social and cards(fact) else fact["strip"]


def strip(key, fact, light, social=False):
    out = []
    for text, look in shown(fact, social):
        if look.startswith("card"):
            name, code = text.split()
            drawing = symbol(PROGRAMS / key / "symbols" / f"{name}.svg")
            out.append(f'<b class="{look}">{drawing}<i>{escape(code)}</i><u>{escape(name)}</u></b>')
            continue
        if look in PICTURES:
            out.append(f'<img class="{look}" src="{art.uri(PROGRAMS / key / "scenes" / (text + ".png"))}">')
            continue
        ink = f' style="color:{NUMBER[text][0 if light else 1]}!important"' if "open" in look and text in NUMBER else ""
        out.append(f'<b class="{look}"{ink}>{FLAG if text == "flag" else escape(text).replace('√', ROOT)}</b>')
    row = "".join(out)
    return f'<div class="cells">{row}</div>' if fact["strip"][0][1].startswith("cell") else row


def sources(key, fact):
    """Every file the pictures of one program are drawn from."""
    scenes = [PROGRAMS / key / "scenes" / f"{text}.png" for text, look in fact["strip"] if look in PICTURES]
    scenes += [PROGRAMS / key / "symbols" / f"{text.split()[0]}.svg" for text, look in fact["strip"] if look.startswith("card")]
    if own_icon(fact):
        scenes += [picture(fact).with_name("icon-small.svg"), art.ROOT / "scripts/campaign-icon.py"]
    return [art.ROOT / "tools/identity.py", art.ROOT / "tools/program_banners.py", picture(fact),
            art.ROOT / "wallpapers/silk-light.jpg", art.ROOT / "wallpapers/silk-dark.jpg", *scenes]


def entry(key, fact, folder):
    def digest(path):
        return sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return dict(facts=sha256(json.dumps(fact, sort_keys=True).encode()).hexdigest(),
                sources={str(p.relative_to(art.ROOT)): digest(p) for p in sources(key, fact)},
                pictures={name: digest(folder / name) for name in files(fact)})


def stale(facts):
    """The programs whose pictures are missing, changed by hand or older than what they are drawn from."""
    saved = json.loads(RECORD.read_bytes()) if RECORD.is_file() else {}
    wrong = [key for key, fact in facts.items() if saved.get(key) != entry(key, fact, PROGRAMS / key)]
    return wrong + sorted(set(saved) - set(facts))


def inked(path, ground, boxes, scale):
    """Every element of the page changed the bare ground where the browser placed it."""
    with Image.open(path, formats=["PNG"]) as image, Image.open(io.BytesIO(ground), formats=["PNG"]) as bare:
        change = ImageChops.difference(image.convert("RGB"), bare.convert("RGB")).convert("L").point(lambda v: 255 if v > 8 else 0)
    for box in boxes:
        part = change.crop([round(v * scale) for v in box])
        if part.histogram()[255] < part.width * part.height * .1:
            raise ValueError(f"{path.name}: nothing drawn at {box}")


def symbols(path, boxes, pieces, scale):
    """Every card shows its symbol, 40 pixels wide and 12 from its corner."""
    with Image.open(path, formats=["PNG"]) as image:
        for (x, y, *_), (text, _) in zip([b for b in boxes if round(b[2] - b[0]) == 104], pieces, strict=True):
            low, high = image.crop([round(v * scale) for v in (x + 12, y + 12, x + 52, y + 52)]).convert("L").getextrema()
            if high - low < 80:
                raise ValueError(f"{path.name}: the card {text} has no symbol")


def draw(key, fact, folder):
    folder.mkdir(parents=True)
    for name, (width, height, scale) in art.PROMOS.items():
        light, social = name == "banner-light.png", name == "social-preview.png"
        beside = cards(fact) and not social
        html = art.page(light, width, height, social, fact["name"], fact["line"], picture(fact),
                        strip(key, fact, light, social), pieces(light) + (CARDS if beside else ""), beside)
        result = art.shoot(art.chrome(), html, folder / name, width, height, scale, len(shown(fact, social)), ground=True)
        with Image.open(folder / name, formats=["PNG"]) as image:
            if image.size != (width * scale, height * scale) or image.mode != "RGB":
                raise ValueError(f"{key}/{name}: invalid render")
        inked(folder / name, result["ground"], result["boxes"], scale)
        if cards(fact):
            symbols(folder / name, result["boxes"], shown(fact, social), scale)
    if own_icon(fact):
        art.icons(folder, PROGRAMS / key)


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("program", nargs="*")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="name what is out of date and draw nothing")
    mode.add_argument("--scenes", action="store_true", help="take the new pictures of the websites, draw what shows them and build the pack")
    options = parser.parse_args(arguments)
    if options.scenes and options.program:
        parser.error("--scenes takes no program")
    facts = programs(lost=options.scenes)
    if options.scenes:
        try:
            take(facts)
        except ValueError as error:
            raise SystemExit(f"error: {error}") from None
    elif cut := cut_wrong(facts):
        raise SystemExit(f"error: {', '.join(cut)}: not cut from the picture that the facts name; run python3 tools/program_banners.py --scenes")
    unknown = set(options.program) - set(facts)
    if unknown:
        raise SystemExit(f"error: no such program: {', '.join(sorted(unknown))}")
    wrong = stale(facts)
    if options.check:
        if wrong:
            raise SystemExit(f"error: stale banners: {', '.join(wrong)}; run python3 tools/program_banners.py")
        return
    lost = [key for key in wrong if key not in facts and any((PROGRAMS / key / name).exists() for name in art.PROMOS)]
    if lost:
        raise SystemExit(f"error: {', '.join(lost)}: pictures without facts; restore the facts, or delete identity/programs/{lost[0]}")
    due = options.program or [key for key in wrong if key in facts]
    if due or wrong:
        redraw(facts, due)
    if options.scenes:
        build_pack()


def redraw(facts, due):
    """Draw the pictures of the programs DUE and publish them with the record."""
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "programs"
        fresh.mkdir()
        saved = json.loads(RECORD.read_bytes()) if RECORD.is_file() else {}
        for key in due:
            draw(key, facts[key], fresh / key)
            saved[key] = entry(key, facts[key], fresh / key)
        record = {key: saved[key] for key in facts if key in saved}
        # The record comes last: a run killed before it leaves an old record, which --check finds and the next run mends.
        written = Path(tmp) / "record.json"
        written.write_text(json.dumps(record, indent=1) + "\n")
        art.publish(fresh, PROGRAMS, [(written, RECORD)])


if __name__ == "__main__":
    sys.exit(main())
