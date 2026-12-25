"""Draws the lantern guestbook from issues titled "Lantern: ...". Run by the daily workflow and on new issues.

Usage: GITHUB_TOKEN=... python3 assets/guestbook.py OWNER/REPO OUTPUT_DIR
A lantern shows up right away, but its message only appears once the issue is labelled "approved".
To take a lantern down, delete its issue or label it "hidden".
"""
import base64
import json
import os
import random
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

import art
from art import MID, N, t

PREFIX = "lantern:"
SHOWN = 13


def fetch(repo):
    issues = []
    for page in range(1, 11):
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}/issues?state=all&per_page=100&page={page}",
                                     headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
        batch = json.load(urllib.request.urlopen(req, timeout=30))
        issues += batch
        if len(batch) < 100:
            break
    return issues


def clean(text, limit):
    """Visitors write this, so keep it to one short line of plain text without links."""
    text = "".join(" " if ch.isspace() else ch for ch in text if ch.isspace() or unicodedata.category(ch)[0] != "C")
    text = re.sub(r"(https?://|www\.)\S*|\S+\.(com|net|org|io|xyz|ru|me|gg|ly|co)\b\S*", "", text, flags=re.I)
    # Stacked accents can spill over the rest of the picture.
    text = re.sub(r"([\u0300-\u036f\u0483-\u0489\u1ab0-\u1aff\u1dc0-\u1dff\u20d0-\u20ff]{2})[\u0300-\u036f\u0483-\u0489\u1ab0-\u1aff\u1dc0-\u1dff\u20d0-\u20ff]+", r"\1", text)
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def guests(issues):
    """Newest first, one lantern each."""
    seen = {}
    for x in sorted(issues, key=lambda x: x["number"], reverse=True):
        user, labels = x.get("user") or {}, {label["name"].lower() for label in x["labels"]}
        if ("pull_request" in x or user.get("type") != "User" or not x["title"].lower().startswith(PREFIX)
                or "hidden" in labels):
            continue
        seen.setdefault(user["login"], clean(x["title"][len(PREFIX):], 60) if "approved" in labels else "")
    return list(seen.items())


def lantern(x, y, k, name, delay):
    # Position sits on the outer group: a CSS transform would override it on the bobbing one.
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><g class="bob" style="animation-delay:-{delay:.1f}s">'
            '<ellipse cy="12" rx="34" ry="7" fill="#e0a94a" opacity=".22"/><circle class="lit" cy="-8" r="42" fill="url(#halo)"/>'
            '<rect x="-15" y="-27" width="30" height="34" rx="5" fill="url(#paper)"/>'
            '<path d="M-15-16H15M-15-5H15" stroke="#17282b" stroke-opacity=".25"/><path d="M-20 9H20" stroke="#17282b" stroke-width="5" stroke-linecap="round"/></g></g>'
            + t(round(x, 1), round(y + 27 * k + 4, 1), name, 12, "#efe8d6", "", MID))


def flower(x, y, k, turn=0):
    petals = "".join(f'<ellipse cy="-5" rx="2.6" ry="5" fill="{"#f6efdd" if n % 2 else "#d9dac8"}" transform="rotate({n * 51.4 + turn:.0f})"/>' for n in range(7))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.2f} {k * .8:.2f})">{petals}<circle r="2.4" fill="#e0a94a"/></g>'


def boat(r):
    """Deepa paddling her shikara out to the newest lantern. Origin is the waterline under the middle of the boat."""
    coat, fold, skin = art.SHAWL, art.FOLD, art.SKIN
    b = '<ellipse cx="0" cy="15" rx="122" ry="9" fill="#0a1416" opacity=".5"/><ellipse cx="-104" cy="16" rx="52" ry="8" fill="#e0a94a" opacity=".25"/><g class="float">'
    b += '<path d="M-116-22Q-122-64-108-78Q-102-82-96-78" fill="none" stroke="#0c181a" stroke-width="3" stroke-linecap="round"/>' + art.lamp(-96, -79, 1.15)
    # Divyansh's picture, hung as the sail.
    sail = base64.b64encode((Path(__file__).parent / "sail.webp").read_bytes()).decode()
    b += '<path d="M-34-8V-146" stroke="#5a4430" stroke-width="3.5" stroke-linecap="round"/><path d="M-80-138H12" stroke="#5a4430" stroke-width="3" stroke-linecap="round"/><path d="M-34-146L-118-34M-34-146L122-36" stroke="#a88a5a" stroke-width=".8"/>'
    b += f'<g class="sail"><rect x="-76" y="-137" width="84" height="77" fill="{art.PAPER}"/><image href="data:image/webp;base64,{sail}" x="-73" y="-134" width="78" height="71" preserveAspectRatio="xMidYMid slice"/></g>'
    # Far side of the hull, then what it carries.
    b += '<path d="M-122-30Q-60-8 40-9Q92-11 124-36L112-10H-104Z" fill="#241c16"/>'
    for i in range(17):
        x = -78 + i * 5.6
        b += flower(x, -11 - 9 * (1 - abs(i - 8) / 9) * r.uniform(.4, 1.3), r.uniform(.75, 1.15), r.uniform(0, 50))
    # Deepa, drawn once in art.py and shared with the café.
    b += f'<g transform="translate(40 -82) scale(.5)">{art.tresses()}</g>'
    b += f'<path d="M12-6Q18-30 27-50Q34-57 50-56Q66-52 72-34Q80-18 82-6Z" fill="{coat}"/><path d="M50-56Q66-52 72-34Q80-18 82-6H62Q64-34 50-56Z" fill="{fold}"/><path d="M32-46Q26-24 28-6" fill="none" stroke="{fold}" stroke-width="1.4"/>'
    b += "".join(f'<path d="M{51 + n * 2.6:.1f} {-51 + n * 8}l2 3-2 3-2-3z" fill="none" stroke="{art.SILVER}" stroke-width=".9"/>' for n in range(6))
    b += f'<g transform="translate(40 -82) scale(.5)">{art.head()}</g><path d="M31-55Q42-46 53-57Q57-50 51-46Q40-40 29-48Z" fill="{fold}"/>'
    # Near side of the hull hides her knees and the flower stems.
    b += '<path d="M-128-34Q-116-20-92-11Q-30-3 40-5Q94-8 128-38Q126-14 104 5Q88 15 40 16H-54Q-104 14-128-34Z" fill="url(#hull)"/><path d="M-128-34Q-116-20-92-11Q-30-3 40-5Q94-8 128-38" fill="none" stroke="#d9a441" stroke-width="1.8" stroke-linecap="round"/><path d="M-104 0Q-30 7 40 5Q88 3 114-12" fill="none" stroke="#120f0c" stroke-opacity=".6"/>'
    b += "".join(f'<path d="M{x}-1l4 4-4 4-4-4z" fill="#d9a441" opacity=".8"/>' for x in range(-66, 80, 24))
    # Arms and the leaf-shaped paddle swing together from her shoulders.
    b += '<g class="row"><path d="M12-62L-8 12" stroke="#c99a6a" stroke-width="3" stroke-linecap="round"/><path d="M-7 8Q3 18-8 38Q-22 24-13 8Q-10 5-7 8Z" fill="#a8683f"/><path d="M-9 10L-9 32" stroke="#6e3f2a"/>'
    b += f'<path d="M37-45Q22-38 11-54M44-41Q26-20 5-28" fill="none" stroke="{coat}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M44-37Q27-16 9-24" fill="none" stroke="{fold}" stroke-width="1.6"/><circle cx="10" cy="-55" r="4.2" fill="{skin}"/><circle cx="3" cy="-28" r="4.2" fill="{skin}"/></g></g>'
    return b + '<path class="wake" d="M118 14h34M110 20h26M-146 12h20" stroke="#e6e8da" stroke-opacity=".45" stroke-width="1.3" stroke-linecap="round"/>'


def draw(people):
    w, h, sea = 860, 410, 156
    r = random.Random(8)
    css = art.LIT + art.LADY + "@keyframes bob{50%{transform:translateY(-3px)}}.bob{animation:bob 5s infinite ease-in-out}" + """
@keyframes float{0%,100%{transform:translate(0,0) rotate(-.8deg)}50%{transform:translate(-5px,2px) rotate(.8deg)}}.float{animation:float 6s infinite ease-in-out}
@keyframes row{0%,100%{transform:rotate(9deg)}45%{transform:rotate(-13deg)}70%{transform:rotate(-6deg) translateY(-6px)}}.row{transform-origin:40px -44px;animation:row 3.6s infinite ease-in-out}
@keyframes sail{0%,100%{transform:skewX(-2deg)}50%{transform:skewX(3deg) scaleY(.98)}}.sail{transform-origin:-34px -138px;animation:sail 5s infinite ease-in-out}
@keyframes wake{0%,100%{opacity:.2}50%{opacity:1}}.wake{animation:wake 3.6s infinite}
@keyframes petal{from{transform:translate(0,0) rotate(0)}to{transform:translate(-300px,250px) rotate(420deg)}}.petal{animation:petal 14s linear infinite}
"""
    b = ('<defs><linearGradient id="hull" x2="0" y2="1"><stop stop-color="#8a5a38"/><stop offset="1" stop-color="#33261c"/></linearGradient></defs>'
         f'<defs>{art.LANTERN}{art.SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs><g clip-path="url(#r)">'
         f'<rect width="{w}" height="{sea}" fill="url(#sky)"/>')
    for _ in range(45):
        b += f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(3, 95):.0f}" r="{r.uniform(.4, 1.1):.1f}" fill="#efe8d6" opacity="{r.uniform(.2, .8):.1f}"/>'
    b += art.mountains(w, sea, .5) + f'<rect y="{sea}" width="{w}" height="{h - sea}" fill="url(#water)"/>'
    for _ in range(40):
        b += f'<path d="M{r.uniform(0, w):.0f} {r.uniform(sea + 6, h - 6):.0f}h{r.uniform(10, 40):.0f}" stroke="#e6d3a6" stroke-opacity="{r.uniform(.05, .16):.2f}"/>'
    count = len(people)
    title = {0: "No lanterns yet", 1: "1 lantern on the water"}.get(count, f"{count} lanterns on the water")
    b += t(24, 38, title, 18, N["fg"], "", 'font-weight="600"')
    notes = [(n, m) for n, m in people if m][:2]
    for i, (name, message) in enumerate(notes):
        b += t(24, 62 + i * 20, f"“{message}”  @{name}", 13.5, N["dim"])
    if not people:
        b += t(24, 62, "Be the first to light one.", 13.5, N["dim"])
    # Newest lanterns float closest, and the very newest sits beside the boat. Rows are drawn back to front.
    rows, left = [], people[:SHOWN]
    for size, y, k, span in ((4, 363, 1.15, 570), (4, 284, .9, 590), (5, 214, .7, 630)):
        rows.append((left[:size][::-1], y, k, span))
        left = left[size:]
    for row, y, k, span in reversed(rows):
        for i, (name, _) in enumerate(row):
            x = span * (i + .5) / len(row) + r.uniform(-14, 14)
            b += lantern(x, y + r.uniform(-7, 7), k, name if len(name) <= 15 else name[:14] + "…", r.uniform(0, 5))
    b += f'<g transform="translate(716 356)">{boat(random.Random(4))}</g>'
    for x, y, k in ((22, 396, 1.3), (44, 402, 1), (8, 380, .9), (838, 398, 1.3), (814, 404, 1), (852, 380, .9), (590, 400, .8), (612, 404, .6)):
        b += flower(x, y, k, x % 50)
    for _ in range(18):
        x, y = r.uniform(120, w + 220), r.uniform(-60, 210)
        b += (f'<g transform="translate({x:.0f} {y:.0f})"><path class="petal" style="animation-delay:-{r.uniform(0, 14):.1f}s;animation-duration:{r.uniform(11, 18):.1f}s" '
              f'd="M0-4Q4-1 0 4Q-3 0 0-4Z" fill="#f4ead2" opacity="{r.uniform(.45, .9):.2f}"/></g>')
    art.save("guestbook.svg", w, h, f"Guestbook: {count} lanterns floating on the lake, tended by Deepa in her boat", css, b + f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".2"/></g>')


if __name__ == "__main__":
    art.OUT = Path(sys.argv[2])
    draw(guests(fetch(sys.argv[1])))
