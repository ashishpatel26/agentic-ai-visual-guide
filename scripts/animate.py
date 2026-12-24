# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Turn the cover and six pages of the PDF into animated SVGs in images/animated/.

Run from anywhere:  uv run scripts/animate.py

The artwork is the PDF's own vector art. Shapes are grouped by position so each box can
build in and pulse, and dots travel along the arrows. Only CSS inside the SVG is used, so
it plays in a GitHub README and stays still for people who ask for reduced motion.
"""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "VisualGuide_of_AgenticAI.pdf"
OUT = ROOT / "images" / "animated"
SVG = "http://www.w3.org/2000/svg"
PANEL = (55, 247, 755, 627)  # diagram area on every topic page
LOOP = 10  # seconds
AMBER, RED = "#ffb020", "#e11d48"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

# Boxes: (x0, y0, x1, y1), appears at, pulses at. Page points and seconds; put inner boxes first.
# Dots: path, start, duration, colour. Paths use the diagram's own units (see DOT_SPACE).
CARDS = {
    "agent-loop": {
        "page": 37,
        "boxes": [
            ((353, 384, 457, 489), 0.2, []),
            ((327, 282, 483, 343), 0.5, [2.2, 5.2]),
            ((470, 408, 626, 469), 0.7, [2.95, 5.95]),
            ((327, 535, 483, 596), 0.9, [3.7, 6.7]),
            ((184, 408, 340, 469), 1.1, [4.45, 7.45]),
            ((67, 460, 164, 509), 1.4, [8.2]),
            ((595, 545, 738, 609), 1.6, []),
        ],
        "dots": [
            (path, start + lap, 0.55, AMBER)
            for lap in (0, 3)
            for path, start in (
                ("M578 100C626 113.3 656 148.7 668 206", 2.4),
                ("M660 298C646.7 366 619.3 406.7 578 420", 3.15),
                ("M358 420C312.7 406.7 284 367.3 272 302", 3.9),
                ("M276 208C285.3 139.3 312.7 98.7 358 86", 4.65),
            )
            if (lap, start) != (3, 4.65)
        ]
        + [("M168 254H68", 7.65, 0.55, "#15803d")],
    },
    "rag": {
        "page": 20,
        "boxes": [
            ((84, 289, 164, 414), 0.2, [2.1, 8.4]),
            ((262, 289, 404, 374), 0.5, [2.85, 4.75]),
            ((512, 270, 731, 401), 0.8, [3.8]),
            ((228, 463, 473, 564), 1.1, [5.6]),
            ((545, 460, 649, 564), 1.4, [6.5]),
        ],
        "dots": [
            ("M150 110H260", 2.3, 0.55, AMBER),
            ("M468 84H588", 3.2, 0.6, AMBER),
            ("M606 138H474", 4.1, 0.6, AMBER),
            ("M370 172V280", 4.95, 0.6, AMBER),
            ("M566 355H638", 5.9, 0.5, AMBER),
            ("M726 430C726 478 400 478 90 478V232", 6.8, 1.5, "#15803d"),
        ],
    },
    "mcp": {
        "page": 39,
        "boxes": [
            ((79, 292, 258, 371), 0.5, [2.2, 8.2]),
            ((79, 396, 258, 475), 0.7, [3.2]),
            ((79, 500, 258, 579), 0.9, [4.2]),
            ((334, 337, 476, 541), 0.2, [3.0, 4.0, 5.0, 7.4]),
            ((552, 292, 731, 371), 0.5, [3.8, 6.4]),
            ((552, 396, 731, 475), 0.7, [4.8]),
            ((552, 500, 731, 579), 0.9, [5.8]),
        ],
        "dots": [
            ("M272 110C320 110 320 254 370 254", 2.4, 0.6, AMBER),
            ("M566 254C616 254 616 110 664 110", 3.2, 0.6, AMBER),
            ("M272 250C320 250 320 254 370 254", 3.4, 0.6, AMBER),
            ("M566 254C616 254 616 250 664 250", 4.2, 0.6, AMBER),
            ("M272 390C320 390 320 254 370 254", 4.4, 0.6, AMBER),
            ("M566 254C616 254 616 390 664 390", 5.2, 0.6, AMBER),
            ("M664 110C616 110 616 254 566 254", 6.7, 0.6, "#22c55e"),
            ("M370 254C320 254 320 110 272 110", 7.6, 0.6, "#22c55e"),
        ],
    },
    "reference-architecture": {
        "page": 56,
        "boxes": [
            ((72, 396, 153, 475), 0.2, [2.1]),
            ((182, 389, 286, 483), 0.45, [2.8]),
            ((314, 389, 418, 483), 0.7, [3.5]),
            ((447, 381, 573, 490), 0.95, [4.2]),
            ((613, 265, 740, 356), 1.2, [5.4]),
            ((613, 389, 740, 480), 1.35, [5.4]),
            ((613, 512, 740, 603), 1.5, [5.4]),
            ((182, 542, 573, 615), 1.7, [7.2]),
        ],
        "dots": [
            ("M132 250H154", 2.35, 0.4, AMBER),
            ("M310 250H332", 3.05, 0.4, AMBER),
            ("M488 250H510", 3.75, 0.4, AMBER),
            ("M696 250C722 250 718 82 744 82", 4.55, 0.7, AMBER),
            ("M696 250C722 250 718 248 744 248", 4.55, 0.7, AMBER),
            ("M696 250C722 250 718 414 744 414", 4.55, 0.7, AMBER),
            ("M238 312V392", 6.3, 0.7, "#64748b"),
            ("M416 312V392", 6.3, 0.7, "#64748b"),
            ("M609 321V387", 6.3, 0.7, "#64748b"),
        ],
    },
    "prompt-injection": {
        "page": 71,
        "boxes": [
            ((85, 483, 281, 562), 0.8, [3.2, 3.6]),
            ((72, 277, 206, 349), 0.2, [2.1]),
            ((72, 396, 295, 609), 0.5, []),
            ((319, 368, 435, 484), 1.0, [2.95, 4.5]),
            ((570, 277, 738, 364), 1.2, [5.7]),
            ((508, 426, 619, 520), 1.4, [7.0]),
            ((649, 471, 738, 550), 1.6, [8.0]),
        ],
        "dots": [
            ("M204 85 323.6 175.2", 2.3, 0.6, AMBER),
            ("M324 340 360.7 298", 3.9, 0.5, RED),
            ("M508 220C570 190 590 96 682 90", 4.8, 0.8, RED),
            ("M512 260 592.3 283.7", 6.3, 0.55, RED),
            ("M760 300 784.3 324.3", 7.4, 0.45, "#15803d"),
        ],
    },
    "speculative-decoding": {
        "page": 95,
        # Row 1 is guessed one by one, row 2 is checked in one go, row 3 is the result.
        "boxes": [((x - 1, 306, x + 117, 368), 0.4 + 0.5 * i, []) for i, x in enumerate((242, 366, 490, 615))]
        + [((290, 365, 690, 395), 2.7, [])]
        + [((x - 1, 395, x + 117, 458), 3.1, [4.2] if x == 615 else []) for x in (242, 366, 490, 615)]
        + [((290, 455, 690, 485), 4.9, [])]
        + [((x - 1, 485, x + 117, 548), 5.2 + 0.2 * i, [7.4] if x == 615 else []) for i, x in enumerate((242, 366, 490, 615))]
        + [((60, 552, 740, 620), 6.4, [7.4])],
        "dots": [],
    },
}
DOT_SPACE = "matrix(.7440945,0,0,.7440945,56.76378,247.5)"


def tag(el):
    return el.tag.split("}")[1]


def node(name, parent=None, **attrs):
    attrs = {k.rstrip("_").replace("_", "-"): str(v) for k, v in attrs.items()}
    el = ET.Element(f"{{{SVG}}}{name}", attrs)
    if parent is not None:
        parent.append(el)
    return el


def extent(el):
    """Bounding box of a path or glyph in page points. The PDF export writes absolute commands only."""
    a, _, _, d, e, f = map(float, re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", el.get("transform", "1,0,0,1,0,0")))
    if tag(el) == "use":
        return e, f, e, f
    xs, ys = [], []
    for cmd, args in re.findall(r"([MLHVCZ])([^MLHVCZ]*)", el.get("d", "")):
        nums = [float(n) for n in re.findall(r"-?\d*\.?\d+", args)]
        if cmd == "H":
            xs += nums
        elif cmd == "V":
            ys += nums
        else:
            xs += nums[::2]
            ys += nums[1::2]
    return a * min(xs) + e, d * min(ys) + f, a * max(xs) + e, d * max(ys) + f


def inside(box, rect, pad=8):
    return (
        box[0] >= rect[0] - pad and box[1] >= rect[1] - pad and box[2] <= rect[2] + pad and box[3] <= rect[3] + pad
    )


def pct(t):
    return f"{100 * t / LOOP:.2f}%"


def box_css(name, rect, appear, pulses):
    cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
    hidden, shown = "opacity:0;transform:translateY(14px) scale(.94)", "opacity:1;transform:none"
    frames = [f"0%,{pct(appear)}{{{hidden}}}", f"{pct(appear + 0.45)}{{{shown}}}"]
    for t in pulses:
        frames += [f"{pct(t - 0.05)}{{{shown}}}", f"{pct(t + 0.15)}{{opacity:1;transform:scale(1.1)}}"]
        frames.append(f"{pct(t + 0.5)}{{{shown}}}")
    frames += [f"{pct(LOOP - 0.4)}{{{shown}}}", "to{opacity:0;transform:none}"]
    return (
        f".{name}{{transform-origin:{cx:.0f}px {cy:.0f}px;animation-name:{name}}}"
        f"@keyframes {name}{{{''.join(frames)}}}"
    )


def dot_css(name, start, length):
    a, b = pct(start), pct(start + length)
    return (
        f".{name}{{animation-name:{name}}}@keyframes {name}{{0%,{a}{{opacity:0;stroke-dashoffset:0}}"
        f"{pct(start + 0.04)}{{opacity:1}}{pct(start + length - 0.04)}{{opacity:1}}"
        f"{b},to{{opacity:0;stroke-dashoffset:-100}}}}"
    )


def load(doc, page):
    root = ET.fromstring(doc[page - 1].get_svg_image())
    for el in root.iter():
        el.attrib.pop("data-text", None)
    return root


def save(root, name, label):
    root.set("role", "img")
    title = node("title")
    title.text = label
    root.insert(0, title)
    # Nothing outside the file may be needed: GitHub blocks scripts and embedded or remote images.
    assert not [e for e in root.iter() if tag(e) in ("image", "script", "foreignObject")]
    text = re.sub(r"(\d*\.\d{4})\d+", r"\1", ET.tostring(root, encoding="unicode"))
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.svg"
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{path.name}: {len(text) // 1024} KB")


def build_card(doc, name, card):
    root = load(doc, card["page"])
    defs, body = root[0], root[1]

    # The dotted panel texture is a bitmap in the PDF. Redraw it as a vector pattern.
    for el in [e for e in defs if tag(e) == "mask"]:
        defs.remove(el)
    for parent in list(body.iter()):
        for child in list(parent):
            if child.get("mask"):
                pattern = node("pattern", defs, id="dots", width=16.5, height=16.5, patternUnits="userSpaceOnUse")
                node("circle", pattern, cx=8, cy=8, r=1, fill="#0e1626", opacity=0.09)
                parent.remove(child)
                node("rect", parent, x=54, y=246, width=702, height=381, fill="url(#dots)")

    css = [
        f".b,.d{{animation-duration:{LOOP}s;animation-iteration-count:infinite;animation-delay:-8.6s;"
        "animation-timing-function:ease-in-out}.d{opacity:0}"
        "@media (prefers-reduced-motion:reduce){.b,.d{animation:none}}"
    ]
    used = set()
    for parent in list(body.iter()):
        run = None  # neighbours in the same box share one group
        for child in list(parent):
            if tag(child) not in ("path", "use"):
                run = None
                continue
            box = extent(child)
            hit = next((i for i, b in enumerate(card["boxes"]) if inside(box, PANEL, 0) and inside(box, b[0])), None)
            if hit is None:
                run = None
                continue
            if run is None or run[0] != hit:
                group = node("g", class_=f"b b{hit}")
                parent.insert(list(parent).index(child), group)
                run = (hit, group)
                used.add(hit)
            parent.remove(child)
            run[1].append(child)
    assert len(used) == len(card["boxes"]), f"{name}: empty boxes {set(range(len(card['boxes']))) - used}"
    css += [box_css(f"b{i}", *b) for i, b in enumerate(card["boxes"])]

    for i, (path, start, length, colour) in enumerate(card["dots"]):
        css.append(dot_css(f"d{i}", start, length))
        group = node("g", body, class_=f"d d{i}", transform=DOT_SPACE, fill="none", stroke_linecap="round")
        for width, stroke in ((24, "#fff"), (16, colour)):
            node("path", group, d=path, pathLength=100, stroke=stroke, stroke_width=width, stroke_dasharray="0.01 300")

    style = node("style")
    style.text = "".join(css)
    root.insert(0, style)
    save(root, name, name.replace("-", " "))


LAYERS = ("#9b6bff", "#e05ae8", "#ff5c7c", "#22b8a7", "#4f7bff", "#ff8a3d", "#3ccb6b", "#2cc4e8")


def build_banner(doc):
    cover = load(doc, 1)
    root = node("svg", viewBox="0 0 1280 640", width=1280, height=640)
    fonts = node("defs", root)
    leaves = [e for e in cover[1].iter() if tag(e) == "use"]

    def text(parent, rect):
        found = [e for e in leaves if inside(extent(e), rect, 0)]
        assert found, f"no text in {rect}"
        for e in found:
            parent.append(e)

    slot, cycle = 1.4, 1.4 * len(LAYERS)
    css = [
        "g{transform-box:view-box}"
        ".in{animation:in .7s cubic-bezier(.2,.9,.3,1.15) both}"
        "@keyframes in{from{opacity:0;transform:translateY(-70px)}}"
        ".up{animation:up .8s ease-out both}@keyframes up{from{opacity:0;transform:translateY(36px)}}"
        ".side{animation:side .6s ease-out both}@keyframes side{from{opacity:0;transform:translateX(40px)}}"
        f".l{{animation:l {cycle}s ease-in-out infinite}}"
        "@keyframes l{0%,14%,to{transform:none}3%,10%{transform:translateX(-26px)}}"
        f".t{{animation:t {cycle}s ease-in-out infinite}}"
        "@keyframes t{0%,14%,to{transform:none}3%,10%{transform:translateX(12px)}}"
        f".s{{stroke-dasharray:.01 300;opacity:0;animation:s {cycle}s linear infinite}}"
        "@keyframes s{0%,2%{opacity:0;stroke-dashoffset:0}3%{opacity:1}9%{opacity:1}"
        "10%,to{opacity:0;stroke-dashoffset:-100}}"
        ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{50%{transform:scale(1.35)}}"
        ".r{opacity:0;transform-origin:279px 485px;animation:r 2.4s ease-out infinite}"
        "@keyframes r{0%{opacity:.8;transform:scale(1)}80%,to{opacity:0;transform:scale(3.4)}}"
        ".glow{animation:glow 14s ease-in-out infinite alternate}@keyframes glow{to{transform:translate(620px,-60px)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    ]
    grid = node("pattern", fonts, id="grid", width=36, height=36, patternUnits="userSpaceOnUse")
    node("circle", grid, cx=18, cy=18, r=1.6, fill="#fff", opacity=0.09)
    light = node("radialGradient", fonts, id="light")
    node("stop", light, offset=0, stop_color="#6d5cff", stop_opacity=0.38)
    node("stop", light, offset=1, stop_color="#6d5cff", stop_opacity=0)

    node("rect", root, width=1280, height=640, fill="#080e1c")
    node("circle", root, class_="glow", cx=330, cy=340, r=430, fill="url(#light)")
    node("rect", root, width=1280, height=640, fill="url(#grid)")

    # Title block
    left = node("g", root, transform="translate(2 62) scale(1.067)")
    for i, rect in enumerate(((50, 60, 320, 92), (50, 95, 540, 241), (50, 242, 322, 362), (50, 363, 460, 392))):
        text(node("g", left, class_="up", style=f"animation-delay:{0.15 * i:.2f}s"), rect)
    dot = node("g", node("g", left, class_="up", style="animation-delay:.3s"), class_="p")
    dot.set("style", "transform-origin:347px 319px")
    text(dot, (323, 242, 372, 362))
    foot = node("g", left, class_="up", style="animation-delay:.75s")
    text(node("g", foot, transform="translate(-579.6 -505)"), (636, 920, 752, 951))
    text(node("g", foot, transform="translate(-312 -538.4)"), (495, 957, 752, 982))

    # Layers are drawn bottom to top, and highlighted top to bottom.
    right = node("g", root, transform="translate(526 -326)")
    count = len(LAYERS)
    for i in reversed(range(count)):
        y, wait = 429 + 45 * i, f"animation-delay:{2.6 + slot * i:.2f}s"
        drop = node("g", right, class_="in", style=f"animation-delay:{0.12 * (count - 1 - i):.2f}s")
        layer = node("g", drop, class_="l", style=wait)
        for shape, shade in (
            (f"112,{y + 55} 278,{y + 111} 278,{y + 133} 112,{y + 77}", 0.38),
            (f"278,{y + 111} 442,{y + 55} 442,{y + 77} 278,{y + 133}", 0.17),
            (f"277,{y} 442,{y + 55} 278,{y + 111} 112,{y + 55}", 0),
        ):
            node("polygon", layer, points=shape, fill=LAYERS[i])
            if shade:
                node("polygon", layer, points=shape, fill="#000", opacity=shade)
            else:
                node("polygon", layer, points=shape, fill="none", stroke="#0b1020", stroke_width=2.2)
        if i == 0:
            node("circle", layer, class_="r", cx=279, cy=485, r=15, fill="none", stroke="#fff", stroke_width=2)
            node("path", layer, d="M278 450V518M217 483H339", stroke="#fff", stroke_width=3)
            for n, (cx, cy, r) in enumerate(((277, 450, 9), (217, 483, 9), (339, 481, 9), (279, 517, 9), (279, 485, 15))):
                node(
                    "circle", layer, class_="p", cx=cx, cy=cy, r=r, fill="#fff",
                    style=f"transform-origin:{cx}px {cy}px;animation-delay:{0.3 * n:.1f}s",
                )
        line = node("g", right, class_="side", style=f"animation-delay:{1 + 0.09 * i:.2f}s")
        node("path", line, d=f"M447 {y + 66}H488", stroke=LAYERS[i], stroke_width=2.2)
        node("circle", line, cx=447, cy=y + 66, r=4.5, fill=LAYERS[i])
        node(
            "path", line, class_="s", d=f"M447 {y + 66}H488", pathLength=100, stroke="#fff", stroke_width=11,
            stroke_linecap="round", style=wait,
        )
        text(node("g", line, class_="t", style=wait), (495, y + 50, 725, y + 82))

    names = {e.get(k)[1:] for e in root.iter() if tag(e) == "use" for k in e.attrib if k.endswith("href")}
    for el in cover[0]:
        if el.get("id") in names:
            fonts.append(el)
    style = node("style")
    style.text = "".join(css)
    root.insert(0, style)
    save(root, "banner", "AI in One Page: From Agents to GPUs. 128 topics, one page, one picture each.")


def main():
    doc = pymupdf.open(PDF)
    build_banner(doc)
    for name, card in CARDS.items():
        build_card(doc, name, card)


if __name__ == "__main__":
    main()
