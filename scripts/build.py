# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Rebuild images/, parts/, glossary.md, interview-questions.md and the README topic list from the PDF.

Run from anywhere:  uv run scripts/build.py
"""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import unquote

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "VisualGuide_of_AgenticAI.pdf"
WIDTH = 1080  # exported card width in pixels
LABELS = ("Think of it", "Why it helps", "Watch out")

# Corrections to the artwork, keyed by PDF page number.
NOTES = {
    86: "**Correction:** the caption mentions blue and green. In this picture, "
    "**dark orange** means worked out now and **light orange** means read from memory.",
}


def slug(text):
    """Same rule GitHub uses for heading anchors."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def lines(page):
    """Every text line as (x, y, font size, text), top to bottom."""
    out = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(s["text"] for s in line["spans"]).strip()
            if text:
                x, y = line["bbox"][:2]
                out.append((x, y, line["spans"][0]["size"], text))
    return sorted(out, key=lambda r: (round(r[1]), r[0]))


def join(parts):
    """Join wrapped lines, keeping words that were split at a hyphen together."""
    return re.sub(r"(?<=\w)- (?=\w)", "-", " ".join(parts))


def read_topic(page):
    rows = lines(page)
    topic = {
        "page": page.number + 1,
        "title": join(t for x, y, s, t in rows if 80 < y < 150 and s > 30),
        "line": join(t for x, y, s, t in rows if 155 < y < 240 and x < 60),
    }
    starts = [(y, t) for x, y, s, t in rows if t in LABELS and x < 90 and y > 640]
    assert [t for _, t in starts] == list(LABELS), f"page {topic['page']}: labels {starts}"
    for i, (y0, label) in enumerate(starts):
        y1 = starts[i + 1][0] if i < 2 else 950
        topic[label] = join(t for x, y, s, t in rows if 225 < x < 240 and y0 - 5 < y < y1 - 5)
    assert all(topic.values()), f"page {topic['page']}: empty field {topic}"
    return topic


def read_book(doc):
    parts, glossary, questions = [], [], []
    for page in doc:
        rows = lines(page)
        first = rows[0][3]
        if re.fullmatch(r"Part \d", first) or any(re.fullmatch(r"Part \d", r[3]) for r in rows[:3]):
            body = [r for r in rows if re.search(r"[A-Za-z]{3}", r[3]) and not re.fullmatch(r"Part \d", r[3])]
            parts.append({"title": body[0][3], "line": body[1][3], "topics": []})
        elif any(re.match(r"Part \d:", r[3]) for r in rows[:2]):
            parts[-1]["topics"].append(read_topic(page))
        elif first == "Glossary":
            terms = [r for r in rows if r[0] < 60 and 120 < r[1] < 950]
            glossary += [(t[3], next(r[3] for r in rows if r[0] > 280 and abs(r[1] - t[1]) < 4)) for t in terms]
        elif first == "Interview Questions":
            for x, y, size, text in rows[1:]:
                if y > 950:
                    break
                if re.match(r"\d+\. ", text):
                    questions.append([text, []])
                else:
                    questions[-1][1].append(text)
    return parts, glossary, [(q, join(a)) for q, a in questions]


def save_png(page, path, clip=None):
    zoom = WIDTH / page.rect.width
    page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip).save(path)


def build_banner(doc, path):
    """1280x640 banner (also the social preview) made from the cover artwork."""
    cover = doc[0]
    out = pymupdf.open()
    page = out.new_page(width=1280, height=640)
    px = cover.get_pixmap(clip=pymupdf.Rect(5, 880, 9, 884)).pixel(1, 1)
    page.draw_rect(page.rect, color=None, fill=[c / 255 for c in px])
    page.show_pdf_page(pymupdf.Rect(50, 120, 610, 520), doc, 0, clip=pymupdf.Rect(45, 50, 570, 405))
    page.show_pdf_page(pymupdf.Rect(620, 70, 1250, 570), doc, 0, clip=pymupdf.Rect(95, 420, 730, 885))
    page.get_pixmap().save(path)


def build_site(doc, parts, images):
    """Page list, texts and links for the website reader (index.html)."""
    width, height = doc[0].rect.width, doc[0].rect.height
    topics = {t["page"]: t for p in parts for t in p["topics"]}
    starts = [p["topics"][0]["page"] - 1 for p in parts]
    ends = [p["topics"][-1]["page"] for p in parts]
    (ROOT / "images/pages").mkdir(exist_ok=True)
    pages = []
    for page in doc:
        n = page.number + 1
        entry = {"links": []}
        for link in page.get_links():
            if link["kind"] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED):
                r = link["from"]
                box = (r.x0 / width, r.y0 / height, r.width / width, r.height / height)
                entry["links"].append([round(100 * v, 2) for v in box] + [link["page"] + 1])
        if n in topics:
            t = topics[n]
            entry |= {"img": images[n], "title": t["title"], "line": t["line"], "text": [t[k] for k in LABELS]}
            if n in NOTES:
                entry["note"] = NOTES[n].replace("**", "")
            entry["alt"] = f"{t['title']}. {t['line']} " + " ".join(f"{k}: {t[k]}" for k in LABELS)
        else:
            image = f"images/pages/{n:03d}.png"
            save_png(page, ROOT / image)
            texts = [r[3] for r in lines(page) if r[1] < 950]
            title = "Cover" if n == 1 else parts[starts.index(n)]["title"] if n in starts else texts[0]
            entry |= {"img": image, "title": title, "alt": " ".join(texts)}
        pages.append(entry)

    def colour(n):  # every part cover is one flat colour
        return "#%02x%02x%02x" % doc[n - 1].get_pixmap(clip=pymupdf.Rect(10, 900, 14, 904)).pixel(1, 1)

    book = {
        "pages": pages,
        "parts": [
            {"title": p["title"], "page": a, "end": b, "color": colour(a)} for p, a, b in zip(parts, starts, ends)
        ],
        "extras": [
            {"title": "Glossary", "page": 143, "end": 146, "color": "#0e1626"},
            {"title": "Interview questions", "page": 147, "end": 150, "color": "#0e1626"},
        ],
    }
    assert pages[142]["title"] == "Glossary" and pages[146]["title"] == "Interview Questions"
    assert all((ROOT / p["img"]).exists() for p in pages)
    assert sum(len(p["links"]) for p in pages) == 139
    write(ROOT / "site/book.js", "const BOOK = " + json.dumps(book, ensure_ascii=False, separators=(",", ":")) + ";")


def part_file(n, part):
    return f"{n}-{slug(part['title'].replace(',', ''))}.md"


def write(path, text):
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def main():
    doc = pymupdf.open(PDF)
    parts, glossary, questions = read_book(doc)
    total = sum(len(p["topics"]) for p in parts)
    counts = (len(parts), total, len(glossary), len(questions))
    assert counts == (9, 128, 64, 20), f"unexpected (parts, topics, terms, questions): {counts}"

    for folder in ("images", "images/parts", "parts"):
        (ROOT / folder).mkdir(exist_ok=True)
    build_banner(doc, ROOT / "images/banner.png")

    files = [part_file(n, p) for n, p in enumerate(parts, 1)]
    toc, number, images = [], 0, {}
    for i, part in enumerate(parts):
        n = i + 1
        nav = ["[Home](../README.md)"]
        if i:
            nav.insert(0, f"[← Part {n - 1}: {parts[i - 1]['title']}]({files[i - 1]})")
        if i < len(parts) - 1:
            nav.append(f"[Part {n + 1}: {parts[i + 1]['title']} →]({files[i + 1]})")
        nav = " · ".join(nav)

        header = f"images/parts/{files[i][:-3]}.png"
        save_png(doc[part["topics"][0]["page"] - 2], ROOT / header, clip=pymupdf.Rect(0, 0, 810, 314))
        md = [f"# Part {n}: {part['title']}", part["line"], f'<img src="../{header}" width="100%" alt="">', nav]
        md.append("\n".join(f"- [{t['title']}](#{slug(t['title'])})" for t in part["topics"]))
        rows = ["| # | Topic | In one line |", "|--:|---|---|"]
        for t in part["topics"]:
            number += 1
            image = f"images/{number:03d}-{slug(t['title'])}.png"
            save_png(doc[t["page"] - 1], ROOT / image)
            animated = f"images/animated/{slug(t['title'])}.svg"  # made by animate.py for a few topics
            shown = animated if (ROOT / animated).exists() else image
            images[t["page"]] = shown
            alt = escape(f"{t['title']}: {t['line']}")
            md += [
                "---",
                f"## {t['title']}",
                t["line"],
                f'<a href="../{image}"><img src="../{shown}" width="560" alt="{alt}"></a>',
            ]
            if t["page"] in NOTES:
                md.append("> " + NOTES[t["page"]])
            md.append(
                "<details>\n<summary>Text version</summary>\n\n"
                + "\n".join(f"- **{label}:** {t[label]}" for label in LABELS)
                + "\n\n</details>"
            )
            rows.append(f"| {number} | [{t['title']}](parts/{files[i]}#{slug(t['title'])}) | {t['line']} |")
        md += ["---", nav]
        write(ROOT / "parts" / files[i], "\n\n".join(md))
        toc.append(
            f"<details>\n<summary><b>Part {n}: {part['title']}</b> · {len(part['topics'])} topics · "
            f"{part['line']}</summary>\n\n[Read Part {n} →](parts/{files[i]})\n\n" + "\n".join(rows) + "\n\n</details>"
        )

    write(
        ROOT / "glossary.md",
        "# Glossary\n\n[Home](README.md)\n\n| Term | Meaning |\n|---|---|\n"
        + "\n".join(f"| **{t}** | {m} |" for t, m in glossary),
    )
    write(
        ROOT / "interview-questions.md",
        "# Interview Questions\n\n[Home](README.md)\n\nTry to answer first, then open each one to check.\n\n"
        + "\n\n".join(f"<details>\n<summary><b>{escape(q, False)}</b></summary>\n\n{a}\n\n</details>" for q, a in questions),
    )

    build_site(doc, parts, images)

    readme = ROOT / "README.md"
    text, hits = re.subn(
        r"(<!-- topics:start -->).*(<!-- topics:end -->)",
        lambda m: f"{m[1]}\n\n" + "\n\n".join(toc) + f"\n\n{m[2]}",
        readme.read_text(encoding="utf-8"),
        flags=re.S,
    )
    assert hits == 1, "README.md needs one pair of topics:start / topics:end markers"
    write(readme, text)
    print("built (parts, topics, terms, questions):", counts, "| local links checked:", check_links())


def check_links():
    """Fail if any relative link, image or #anchor in the Markdown files is broken."""
    docs = [p for p in ROOT.rglob("*.md") if not any(d.startswith(".") for d in p.relative_to(ROOT).parts[:-1])]
    anchors = {p: {slug(h) for h in re.findall(r"^#+ (.+)$", p.read_text(encoding="utf-8"), re.M)} for p in docs}
    checked = 0
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text):
            if re.match(r"[a-z]+:", link):
                continue
            path, _, anchor = unquote(link).partition("#")
            target = (doc.parent / path).resolve() if path else doc
            assert target.exists(), f"{doc.name}: missing {link}"
            assert not anchor or anchor in anchors[target], f"{doc.name}: bad anchor {link}"
            checked += 1
    return checked


if __name__ == "__main__":
    main()
