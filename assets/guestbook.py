"""Draws the lantern guestbook from issues titled "Lantern: ...". Run by the daily workflow and on new issues.

Usage: GITHUB_TOKEN=... python3 assets/guestbook.py OWNER/REPO OUTPUT_DIR
A lantern shows up right away, but its message only appears once the issue is labelled "approved".
To take a lantern down, delete its issue or label it "hidden".
"""
import json
import os
import random
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

import art
from art import C, MID, t

PREFIX = "lantern:"
SHOWN = 17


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
            '<ellipse cy="12" rx="34" ry="7" fill="#ffb066" opacity=".22"/><circle class="lit" cy="-8" r="42" fill="url(#halo)"/>'
            '<rect x="-15" y="-27" width="30" height="34" rx="5" fill="url(#paper)"/>'
            '<path d="M-15-16H15M-15-5H15" stroke="#7a3b22" stroke-opacity=".25"/><path d="M-20 9H20" stroke="#3a2430" stroke-width="5" stroke-linecap="round"/></g></g>'
            + t(round(x, 1), round(y + 27 * k + 4, 1), name, 12, "#efe6f2", "", MID))


def draw(people):
    w, h, sea = 860, 410, 156
    r = random.Random(8)
    css = art.LIT + "@keyframes bob{50%{transform:translateY(-3px)}}.bob{animation:bob 5s infinite ease-in-out}"
    b = (f'<defs>{art.LANTERN}{art.SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs><g clip-path="url(#r)">'
         f'<rect width="{w}" height="{sea}" fill="url(#sky)"/>')
    for _ in range(45):
        b += f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(3, 95):.0f}" r="{r.uniform(.4, 1.1):.1f}" fill="#dfe6ff" opacity="{r.uniform(.2, .8):.1f}"/>'
    b += art.mountains(w, sea, .5) + f'<rect y="{sea}" width="{w}" height="{h - sea}" fill="url(#water)"/>'
    for _ in range(40):
        b += f'<path d="M{r.uniform(0, w):.0f} {r.uniform(sea + 6, h - 6):.0f}h{r.uniform(10, 40):.0f}" stroke="#ffcfa8" stroke-opacity="{r.uniform(.05, .16):.2f}"/>'
    count = len(people)
    title = {0: "No lanterns yet", 1: "1 lantern on the water"}.get(count, f"{count} lanterns on the water")
    b += t(24, 38, title, 18, C["fg"], "", 'font-weight="600"')
    notes = [(n, m) for n, m in people if m][:2]
    for i, (name, message) in enumerate(notes):
        b += t(24, 62 + i * 20, f"“{message}”  @{name}", 13.5, C["dim"])
    if not people:
        b += t(24, 62, "Be the first to light one.", 13.5, C["dim"])
    # Newest lanterns float closest. Rows are drawn back to front.
    rows, left = [], people[:SHOWN]
    for size, y, k in ((5, 363, 1.15), (6, 284, .9), (6, 214, .7)):
        rows.append((left[:size], y, k))
        left = left[size:]
    for row, y, k in reversed(rows):
        for i, (name, _) in enumerate(row):
            x = w * (i + .5) / len(row) + r.uniform(-16, 16)
            b += lantern(x, y + r.uniform(-7, 7), k, name if len(name) <= 15 else name[:14] + "…", r.uniform(0, 5))
    art.save("guestbook.svg", w, h, f"Guestbook: {count} lanterns floating on the lake", css, b + f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".2"/></g>')


if __name__ == "__main__":
    art.OUT = Path(sys.argv[2])
    draw(guests(fetch(sys.argv[1])))
