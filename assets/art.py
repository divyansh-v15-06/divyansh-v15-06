"""Draws the README artwork. Edit the text here, then run: python3 assets/art.py"""
import json
import math
import random
import re
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans','Noto Sans Devanagari',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
# One night palette for the whole page.
C = dict(bg="#10162c", art="#182040", line="#343e6b", fg="#f4eef6", dim="#aab0d3", hot="#ffb074")
STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
MID = 'text-anchor="middle"'
END = 'text-anchor="end"'

# A dash that travels along a wire.
PULSE = ("@keyframes go{from{stroke-dashoffset:9}to{stroke-dashoffset:-101}}"
         ".p{fill:none;stroke-width:2.5;stroke-linecap:round;stroke-dasharray:8 300;"
         "stroke-dashoffset:-46;animation:go 2.4s linear infinite}")


def save(name, w, h, label, css, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'aria-label="{escape(label)}"><style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}{STILL}</style>'
        f'{body}</svg>\n')


def t(x, y, s, size, fill, cls="", extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


def wire(d, c, delay=0, dur=2.4):
    return (f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>'
            f'<path class="p" pathLength="100" d="{d}" stroke="{c["hot"]}" '
            f'style="animation-delay:{delay}s;animation-duration:{dur}s"/>')


def box(x, y, w, h, c, stroke="line"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c["bg"]}" '
            f'stroke="{c[stroke]}" stroke-width="1.5"/>')


# Each function below draws one card's scene in a 390 x 112 area and returns (css, svg).

def chainmerge(c):
    b = ""
    for i, n in enumerate("ETH SOL ATOM APT SUI DOT BTC STRK".split()):
        y = 14 + i * 12
        b += t(52, y + 3, n, 9, c["dim"], "m", END)
        b += wire(f"M60 {y}C120 {y} 120 56 172 56", c, -round(i * 1.37 % 2.4, 2))
    b += wire("M218 56H262", c, -.6, 1.2) + box(172, 38, 46, 36, c, "hot") + t(195, 61, "{ }", 15, c["hot"], "m", MID)
    for i, (key, w) in enumerate((("chain", 38), ("from", 28), ("to", 34), ("value", 22), ("intent", 40))):
        y = 26 + i * 16
        b += f'<g class="r" style="animation-delay:{i * .18:.2f}s">' + t(270, y, key, 10.5, c["fg"], "m")
        b += f'<rect x="318" y="{y - 7}" width="{w}" height="6" rx="3" fill="{c["line"]}"/></g>'
    return PULSE + "@keyframes r{50%{opacity:.35}}.r{animation:r 2.4s infinite}", b


def lookout(c):
    css = PULSE + """
@keyframes off{0%,18%{opacity:1}26%,88%{opacity:.25}96%,100%{opacity:1}}
@keyframes lab{0%,20%{opacity:0}26%,88%{opacity:1}94%,100%{opacity:0}}
@keyframes send{0%,34%{stroke-dashoffset:9}56%,100%{stroke-dashoffset:-101}}
@keyframes ok{0%,54%{opacity:0}60%,88%{opacity:1}94%,100%{opacity:0}}
.off{opacity:.25;animation:off 10s infinite}.lab{animation:lab 10s infinite}.ok{animation:ok 10s infinite}
.p.send{animation:send 10s linear infinite}"""
    b = wire("M98 34H160", c)
    b += '<g class="off">' + wire("M230 34H292", c, -1) + box(292, 18, 74, 32, c) + t(329, 38, "you", 12, c["fg"], "", MID) + "</g>"
    b += t(329, 66, "offline", 10.5, c["dim"], "lab m", MID)
    b += box(24, 18, 74, 32, c) + t(61, 38, "payer", 12, c["fg"], "", MID)
    b += f'<path d="M195 80V50" stroke="{c["line"]}" stroke-width="1.5"/>'
    b += f'<path class="p send" pathLength="100" d="M195 80V50" stroke="{c["hot"]}"/>'
    b += box(160, 18, 70, 32, c) + t(195, 38, "vault", 12, c["fg"], "", MID)
    b += box(156, 78, 78, 24, c, "hot") + t(195, 94, "lookout", 11.5, c["hot"], "", MID)
    return css, b + t(246, 94, "settled for you", 11, c["hot"], "ok")


def atlas(c):
    b = ""
    for i in range(14):  # one page per department
        x, y = 27 + i % 7 * 49, 12 + i // 7 * 47
        b += box(x, y, 42, 40, c) + f'<circle cx="{x + 11}" cy="{y + 12}" r="4" fill="{c["line"]}"/>'
        b += (f'<path d="M{x + 20} {y + 12}h14M{x + 8} {y + 23}h26M{x + 8} {y + 30}h18" stroke="{c["line"]}" '
              f'stroke-width="2.5" stroke-linecap="round"/>')
        b += (f'<rect class="f" style="animation-delay:{i * .35:.2f}s" x="{x}" y="{y}" width="42" height="40" rx="6" '
              f'fill="{c["hot"]}" fill-opacity=".16" stroke="{c["hot"]}" stroke-width="2"/>')
    return "@keyframes f{0%{opacity:0}3%,9%{opacity:1}22%,100%{opacity:0}}.f{opacity:0;animation:f 5s infinite}", b


def pipedream(c):
    css = """@keyframes s{0%,8%{transform:scaleX(1)}22%,30%{transform:scaleX(.82)}44%,52%{transform:scaleX(.62)}
66%,90%{transform:scaleX(.42)}100%{transform:scaleX(1)}}
.s{transform-box:fill-box;transform-origin:left;animation:s 10s infinite ease-in-out}"""
    b = t(24, 20, "LLVM IR", 10, c["dim"], "m") + t(218, 20, "next pass", 10, c["dim"], "m")
    for i, w in enumerate((128, 96, 142, 84, 116, 104)):
        b += (f'<rect class="s" x="24" y="{29 + i * 13}" width="{w}" height="7" rx="3.5" fill="{c["line"]}" '
              f'style="animation-delay:{i * .06:.2f}s"/>')
    # The policy doesn't pick passes top to bottom, so the highlight doesn't either.
    for i, (name, at) in enumerate((("mem2reg", 9), ("licm", 53), ("simplifycfg", None), ("gvn", 31))):
        y = 28 + i * 20
        b += t(230, y + 11, name, 11, c["fg"], "m")
        if at:
            css += (f"@keyframes k{i}{{0%,{at - 2}%{{opacity:0}}{at}%,{at + 17}%{{opacity:1}}{at + 20}%,100%{{opacity:0}}}}"
                    f".k{i}{{opacity:0;animation:k{i} 10s infinite}}")
            b += (f'<rect class="k{i}" x="218" y="{y - 2}" width="106" height="18" rx="5" fill="{c["hot"]}" '
                  f'fill-opacity=".16" stroke="{c["hot"]}" stroke-width="1.5"/>')
    return css, b


def dheere(c):
    lines = ("घर्षण बल गति को रोकता है।", "Friction गति को रोकता है।", "Frictional force motion को रोकता है।",
             "Frictional force motion को oppose करता है।", "Frictional force opposes motion.")
    css = """@keyframes k{0%,17%{transform:translateX(-240px)}20%,37%{transform:translateX(-180px)}
40%,57%{transform:translateX(-120px)}60%,77%{transform:translateX(-60px)}80%,97%{transform:none}
100%{transform:translateX(-240px)}}.k{animation:k 10s infinite ease-in-out}"""
    b = ""
    for i, s in enumerate(lines):
        a = i * 20
        before = f"0%,{a}%{{opacity:0}}" if i else ""
        css += (f"@keyframes w{i}{{{before}{a + 2 if i else 0}%,{a + 17}%{{opacity:1}}{a + 19}%,100%{{opacity:0}}}}"
                f".w{i}{{opacity:{int(i == 4)};animation:w{i} 10s infinite}}")
        b += t(195, 46, s, 16.5, c["fg"], f"w{i}", MID)
    b += f'<path d="M75 80H315" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{75 + i * 60}" cy="80" r="4" fill="{c["line"]}"/>' for i in range(5))
    b += f'<circle class="k" cx="315" cy="80" r="8" fill="{c["hot"]}"/>'
    return css, b + t(60, 84, "हिंदी", 11, c["dim"], "", END) + t(330, 84, "English", 11, c["dim"])


def linuxquest(c):
    css, b = "@keyframes b{50%{opacity:0}}.b{animation:b 1s steps(1) infinite}", ""
    rows = (("$ ps aux | grep rogue", "fg", 4), ("root  4242  ./rogue --wipe", "dim", 24),
            ("$ kill -9 4242", "fg", 38), ("server restored", "hot", 58))
    for i, (s, colour, at) in enumerate(rows):
        typed = s[0] == "$"
        steps, end = (len(s), at + 16) if typed else (1, at + 1)
        css += (f"@keyframes q{i}{{0%{{transform:scaleX(0)}}{at}%{{transform:scaleX(0);animation-timing-function:steps({steps})}}"
                f"{end}%,94%{{transform:none}}95%,100%{{transform:scaleX(0)}}}}"
                f".q{i}{{transform-origin:28px 0;animation:q{i} 10s infinite}}")
        y = 28 + i * 22
        b += f'<clipPath id="q{i}"><rect class="q{i}" x="28" y="{y - 14}" width="{len(s) * 8 + 14}" height="20"/></clipPath>'
        b += f'<g clip-path="url(#q{i})">' + t(28, y, s, 13, c[colour], "m", 'xml:space="preserve"') + "</g>"
    return css, b + f'<g clip-path="url(#q3)"><rect class="b" x="152" y="83" width="8" height="14" fill="{c["hot"]}"/></g>'


def plant(c):
    css = PULSE + """
@keyframes a{50%{transform:translateY(26px)}}.a{animation:a 7s infinite ease-in-out}.z{animation-delay:-3.5s}
@keyframes n{0%,100%{transform:rotate(-50deg)}50%{transform:rotate(45deg)}}
.n{transform-origin:327px 60px;animation:n 7s infinite ease-in-out}"""
    b = ""
    for i, (x, name) in enumerate(((30, "raw milk"), (168, "storage"))):
        tank = f'x="{x}" y="14" width="66" height="78" rx="12"'
        b += f'<clipPath id="k{i}"><rect {tank}/></clipPath><rect {tank} fill="{c["bg"]}"/>'
        b += (f'<g clip-path="url(#k{i})"><rect class="a{" z" * i}" x="{x}" y="38" width="66" height="90" '
              f'fill="{c["hot"]}" fill-opacity=".3"/></g>')
        b += f'<rect {tank} fill="none" stroke="{c["line"]}" stroke-width="1.5"/>' + t(x + 33, 106, name, 9.5, c["dim"], "m", MID)
    b += wire("M96 78H168", c, 0, 1.6) + f'<circle cx="132" cy="78" r="9" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    b += f'<path d="M129 74l7 4-7 4z" fill="{c["fg"]}"/>' + wire("M234 60H292", c, -1)
    b += f'<circle cx="327" cy="60" r="35" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    b += f'<path d="M303 74A28 28 0 1 1 351 74" fill="none" stroke="{c["line"]}" stroke-width="4"/>'
    b += f'<path class="n" d="M327 60V38" stroke="{c["hot"]}" stroke-width="3" stroke-linecap="round"/>'
    return css, b + f'<circle cx="327" cy="60" r="4" fill="{c["hot"]}"/>' + t(327, 82, "PLC", 9.5, c["dim"], "m", MID)


def pulse(c):
    css = PULSE + """@keyframes c{50%{transform:scaleX(.1)}}
.c{transform-box:fill-box;transform-origin:center;animation:c 2.5s infinite ease-in-out}"""
    d = "M195 20H290A36 36 0 0 1 290 92H100A36 36 0 0 1 100 20Z"
    b = wire(d, c, 0, 5) + f'<path class="p" pathLength="100" d="{d}" stroke="{c["hot"]}" style="animation-duration:5s;animation-delay:-2.5s"/>'
    for x, y, s, w in ((195, 20, "settled market", 112), (290, 92, "claim", 62), (100, 92, "reuse", 62)):
        b += box(x - w / 2, y - 13, w, 26, c) + t(x, y + 4, s, 11.5, c["fg"], "", MID)
    b += (f'<g class="c"><circle cx="195" cy="59" r="13" fill="{c["hot"]}" fill-opacity=".16" stroke="{c["hot"]}" '
          f'stroke-width="2"/><path d="M195 53v12" stroke="{c["hot"]}" stroke-width="2"/></g>')
    return css, b


CARDS = (
    (chainmerge, "ChainMerge", "Rust, TypeScript, Python", "Decodes transactions from eight blockchains", "into one common schema."),
    (lookout, "Lookout", "Rust, Soroban, TypeScript", "Settles your Stellar payment channel while your", "server is down, without your secret key."),
    (atlas, "Atlas", "Go, Next.js, PostgreSQL", "One portal for 14 departments at NIT Hamirpur:", "faculty, publications, patents and projects."),
    (pipedream, "Pipedream", "Python, PPO, LLVM", "A reinforcement learning agent that chooses", "which LLVM optimization pass to run next."),
    (dheere, "Dheere", "Python, FastAPI", "Moves a science textbook page from Hindi to", "English in five steps, at the student's pace."),
    (linuxquest, "LinuxQuest", "Go, TypeScript", "Learn Linux by solving a story-driven CTF,", "entirely from a terminal. In development."),
    (plant, "PLANT//OS", "Go, Python, Modbus TCP", "A simulated dairy plant with virtual PLCs,", "a control backend and a 3D view."),
    (pulse, "Pulse", "TypeScript, Solidity", "Finds unclaimed prediction market winnings", "and puts them back to work. Testnet."),
)


# Each slot flips between two projects.
SLOTS = (("ChainMerge", "Dheere"), ("Lookout", "LinuxQuest"), ("Atlas", "PLANT//OS"), ("Pipedream", "Pulse"))
FLIP = """
@keyframes front{0%,48%{transform:none}50%,98%{transform:scaleX(0)}100%{transform:none}}
@keyframes back{0%,50%{transform:scaleX(0)}52%,96%{transform:none}98%,100%{transform:scaleX(0)}}
.front,.back{transform-origin:195px 0;animation:front 20s infinite}.back{transform:scaleX(0);animation-name:back}"""


def scoped(prefix, css, svg):
    """Prefix names so two scenes can share one file."""
    css = re.sub(r"(@keyframes |animation:)(\w+)", rf"\1{prefix}\2", css)
    css = re.sub(r"\.([a-z]\w*)(?=[.{])", rf".{prefix}\1", css)
    svg = re.sub(r'class="([^"]*)"', lambda m: 'class="' + " ".join(
        n if n == "m" else prefix + n for n in m[1].split()) + '"', svg)
    return css, svg.replace('id="', f'id="{prefix}').replace("url(#", f"url(#{prefix}")


def face(prefix, c, scene, title, stack, l1, l2):
    css, art = scoped(prefix, *scene(c))
    frame = 'x="1" y="1" width="388" height="206" rx="8"'
    b = f'<clipPath id="{prefix}card"><rect {frame}/></clipPath><rect {frame} fill="{c["bg"]}"/>'
    b += f'<g clip-path="url(#{prefix}card)"><rect width="390" height="119" fill="{c["art"]}"/><g transform="translate(0 3)">{art}</g></g>'
    b += f'<path d="M1 119H389" stroke="{c["line"]}"/><rect {frame} fill="none" stroke="{c["line"]}"/>'
    b += t(18, 146, title, 17, c["fg"], "", 'font-weight="600"') + t(372, 145, stack, 11.5, c["dim"], "", END)
    return css, b + t(18, 171, l1, 13.5, c["dim"]) + t(18, 190, l2, 13.5, c["dim"])


def cards():
    info = {card[1]: card for card in CARDS}
    for n, (a, z) in enumerate(SLOTS, 1):
        css1, front = face("a-", C, *info[a])
        css2, back = face("z-", C, *info[z])
        when = f'style="animation-delay:{(n - 1) * .15:.2f}s"'
        save(f"projects-{n}.svg", 390, 208, f"{a} and {z}", css1 + css2 + FLIP,
             f'<g class="front" {when}>{front}</g><g class="back" {when}>{back}</g>')


LANTERN = ('<radialGradient id="halo"><stop stop-color="#ffb066" stop-opacity=".55"/><stop offset="1" stop-color="#ffb066" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="paper" cy=".6"><stop stop-color="#ffe9b8"/><stop offset="1" stop-color="#ff9a5c"/></radialGradient>')
LIT = "@keyframes lit{50%{opacity:.5}}.lit{animation:lit 4s infinite ease-in-out}"


def lamp(x, y, k, delay=0):
    """A small paper lantern hanging from (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle class="lit" style="animation-delay:-{delay:.1f}s" cy="17" r="26" fill="url(#halo)"/>'
            '<path d="M0 0V7" stroke="#7b739a" stroke-width="1.5"/><rect x="-10" y="7" width="20" height="20" rx="8" fill="url(#paper)"/>'
            '<path d="M-5 7H5M-5 27H5" stroke="#3a2430" stroke-width="2.5"/></g>')


def ridge(r, x0, x1, y, rough, steps=6):
    """A natural looking skyline by midpoint displacement."""
    pts = [(x0, y + r.uniform(-rough, rough)), (x1, y + r.uniform(-rough, rough))]
    for _ in range(steps):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + r.uniform(-rough, rough)), b]
        pts, rough = out, rough * .52
    return pts


def path(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


# The Dhauladhar range above Hamirpur: (x, y) of peaks and the saddles between them, for a shore at y = 0.
PEAKS = ((-20, -38), (45, -72), (92, -50), (150, -84), (196, -58), (262, -78), (318, -52), (392, -98), (438, -70), (498, -126),
         (546, -88), (604, -146), (662, -98), (716, -132), (768, -84), (822, -112), (880, -70))


def mountains(w, shore, k=1.0, seed=5):
    """Snow peaks, two forested ridges and mist, standing on a shoreline."""
    r = random.Random(seed)
    peaks = [(x * w / 860, shore + y * k) for x, y in PEAKS]
    line = [peaks[0]]
    for a, b in zip(peaks, peaks[1:]):
        for f in (.25, .5, .75):
            line.append((a[0] + (b[0] - a[0]) * f + r.uniform(-3, 3), a[1] + (b[1] - a[1]) * f + r.uniform(-5, 5) * k))
        line.append(b)
    b = f'<path d="{path(line)}V{shore}H-20Z" fill="url(#rock)"/>'
    for n in range(1, len(peaks) - 1, 2):  # snow catches the last light on the right-hand faces
        at = line.index(peaks[n])
        (px, py), side = peaks[n], line[at:at + 4]
        drop = (shore - py) * .62
        inner = [(px + dx, py + drop * f) for dx, f in ((13, .92), (5, .8), (9, .62), (-1, .52), (4, .34), (-2, .2))]
        b += f'<path d="{path(side + inner)}Z" fill="url(#snow)"/>'
        shade = [line[at - 1], (px - 9, py + drop * .42), (px - 4, py + drop * .3), (px - 5, py + drop * .52), (px, py + drop * .36)]
        b += f'<path d="{path([(px, py)] + shade)}Z" fill="#8f8fc0" opacity=".3"/>'
    b += f'<rect y="{shore - 62 * k:.0f}" width="{w}" height="{62 * k:.0f}" fill="url(#mist)"/>'
    for y, rough, colour in ((-34, 15, "#232a52"), (-15, 10, "#131a38")):
        hill = ridge(r, -10, w + 10, shore + y * k, rough * k)
        b += f'<path d="{path(hill)}V{shore}H-10Z" fill="{colour}"/>'
    return b


SCENE = ('<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0a1024"/><stop offset=".55" stop-color="#232a55"/><stop offset=".85" stop-color="#6a4a68"/><stop offset="1" stop-color="#b06f68"/></linearGradient>'
         '<linearGradient id="water" x2="0" y2="1"><stop stop-color="#4a3a5c"/><stop offset=".35" stop-color="#1c2145"/><stop offset="1" stop-color="#0a1024"/></linearGradient>'
         '<linearGradient id="rock" x2="0" y2="1"><stop stop-color="#4b4f86"/><stop offset="1" stop-color="#383a68"/></linearGradient>'
         '<linearGradient id="snow" x2="0" y2="1"><stop stop-color="#ffe3cf"/><stop offset=".6" stop-color="#d79c9c" stop-opacity=".75"/><stop offset="1" stop-color="#8a6a92" stop-opacity="0"/></linearGradient>'
         '<linearGradient id="mist" x2="0" y2="1"><stop stop-color="#a77a92" stop-opacity="0"/><stop offset="1" stop-color="#a77a92" stop-opacity=".55"/></linearGradient>'
         '<filter id="soft"><feGaussianBlur stdDeviation="1.6 .8"/></filter>'
         '<filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .9  .5 0 0 0 -.17"/></filter>')


def pines(r, xs, y, tall, colour="#080c1c"):
    """Deodars on the bank."""
    b = ""
    for x in xs:
        h = tall * r.uniform(.6, 1.1)
        half = h * .2
        left, right = [], []
        for n in range(1, 7):
            level, reach = y - h * (1 - n / 6.4), half * n / 6
            left += [(x - reach, level), (x - reach * .5, level - h * .02)]
            right += [(x + reach, level), (x + reach * .5, level - h * .02)]
        b += f'<path d="{path([(x, y - h)] + right + [(x + 1.5, y), (x - 1.5, y)] + left[::-1])}Z" fill="{colour}"/>'
    return b


def pier(shore, bottom):
    """A jetty with one lantern left burning."""
    y = bottom - 40
    b = f'<path d="M0 {y}H398L404 {y + 6}H0Z" fill="#0b0f20"/><path d="M0 {y}H398" stroke="#c98a78" stroke-opacity=".55"/>'
    b += "".join(f'<path d="M{x} {y + 6}V{bottom}" stroke="#0b0f20" stroke-width="5"/><path d="M{x + 1} {y + 24}v{bottom - y}" stroke="#0b0f20" stroke-width="9" opacity=".25"/>' for x in range(150, 400, 58))
    b += f'<path d="M384 {y}V{y - 84}Q384 {y - 92} 376 {y - 92}H362" fill="none" stroke="#0b0f20" stroke-width="3" stroke-linecap="round"/>'
    b += f'<ellipse cx="362" cy="{y + 2}" rx="38" ry="3" fill="#ffb066" opacity=".35"/>' + lamp(362, y - 91, 1.05)
    return b + "".join(f'<path d="M{362 - q} {y + 14 + n * 6}h{2 * q}" stroke="#ffb066" stroke-opacity="{.4 - n * .08:.2f}" stroke-width="1.5"/>' for n, q in enumerate((15, 9, 12, 6)))


STACK = (
    ("rust Rust", "go Go", "python Python", "typescript TypeScript", "javascript JavaScript", "cplusplus C++", "solidity Solidity", "gnubash Bash"),
    ("nodedotjs Node.js", "express Express", "flask Flask", "react React", "nextdotjs Next.js", "postgresql PostgreSQL", "sqlite SQLite", "ipfs IPFS"),
    ("linux Linux", "docker Docker", "kubernetes Kubernetes", "terraform Terraform", "amazonaws AWS", "googlecloud Google Cloud", "nginx Nginx", "jenkins Jenkins", "githubactions Actions"),
    ("bitcoin Bitcoin", "ethereum Ethereum", "solana Solana", "stellar Stellar", "aptos Aptos", "sui Sui", "cosmos Cosmos", "polkadot Polkadot", "starknet Starknet"),
)


def lanterns():
    """Tech stack as festival lanterns. Logos come from simple-icons, saved in icons.json."""
    icons = json.loads((OUT / "icons.json").read_text())
    r = random.Random(4)
    w, row = 860, 124
    h = row * len(STACK) + 22
    css = """@keyframes lit{50%{opacity:.55}}.lit{animation:lit 4s infinite ease-in-out}"""
    b = f'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0a1024"/><stop offset="1" stop-color="#2a2547"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#ffb066" stop-opacity=".5"/><stop offset="1" stop-color="#ffb066" stop-opacity="0"/></radialGradient>
<radialGradient id="l0" cy=".6"><stop stop-color="#ffe9b8"/><stop offset="1" stop-color="#ff9a5c"/></radialGradient>
<radialGradient id="l1" cy=".6"><stop stop-color="#fff6df"/><stop offset="1" stop-color="#f3c98b"/></radialGradient>
<radialGradient id="l2" cy=".6"><stop stop-color="#ffd0b0"/><stop offset="1" stop-color="#ee6f5e"/></radialGradient></defs>
<rect width="{w}" height="{h}" rx="8" fill="url(#sky)"/>'''
    for _ in range(60):
        b += f'<circle cx="{r.uniform(4, w - 4):.0f}" cy="{r.uniform(4, h - 4):.0f}" r="{r.uniform(.4, 1.1):.1f}" fill="#dfe6ff" opacity="{r.uniform(.2, .7):.1f}"/>'
    for i, names in enumerate(STACK):
        top, sag, n = 14 + i * row, 16, len(names)
        b += f'<path d="M0 {top}Q{w / 2} {top + 2 * sag} {w} {top}" fill="none" stroke="#6b6385" stroke-width="1.5"/>'
        for j, item in enumerate(names):
            slug, name = item.split(" ", 1)
            x = w * (j + .5) / n
            y = top + 4 * sag * (x / w) * (1 - x / w)
            when = f'style="animation-delay:-{r.uniform(0, 5):.1f}s"'
            b += f'<g transform="translate({x:.1f} {y:.1f})"><g><circle class="lit" {when} cy="39" r="46" fill="url(#halo)"/>'
            b += '<path d="M0 0V12" stroke="#6b6385" stroke-width="1.5"/>'
            b += f'<rect x="-26" y="15" width="52" height="48" rx="19" fill="url(#l{(i + j) % 3})"/>'
            b += '<path d="M-22 26Q0 30 22 26M-22 52Q0 56 22 52" fill="none" stroke="#7a3b22" stroke-opacity=".22"/>'
            b += '<rect x="-12" y="11" width="24" height="5" rx="2" fill="#3a2430"/><rect x="-12" y="62" width="24" height="5" rx="2" fill="#3a2430"/>'
            if slug in icons:
                b += f'<path transform="translate(-13 26) scale(1.083)" d="{icons[slug]}" fill="#3a1d1a"/>'
            else:
                b += t(0, 47, name[:2], 20, "#3a1d1a", "", MID + ' font-weight="700"')
            b += "</g>" + t(0, 86, name, 13, "#efe6f2", "", MID) + "</g>"
    save("stack.svg", w, h, "Tech stack: " + ", ".join(x.split(" ", 1)[1] for g in STACK for x in g), css, b)


def lettering(x, y, k):
    """The name as drawn outlines (Gloock typeface), with a lantern for the dot of the i."""
    name = json.loads((OUT / "name.json").read_text())
    dx, dy = name["dot"]
    b = ('<linearGradient id="ink" x2="0" y2="1"><stop stop-color="#fffaf0"/><stop offset=".6" stop-color="#ffe6c4"/><stop offset="1" stop-color="#ffb98a"/></linearGradient>'
         f'<g transform="translate({x} {y}) scale({k})"><path d="{name["path"]}" fill="#0a1024" opacity=".45" transform="translate(1.5 3)"/><path d="{name["path"]}" fill="url(#ink)"/></g>')
    return b + lamp(x + dx * k, y + dy * k - 17.5, .52)


def night():
    """Header: a festival night on a lake below the Dhauladhar."""
    r = random.Random(15)
    w, h, shore = 860, 360, 246
    css = LIT + """@keyframes ray{0%{stroke-dashoffset:14;opacity:0}4%{opacity:1}26%{stroke-dashoffset:-72;opacity:.9}40%,100%{stroke-dashoffset:-92;opacity:0}}
.ray{fill:none;stroke-width:1.4;stroke-linecap:round;stroke-dasharray:16 300;stroke-dashoffset:-60;animation:ray 12s cubic-bezier(.1,.6,.3,1) infinite both}
@keyframes glow{0%{opacity:0}6%{opacity:.4}30%,100%{opacity:0}}.glow{opacity:.2;animation:glow 12s infinite both}
@keyframes tw{50%{opacity:.25}}.tw{animation:tw 4s infinite}
@keyframes sea{50%{transform:translateX(10px)}}.sea{animation:sea 8s infinite ease-in-out}"""
    b = (f'<defs>{LANTERN}{SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath><clipPath id="lake"><rect y="{shore}" width="{w}" height="{h - shore}"/></clipPath>'
         '<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="16"/></filter></defs>'
         f'<g clip-path="url(#r)"><rect width="{w}" height="{shore}" fill="url(#sky)"/>')
    for _ in range(110):
        cls = "tw" if r.random() < .2 else ""
        y = 150 * r.random() ** 1.5
        b += (f'<circle class="{cls}" cx="{r.uniform(0, w):.0f}" cy="{y + 3:.0f}" r="{r.choice((.4, .5, .6, .8, 1.1))}" fill="#e8ecff" '
              f'opacity="{r.uniform(.25, .9):.1f}" style="animation-delay:-{r.uniform(0, 4):.1f}s"/>')
    bursts = ((668, 62, 50, "#ffc894", 34, 0), (770, 92, 34, "#ff9a8e", 24, 1.6), (560, 84, 30, "#ffe6b0", 22, 5.4))
    for x, y, size, colour, n, delay in bursts:
        when = f'style="animation-delay:{delay}s"'
        b += f'<circle class="glow" {when} cx="{x}" cy="{y}" r="{size * .6:.0f}" fill="{colour}" filter="url(#bl)"/>'
        for ring, count in ((1, n), (.6, n // 2)):
            for i in range(count):
                a = 2 * math.pi * i / count + ring + r.uniform(-.05, .05)
                reach = size * ring * r.uniform(.8, 1.08)
                ex, ey = x + reach * math.cos(a), y + reach * math.sin(a)
                b += (f'<path class="ray" pathLength="100" {when} stroke="{colour}" '
                      f'd="M{x} {y}Q{(x + ex) / 2:.1f} {(y + ey) / 2 - 3:.1f} {ex:.1f} {ey + reach * .2:.1f}"/>')
    b += f'<g id="range">{mountains(w, shore)}</g>'
    for _ in range(54):  # the town along the far bank
        x = r.choice((r.gauss(610, 60), r.gauss(250, 45), r.uniform(0, w)))
        up = r.uniform(2, 11)
        b += f'<circle cx="{x:.0f}" cy="{shore - up:.0f}" r="{r.choice((.7, .9, 1.2))}" fill="#ffd9a0" opacity="{r.uniform(.5, 1):.1f}"/>'
    b += f'<rect y="{shore}" width="{w}" height="{h - shore}" fill="url(#water)"/>'
    b += f'<g clip-path="url(#lake)"><use href="#range" transform="translate(0 {shore * 1.72:.1f}) scale(1 -.72)" opacity=".34" filter="url(#soft)"/>'
    for x, y, size, colour, n, delay in bursts:
        b += f'<ellipse class="glow" style="animation-delay:{delay}s" cx="{x}" cy="{shore + 40}" rx="{size * .5:.0f}" ry="26" fill="{colour}" filter="url(#bl)"/>'
    for i in range(70):  # ripples, finer towards the far bank
        d = r.random() ** 1.4
        y = shore + 3 + d * (h - shore - 6)
        tone = r.choice(("#ffcfa8", "#c9b4d8", "#0a1024"))
        b += (f'<path class="sea" style="animation-delay:-{r.uniform(0, 8):.1f}s" d="M{r.uniform(-10, w):.0f} {y:.1f}h{r.uniform(6, 18) + d * 44:.0f}" '
              f'stroke="{tone}" stroke-opacity="{r.uniform(.08, .3):.2f}" stroke-width="{.6 + d * 1:.1f}"/>')
    b += "</g>" + pier(shore, h)
    b += f'<path d="M0 {h}V318Q46 312 84 326T150 {h}Z" fill="#080c1c"/>' + pines(r, (4, 20, 38, 55, 74, 96), 330, 92)
    b += f'<path d="M{w} {h}V330Q820 326 796 340T756 {h}Z" fill="#080c1c"/>' + pines(r, (806, 826, 843, 858), 344, 74)
    b += f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".22"/></g>'
    b += lettering(36, 80, .54) + t(38, 113, "Backend and infrastructure, mostly in Rust and Go", 16, "#ccd2ee", "", 'letter-spacing=".2"')
    save("night.svg", w, h, "A festival night on a lake below the Dhauladhar mountains. Divyansh Jamwal, backend and infrastructure, mostly in Rust and Go", css, b)


def keeper():
    """Deepa, who looks after the lanterns: teal braid, round glasses, mustard raincoat, red scarf. Origin is the middle of her face."""
    coat, fold, skin, warm, hair, deep = "#e2a83c", "#b47a2c", "#c98d6c", "#a96b54", "#2f8a8c", "#1b5563"
    b = f'<path d="M-27 34Q-34 14-20 12H20Q34 14 27 34Q14 46 0 46T-27 34Z" fill="{fold}"/>'  # hood, folded back
    b += f'<path d="M-27 4C-31-32 31-32 27 4C28 16 27 24 30 31L10 36H-12L-24 30C-22 22-27 14-27 4Z" fill="{deep}"/>'
    b += f'<path d="M-54 104C-56 62-42 46-18 38H18C42 46 56 62 54 104Z" fill="{coat}"/><path d="M-54 104C-55 78-50 62-40 52Q-44 78-38 104ZM54 104C55 78 50 62 40 52Q44 78 38 104Z" fill="{fold}" opacity=".7"/>'
    b += f'<path d="M0 46V104" stroke="{fold}" stroke-width="2"/><path d="M-7 24H7V40H-7Z" fill="{warm}"/>'
    b += '<path d="M-21 32Q0 44 21 32Q26 40 20 46Q0 56-20 46Q-26 40-21 32Z" fill="#c8433f"/><path d="M-20 38Q0 49 21 38" fill="none" stroke="#8f2b33" stroke-width="1.5"/><path d="M-16 45L-24 74L-13 77L-7 49Z" fill="#b53a3a"/><path d="M-24 74l-1 5M-20 75l-1 5M-16 76l-1 5" stroke="#c8433f" stroke-width="1.6"/>'
    # Head: dips a little when she drinks.
    b += f'<g transform="translate(0 7)"><g class="head"><path d="M-22-6C-23 12-12 25 0 27C12 25 23 12 22-6C22-28-22-28-22-6Z" fill="{skin}"/><path d="M-22-5Q-27-4-24 5Q-22 9-20 7ZM22-5Q27-4 24 5Q22 9 20 7Z" fill="{skin}"/>'
    b += '<ellipse cx="-13" cy="12" rx="5" ry="2.6" fill="#e0705c" opacity=".45"/><ellipse cx="13" cy="12" rx="5" ry="2.6" fill="#e0705c" opacity=".45"/>'
    b += '<g class="blink">'
    for x in (-9.8, 9.8):
        b += f'<ellipse cx="{x}" cy="4" rx="5" ry="5.6" fill="#fff8ee"/><g class="look"><ellipse cx="{x}" cy="4.6" rx="3.9" ry="4.9" fill="#b9652a"/><ellipse cx="{x}" cy="6.6" rx="2.8" ry="2.6" fill="#f0a94e"/><ellipse cx="{x}" cy="4.2" rx="2" ry="2.6" fill="#2a1418"/><circle cx="{x + 1.5}" cy="2.2" r="1.3" fill="#fff"/></g>'
        out = 1 if x > 0 else -1
        b += f'<path d="M{x - 5.4} 2.6Q{x} -4 {x + 5.4} 2.6" fill="none" stroke="#2a1a24" stroke-width="2" stroke-linecap="round"/><path d="M{x + out * 5.2:.1f} 2.4l{out * 2} -1.8" stroke="#2a1a24" stroke-width="1.5" stroke-linecap="round"/>'
    b += '</g><g fill="none" stroke="#f0c27a" stroke-width="1" opacity=".9"><circle cx="-9.8" cy="5" r="8.6"/><circle cx="9.8" cy="5" r="8.6"/><path d="M-1.3 4Q0 3 1.3 4"/></g>'
    b += f'<path d="M-14-6.5Q-10-9-6-7.5M6-7.5Q10-9 14-6.5" fill="none" stroke="{deep}" stroke-width="1.6" stroke-linecap="round"/><path d="M-.5 12.2h1.2" stroke="{warm}" stroke-width="1.4" stroke-linecap="round"/><path d="M-3.5 17Q0 20 3.8 16.6" fill="none" stroke="#8a3a3c" stroke-width="1.5" stroke-linecap="round"/>'
    # Fringe swept to one side in loose locks, with two strands framing the face.
    b += f'<path d="M-9-24C-24-24-30-10-27 8C-27 16-25 22-21 27C-22 18-23 8-20 0C-17-4-14-8-11-14C-12-8-13-5-15-2C-8-5-3-10 0-16C0-11-1-8-3-5C5-7 11-11 14-16C17-10 20-5 21 1C23 9 23 17 20 25C26 20 28 12 27 4C30-14 20-29 4-30C-2-30-6-28-9-24Z" fill="{hair}"/>'
    b += '<path d="M-20-10C-16-19-8-24 2-25M8-24C15-22 20-17 22-10" fill="none" stroke="#7fd0c4" stroke-opacity=".65" stroke-width="1.8" stroke-linecap="round"/>'
    b += f'<path d="M-11-14C-9-19-6-22-2-24M0-16C1-20 3-22 6-24M14-16C13-20 11-22 8-24" fill="none" stroke="{deep}" stroke-width="1"/><path d="M5-30Q8-36 14-34M2-30Q1-35-4-36" fill="none" stroke="{hair}" stroke-width="1.6" stroke-linecap="round"/></g></g>'
    # Braid over one shoulder.
    for n in range(5):
        x, y, wide = 26 + n * 1.8 - n * n * .35, 32 + n * 8.6, 7.6 - n * .55
        b += f'<path d="M{x - wide:.1f} {y - 4:.1f}Q{x - 1:.1f} {y - 3:.1f} {x + 1:.1f} {y + 7:.1f}Q{x - wide:.1f} {y + 6:.1f} {x - wide:.1f} {y - 4:.1f}Z" fill="{deep}"/><path d="M{x + wide:.1f} {y - 4:.1f}Q{x + 1:.1f} {y - 3:.1f} {x - 1:.1f} {y + 7:.1f}Q{x + wide:.1f} {y + 6:.1f} {x + wide:.1f} {y - 4:.1f}Z" fill="{hair}"/>'
    b += '<path d="M22 80h10" stroke="#c8433f" stroke-width="3.5" stroke-linecap="round"/>' + f'<path d="M23 82Q22 92 26 97Q32 92 31 82Z" fill="{hair}"/>'
    return b


def hands():
    """Forearms and mug, lifted together for a sip. The elbows stay hidden behind the table."""
    b = '<path d="M-33 116L-13 62M33 116L13 62" stroke="#e2a83c" stroke-width="16" stroke-linecap="round"/><path d="M-20 70l12 4M20 70l-12 4" stroke="#b47a2c" stroke-width="2.5"/>'
    b += '<path d="M-13 46H13V64Q13 70 7 70H-7Q-13 70-13 64Z" fill="#f7eae2"/><path d="M-13 53H13" stroke="#c8433f" stroke-width="2.5"/><ellipse cy="46" rx="13" ry="2.800" fill="#4b2a24" stroke="#f3e4dc" stroke-width="1.500"/>'
    b += '<path d="M-14 53Q-19 58-15 66Q-9 69-7 64Q-5 57-9 54ZM14 53Q19 58 15 66Q9 69 7 64Q5 57 9 54Z" fill="#c98d6c"/><path d="M-13 59h6M-13 62.500h5M13 59h-6M13 62.500h-5" stroke="#a96b54" stroke-width="1"/>'
    return re.sub(r"(\.\d)00\b", r"\1", b)


def cat():
    """Asleep on the table, as always."""
    b = '<ellipse cy="13" rx="42" ry="4" fill="#120c18" opacity=".45"/><g class="breath"><path d="M-34 12C-38-12-6-22 14-16C36-10 42 6 34 12Q0 17-34 12Z" fill="#efe3da"/><path d="M4-17.500Q18-20 28-8Q14-4 4-17.500ZM-12-14Q-2-19 4-17Q0-6-9-7Z" fill="#8b86a8"/></g>'
    b += '<path d="M33 10Q44 16 22 15Q0 18-14 14" fill="none" stroke="#8b86a8" stroke-width="6" stroke-linecap="round"/>'
    b += '<path d="M-41-4L-40-16L-31-10H-25L-17-16L-15-3Q-15 11-28 11T-41-4Z" fill="#efe3da" stroke="#b9a9b4" stroke-width="1"/><path d="M-25-10L-17-16L-15-4Q-20-5-25-10Z" fill="#8b86a8"/><path d="M-41-4L-40-16L-31-10Q-32-4-41-2Z" fill="#8b86a8"/><path d="M-36 0Q-33.500 2.500-31 0M-25 0Q-22.500 2.500-20 0" fill="none" stroke="#3a2430" stroke-width="1.400" stroke-linecap="round"/><path d="M-29.500 4H-26.500L-28 5.500Z" fill="#d98880"/>'
    return re.sub(r"(\.\d)00\b", r"\1", b)


def cafe():
    """Deepa's window seat on a rainy night, with coffee, the cat and a white flower."""
    r = random.Random(11)
    w, h, sill = 400, 250, 186
    css = LIT + """@keyframes fall{from{transform:translateY(-60px)}to{transform:translateY(230px)}}.fall{animation:fall 1s linear infinite}
@keyframes slide{0%{transform:none}35%{transform:translateY(8px)}45%{transform:translateY(46px)}70%{transform:translateY(54px)}100%{transform:translateY(130px);opacity:0}}.slide{animation:slide 9s infinite ease-in}
@keyframes steam{0%{stroke-dashoffset:60;opacity:0}30%{opacity:.4}100%{stroke-dashoffset:-60;opacity:0}}.steam{fill:none;stroke:#fff1e0;stroke-width:2;stroke-linecap:round;stroke-dasharray:20 90;animation:steam 5s infinite linear both}
@keyframes nod{50%{transform:rotate(2.5deg)}}.nod{transform-origin:352px 176px;animation:nod 6s infinite ease-in-out}
@keyframes blink{0%,94%,100%{transform:none}97%{transform:scaleY(.08)}}.blink{transform-origin:0 5px;animation:blink 4.6s infinite}
@keyframes look{0%,38%,66%,100%{transform:none}42%,62%{transform:translate(-1.3px,-1.2px)}}.look{animation:look 12s infinite}
@keyframes sip{0%,72%,96%,100%{transform:none}78%,90%{transform:translateY(-21px)}}.sip{animation:sip 12s infinite ease-in-out}
@keyframes head{0%,72%,96%,100%{transform:none}78%,90%{transform:translateY(3px) rotate(-2deg)}}.head{animation:head 12s infinite ease-in-out}
@keyframes breath{50%{transform:scaleY(1.05)}}.breath{transform-origin:0 13px;animation:breath 4s infinite ease-in-out}
@keyframes ray{0%,38%{stroke-dashoffset:14;opacity:0}40%{opacity:1}56%{stroke-dashoffset:-72;opacity:.9}64%,100%{stroke-dashoffset:-92;opacity:0}}
.ray{fill:none;stroke:#ffc894;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:18 300;stroke-dashoffset:14;opacity:0;animation:ray 12s infinite}"""
    b = (f'<defs>{LANTERN}{SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath><clipPath id="pane"><rect x="14" y="12" width="{w - 28}" height="{sill - 12}"/></clipPath>'
         '<filter id="far"><feGaussianBlur stdDeviation="1.8"/></filter><linearGradient id="wood" x2="0" y2="1"><stop stop-color="#4a2f38"/><stop offset="1" stop-color="#1d1422"/></linearGradient></defs>'
         f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="#1a1322"/><g clip-path="url(#pane)"><g filter="url(#far)"><rect width="{w}" height="150" fill="url(#sky)"/>'
         f'{mountains(w, 140, .8)}<rect y="140" width="{w}" height="60" fill="url(#water)"/>')
    for _ in range(16):  # town lights, out of focus
        b += f'<circle cx="{r.uniform(20, 380):.0f}" cy="{r.uniform(128, 140):.0f}" r="{r.uniform(2, 5):.1f}" fill="#ffc98a" opacity="{r.uniform(.25, .6):.2f}"/>'
    b += "".join(f'<path class="ray" pathLength="100" d="M176 44L{176 + 26 * math.cos(n * .393):.1f} {44 + 26 * math.sin(n * .393):.1f}"/>' for n in range(16)) + "</g>"
    for _ in range(46):
        x, y = r.uniform(10, 390), r.uniform(-20, 20)
        b += f'<path class="fall" style="animation-delay:-{r.uniform(0, 1):.2f}s;animation-duration:{r.uniform(.7, 1.2):.2f}s" d="M{x:.0f} {y:.0f}l-2 {r.uniform(10, 20):.0f}" stroke="#cdd6ff" stroke-opacity="{r.uniform(.12, .35):.2f}"/>'
    for _ in range(60):
        b += f'<circle cx="{r.uniform(16, 384):.0f}" cy="{r.uniform(14, 184):.0f}" r="{r.uniform(.6, 1.7):.1f}" fill="#e6ebff" opacity="{r.uniform(.2, .5):.2f}"/>'
    for _ in range(9):
        x, y = r.uniform(24, 376), r.uniform(14, 90)
        b += f'<g class="slide" style="animation-delay:-{r.uniform(0, 9):.1f}s"><path d="M{x:.0f} {y:.0f}v-22" stroke="#e6ebff" stroke-opacity=".16" stroke-width="1.6"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="1.8" ry="2.6" fill="#f0f3ff" opacity=".75"/></g>'
    b += '</g><path d="M14 12H386V186H14ZM138 12V186M262 12V186M14 70H386" fill="none" stroke="#2a1c28" stroke-width="7"/>'
    b += '<path d="M141 15V186M265 15V186M17 73H386" stroke="#7a4d48" stroke-opacity=".5"/>' + lamp(76, 8, 1.25)
    b += f'<g transform="translate(256 104)">{keeper()}<g class="sip">{hands()}'
    b += "".join(f'<path class="steam" style="animation-delay:-{i * 1.7:.1f}s" d="{d}"/>' for i, d in enumerate(("M-6 42c-5-5 2-8-2-13", "M6 42c5-5-2-8 2-13"))) + "</g></g>"
    b += f'<rect y="{sill}" width="{w}" height="{h - sill}" fill="url(#wood)"/><path d="M0 {sill}H{w}" stroke="#c98a78" stroke-opacity=".6"/><ellipse cx="100" cy="206" rx="110" ry="14" fill="#ffb066" opacity=".12"/>'
    b += '<path d="M0 212H400M0 234H400" stroke="#120c18" stroke-opacity=".5"/>'
    b += '<g class="nod"><path d="M352 206Q350 170 358 132" fill="none" stroke="#7f9a7c" stroke-width="2.5"/><path d="M353 172q14-14 22-12-6 14-22 14Z" fill="#6d8a70"/><g transform="translate(358 128)">'
    b += "".join(f'<ellipse cy="-10" rx="5" ry="10" fill="{"#fffaf4" if n % 2 else "#e9dfe8"}" transform="rotate({n * 45})"/>' for n in range(8))
    b += '<circle r="5" fill="#ffc46b"/></g></g><path d="M337 166H369L365 214H341Z" fill="#cfe0ff" fill-opacity=".2" stroke="#dfe8ff" stroke-opacity=".55"/><path d="M339 184H367L365 213H341Z" fill="#a9c4ff" fill-opacity=".22"/><path d="M343 171l2 36" stroke="#fff" stroke-opacity=".5"/>'
    b += f'<g transform="translate(108 203)">{cat()}</g>'
    b += f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".2"/></g>'
    save("cafe.svg", w, h, "Deepa the lantern keeper drinking coffee by a rainy window, with her cat asleep on the table", css, b)


if __name__ == "__main__":
    night()
    cards()
    lanterns()
    cafe()
