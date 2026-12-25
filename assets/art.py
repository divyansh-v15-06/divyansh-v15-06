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
THEMES = {
    "dark": dict(bg="#0d1117", art="#151b23", line="#3d444d", fg="#f0f6fc", dim="#9198a1", hot="#ff9166"),
    "light": dict(bg="#ffffff", art="#f6f8fa", line="#c8d1da", fg="#1f2328", dim="#59636e", hot="#bc4c00"),
}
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
        for theme, c in THEMES.items():
            css1, front = face("a-", c, *info[a])
            css2, back = face("z-", c, *info[z])
            when = f'style="animation-delay:{(n - 1) * .15:.2f}s"'
            save(f"projects-{n}-{theme}.svg", 390, 208, f"{a} and {z}", css1 + css2 + FLIP,
                 f'<g class="front" {when}>{front}</g><g class="back" {when}>{back}</g>')


def pier():
    """Someone watching from the pier, seen from behind. A nod to Reze: the bun, the choker, the pin."""
    b = '<path d="M0 270H470V277H0Z" fill="#0a0d1c"/><path d="M0 270H470" stroke="#6d5570" stroke-width="1"/>'
    b += "".join(f'<rect x="{x}" y="277" width="7" height="23" fill="#0a0d1c"/>' for x in range(30, 470, 72))
    b += '<g transform="translate(410 270)">'
    b += '<path d="M-7-40L-6-3H-1L-.5-40ZM.5-40L1-3H6L7-40Z" fill="#b58f96"/><path d="M-7-5H-.5V0H-8ZM.5-5H7L8 0H.5Z" fill="#14101f"/>'
    b += '<path d="M-10-66Q0-63 10-66L14-34Q0-30-14-34Z" fill="#231c38"/>'
    b += '<path d="M-14-88Q-18-72-15-55L-12-55Q-13-70-9-82ZM14-88Q18-72 15-55L12-55Q13-70 9-82Z" fill="#b58f96"/>'
    b += '<path d="M-4-95Q-13-92-15-86L-15-77-10-76-10-64Q0-61 10-64L10-76 15-77 15-86Q13-92 4-95Z" fill="#d9cbd8"/>'
    b += '<path d="M-3.5-101H3.500V-93Q0-91-3.5-93Z" fill="#b58f96"/><path d="M-4-97.500H4V-94.500H-4Z" fill="#0d0a16"/>'
    b += '<circle cx="6.2" cy="-94.5" r="2" fill="none" stroke="#ffcf9a" stroke-width="1"/>'
    b += '<path class="hair" d="M0-124C-11-124-13-114-12-106Q-12-99-9-97Q-6-100-3-97.500Q0-100 3-97.500Q6-100 9-97Q12-99 12-106C13-114 11-124 0-124Z" fill="#3a2550"/>'
    b += '<circle cx="1" cy="-121" r="6" fill="#452c5f"/><path d="M4-126Q8-122 6-117M9-119Q13-112 11-101" fill="none" stroke="#ffb37a" stroke-opacity=".75" stroke-width="1.2"/>'
    return b + '<path d="M13-89Q16.5-86 16-76M12-60L14-36" fill="none" stroke="#ffb37a" stroke-opacity=".7" stroke-width="1.2"/></g>'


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
    css = """@keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}.sway{animation:sway 5s infinite ease-in-out}
@keyframes lit{50%{opacity:.55}}.lit{animation:lit 4s infinite ease-in-out}"""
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
            b += f'<g transform="translate({x:.1f} {y:.1f})"><g class="sway" {when}><circle class="lit" {when} cy="39" r="46" fill="url(#halo)"/>'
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


def night():
    """Header: summer fireworks over a harbour."""
    r = random.Random(15)
    w, h, sea = 860, 300, 212
    css = """@keyframes ray{0%{stroke-dashoffset:14;opacity:0}4%{opacity:1}26%{stroke-dashoffset:-72;opacity:.9}40%,100%{stroke-dashoffset:-92;opacity:0}}
.ray{fill:none;stroke-width:1.8;stroke-linecap:round;stroke-dasharray:13 300;stroke-dashoffset:-60;animation:ray 7s cubic-bezier(.1,.6,.3,1) infinite both}
@keyframes glow{0%{opacity:0}6%{opacity:.5}36%,100%{opacity:0}}.glow{opacity:.3;animation:glow 7s infinite both}
@keyframes tw{50%{opacity:.25}}.tw{animation:tw 4s infinite}
@keyframes sea{50%{transform:translateX(12px)}}.sea{animation:sea 6s infinite ease-in-out}"""
    b = f'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0a1024"/><stop offset=".62" stop-color="#1c2547"/><stop offset="1" stop-color="#5a3f5c"/></linearGradient>
<linearGradient id="water" x2="0" y2="1"><stop stop-color="#3a3150"/><stop offset="1" stop-color="#0a1024"/></linearGradient>
<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath>
<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="16"/></filter></defs>
<g clip-path="url(#r)"><rect width="{w}" height="{sea}" fill="url(#sky)"/><rect y="{sea}" width="{w}" height="{h - sea}" fill="url(#water)"/>'''
    for _ in range(70):
        cls = "tw" if r.random() < .3 else ""
        b += (f'<circle class="{cls}" cx="{r.uniform(0, w):.0f}" cy="{r.uniform(4, 150):.0f}" r="{r.uniform(.4, 1.2):.1f}" '
              f'fill="#dfe6ff" opacity="{r.uniform(.3, .9):.1f}" style="animation-delay:-{r.uniform(0, 4):.1f}s"/>')
    bursts = ((610, 84, 74, "#ffb37a", 30, 0), (742, 66, 52, "#ff7f8e", 24, 1.9),
              (505, 62, 44, "#a9c7ff", 22, 3.6), (690, 122, 40, "#ffe3a3", 20, 5.1))
    for x, y, size, colour, n, delay in bursts:
        when = f'style="animation-delay:{delay}s"'
        b += f'<circle class="glow" {when} cx="{x}" cy="{y}" r="{size * .6:.0f}" fill="{colour}" filter="url(#bl)"/>'
        b += f'<ellipse class="glow" {when} cx="{x}" cy="{sea + 28}" rx="{size * .5:.0f}" ry="22" fill="{colour}" filter="url(#bl)"/>'
        for ring, count in ((1, n), (.58, n // 2)):
            for i in range(count):
                a = 2 * math.pi * i / count + ring
                reach = size * ring * r.uniform(.92, 1.06)
                ex, ey = x + reach * math.cos(a), y + reach * math.sin(a)
                b += (f'<path class="ray" pathLength="100" {when} stroke="{colour}" '
                      f'd="M{x} {y}Q{(x + ex) / 2:.1f} {(y + ey) / 2 - 3:.1f} {ex:.1f} {ey + reach * .16:.1f}"/>')
    b += f'<path d="M0 {sea}V188Q90 172 170 190T340 194T520 200L640 {sea}ZM700 {sea}Q770 184 {w} 180V{sea}Z" fill="#0c1226"/>'
    for _ in range(46):
        x = r.choice((r.uniform(8, 540), r.uniform(770, 855)))
        b += f'<rect x="{x:.0f}" y="{r.uniform(202, 209):.0f}" width="2" height="2" fill="#ffd9a0" opacity="{r.uniform(.5, 1):.1f}"/>'
        b += f'<rect x="{x:.0f}" y="{sea + 3}" width="1.5" height="{r.uniform(6, 20):.0f}" fill="#ffd9a0" opacity=".14"/>'
    for i in range(34):
        b += (f'<path class="sea" style="animation-delay:-{r.uniform(0, 6):.1f}s" d="M{r.uniform(420, 800):.0f} {sea + 5 + i * 2.5:.0f}'
              f'h{r.uniform(10, 46):.0f}" stroke="#ffcfa8" stroke-opacity="{r.uniform(.1, .32):.2f}" stroke-width="1.2"/>')
    b += pier() + "</g>" + t(36, 72, "Divyansh Jamwal", 38, "#fff", "", 'font-weight="600"')
    b += t(37, 102, "Backend and infrastructure, mostly in Rust and Go", 16.5, "#c9d2ea")
    save("night.svg", w, h, "Reze watching fireworks over a harbour at night. Divyansh Jamwal, backend and infrastructure, mostly in Rust and Go", css, b)


if __name__ == "__main__":
    night()
    cards()
    lanterns()
