"""Draws the long scroll painting, cut into tiles that join up so each place can link somewhere.

GITHUB_TOKEN=... python3 assets/scroll.py OWNER/REPO OUTPUT_DIR [SEASON]
Run by the daily workflow. The season follows the date in Hamirpur unless you name one; see seasons.py.
"""
import json
import math
import random
import re
import sys
import tempfile
from html import escape
from pathlib import Path

import art
import seasons
from art import MID, path, t

HERE = OUT = Path(__file__).parent
NIGHT, DEEP, MIDB, BLUE, ICE, SNOW, AMBER, RED = "#0d1836", "#16294f", "#2b4a7c", "#5b83b5", "#bcd3e8", "#edf3f7", "#f0b357", "#c8553d"
# Near-identical shades with a job of their own, so a season can repaint them separately.
RIDGE, RIM, CAP, MOON = "#bcd3e9", "#edf3f9", "#edf3f8", "#edf3f5"
SEASON = "winter"
W, SKY, CAFE, SIGNS, ROW = 860, 400, 330, 96, 296
STREET = 354
Y0 = SKY + CAFE + SIGNS
YS = Y0 + 3 * ROW
WATER = "#142850"
RY = lambda k: Y0 + ROW * k + (STREET if k > 2 else 0)
MAP = {"#17282b": NIGHT, "#3f6361": MIDB, "#8fa596": "#86a7cc", "#ece2cb": SNOW, "#d9a441": AMBER, "#bf4f2e": RED, "#2c4560": "#22407a",
       "#12242a": "#0f1d40", "#2b4a4e": "#27457a", "#7f9383": "#6e93c3", "#cdb98a": "#c6d9ea", "#4d6a64": "#4a6fa5", "#213c40": "#1c3463", "#38595a": "#3d6196",
       "#f1e8d2": "#f2f5f3", "#e3d7ba": "#cfdfec", "#b9bda4": "#9dbbd8", "#274544": "#29477a", "#16292b": "#16294f", "#0c181a": "#0b142c", "#1b2e43": "#152b59",
       "#e0a94a": AMBER, "#8fa3a2": "#8ea6c4", "#dcded3": "#dfe6ee", "#a9b8b3": "#aabdd4", "#5f7674": "#5b7aa3", "#c9bb98": "#a9c0da"}
blue = lambda s: re.sub(r"#[0-9a-f]{6}", lambda m: MAP.get(m[0], m[0]), s)
R = random.Random(21)
items = []


def add(x0, y0, x1, y1, svg, css=""):
    items.append((x0, y0, x1, y1, svg, css))


FALL = "@keyframes snow{0%{transform:translate(0,0);opacity:0}12%,85%{opacity:.9}100%{transform:translate(-26px,var(--d));opacity:0}}.snow{animation:snow 9s linear infinite}"
FALL += "@keyframes turn{0%{transform:translate(0,0) rotate(0);opacity:0}12%,85%{opacity:.95}100%{transform:translate(-46px,var(--d)) rotate(320deg);opacity:0}}.turn{animation:turn 9s linear infinite}@keyframes rain{0%{transform:none;opacity:0}15%,85%{opacity:1}100%{transform:translate(-34px,var(--d));opacity:0}}.rain{animation:rain 1s linear infinite}"
GLOW = art.LIT + "@keyframes win{50%{opacity:.7}}.win{animation:win 5s infinite ease-in-out}"
DEFS = ('<defs><linearGradient id="air" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="400"><stop stop-color="#0d1837"/><stop offset=".45" stop-color="#1f3a6c"/><stop offset=".8" stop-color="#5b83b6"/><stop offset="1" stop-color="#a9c6e3"/></linearGradient>'
        '<radialGradient id="halo"><stop stop-color="#f0b357" stop-opacity=".45"/><stop offset="1" stop-color="#f0b357" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="paper" cy=".6"><stop stop-color="#ffe3a8"/><stop offset="1" stop-color="#ee9f45"/></radialGradient>'
        '<linearGradient id="fade" x2="0" y2="1"><stop stop-color="#a9c6e2" stop-opacity="0"/><stop offset="1" stop-color="#a9c6e2" stop-opacity=".8"/></linearGradient><linearGradient id="ray" gradientUnits="userSpaceOnUse" x1="120" y1="0" x2="415" y2="0"><stop stop-color="#f0b357" stop-opacity=".6"/><stop offset="1" stop-color="#f0b357" stop-opacity="0"/></linearGradient></defs>')

# --- hills -------------------------------------------------------------------------------------------------
HILLS = [(SKY - 12, "#41689f"), (SKY + CAFE - 30, "#375c93"), (Y0 - 14, "#30528a")] + [(Y0 + ROW * k - 30, c) for k, c in ((1, "#294879"), (2, "#223e6c"), (3, "#1d3662"))] + [(RY(3) - 30, "#1a305b"), (RY(4) - 62, WATER)]
WAVE = [(R.uniform(0, 6), R.uniform(0, 6), R.uniform(5, 10)) for _ in HILLS]


def crest(i, x):
    a, b, h = WAVE[i]
    return HILLS[i][0] + (0 if i == len(HILLS) - 1 else h * math.sin(x / 150 + a) + 4 * math.sin(x / 47 + b))


def hill(i):
    base, colour = HILLS[i]
    deep = 400 if i == 5 else 330
    xs = range(-10, W + 11, 10)
    top = [(x, crest(i, x)) for x in xs]
    b = f'<path d="{path(top)}V{base + deep}H-10Z" fill="{colour}"/>'
    if i < len(HILLS) - 1:  # snow lying along the ridge, with a scalloped lower edge
        low = [(x, crest(i, x) + 9 + 5 * math.sin(x / 31 + i) + 4 * abs(math.sin(x / 17 + i * 2))) for x in xs]
        b += f'<path d="{path(top + low[::-1])}Z" fill="{RIDGE}"/><path d="{path([(x, y + 1) for x, y in top])}" fill="none" stroke="{RIM}" stroke-width="2.5"/>'
        for _ in range(26):  # carved strokes that follow the slope
            x = R.uniform(0, W - 60)
            d, n = R.uniform(34, 230), R.uniform(16, 54)
            b += f'<path d="M{x:.0f} {crest(i, x) + d:.0f}Q{x + n / 2:.0f} {crest(i, x + n / 2) + d - 3:.0f} {x + n:.0f} {crest(i, x + n) + d:.0f}" fill="none" stroke="{ICE}" stroke-opacity="{R.uniform(.1, .28):.2f}" stroke-width="{R.uniform(1, 2.2):.1f}" stroke-linecap="round"/>'
    add(0, base - 20, W, base + deep, b)


def pine(x, y, h):
    if SEASON in ("spring", "summer", "autumn"):  # blossom, leaf and maple
        k = h / 80
        b = f'<path d="M{x - 3 * k:.1f} {y}q3-{h * .3:.0f} 0-{h * .5:.0f}h{6 * k:.1f}q-2 {h * .2:.0f} 1 {h * .5:.0f}z" fill="#4a3440"/>'
        for dx, dy, q, c in ((-13, 44, 16, "#12224a"), (13, 46, 16, "#12224a"), (0, 62, 19, "#152853"), (-3, 42, 15, "#152853"), (7, 68, 9, "#bcd3eb"), (-12, 51, 7, "#bcd3eb"), (15, 50, 6, "#bcd3eb")):
            b += f'<circle cx="{x + dx * k:.1f}" cy="{y - dy * k:.1f}" r="{q * k:.1f}" fill="{c}"/>'
        return add(x - 32 * k, y - 84 * k, x + 32 * k, y + 6, b)
    half, b = h * .24, f'<path d="M{x - 2} {y}h4v-{h * .2:.0f}h-4z" fill="{NIGHT}"/>'
    for n in range(4):
        q, top = half * (1 - n * .2), y - h * (.12 + n * .21)
        b += f'<path d="M{x} {top - h * .3:.0f}L{x + q:.0f} {top:.0f}Q{x} {top + 5:.0f} {x - q:.0f} {top:.0f}Z" fill="{"#12224a" if n % 2 else "#152853"}"/><path d="M{x} {top - h * .3:.0f}L{x + q:.0f} {top:.0f}L{x + q * .45:.0f} {top - 3:.0f}Z" fill="#bcd3eb"/>'
    add(x - half - 2, y - h * 1.1, x + half + 2, y + 6, b)


def lamppost(x, y):
    add(x - 34, y - 80, x + 34, y + 4, f'<ellipse cx="{x}" cy="{y + 2}" rx="26" ry="5" fill="{AMBER}" opacity=".3"/><path d="M{x - 11} {y}V{y - 52}q0-6 6-6h6" fill="none" stroke="{NIGHT}" stroke-width="2.5"/>' + art.lamp(x + 1, y - 58, .8, R.uniform(0, 4)), GLOW)


def trail(i, x0, x1):
    """The lane that winds downhill between the places."""
    y0, y1 = crest(i, x0) + 6, HILLS[i + 1][0] + 14
    side = 34 if i % 2 else -34
    d = lambda w: f'M{x0 - w * .6:.0f} {y0:.0f}C{x0 + side - w:.0f} {y0 + 70:.0f} {x1 - side * 2 - w:.0f} {y1 - 80:.0f} {x1 - w:.0f} {y1:.0f}H{x1 + w:.0f}C{x1 - side * 2 + w:.0f} {y1 - 80:.0f} {x0 + side + w:.0f} {y0 + 70:.0f} {x0 + w * .6:.0f} {y0:.0f}Z'
    add(300, y0, 560, y1, f'<path d="{d(11)}" fill="#bcd3ea" opacity=".9"/><path d="{d(5)}" fill="#edf3fa" opacity=".7"/>')


def flakes(x0, y0, x1, y1, n):
    """Whatever is in the air: snow, petals, pollen, rain or leaves."""
    b = ""
    for _ in range({"summer": n // 2, "monsoon": n * 3}.get(SEASON, n)):
        fall = R.uniform(90, 170)
        x, y = R.uniform(x0 + 60, x1 - 8), R.uniform(y0 + 4, y1 - fall - 6)
        if y0 == SKY and x > 480 and y < 640 and y + fall > 480:  # keep the intro readable
            x = R.uniform(x0 + 60, 470)
        slow = R.uniform(.7, 1.1) if SEASON == "monsoon" else R.uniform(7, 13)
        when = f'style="--d:{fall:.0f}px;animation-delay:-{R.uniform(0, 12):.1f}s;animation-duration:{slow:.2f}s"'
        shape = {"winter": f'<circle class="snow" {when} r="{R.uniform(1, 2.5):.1f}" fill="{SNOW}"/>', "summer": f'<circle class="snow" {when} r="{R.uniform(1.2, 2.2):.1f}" fill="#fff3b0"/>',
                 "spring": f'<path class="turn" {when} d="M0-5Q5-2 0 5Q-4 0 0-5Z" fill="{R.choice(("#ffc4d3", "#ffe3ea", "#f59ab4"))}"/>', "monsoon": f'<path class="rain" {when} d="M0 0l-5 {R.uniform(12, 22):.0f}" stroke="#d5e4e4" stroke-opacity=".45" stroke-width="1.2"/>',
                 "autumn": f'<path class="turn" {when} d="M0-7Q7-3 1 7Q-6 2 0-7ZM0-5L1 9" fill="{R.choice(("#f08a34", "#d9532c", "#f5b04a"))}" stroke="#8f3326" stroke-width=".6"/>'}[SEASON]
        b += f'<g transform="translate({x:.0f} {y:.0f})">{shape}</g>'
    add(x0 + 1, y0 + 1, x1 - 1, y1 - 1, b, FALL)


# --- sky ---------------------------------------------------------------------------------------------------
def sky():
    b = f'<rect width="{W}" height="{SKY + 30}" fill="url(#air)"/>'
    for _ in range({"winter": 120, "autumn": 50, "spring": 24}.get(SEASON, 0)):
        b += f'<circle cx="{R.uniform(0, W):.0f}" cy="{210 * R.random() ** 1.4 + 3:.0f}" r="{R.choice((.5, .7, .9, 1.3))}" fill="{SNOW}" opacity="{R.uniform(.25, .95):.1f}"/>'
    b += f'<circle cx="668" cy="98" r="58" fill="{MOON}"/><path d="M632 80q16-16 34-4t-5 18-29-14ZM682 112q18-8 24 5t-19 11-5-16ZM664 60q10-6 16 0t-8 6-8-6Z" fill="#cfdfed"/>'
    for x, y, q, slow in ((520, 92, 170, 46), (640, 126, 200, 60), (60, 178, 150, 70)):
        b += f'<path class="cloud" style="animation-duration:{slow}s" d="M{x} {y}h{q}q9 0 9 4t-9 4h-{q * .3:.0f}q-6 0-6 3.5t-8 3.5h-{q * .45:.0f}q-8 0-8-3.5t-8-3.5h-{q * .12:.0f}q-9 0-9-4t9-4Z" fill="{"#ffffff" if SEASON == "summer" else "#86a7cc"}" opacity=".85"/>'

    if SEASON == "monsoon":  # heavy cloud over the peaks
        for x, y, q, slow in ((-60, 196, 300, 80), (500, 112, 330, 95), (570, 176, 340, 70), (190, 214, 300, 90)):
            b += f'<g class="cloud" style="animation-duration:{slow}s">' + "".join(f'<ellipse cx="{x + q * f:.0f}" cy="{y - u}" rx="{q * .24:.0f}" ry="{v}" fill="{c}"/>' for f, u, v, c in ((.2, 4, 24, "#546e78"), (.5, 16, 34, "#5d7882"), (.8, 3, 25, "#546e78"), (.5, -10, 18, "#48616b"))) + "</g>"
    if SEASON in ("summer", "autumn"):  # birds heading over
        for n in range(6):
            x, y = (470 + n * 17, 196 + abs(n - 2) * 9) if SEASON == "autumn" else (R.uniform(330, 560), R.uniform(150, 200))
            b += f'<path class="cloud" style="animation-duration:38s" d="M{x:.0f} {y:.0f}q6-7 10 0q5-7 10-1" fill="none" stroke="{NIGHT}" stroke-width="2" stroke-linecap="round"/>'

    def range_(peaks, foot, lit, dark, streak):
        out = ""
        for x, y, half in peaks:
            left, right, mid = [], [], []
            for n in range(9):
                f, jag = n / 8, (0 if n in (0, 8) else 1)
                left.append((x - half * f + R.uniform(-5, 5) * jag, y + (foot - y) * f + R.uniform(-6, 6) * jag))
                right.append((x + half * f * 1.05 + R.uniform(-5, 5) * jag, y + (foot - y) * f + R.uniform(-6, 6) * jag))
                mid.append((x + (half * .16 * f + (9 if n % 2 else -9) * (.4 + f)) * bool(n), y + (foot - y) * f))
            out += f'<path d="{path(left + right[::-1])}Z" fill="{dark}"/><path d="{path(mid + right[::-1])}Z" fill="{lit}"/>'
            for n in range(5):  # rock showing through the snow
                f = R.uniform(.25, .8); sx = x + half * f * R.uniform(.35, .8); sy = y + (foot - y) * f
                out += f'<path d="M{sx:.0f} {sy:.0f}l{R.uniform(5, 11):.0f} {R.uniform(14, 26):.0f}l-{R.uniform(6, 12):.0f}-{R.uniform(4, 9):.0f}Z" fill="{streak}"/>'
                f = R.uniform(.3, .85); sx = x - half * f * R.uniform(.3, .75); sy = y + (foot - y) * f
                out += f'<path d="M{sx:.0f} {sy:.0f}l-{R.uniform(4, 10):.0f} {R.uniform(14, 30):.0f}l{R.uniform(8, 14):.0f}-{R.uniform(6, 12):.0f}Z" fill="{lit}" opacity=".5"/>'
        return out
    b += range_([(40, 232, 130), (190, 222, 120), (330, 240, 110), (470, 196, 150), (800, 214, 150), (640, 206, 130)], 400, "#a9c6e2", "#6e93c2", "#7da0cb")
    b += '<rect y="290" width="860" height="90" fill="url(#fade)" opacity=".5"/>'
    b += range_([(-10, 280, 130), (128, 262, 128), (270, 292, 110), (400, 262, 120), (560, 226, 170), (735, 262, 140), (860, 270, 120)], 412, SNOW, "#4a70a6", "#86a7cc")
    b += '<rect y="330" width="860" height="80" fill="url(#fade)" opacity=".75"/>'
    b += blue(art.lettering(36, 92, .58)) + t(38, 126, "Backend and infrastructure, mostly in Rust and Go", 17, "#d5e2ef")
    add(0, 0, W, SKY + 30, b, "@keyframes cloud{50%{transform:translateX(-46px)}}.cloud{animation:cloud 60s infinite ease-in-out}" + GLOW)


# --- buildings ---------------------------------------------------------------------------------------------
def roof(x, y, w, rise, over=16):
    m = x + w / 2
    return (f'<path d="M{x - over} {y}L{m} {y - rise}L{x + w + over} {y}V{y + 7}H{x - over}Z" fill="{NIGHT}"/>'
            f'<path d="M{x - over - 2} {y - 1}L{m} {y - rise - 9}L{x + w + over + 2} {y - 1}q-9 7-17-1t-17-3-16-4L{m} {y - rise + 9}L{x + 32} {y - 8}q-7 7-16 4t-16 6-18-3Z" fill="{CAP}"/>')


def chimney(x, y):
    puff = "".join(f'<circle class="puff" style="animation-delay:-{n * 2}s" cx="{x + 7}" cy="{y - 10}" r="5" fill="{ICE}"/>' for n in range(3))
    return f'<path d="M{x} {y}h14v34h-14z" fill="{DEEP}"/><path d="M{x - 3} {y - 5}h20v7h-20z" fill="{CAP}"/>' + puff


SEA = "@keyframes sea{50%{transform:translateX(9px)}}.sea{animation:sea 7s infinite ease-in-out}"
PUFF = "@keyframes puff{0%{transform:none;opacity:.7}100%{transform:translate(16px,-34px);opacity:0}}.puff{animation:puff 6s linear infinite}"


def cutaway(prefix, scene, x, y, w, crop, edit=lambda s: s, wall="#22407a"):
    """A house with its front wall open, so you can watch the work inside. y is the ground."""
    css, body = scene()
    css, body = art.scoped(prefix, edit(css), body)
    cx, cy, cw, ch = crop
    h = w * ch / cw
    b = f'<ellipse cx="{x + w / 2}" cy="{y}" rx="{w * .62:.0f}" ry="11" fill="{AMBER}" opacity=".22"/>' + chimney(x + w * .74, y - h - 58)
    b += f'<rect x="{x - 8}" y="{y - h - 14:.1f}" width="{w + 16}" height="{h + 14:.1f}" fill="{DEEP}"/><path d="M{x - 8} {y - h - 14:.1f}V{y}M{x + w + 8} {y - h - 14:.1f}V{y}" stroke="{NIGHT}" stroke-width="5"/>'
    b += f'<svg x="{x}" y="{y - h - 4:.1f}" width="{w}" height="{h:.1f}" viewBox="{cx} {cy} {cw} {ch}">{blue(body).replace("#22407a", wall)}</svg><rect x="{x}" y="{y - h - 4:.1f}" width="{w}" height="{h:.1f}" fill="none" stroke="{NIGHT}" stroke-width="3"/>'
    b += roof(x - 8, y - h - 14, w + 16, 40)
    add(x - 30, y - h - 95, x + w + 30, y + 10, b, blue(css) + PUFF)


def label(k, right, name, l1, l2):
    x, y = (556 if right else 28), RY(k) + 42
    add(x - 4, y - 24, x + 300, y + 44, t(x, y, name, 25, SNOW, "s", 'font-weight="700"') + t(x, y + 22, l1, 14.5, "#cddcec") + t(x, y + 40, l2, 14.5, "#cddcec"))


def bare(scene, edit=lambda s: s, prefix="q-"):
    """One of the project scenes without its flat backdrop."""
    css, body = scene()
    css, body = art.scoped(prefix, edit(css), re.sub(r'^<rect width="390" height="119"[^>]*/>', "", body))
    return blue(css), blue(body)


def cafe_house():
    with tempfile.TemporaryDirectory() as tmp:
        art.OUT = Path(tmp)
        art.cafe()
        svg, art.OUT = (Path(tmp) / "cafe.svg").read_text(), HERE
    if SEASON != "monsoon":  # rain on the glass only in the rains
        svg = re.sub(r'<path class="fall"[^>]*/>|<g class="slide".*?</g>|<circle [^>]*fill="#e6e8da"[^>]*/>', "", svg)
    css = re.search(r"<style>(.*?)</style>", svg, re.S)[1]
    css = css[css.index("@keyframes"):].replace(art.STILL, "")
    body = re.sub(r'<rect[^>]*url\(#grain\)[^>]*/>|<filter id="grain".*?</filter>', "", svg[svg.index("</style>") + 8:svg.rindex("</svg>")], flags=re.S)
    css, body = art.scoped("c-", css, body)
    x, w = 64, 300; h = w * .625; y = crest(1, x + w / 2) + 4
    b = f'<ellipse cx="{x + w / 2}" cy="{y}" rx="230" ry="16" fill="{AMBER}" opacity=".25"/>' + chimney(x + 226, y - h - 86)
    b += f'<rect x="{x - 26}" y="{y - h - 26:.0f}" width="{w + 100}" height="{h + 28:.0f}" fill="#4a3440"/>'
    b += "".join(f'<path d="M{x - 26} {y - h - 26 + n * 15:.0f}h{w + 100}" stroke="#2c1f30" stroke-width="1.5"/>' for n in range(1, 15))
    b += f'<svg x="{x}" y="{y - h - 10:.0f}" width="{w}" height="{h:.0f}" viewBox="0 0 400 250">{blue(body)}</svg><rect x="{x - 3}" y="{y - h - 13:.0f}" width="{w + 6}" height="{h + 6:.0f}" fill="none" stroke="#2c1f30" stroke-width="6"/><path d="M{x - 9} {y - 5:.0f}h{w + 18}" stroke="{CAP}" stroke-width="6" stroke-linecap="round"/>'
    dx = x + w + 18
    b += f'<path d="M{dx} {y}v-118h44v118z" fill="{NIGHT}"/><path d="M{dx + 6} {y - 62:.0f}v-50h32v50z" fill="{AMBER}" class="win"/><path d="M{dx + 22} {y - 112:.0f}v50M{dx + 6} {y - 87:.0f}h32" stroke="{NIGHT}" stroke-width="2.5"/><circle cx="{dx + 37}" cy="{y - 48:.0f}" r="2.5" fill="{AMBER}"/>'
    b += roof(x - 26, y - h - 26, w + 100, 66, 22)
    add(10, y - h - 125, 470, y + 16, b, css + PUFF + GLOW)
    x = 508
    lines = (("CS undergrad at NIT Hamirpur, 2024 – 2028.", 17), ("I build backend systems and run three Linux", 17), ("servers for my college. Right now I'm working", 17), ("on Lookout and Dheere.", 17))
    b = t(x, 512, seasons.WELCOME[SEASON], 25, SNOW, "s", 'font-weight="700"')
    b += "".join(t(x, 544 + n * 24, s, 15.5, "#e3ecf5") for n, (s, _) in enumerate(lines))
    add(x - 4, 485, W, 630, b)


def signs():
    y = Y0 - 32
    add(0, y - 62, W, y + 6, f'<path d="M0 {y - 50}Q430 {y - 34} 860 {y - 50}" fill="none" stroke="{NIGHT}" stroke-width="2"/>')
    for n, name in enumerate(("LinkedIn", "Email", "X", "LeetCode")):
        m = 107.5 + n * 215; top = y - 50 + 8 * (1 - ((m - 430) / 430) ** 2)
        add(m - 80, y - 52, m + 80, y + 12, f'<g transform="translate({m} {top:.1f})"><g class="swing" style="animation-delay:-{n * 1.1}s"><path d="M-38 0V14M38 0V14" stroke="{NIGHT}" stroke-width="2"/><rect x="-62" y="12" width="124" height="34" rx="3" fill="#5a3f42" stroke="{NIGHT}" stroke-width="2"/><path d="M-63 13q15-8 30-3t32-2 34 1 30 4z" fill="{CAP}"/>{t(0, 35, name, 17, "#ffe9c4", "s", MID + " font-weight=" + chr(34) + "700" + chr(34))}</g></g>',
            "@keyframes swing{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}.swing{animation:swing 4.6s infinite ease-in-out}")


def row1():
    """A door in the rock, and a snail on the lane."""
    g = crest
    css, body = bare(art.linuxquest, lambda s: s.replace("0%,54%", "0%,8%").replace("}68%", "}28%").replace("0%,70%", "0%,34%").replace("77%", "44%").replace("20s", "14s"), "l-")
    body = body.replace("M0 112H390V119H0Z", "M30 60V119M152 60V119").replace("L390 70V119Z", "L366 58L392 119Z")
    body = body.replace('<path d="M30 60V119M152 60V119" fill="%s"/>' % NIGHT, '<path d="M30 30V119M152 30V119" stroke="%s" stroke-width="4"/><path d="M13 31q20-10 50-6t50-2 40 1 16 7z" fill="%s"/>' % (NIGHT, CAP))
    add(4, Y0 + 60, 400, Y0 + ROW, f'<g transform="translate(6 {g(3, 220) - 118:.0f}) scale(1.02)">{body}</g>', css)
    css, body = bare(art.dheere, lambda s: s.replace("0%,50%{", "0%,3%{").replace("97%,100%", "95%,100%").replace("20s", "44s"), "d-")
    body = re.sub(r'<circle cx="195" cy="66" r="44"[^>]*/>|<path d="M0 92Q90 84[^>]*/>', "", body)
    body = re.sub(r'<ellipse cx="\d+" cy="105"[^>]*/><text[^>]*>\d</text>', "", body)
    add(440, Y0 + 80, 856, Y0 + ROW, f'<g transform="translate(456 {g(3, 650) - 97:.0f})">{body}</g>', css)


def row2():
    """The college, and the rope maker."""
    g = crest
    css, body = bare(art.atlas, prefix="a-")
    body = re.sub(r'<circle cx="330" cy="30" r="15"[^>]*/><path d="M0 82L50[^>]*/>|<path d="M0 106H390[^>]*/>|<path d="M(24|42|352|372) 108V80"[^>]*/><ellipse[^>]*/>', "", body).replace('d="M50 38H340V45H50ZM168', f'd="M50 38H340V45H50Z" fill="{NIGHT}"/><path d="M48 38q10-9 60-7t60-1q27-22 27-22t27 22q50 3 70 1t50 7z" fill="{CAP}"/><path d="M178')
    add(4, Y0 + ROW + 70, 416, Y0 + 2 * ROW, f'<ellipse cx="205" cy="{g(4, 200) + 2:.0f}" rx="170" ry="10" fill="{AMBER}" opacity=".2"/><g transform="translate(8 {g(4, 200) - 108:.0f})">{body}</g>', css)
    cutaway("m-", art.chainmerge, 560, g(4, 690) - 8, 250, (4, 4, 372, 112), wall="#22407b")


def row3():
    """The press, and the dairy."""
    g = crest
    cutaway("p-", art.pipedream, 70, g(5, 190) - 3, 250, (40, 0, 310, 112), lambda s: s)
    cutaway("t-", art.plant, 592, g(5, 690) - 2, 178, (92, 0, 206, 116))
    sx, sy = 822, g(5, 822) + 4
    add(800, sy - 110, 846, sy + 4, f'<path d="M804 {sy:.0f}v-84q18-22 36 0v84z" fill="#86a7cc"/><path d="M822 {sy:.0f}v-95q12 1 18 11v84z" fill="{BLUE}"/><path d="M802 {sy - 82:.0f}q20-30 40 0-10 5-20 1t-20-1Z" fill="{CAP}"/>')


LABELS = (
    (0, 0, "LinuxQuest", "Learn Linux through a story-driven CTF,", "all from a terminal. In development."),
    (0, 1, "Dheere", "Moves a science textbook from Hindi", "to English in five slow steps."),
    (1, 0, "Atlas", "One portal for the 14 departments", "of NIT Hamirpur, one window each."),
    (1, 1, "ChainMerge", "Winds transactions from eight", "blockchains into one schema."),
    (2, 0, "Pipedream", "Teaches an agent which LLVM pass", "to run next, to press code smaller."),
    (2, 1, "PLANT//OS", "A simulated dairy with virtual PLCs,", "a control backend and a 3D view."),
    (3, 0, "Lookout", "Settles your Stellar payment channel", "while your own server is dark."),
    (3, 1, "Pulse", "Fishes out prediction market winnings", "people forgot to claim. On testnet."),
)


def shore():
    """Row 4: the lighthouse and the fisher, where the village meets the lake."""
    sea = HILLS[-1][0]
    x, y = 120, sea + 26
    b = f'<path class="beam" d="M{x} {y - 141}L470 {y - 196}V{y - 40}L{x} {y - 129}Z" fill="url(#ray)"/>'
    b += f'<path d="M20 {y + 6}Q60 {y - 24} 96 {y - 22}H150Q190 {y - 18} 214 {y + 6}Z" fill="{NIGHT}"/><path d="M58 {y - 12}Q76 {y - 27} 98 {y - 26}H148Q170 {y - 24} 184 {y - 12}Q160 {y - 18} 122 {y - 16}T58 {y - 12}Z" fill="{CAP}"/>'
    b += f'<path d="M{x - 13} {y - 122}h26l7 100h-40z" fill="{SNOW}"/><path d="M{x} {y - 122}h13l7 100h-13z" fill="{ICE}"/><path d="M{x - 14} {y - 104}h28l1.500 20h-31zM{x - 17} {y - 62}h34l1.500 20h-37z" fill="{RED}"/><path d="M{x - 18} {y - 126}h36v6h-36z" fill="{NIGHT}"/><path d="M{x - 11} {y - 146}h22v20h-22z" fill="{AMBER}"/><path d="M{x} {y - 146}v20" stroke="{NIGHT}" stroke-width="2"/><path d="M{x - 17} {y - 146}l17-15 17 15z" fill="{RED}"/><path d="M{x - 18} {y - 146}l18-19 18 19q-9-1-18-5t-18 5z" fill="{CAP}"/><circle class="lit" cx="{x}" cy="{y - 136}" r="44" fill="url(#halo)"/>'.replace("1.500", "1.5")
    add(0, y - 205, 430, y + 10, f'<clipPath id="lk"><rect width="430" height="{RY(4)}"/></clipPath><g clip-path="url(#lk)">{b}</g>', "@keyframes beam{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(12deg)}}.beam{transform-origin:120px YYpx;animation:beam 8s infinite ease-in-out}".replace("YY", str(round(y - 135))) + GLOW)
    css, body = bare(art.pulse, prefix="u-")
    line = re.search(r'<clipPath id="u-under">.*', body, re.S)[0]
    add(520, sea - 60, 856, sea + 62, f'<g transform="translate(476 {sea - 62:.0f}) scale(1.05)">{line}</g>', css)
    r2 = ""
    for _ in range(34):
        q = R.uniform(14, 60)
        r2 += f'<path class="sea" style="animation-delay:-{R.uniform(0, 7):.1f}s" d="M{R.uniform(0, W - 40):.0f} {R.uniform(sea + 14, sea + 58):.0f}h{q:.0f}" stroke="{R.choice((ICE, BLUE, AMBER))}" stroke-opacity="{R.uniform(.15, .45):.2f}" stroke-width="1.6" stroke-linecap="round"/>'
    add(0, sea, W, sea + 62, r2, SEA)


TOOLS = (("rust Rust", "go Go", "typescript TypeScript", "python Python", "nodedotjs Node.js", "postgresql PostgreSQL"),
         ("linux Linux", "docker Docker", "kubernetes Kubernetes", "terraform Terraform", "solidity Solidity", "stellar Stellar"))


def street():
    """Tools as paper lanterns strung over the village street."""
    icons = json.loads((HERE / "icons.json").read_text())
    b = ""
    for x in range(8, W, 74):  # houses along the street, half hidden by the snow
        w, h = R.randint(52, 66), R.randint(44, 74)
        y = crest(6, x + w / 2) + 14
        b += f'<path d="M{x} {y:.0f}v-{h}h{w}v{h}z" fill="{R.choice((NIGHT, "#132347", "#182c57"))}"/>'
        for n in range(2):
            if R.random() < .85:
                b += f'<path class="win" style="animation-delay:-{R.uniform(0, 5):.1f}s" d="M{x + 9 + n * (w - 32)} {y - h + 12:.0f}h14v17h-14z" fill="{AMBER}"/><path d="M{x + 16 + n * (w - 32)} {y - h + 12:.0f}v17" stroke="{NIGHT}" stroke-width="1.5"/>'
        b += roof(x, y - h, w, R.randint(18, 28), 6) if w > 60 else f'<path d="M{x - 5} {y - h:.0f}L{x + 8} {y - h - 20:.0f}H{x + w - 8}L{x + w + 5} {y - h:.0f}Z" fill="{NIGHT}"/><path d="M{x - 6} {y - h:.0f}L{x + 7} {y - h - 22:.0f}q{w / 2 - 7:.0f}-5 {w - 14} 0L{x + w + 6} {y - h:.0f}q-10 5-17-3t-20 1-{w - 25} 2Z" fill="{CAP}"/>'
    add(0, YS + 150, W, YS + STREET, b, GLOW)
    for i, names in enumerate(TOOLS):
        top, sag = YS + 22 + i * 98, 13
        add(0, top - 2, W, top + 30, f'<path d="M0 {top}Q{W / 2} {top + 2 * sag} {W} {top}" fill="none" stroke="{NIGHT}" stroke-width="2"/>')
        for j, item in enumerate(names):
            slug, name = item.split(" ", 1)
            x = W * (j + .5) / len(names) + (18 if i else -18); f = x / W
            y = top + 4 * sag * f * (1 - f)
            g = f'<g transform="translate({x:.1f} {y:.1f})"><g class="hang" style="animation-delay:-{R.uniform(0, 5):.1f}s"><circle class="lit" style="animation-delay:-{R.uniform(0, 4):.1f}s" cy="36" r="46" fill="url(#halo)"/><path d="M0 0V11" stroke="{NIGHT}" stroke-width="2"/>'
            g += f'<rect x="-26" y="13" width="52" height="46" rx="18" fill="url(#paper)"/><path d="M-23 24Q0 28 23 24M-23 49Q0 53 23 49" fill="none" stroke="{NIGHT}" stroke-opacity=".2"/><path d="M-12 9h24v5h-24zM-12 58h24v5h-24z" fill="{NIGHT}"/><path transform="translate(-13 23) scale(1.083)" d="{icons[slug]}" fill="{NIGHT}"/></g>{t(0, 79, name, 13.5, SNOW, "", MID)}</g>'
            add(x - 50, y - 10, x + 50, y + 88, g, GLOW + "@keyframes hang{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}.hang{animation:hang 5s infinite ease-in-out}")


def lake(people):
    """The guestbook: one lantern for each visitor, tended by Deepa in her boat. Redrawn whenever somebody signs."""
    import guestbook as g
    r, h = random.Random(8), 400
    b = f'<defs><linearGradient id="deep" x2="0" y2="1"><stop stop-color="{WATER}"/><stop offset="1" stop-color="#0d1a3a"/></linearGradient><linearGradient id="hull" x2="0" y2="1"><stop stop-color="#8a5a38"/><stop offset="1" stop-color="#2c1f30"/></linearGradient></defs><rect width="{W}" height="{h}" fill="url(#deep)"/>'
    for _ in range(90):
        b += f'<path class="sea" style="animation-delay:-{r.uniform(0, 7):.1f}s" d="M{r.uniform(-10, W - 20):.0f} {r.uniform(2, h - 14):.0f}h{r.uniform(12, 58):.0f}" stroke="{r.choice((ICE, BLUE, BLUE, AMBER))}" stroke-opacity="{r.uniform(.1, .38):.2f}" stroke-width="1.6" stroke-linecap="round"/>'
    count = len(people)
    b += t(28, 48, {0: "No lanterns yet", 1: "1 lantern on the water"}.get(count, f"{count} lanterns on the water"), 25, SNOW, "s", 'font-weight="700"')
    notes = [(n, m) for n, m in people if m][:2]
    for i, (name, message) in enumerate(notes):
        b += t(28, 72 + i * 20, f"“{message}”  @{name}", 14.5, "#cddcec")
    b += t(832, 48, "Click the lake to light yours", 14.5, "#ffe0a8", "", art.END)
    rows, left = [], people[:13]
    for size, y, k, span in ((4, 330, 1.15, 580), (4, 236, .9, 600), (5, 152, .7, 640)):
        rows.append((left[:size][::-1], y, k, span)); left = left[size:]
    for row, y, k, span in reversed(rows):
        for i, (name, _) in enumerate(row):
            b += g.lantern(span * (i + .5) / len(row) + r.uniform(-14, 14), y + r.uniform(-7, 7), k, name if len(name) <= 15 else name[:14] + "…", r.uniform(0, 5))
    b += f'<g transform="translate(712 322)">{g.boat(random.Random(4))}</g>'
    for x, y, k in ((22, 380, 1.3), (46, 387, 1), (836, 382, 1.3), (812, 388, 1)):
        b += g.flower(x, y, k, x % 50)
    css = GLOW + art.LADY + g.MOTION + SEA
    svg("lake", 0, 0, W, h, f"Guestbook: {count} lanterns floating on the lake, tended by {seasons.KEEPERS[SEASON][0]} in a boat", css, blue(b))


def bed(info, days):
    """The lake bed: one glowing plant for each week of the last year, taller for busier weeks."""
    from stats import streaks
    r, h, ground = random.Random(12), 400, 340
    counts = [n for _, n in days]
    current, longest = streaks(counts)
    best = max(days, key=lambda d: d[1])
    last = days[-364:]
    weeks = [last[i:i + 7] for i in range(0, len(last), 7)]
    sums = [sum(n for _, n in wk) for wk in weeks]
    b = f'<defs><linearGradient id="deep" x2="0" y2="1"><stop stop-color="#12285a"/><stop offset=".6" stop-color="#0a1633"/><stop offset="1" stop-color="#060d20"/></linearGradient><linearGradient id="shaft" x2="0" y2="1"><stop stop-color="{ICE}" stop-opacity=".22"/><stop offset="1" stop-color="{ICE}" stop-opacity="0"/></linearGradient></defs>'
    wave = [(x, 16 + 4 * math.sin(x / 38) + 2 * math.sin(x / 15)) for x in range(-10, W + 11, 8)]
    b += f'<rect width="{W}" height="{h}" fill="#0d1a3a"/><path d="{path(wave)}V{h}H-10Z" fill="url(#deep)"/><path d="{path(wave)}" fill="none" stroke="{ICE}" stroke-opacity=".7" stroke-width="2"/>'
    for x, q in ((120, 30), (260, 46), (430, 26), (600, 54), (760, 34)):  # moonlight coming down
        b += f'<path class="shaft" style="animation-delay:-{x % 7}s" d="M{x} 20h{q}l-{60 + q} 300h-{q * 2}z" fill="url(#shaft)"/>'
    b += f'<path d="{path([(x, ground - 6 + 7 * math.sin(x / 90) + 3 * math.sin(x / 31)) for x in range(-10, W + 11, 10)])}V{h}H-10Z" fill="#0d1a38"/>'
    step, month = (W - 48) / len(sums), None
    top = max(sums) or 1
    for i, (wk, v) in enumerate(zip(weeks, sums)):
        x, tall = 24 + (i + .5) * step, 8 + 168 * math.sqrt(v / top)
        y = ground + 2 + 7 * math.sin(x / 90)
        tone = AMBER if v == top else r.choice(("#7fb4e0", "#9cc7ea", "#6ba0d4"))
        bend = r.choice((-1, 1)) * min(7, tall / 14)
        d = f"M{x:.1f} {y:.1f}Q{x + bend:.1f} {y - tall / 2:.1f} {x:.1f} {y - tall:.1f}"
        leaves = ""
        for n in range(int(tall // 13)):
            u = (n + .6) * 13 / tall
            lx, ly = x + 2 * u * (1 - u) * bend, y - tall * u
            q = 6.5 * (1 - u * .55)
            leaves += f"M{lx:.1f} {ly:.1f}q{-q:.1f}-1 {-q:.1f}-{q:.1f}q{q * .9:.1f} 1 {q:.1f} {q:.1f}q0-{q * .9:.1f} {q:.1f}-{q:.1f}q0 {q * .9:.1f}-{q:.1f} {q:.1f}"
        b += f'<g class="kelp" style="transform-origin:{x:.0f}px {y:.0f}px;animation-delay:-{i * .23:.1f}s"><path d="{d}" fill="none" stroke="{tone}" stroke-width="1.8" stroke-linecap="round"/><path d="{leaves}" fill="{tone}" opacity=".8"/>'
        if v:
            b += f'<circle class="lit" style="animation-delay:-{r.uniform(0, 4):.1f}s" cx="{x:.1f}" cy="{y - tall:.1f}" r="{3 + 9 * v / top:.1f}" fill="{tone}" opacity=".3"/><circle cx="{x:.1f}" cy="{y - tall:.1f}" r="2.4" fill="{SNOW}"/>'
        b += "</g>"
        if wk[0][0].month != month:
            if month is not None and i < len(sums) - 1:
                b += t(round(x, 1), 374, f"{wk[0][0]:%b}", 12, "#9fb6d4", "", MID)
            month = wk[0][0].month
    for x, y in ((70, 352), (212, 356), (396, 351), (575, 357), (742, 351)):  # coins nobody has claimed yet
        b += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="{AMBER}" stroke="{NIGHT}" stroke-width="1.2"/>'
    for n, (y, k, slow) in enumerate(((118, 1, 34), (150, .7, 46), (132, .8, 40), (205, .6, 52))):  # a few fish
        b += f'<g class="fish" style="animation-duration:{slow}s;animation-delay:-{n * 11 + 6}s"><g transform="translate(0 {y}) scale({k})"><path d="M0 0Q12-10 26 0Q12 10 0 0ZM2 0L-9-7Q-6 0-9 7Z" fill="{"#e9875f" if n == 0 else ICE}"/><circle cx="19" cy="-1.5" r="1.5" fill="{NIGHT}"/></g></g>'
    for _ in range(16):
        b += f'<circle class="bubble" style="animation-delay:-{r.uniform(0, 9):.1f}s" cx="{r.uniform(20, W - 20):.0f}" cy="{r.uniform(230, 330):.0f}" r="{r.uniform(1.5, 3.5):.1f}" fill="none" stroke="{ICE}" stroke-opacity=".7"/>'
    facts = ((f"{sum(counts):,}", "contributions"), (info["merged"]["totalCount"], "merged pull requests"), (current, "day streak"), (longest, "longest streak"), (best[1], f"best day, {best[0].day} {best[0]:%b}"))
    for i, (value, name) in enumerate(facts):
        b += t(28 + i * 166, 68, str(value), 27, "#ffd48a" if i == 2 else SNOW, "s", 'font-weight="700"') + t(28 + i * 166, 88, name, 13.5, "#b5c9e2")
    b += t(W / 2, 393, "one plant for each week of the last year, taller when I committed more", 12, "#8ba4c6", "", MID)
    css = GLOW + """@keyframes kelp{0%,100%{transform:rotate(-2.2deg)}50%{transform:rotate(2.2deg)}}.kelp{animation:kelp 7s infinite ease-in-out}
@keyframes fish{from{transform:translateX(-40px)}to{transform:translateX(900px)}}.fish{animation:fish 40s linear infinite}
@keyframes bubble{0%{transform:none;opacity:0}15%{opacity:1}100%{transform:translate(6px,-190px);opacity:0}}.bubble{animation:bubble 9s linear infinite}
@keyframes shaft{50%{opacity:.45}}.shaft{animation:shaft 9s infinite ease-in-out}"""
    svg("bed", 0, 0, W, h, "My year on GitHub as plants on the lake bed: " + ", ".join(f"{v} {n}" for v, n in facts), css, b)


def mosaic(days):
    """Under the lake bed: the contribution graph as a buried mosaic, one tile a day, weeks starting on Sunday."""
    r, h = random.Random(3), 208
    last = days[-365:]
    busy = sorted(n for _, n in last if n) or [1]
    cuts = [busy[int(len(busy) * f)] for f in (.25, .5, .8)]
    first = last[0][0]
    lead = (first.weekday() + 1) % 7
    step = 812 / ((lead + len(last) + 6) // 7)
    b = f'<rect width="{W}" height="{h}" fill="#0d1a38"/>' + t(24, 30, "Every day of the last year", 19, SNOW, "s", 'font-weight="700"')
    month = first.month
    for i, (day, n) in enumerate(last):
        col, row = divmod(lead + i, 7)
        x, y, level = 24 + col * step, 62 + row * step, sum(n > c for c in cuts) + 1 if n else 0
        fill, see = ((SNOW, .07), ("#7fb4e0", .35), ("#7fb4e0", .65), ("#b9dcf5", .95), (AMBER, 1))[level]
        shine = f' class="win" style="animation-delay:-{r.uniform(0, 5):.1f}s"' if level > 2 and r.random() < .4 else ""
        b += f'<rect{shine} x="{x:.1f}" y="{y:.1f}" width="{step - 3:.1f}" height="{step - 3:.1f}" rx="2.5" fill="{fill}" fill-opacity="{see}"/>'
        if day.month != month:
            month = day.month
            b += t(round(x, 1), 54, f"{day:%b}", 11.5, "#b5c9e2")
    b += t(836, 196, "brighter means more commits, orange is a big day", 12, "#b5c9e2", "", art.END)
    svg("mosaic", 0, 0, W, h, f"Contribution graph: {sum(n for _, n in last):,} contributions in the last year", GLOW, b)


def medal():
    """For 50 active days on LeetCode in 2026."""
    points = " ".join(f"{100 + q * math.sin(n * math.pi / 16):.1f},{104 - q * math.cos(n * math.pi / 16):.1f}" for n in range(32) for q in ((58, 51)[n % 2],))
    b = f'<path d="M66 6H94L106 60L84 72ZM134 6H106L94 60L116 72Z" fill="{RED}"/><path d="M76 6h8l14 58-6 4ZM124 6h-8l-14 58 6 4Z" fill="{SNOW}"/>'
    b += f'<g class="spin"><polygon points="{points}" fill="#d9912f"/><circle cx="100" cy="104" r="45" fill="{AMBER}"/><circle cx="100" cy="104" r="39" fill="none" stroke="#a8651c" stroke-width="2" stroke-dasharray="2 5"/>'
    b += t(100, 112, "50", 38, "#5a3410", "s", MID + ' font-weight="700"') + t(100, 130, "DAYS", 13, "#5a3410", "", MID + ' font-weight="700" letter-spacing="2"') + '</g>'
    b += t(100, 186, "LeetCode 2026", 15, "#9aa7b8", "", MID)
    svg("medal", 0, 0, 200, 200, "LeetCode 50 Days Badge 2026", "@keyframes spin{0%,70%,100%{transform:none}78%{transform:scaleX(.1)}86%{transform:none}}.spin{transform-origin:100px 104px;animation:spin 7s infinite ease-in-out}", b)


def svg(name, x, y, w, h, label, css, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label, quote=True)}"><style>text{{font-family:{art.SANS}}}'
           f'.m{{font-family:{art.MONO}}}.s{{font-family:{art.SERIF}}}{css}{art.STILL}</style>{DEFS}{body}</svg>\n')
    colours = seasons.COLOURS[SEASON]
    (OUT / f"{name}.svg").write_text(re.sub(r"#[0-9a-f]{6}", lambda m: colours.get(m[0], m[0]), doc))


def dress(season):
    global SEASON
    SEASON = season
    art.SEASON = season
    _, art.SHAWL, art.FOLD, art.SKIN, art.BLUSH, art.TRIM = seasons.KEEPERS[season]


ALT = {"sky": "Divyansh Jamwal, backend and infrastructure, mostly in Rust and Go. The sky over snow peaks.", "cafe": "The lantern keeper of the season drinks coffee in a mountain cabin, with a cat asleep on the table.",
       "sign-linkedin": "LinkedIn", "sign-email": "Email", "sign-x": "X", "sign-leetcode": "LeetCode",
       "linuxquest": "LinuxQuest: a command opens a door in the mountain.", "dheere": "Dheere: a snail carries a textbook from Hindi to English.", "atlas": "Atlas: a college with 14 windows, one per department.",
       "chainmerge": "ChainMerge: eight threads wound into one rope.", "pipedream": "Pipedream: a block of code pressed smaller.", "plantos": "PLANT//OS: milk bottles filling in a dairy.",
       "street": "Lanterns over the village street: " + ", ".join(x.split(" ", 1)[1] for g in TOOLS for x in g) + ".", "lookout": "Lookout: a lighthouse shining over the lake.", "pulse": "Pulse: a fisher pulling a coin from the lake."}


def paint():
    """Everything that never changes. Painted back to front: each place goes in before the ridge that hides its foundations."""
    global R
    R = random.Random(21); sky(); hill(0)
    for x, h in ((20, 74), (486, 58), (838, 92), (806, 66)): pine(x, crest(1, x) + 6, h)
    cafe_house(); hill(1); signs(); hill(2)
    R = random.Random(5); trail(2, 440, 420)
    for x, h in ((410, 60), (846, 88), (446, 46)): pine(x, crest(3, x) + 6, h)
    for k, row in enumerate((row1, row2, row3)):
        row(); hill(3 + k); trail(3 + k, 420 if k % 2 == 0 else 445, 445 if k % 2 == 0 else 420)
        if k < 2:
            for x, h in (((846, 80), (14, 58), (470, 62)), ((22, 86), (396, 64), (508, 74)))[k]: pine(x, crest(4 + k, x) + 6, h)
            lamppost(388 if k % 2 else 472, crest(3 + k, 430) + 70)
    street(); hill(6); trail(6, 420, 445); lamppost(480, crest(6, 480) + 70); hill(7); shore()
    for k, right, name, l1, l2 in LABELS: label(k, right, name, l1, l2)
    tiles = [("sky", 0, 0, W, SKY), ("cafe", 0, SKY, W, CAFE)] + [(n, i * 215, SKY + CAFE, 215, SIGNS) for i, n in enumerate(("sign-linkedin", "sign-email", "sign-x", "sign-leetcode"))]
    tiles += [(n, (i % 2) * 430, RY(i // 2), 430, ROW) for i, n in enumerate(("linuxquest", "dheere", "atlas", "chainmerge", "pipedream", "plantos"))]
    tiles += [("street", 0, YS, W, STREET), ("lookout", 0, RY(3), 430, ROW), ("pulse", 430, RY(3), 430, ROW)]
    R = random.Random(8)
    for n, x, y, w, h in tiles:
        if h > 280: flakes(x, y, x + w, y + h, 26 if w == W else 10)
    for name, x, y, w, h in tiles:
        inside = [it for it in items if it[0] < x + w and it[2] > x and it[1] < y + h and it[3] > y]
        svg(name, x, y, w, h, ALT[name], "".join(dict.fromkeys(it[5] for it in inside if it[5])), "".join(it[4] for it in inside))


if __name__ == "__main__":
    import guestbook
    import stats
    OUT = Path(sys.argv[2])
    dress(sys.argv[3] if len(sys.argv) > 3 else seasons.today())
    paint()
    lake(guestbook.guests(guestbook.fetch(sys.argv[1])))
    profile, calendar = stats.fetch(sys.argv[1].split("/")[0])
    bed(profile, calendar)
    mosaic(calendar)
    medal()
