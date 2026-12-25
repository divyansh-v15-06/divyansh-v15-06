"""Draws the README artwork. Edit the text here, then run: python3 assets/art.py"""
import base64
import json
import math
import random
import re
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans','Noto Sans Devanagari',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
# Flat inks, like a woodblock print: cards are ink on paper (C), scenes are paper on ink (N).
C = dict(bg="#ece2cb", line="#c9bb98", fg="#17282b", dim="#55625a", hot="#bf4f2e")
N = dict(fg="#f4ead2", dim="#b9c2ae", hot="#e0a94a")
SERIF = "Georgia,'Noto Serif','Times New Roman',serif"
STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
MID = 'text-anchor="middle"'
END = 'text-anchor="end"'


def save(name, w, h, label, css, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'aria-label="{escape(label)}"><style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}.s{{font-family:{SERIF}}}{css}{STILL}</style>'
        f'{body}</svg>\n')


def t(x, y, s, size, fill, cls="", extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


# Each function below draws one card's picture in a 390 x 119 area and returns (css, svg).
INK, TEAL, SAGE, PAPER, OCHRE, BRICK, INDIGO = "#17282b", "#3f6361", "#8fa596", "#ece2cb", "#d9a441", "#bf4f2e", "#2c4560"


def ground(colour):
    return f'<rect width="390" height="119" fill="{colour}"/>'


def chainmerge():
    """Eight threads, one per blockchain, pulled into a single rope."""
    css = "@keyframes pull{to{stroke-dashoffset:-56}}.pull{animation:pull 3s linear infinite}@keyframes twist{to{transform:translateX(14px)}}.twist{animation:twist .75s linear infinite}"
    b = ground(INDIGO)
    for i, (name, tone) in enumerate(zip("ETH SOL ATOM APT SUI DOT BTC STRK".split(), (PAPER, OCHRE, SAGE, BRICK) * 2)):
        y = 12 + i * 13.6
        d = f"M50 {y:.1f}C120 {y:.1f} 130 {53 + i * 1.8:.1f} 196 {53 + i * 1.8:.1f}"
        b += t(42, round(y + 3, 1), name, 8.5, PAPER, "m", END) + f'<path d="{d}" fill="none" stroke="{tone}" stroke-width="2.6"/>'
        b += f'<path class="pull" d="{d}" fill="none" stroke="{INK}" stroke-opacity=".45" stroke-width="2.6" stroke-dasharray="3 11"/>'
    b += f'<clipPath id="rope"><path d="M190 51H306V68H190Q184 60 190 51Z"/></clipPath><g clip-path="url(#rope)"><rect x="180" y="50" width="130" height="20" fill="{PAPER}"/><g class="twist">'
    for i in range(12):
        x = 160 + i * 14
        b += f'<path d="M{x} 69Q{x + 5} 58 {x + 16} 50" fill="none" stroke="{(OCHRE, BRICK)[0]}" stroke-width="4"/><path d="M{x + 5} 69Q{x + 10} 58 {x + 21} 50" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    b += '</g></g>' + f'<rect x="306" y="26" width="46" height="67" fill="{PAPER}"/>'
    b += "".join(f'<path d="M306 {31 + n * 8}Q329 {36 + n * 8} 352 {31 + n * 8}" fill="none" stroke="{OCHRE if n % 2 else INK}" stroke-width="{3 if n % 2 else 1.2}"/>' for n in range(8))
    return css, b + f'<path d="M296 16H362V26H296ZM296 93H362V103H296Z" fill="{BRICK}"/><path d="M324 8h10v8h-10zM324 103h10v16h-10z" fill="{INK}"/>'


def dheere():
    """A snail ("dheere" means slowly) carries the textbook from Hindi to English over five stones."""
    css = "@keyframes crawl{0%,50%{transform:none}97%,100%{transform:translateX(196px)}}.crawl{animation:crawl 20s linear infinite}@keyframes inch{50%{transform:scaleX(1.07)}}.inch{transform-origin:70px 90px;animation:inch 1.6s infinite ease-in-out}"
    b = ground(OCHRE) + f'<circle cx="195" cy="66" r="44" fill="{PAPER}" opacity=".55"/><path d="M0 92Q90 84 195 91T390 88V119H0Z" fill="{INK}"/>'
    b += "".join(f'<ellipse cx="{84 + i * 55}" cy="105" rx="19" ry="5" fill="{SAGE}"/>' + t(84 + i * 55, 108.5, str(i + 1), 9, INK, "", MID) for i in range(5))
    for x, word in ((8, "हिंदी"), (318, "English")):
        b += f'<path d="M{x + 32} 40V94" stroke="{INK}" stroke-width="4"/><path d="M{x} 24H{x + 58}L{x + 66} 35L{x + 58} 46H{x}Z" fill="{BRICK}"/>' + t(x + 30, 40, word, 14, PAPER, "", MID + ' font-weight="600"')
    b += f'<g class="crawl"><g class="inch"><path d="M62 92Q74 80 96 84Q116 88 118 72Q120 62 128 65Q135 69 131 79Q126 93 112 93Z" fill="{PAPER}"/><path d="M125 66l-2-11M130 67l5-10" stroke="{PAPER}" stroke-width="2" stroke-linecap="round"/><circle cx="123" cy="54" r="2" fill="{INK}"/><circle cx="135" cy="56" r="2" fill="{INK}"/>'
    b += f'<circle cx="93" cy="71" r="19" fill="{BRICK}"/><path d="M93 71q4-5 7 0t-6 9q-12 0-11-11t14-11q15 2 14 15" fill="none" stroke="{PAPER}" stroke-width="2.4" stroke-linecap="round"/>'
    return css, b + f'<path d="M74 52L93 48L112 52V42L93 38L74 42Z" fill="{INDIGO}"/><path d="M76 50L93 46.500L110 50V40Q100 35 93 39Q86 35 76 40Z" fill="{PAPER}" stroke="{INK}"/><path d="M93 39V46" stroke="{INK}"/></g></g>'.replace(".500", ".5")


def lookout():
    """Your house goes dark, but the lighthouse still brings the boat in."""
    css = """@keyframes beam{0%,100%{transform:rotate(-13deg)}50%{transform:rotate(15deg)}}.beam{transform-origin:304px 29px;animation:beam 7s infinite ease-in-out}
@keyframes out{0%,14%{opacity:1}16%,80%{opacity:0}82%,100%{opacity:1}}.out{animation:out 10s infinite}
@keyframes sail{from{transform:translateX(-14px)}to{transform:translateX(96px)}}.sail{animation:sail 10s infinite alternate ease-in-out}
@keyframes rock{50%{transform:rotate(4deg)}}.rock{transform-origin:128px 90px;animation:rock 3s infinite ease-in-out}
@keyframes swell{50%{transform:translateX(-12px)}}.swell{animation:swell 5s infinite ease-in-out}"""
    b = ground(INK) + "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="{PAPER}"/>' for x, y in ((24, 20), (70, 12), (112, 30), (158, 14), (206, 24), (250, 10), (352, 18), (374, 44)))
    b += f'<path class="beam" d="M304 25L60 2V74L304 33Z" fill="{OCHRE}" opacity=".5"/>'
    b += f'<path d="M0 82Q34 66 70 84L84 119H0Z" fill="{TEAL}"/><path d="M20 74V54L37 41L54 54V76Z" fill="{PAPER}"/><path d="M15 56L37 38L59 56L55 59L37 45L19 59Z" fill="{BRICK}"/><path d="M31 57h12v11H31z" fill="{INK}"/><path class="out" d="M31 57h12v11H31z" fill="{OCHRE}"/>'
    b += f'<g class="sail"><g class="rock"><path d="M108 87H150L142 98H116Z" fill="{BRICK}"/><path d="M128 87V50" stroke="{PAPER}" stroke-width="2"/><path d="M131 52Q149 68 148 83H131ZM125 58Q113 72 112 83H125Z" fill="{PAPER}"/></g></g>'
    b += f'<path d="M264 119Q272 92 292 90H322Q344 94 358 119Z" fill="{TEAL}"/><path d="M295 38H313L319 92H289Z" fill="{PAPER}"/><path d="M294 49H314.500L315.800 61H292.500ZM291.200 73H317L318 84H290Z" fill="{BRICK}"/><path d="M297 22H311V38H297Z" fill="{OCHRE}"/><path d="M293 22L304 12L315 22ZM292 36H316V40H292Z" fill="{BRICK}"/>'.replace("00H", "H").replace("00Z", "Z").replace("00L", "L")
    for n, tone in enumerate((TEAL, INDIGO)):
        y = 98 + n * 9
        b += f'<path class="swell" style="animation-delay:-{n * 2.5}s" d="M-20 {y}' + "q10-6 20 0t20 0" * 11 + f'V130H-20Z" fill="{tone}"/>'
    return css, b


def linuxquest():
    """Type the right command and the door in the mountain opens."""
    word = "$ sudo open door"
    css = (f"@keyframes key{{0%,54%{{transform:scaleX(0);animation-timing-function:steps({len(word)})}}68%,98%{{transform:none}}100%{{transform:scaleX(0)}}}}.key{{transform-origin:28px 0;animation:key 20s infinite}}"
           "@keyframes door{0%,70%{transform:none}77%,97%{transform:scaleX(.16)}100%{transform:none}}.lh,.rh{transform-origin:264px 0;animation:door 20s infinite ease-in-out}.rh{transform-origin:326px 0}"
           "@keyframes fire{50%{transform:scale(.86,1.12)}}.fire{transform-origin:214px 72px;animation:fire .7s infinite ease-in-out}")
    b = ground(TEAL) + f'<path d="M150 119L196 62L222 74L262 8L300 24L330 4L390 70V119Z" fill="{INK}"/><path d="M262 8L300 24L284 34L272 28L256 40L246 34ZM330 4L352 28L338 24L326 34L316 13Z" fill="{PAPER}"/>'
    b += f'<path d="M256 112V66Q256 40 295 40T334 66V112Z" fill="{SAGE}"/><clipPath id="arch"><path d="M264 112V68Q264 48 295 48T326 68V112Z"/></clipPath><g clip-path="url(#arch)"><rect x="260" y="44" width="70" height="70" fill="{OCHRE}"/><path d="M280 112L290 78H300L310 112Z" fill="{PAPER}"/>'
    for cls, x, knob in (("lh", 264, 290), ("rh", 295, 300)):
        b += f'<g class="{cls}"><rect x="{x}" y="44" width="31" height="70" fill="{BRICK}" stroke="{INK}" stroke-width="1.5"/><path d="M{x + 10} 46V112M{x + 21} 46V112M{x} 66h31M{x} 98h31" stroke="{INK}" stroke-opacity=".5" stroke-width="1.5"/><circle cx="{knob}" cy="83" r="2.4" fill="{OCHRE}"/></g>'
    b += f'</g><path d="M0 112H390V119H0Z" fill="{INK}"/>'
    b += f'<path d="M180 112Q180 84 191 80Q203 84 204 112Z" fill="{BRICK}"/><circle cx="192" cy="74" r="7.500" fill="{PAPER}"/><path d="M183 75Q184 63 195 64Q203 67 200 73Q191 70 183 75Z" fill="{INK}"/><path d="M198 90L213 82" stroke="{PAPER}" stroke-width="4" stroke-linecap="round"/><path d="M214 100V74" stroke="{OCHRE}" stroke-width="3"/>'.replace("7.500", "7.5")
    b += f'<path class="fire" d="M214 58Q221 66 218 73H210Q207 66 214 58Z" fill="{OCHRE}"/><rect x="16" y="30" width="150" height="30" fill="{INK}"/><clipPath id="line"><rect class="key" x="28" y="34" width="132" height="22"/></clipPath>'
    return css, b + f'<g clip-path="url(#line)">{t(28, 49, word, 12.5, PAPER, "m", chr(39).join(("xml:space=", "preserve", "")))}</g>'


def atlas():
    """One building with a window for each of the 14 departments."""
    css = "@keyframes lamp{0%{opacity:0}4%,84%{opacity:1}92%,100%{opacity:0}}.lamp{animation:lamp 10s infinite both}@keyframes flag{50%{transform:skewY(9deg) scaleX(.9)}}.flag{transform-origin:196px 10px;animation:flag 2.2s infinite ease-in-out}@keyframes walk{from{transform:translateX(-20px)}to{transform:translateX(410px)}}.walk{animation:walk 19s linear infinite}"
    b = ground(SAGE) + f'<circle cx="330" cy="30" r="15" fill="{PAPER}"/><path d="M0 82L50 50L88 74L140 40L200 78L268 46L318 72L360 52L390 70V119H0Z" fill="{TEAL}"/>'
    b += f'<path d="M58 44H332V108H58Z" fill="{PAPER}"/><path d="M50 38H340V45H50ZM168 38L195 21L222 38Z" fill="{BRICK}"/><path d="M195 22V5" stroke="{INK}" stroke-width="2"/><path class="flag" d="M196 5H214L209 10L214 15H196Z" fill="{OCHRE}"/>'
    for i in range(14):
        x, y = 70 + i % 7 * 37.5, 52 + i // 7 * 26
        b += f'<path d="M{x} {y + 19}V{y + 5}Q{x + 12.5} {y - 5} {x + 25} {y + 5}V{y + 19}Z" fill="{INK}"/>'
        b += f'<g class="lamp" style="animation-delay:{(i * 5 % 14) * .3:.1f}s"><path d="M{x + 2} {y + 18}V{y + 6}Q{x + 12.5} {y - 2} {x + 23} {y + 6}V{y + 18}Z" fill="{OCHRE}"/><path d="M{x + 12.5} {y + 2}V{y + 18}" stroke="{INK}" stroke-width="1.5"/></g>'
    b += f'<path d="M0 106H390V119H0Z" fill="{INK}"/>'
    for x in (24, 42, 352, 372):
        b += f'<path d="M{x} 108V80" stroke="{INK}" stroke-width="3"/><ellipse cx="{x}" cy="76" rx="11" ry="20" fill="{INK}"/>'
    return css, b + f'<g class="walk"><path d="M-5 114Q-5 100 0 99Q6 100 6 114Z" fill="{BRICK}"/><circle cx="1" cy="95" r="3.6" fill="{PAPER}"/><rect x="-8" y="102" width="5" height="7" fill="{OCHRE}"/></g>'


def plant():
    """A bottling line: each bottle stops under the tap, fills and moves on."""
    css = """@keyframes belt{0%,58%{transform:none}96%,100%{transform:translateX(52px)}}.belt{animation:belt 3s infinite ease-in-out}
@keyframes fill{0%,8%{transform:scaleY(0)}54%,100%{transform:none}}.fill{transform-origin:0 98px;animation:fill 3s infinite linear}
@keyframes pour{0%,5%{transform:scaleY(0)}10%,50%{transform:none}55%,100%{transform:scaleY(0)}}.pour{transform-origin:0 48px;animation:pour 3s infinite}
@keyframes wheel{0%,58%{transform:none}96%,100%{transform:rotate(180deg)}}.wheel{transform-box:fill-box;transform-origin:center;animation:wheel 3s infinite ease-in-out}"""
    glass = lambda x: f'M{x - 5} 56H{x + 5}V65Q{x + 12} 70 {x + 12} 77V98H{x - 12}V77Q{x - 12} 70 {x - 5} 65Z'
    b = ground(BRICK) + f'<path d="M0 0H390V8H0Z" fill="{INK}"/><path d="M166 8H224V32Q224 38 216 38H174Q166 38 166 32Z" fill="{PAPER}"/><path d="M166 17H224M166 27H224" stroke="{INK}" stroke-width="1.5"/><path d="M190 38H200V48H190Z" fill="{INK}"/>'
    b += f'<path d="M224 14H300V8M166 24H92V8" fill="none" stroke="{SAGE}" stroke-width="6"/><circle cx="262" cy="14" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><path d="M262 14l4-5" stroke="{BRICK}" stroke-width="2"/><rect class="pour" x="193" y="48" width="4" height="48" fill="{PAPER}"/><g class="belt">'
    for i in range(-5, 5):
        x = 195 + i * 52
        b += f'<path d="{glass(x)}" fill="{INK}" fill-opacity=".28"/>'
        if i >= 0:
            b += f'<clipPath id="g{i}"><path d="{glass(x)}"/></clipPath><g clip-path="url(#g{i})"><rect{" class=" + chr(34) + "fill" + chr(34) if i == 0 else ""} x="{x - 12}" y="69" width="24" height="29" fill="{PAPER}"/></g>'
        b += f'<path d="{glass(x)}" fill="none" stroke="{PAPER}" stroke-width="1.8"/>' + (f'<rect x="{x - 6}" y="53" width="12" height="5" fill="{OCHRE}"/>' if i > 0 else "")
    b += f'</g><path d="M0 98H390V104H0Z" fill="{INK}"/><path d="M0 104H390V119H0Z" fill="{INK}" opacity=".55"/>'
    return css, b + "".join(f'<g class="wheel"><circle cx="{x}" cy="110" r="6" fill="{SAGE}"/><path d="M{x - 5} 110h10" stroke="{INK}" stroke-width="1.5"/></g>' for x in range(13, 390, 26))


def pipedream():
    """A lump of code goes through three presses and comes out smaller."""
    css = """@keyframes ride{0%{transform:translateX(-50px)}18%,26%{transform:translateX(98px)}42%,50%{transform:translateX(195px)}66%,74%{transform:translateX(292px)}94%,100%{transform:translateX(450px)}}.ride{transform:translateX(98px);animation:ride 10s infinite ease-in-out}
@keyframes squash{0%,20%{transform:none}23%,44%{transform:scale(.9,.74)}47%,68%{transform:scale(.76,.52)}71%,100%{transform:scale(.62,.34)}}.squash{transform-origin:0 88px;animation:squash 10s infinite}"""
    b = ground(OCHRE) + f'<path d="M0 88H390V96H0Z" fill="{INK}"/>' + "".join(f'<circle cx="{x}" cy="104" r="7" fill="{INK}"/><circle cx="{x}" cy="104" r="2.5" fill="{OCHRE}"/>' for x in range(14, 390, 30))
    b += f'<g class="ride"><g class="squash"><path d="M-27 88V44Q-27 38-21 38H21Q27 38 27 44V88Z" fill="{PAPER}"/><path d="M-19 49H12M-19 58H18M-19 67H6M-19 76H14" stroke="{INK}" stroke-width="3"/></g></g>'
    for i, (name, at, stop) in enumerate((("mem2reg", 20, 13), ("gvn", 44, 22), ("licm", 68, 30))):
        x = 98 + i * 97
        css += f"@keyframes hit{i}{{0%,{at}%,{at + 8}%,100%{{transform:none}}{at + 3}%{{transform:translateY({stop}px)}}}}.hit{i}{{animation:hit{i} 10s infinite}}"
        b += f'<g class="hit{i}"><path d="M{x - 6}-30H{x + 6}V16H{x - 6}Z" fill="{INK}"/><path d="M{x - 34} 14H{x + 34}V32H{x - 34}Z" fill="{BRICK}"/><path d="M{x - 34} 32H{x + 34}V36H{x - 34}Z" fill="{INK}"/>' + t(x, 27, name, 11, PAPER, "m", MID) + "</g>"
        b += f'<path d="M{x - 40} 0V88M{x + 40} 0V88" stroke="{INK}" stroke-width="3"/>'
    return css, b


def pulse():
    """Forgotten winnings lie on the lake bed until someone fishes them out."""
    css = """@keyframes reel{0%,12%{transform:translateY(0)}40%,48%{transform:translateY(54px)}80%,100%{transform:translateY(0)}}.reel{animation:reel 8s infinite ease-in-out}
@keyframes coin{0%,8%{opacity:1}12%,43%{opacity:0}45%,100%{opacity:1}}.coin{animation:coin 8s infinite}
@keyframes left{0%,43%{opacity:1}45%,92%{opacity:0}100%{opacity:1}}.left{animation:left 8s infinite}
@keyframes drift{50%{transform:translateY(2px) rotate(-1.2deg)}}.drift{transform-origin:150px 60px;animation:drift 4s infinite ease-in-out}"""
    coin = lambda x, y: f'<circle cx="{x}" cy="{y}" r="8" fill="{OCHRE}" stroke="{INK}" stroke-width="1.5"/><path d="M{x} {y - 4}v8" stroke="{INK}" stroke-width="1.8"/>'
    b = ground(SAGE) + f'<circle cx="54" cy="28" r="15" fill="{PAPER}"/><path d="M0 56L60 34L110 52L190 26L260 54L330 32L390 50V64H0Z" fill="{TEAL}"/><path d="M0 60H390V119H0Z" fill="{INDIGO}"/><path d="M0 119V110Q60 98 130 109T280 106T390 108V119Z" fill="{INK}"/>'
    b += "".join(coin(x, y) for x, y in ((40, 104), (92, 99), (156, 106), (296, 101), (345, 104))) + f'<g class="left">{coin(232, 103)}</g>'
    b += "".join(f'<path d="M{x} {y}h{q}" stroke="{SAGE}" stroke-opacity=".7" stroke-width="1.5"/>' for x, y, q in ((20, 72, 26), (74, 80, 18), (250, 70, 30), (320, 78, 24), (270, 86, 14), (180, 76, 20)))
    b += f'<clipPath id="under"><rect x="200" y="20" width="60" height="100"/></clipPath><g clip-path="url(#under)"><g class="reel"><path d="M232-60V41" stroke="{PAPER}" stroke-width="1.2"/><g class="coin">{coin(232, 49)}</g></g></g>'
    b += f'<g class="drift"><path d="M138 50Q138 32 149 28Q161 32 163 50Z" fill="{BRICK}"/><circle cx="150" cy="22" r="6.5" fill="{PAPER}"/><path d="M137 20L151 9L165 20Z" fill="{OCHRE}"/><path d="M158 38L172 34" stroke="{PAPER}" stroke-width="4" stroke-linecap="round"/><path d="M166 40Q200 10 232 20" fill="none" stroke="{INK}" stroke-width="2.2"/><path d="M104 46Q150 56 192 46L180 66H116Z" fill="{INK}"/><path d="M104 46Q150 56 192 46" fill="none" stroke="{PAPER}" stroke-width="2"/></g>'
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


# Each slot shows two projects: the second slides up over the first like the next print in a stack.
SLOTS = (("ChainMerge", "Dheere"), ("Lookout", "LinuxQuest"), ("Atlas", "PLANT//OS"), ("Pipedream", "Pulse"))
SLIDE = """
@keyframes next{0%,47%{transform:translateY(212px)}50%,97%{transform:none}100%{transform:translateY(212px)}}
.next{transform:translateY(212px);animation:next 20s infinite cubic-bezier(.4,0,.2,1)}"""


def scoped(prefix, css, svg):
    """Prefix names so two scenes can share one file."""
    css = re.sub(r"(@keyframes |animation:)(\w+)", rf"\1{prefix}\2", css)
    css = re.sub(r"\.([a-z]\w*)(?=[.,{])", rf".{prefix}\1", css)
    svg = re.sub(r'class="([^"]*)"', lambda m: 'class="' + " ".join(
        n if n in "ms" else prefix + n for n in m[1].split()) + '"', svg)
    return css, svg.replace('id="', f'id="{prefix}').replace("url(#", f"url(#{prefix}")


def face(prefix, scene, title, stack, l1, l2):
    css, art = scoped(prefix, *scene())
    frame = 'width="390" height="208" rx="6"'
    b = f'<clipPath id="{prefix}card"><rect {frame}/></clipPath><g clip-path="url(#{prefix}card)"><rect {frame} fill="{C["bg"]}"/>'
    b += f'<svg width="390" height="119">{art}</svg><path d="M0 119H390" stroke="{INK}" stroke-width="2"/></g>'
    b += t(18, 147, title, 19, C["fg"], "s", 'font-weight="700"') + t(372, 146, stack, 11.5, C["hot"], "", END)
    return css, b + t(18, 171, l1, 13.5, C["dim"]) + t(18, 190, l2, 13.5, C["dim"])


def cards():
    info = {card[1]: card for card in CARDS}
    for n, (a, z) in enumerate(SLOTS, 1):
        css1, front = face("a-", *info[a])
        css2, back = face("z-", *info[z])
        save(f"projects-{n}.svg", 390, 208, f"{a} and {z}", css1 + css2 + SLIDE,
             f'{front}<g class="next" style="animation-delay:{(n - 1) * .25:.2f}s">{back}</g>')


LANTERN = ('<radialGradient id="halo"><stop stop-color="#e0a94a" stop-opacity=".34"/><stop offset="1" stop-color="#e0a94a" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="paper" cy=".6"><stop stop-color="#f3dfae"/><stop offset="1" stop-color="#dc9440"/></radialGradient>')
LIT = "@keyframes lit{50%{opacity:.5}}.lit{animation:lit 4s infinite ease-in-out}"


def lamp(x, y, k, delay=0):
    """A small paper lantern hanging from (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle class="lit" style="animation-delay:-{delay:.1f}s" cy="17" r="26" fill="url(#halo)"/>'
            '<path d="M0 0V7" stroke="#0c181a" stroke-width="1.5"/><rect x="-10" y="7" width="20" height="20" rx="8" fill="url(#paper)"/>'
            '<path d="M-5 7H5M-5 27H5" stroke="#17282b" stroke-width="2.5"/></g>')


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
        b += f'<path d="{path([(px, py)] + shade)}Z" fill="#8fa596" opacity=".3"/>'
    b += f'<rect y="{shore - 62 * k:.0f}" width="{w}" height="{62 * k:.0f}" fill="url(#mist)"/>'
    for y, rough, colour in ((-34, 15, "#274544"), (-15, 10, "#16292b")):
        hill = ridge(r, -10, w + 10, shore + y * k, rough * k)
        b += f'<path d="{path(hill)}V{shore}H-10Z" fill="{colour}"/>'
    return b


SCENE = ('<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#12242a"/><stop offset=".5" stop-color="#2b4a4e"/><stop offset=".85" stop-color="#7f9383"/><stop offset="1" stop-color="#cdb98a"/></linearGradient>'
         '<linearGradient id="water" x2="0" y2="1"><stop stop-color="#4d6a64"/><stop offset=".4" stop-color="#213c40"/><stop offset="1" stop-color="#12242a"/></linearGradient>'
         '<linearGradient id="rock" x2="0" y2="1"><stop stop-color="#3f6361"/><stop offset="1" stop-color="#38595a"/></linearGradient>'
         '<linearGradient id="snow" x2="0" y2="1"><stop stop-color="#f1e8d2"/><stop offset=".75" stop-color="#e3d7ba"/><stop offset="1" stop-color="#b9bda4"/></linearGradient>'
         '<linearGradient id="mist" x2="0" y2="1"><stop stop-color="#cdb98a" stop-opacity="0"/><stop offset="1" stop-color="#cdb98a" stop-opacity=".45"/></linearGradient>'
         '<filter id="soft"><feGaussianBlur stdDeviation="1.6 .8"/></filter>'
         '<filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .9  .5 0 0 0 -.17"/></filter>')


def pines(r, xs, y, tall, colour="#0b1719"):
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
    b = f'<path d="M0 {y}H398L404 {y + 6}H0Z" fill="#0c181a"/><path d="M0 {y}H398" stroke="#a88a5a" stroke-opacity=".55"/>'
    b += "".join(f'<path d="M{x} {y + 6}V{bottom}" stroke="#0c181a" stroke-width="5"/><path d="M{x + 1} {y + 24}v{bottom - y}" stroke="#0c181a" stroke-width="9" opacity=".25"/>' for x in range(150, 400, 58))
    b += f'<path d="M384 {y}V{y - 84}Q384 {y - 92} 376 {y - 92}H362" fill="none" stroke="#0c181a" stroke-width="3" stroke-linecap="round"/>'
    b += f'<ellipse cx="362" cy="{y + 2}" rx="38" ry="3" fill="#e0a94a" opacity=".35"/>' + lamp(362, y - 91, 1.05)
    return b + "".join(f'<path d="M{362 - q} {y + 14 + n * 6}h{2 * q}" stroke="#e0a94a" stroke-opacity="{.4 - n * .08:.2f}" stroke-width="1.5"/>' for n, q in enumerate((15, 9, 12, 6)))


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
    b = f'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#12242a"/><stop offset="1" stop-color="#1f383a"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#e0a94a" stop-opacity=".26"/><stop offset="1" stop-color="#e0a94a" stop-opacity="0"/></radialGradient>
<radialGradient id="l0" cy=".6"><stop stop-color="#f3dfae"/><stop offset="1" stop-color="#dc9440"/></radialGradient>
<radialGradient id="l1" cy=".6"><stop stop-color="#f4ead2"/><stop offset="1" stop-color="#e0c587"/></radialGradient>
<radialGradient id="l2" cy=".6"><stop stop-color="#d98058"/><stop offset="1" stop-color="#c4603c"/></radialGradient></defs>
<rect width="{w}" height="{h}" rx="8" fill="url(#sky)"/>'''
    for _ in range(60):
        b += f'<circle cx="{r.uniform(4, w - 4):.0f}" cy="{r.uniform(4, h - 4):.0f}" r="{r.uniform(.4, 1.1):.1f}" fill="#efe8d6" opacity="{r.uniform(.2, .7):.1f}"/>'
    for i, names in enumerate(STACK):
        top, sag, n = 14 + i * row, 16, len(names)
        b += f'<path d="M0 {top}Q{w / 2} {top + 2 * sag} {w} {top}" fill="none" stroke="#a88a5a" stroke-width="1.5"/>'
        for j, item in enumerate(names):
            slug, name = item.split(" ", 1)
            x = w * (j + .5) / n
            y = top + 4 * sag * (x / w) * (1 - x / w)
            when = f'style="animation-delay:-{r.uniform(0, 5):.1f}s"'
            b += f'<g transform="translate({x:.1f} {y:.1f})"><g><circle class="lit" {when} cy="39" r="46" fill="url(#halo)"/>'
            b += '<path d="M0 0V12" stroke="#a88a5a" stroke-width="1.5"/>'
            b += f'<rect x="-26" y="15" width="52" height="48" rx="19" fill="url(#l{(i + j) % 3})"/>'
            b += '<path d="M-22 26Q0 30 22 26M-22 52Q0 56 22 52" fill="none" stroke="#17282b" stroke-opacity=".22"/>'
            b += '<rect x="-12" y="11" width="24" height="5" rx="2" fill="#17282b"/><rect x="-12" y="62" width="24" height="5" rx="2" fill="#17282b"/>'
            if slug in icons:
                b += f'<path transform="translate(-13 26) scale(1.083)" d="{icons[slug]}" fill="#17282b"/>'
            else:
                b += t(0, 47, name[:2], 20, "#17282b", "", MID + ' font-weight="700"')
            b += "</g>" + t(0, 86, name, 13, "#efe8d6", "", MID) + "</g>"
    save("stack.svg", w, h, "Tech stack: " + ", ".join(x.split(" ", 1)[1] for g in STACK for x in g), css, b)


def lettering(x, y, k):
    """The name as drawn outlines (Gloock typeface), with a lantern for the dot of the i."""
    name = json.loads((OUT / "name.json").read_text())
    dx, dy = name["dot"]
    b = f'<path d="{name["path"]}" fill="{N["fg"]}" transform="translate({x} {y}) scale({k})"/>'
    return b + lamp(x + dx * k, y + dy * k - 17.5, .52)


def night():
    """Header: a moonlit night on a lake below the Dhauladhar."""
    r = random.Random(15)
    w, h, shore = 860, 360, 246
    css = LIT + """@keyframes cloud{50%{transform:translateX(-46px)}}.cloud{animation:cloud 60s infinite ease-in-out}
@keyframes tw{50%{opacity:.25}}.tw{animation:tw 4s infinite}
@keyframes sea{50%{transform:translateX(10px)}}.sea{animation:sea 8s infinite ease-in-out}"""
    b = (f'<defs>{LANTERN}{SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath><clipPath id="lake"><rect y="{shore}" width="{w}" height="{h - shore}"/></clipPath>'
         '</defs>'
         f'<g clip-path="url(#r)"><rect width="{w}" height="{shore}" fill="url(#sky)"/>')
    for _ in range(110):
        cls = "tw" if r.random() < .2 else ""
        y = 150 * r.random() ** 1.5
        b += (f'<circle class="{cls}" cx="{r.uniform(0, w):.0f}" cy="{y + 3:.0f}" r="{r.choice((.4, .5, .6, .8, 1.1))}" fill="#efe8d6" '
              f'opacity="{r.uniform(.25, .9):.1f}" style="animation-delay:-{r.uniform(0, 4):.1f}s"/>')
    b += '<circle cx="688" cy="82" r="47" fill="#f1e8d2"/><path d="M662 66q14-12 28-3t-4 14-24-11ZM700 92q14-6 18 4t-14 8-4-12Z" fill="#dccfae"/>'
    for x, y, q, slow in ((560, 74, 150, 46), (650, 104, 190, 60)):  # long flat clouds
        b += f'<path class="cloud" style="animation-duration:{slow}s" d="M{x} {y}h{q}q9 0 9 4t-9 4h-{q * .3:.0f}q-6 0-6 3.500t-8 3.500h-{q * .45:.0f}q-8 0-8-3.500t-8-3.500h-{q * .12:.0f}q-9 0-9-4t9-4Z" fill="#7f9383" opacity=".8"/>'.replace("500", "5")
    b += f'<g id="range">{mountains(w, shore)}</g>'
    for _ in range(54):  # the town along the far bank
        x = r.choice((r.gauss(610, 60), r.gauss(250, 45), r.uniform(0, w)))
        up = r.uniform(2, 11)
        b += f'<circle cx="{x:.0f}" cy="{shore - up:.0f}" r="{r.choice((.7, .9, 1.2))}" fill="#edc877" opacity="{r.uniform(.5, 1):.1f}"/>'
    b += f'<rect y="{shore}" width="{w}" height="{h - shore}" fill="url(#water)"/>'
    b += f'<g clip-path="url(#lake)"><use href="#range" transform="translate(0 {shore * 1.72:.1f}) scale(1 -.72)" opacity=".34" filter="url(#soft)"/>'
    for n in range(11):  # the moon, broken up on the water
        q = 44 - abs(n - 3) * 4 + r.uniform(-6, 6)
        b += f'<path class="sea" style="animation-delay:-{n * 1.3:.1f}s;animation-duration:{5 + n % 3}s" d="M{688 - q + r.uniform(-6, 6):.0f} {shore + 6 + n * 8.5:.1f}h{2 * q:.0f}" stroke="#f1e8d2" stroke-opacity="{.75 - n * .05:.2f}" stroke-width="{1.6 + n * .2:.1f}" stroke-linecap="round"/>'
    for i in range(70):  # ripples, finer towards the far bank
        d = r.random() ** 1.4
        y = shore + 3 + d * (h - shore - 6)
        tone = r.choice(("#e6d3a6", "#9db0a2", "#12242a"))
        b += (f'<path class="sea" style="animation-delay:-{r.uniform(0, 8):.1f}s" d="M{r.uniform(-10, w):.0f} {y:.1f}h{r.uniform(6, 18) + d * 44:.0f}" '
              f'stroke="{tone}" stroke-opacity="{r.uniform(.08, .3):.2f}" stroke-width="{.6 + d * 1:.1f}"/>')
    b += "</g>" + pier(shore, h)
    b += f'<path d="M0 {h}V318Q46 312 84 326T150 {h}Z" fill="#0b1719"/>' + pines(r, (4, 20, 38, 55, 74, 96), 330, 92)
    b += f'<path d="M{w} {h}V330Q820 326 796 340T756 {h}Z" fill="#0b1719"/>' + pines(r, (806, 826, 843, 858), 344, 74)
    b += f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".22"/></g>'
    b += lettering(36, 80, .54) + t(38, 113, "Backend and infrastructure, mostly in Rust and Go", 16, "#d5d8c2", "", 'letter-spacing=".2"')
    save("night.svg", w, h, "A moonlit night on a lake below the Dhauladhar mountains. Divyansh Jamwal, backend and infrastructure, mostly in Rust and Go", css, b)


# Deepa, who looks after the lanterns: long silver hair, grey eyes, indigo shawl, moon earring. Seen from the side.
SHAWL, FOLD, SKIN, BLUSH, SILVER, STEEL = "#2c4560", "#1b2e43", "#e2bd9b", "#bb8a6c", "#dcded3", "#8fa3a2"
LADY = """@keyframes hair{50%{transform:rotate(-3.5deg) skewX(-3deg)}}.hair{transform-origin:10px -30px;animation:hair 5s infinite ease-in-out}.slow{animation-duration:7s;animation-delay:-2s}
@keyframes lid{0%,93%,99%,100%{opacity:0}94.5%,97%{opacity:1}}.lid{opacity:0;animation:lid 5s infinite}
@keyframes sway{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}.sway{transform-origin:7px 13px;animation:sway 3.4s infinite ease-in-out}"""


def lock(a, z, r, n=6, base=SILVER):
    """A lock of hair between two curves, with a few carved strands."""
    curve = lambda p: f"C{p[1][0]:.1f} {p[1][1]:.1f} {p[2][0]:.1f} {p[2][1]:.1f} {p[3][0]:.1f} {p[3][1]:.1f}"
    b = f'<path d="M{a[0][0]} {a[0][1]}{curve(a)}L{z[3][0]} {z[3][1]}{curve(z[::-1])}Z" fill="{base}"/>'
    for i in range(1, n):
        f = i / n + r.uniform(-.05, .05)
        p = [tuple(a[k][j] * (1 - f) + z[k][j] * f for j in (0, 1)) for k in range(4)]
        b += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}{curve(p)}" fill="none" stroke="{STEEL if i % 3 else "#fbf6e8"}" stroke-width="{r.uniform(.7, 1.5):.1f}" stroke-linecap="round"/>'
    return b


def tresses():
    """The long hair that blows out behind her. Goes under the shawl and head."""
    r = random.Random(6)
    back = (((8, -46), (62, -44), (50, 34), (122, 44)), ((0, -10), (30, 20), (44, 66), (122, 44))), (((10, -40), (50, -20), (40, 60), (104, 84)), ((0, -10), (20, 20), (26, 84), (104, 84)))
    front = (((4, -48), (60, -50), (42, 20), (98, 62)), ((10, -20), (30, 10), (34, 66), (98, 62))), (((14, -40), (48, -20), (30, 50), (70, 104)), ((6, -10), (20, 20), (12, 80), (70, 104)))
    b = '<g class="hair slow">' + "".join(lock(a, z, r, 7, "#a9b8b3") for a, z in back) + "</g>"
    return b + '<g class="hair">' + "".join(lock(a, z, r, 7) for a, z in front) + "</g>"


def head():
    """Her profile, facing left. About 96 units from crown to chin, origin near the ear."""
    r = random.Random(9)
    b = f'<path d="M-9 30Q-5 48-12 70H22Q14 46 18 18Z" fill="{SKIN}"/><path d="M-9 40Q2 37 12 22L18 18Q13 46 18 60Q3 56-7 46Z" fill="{BLUSH}"/>'
    b += (f'<path d="M-20-38C-29-31-32-19-31-9C-31-5-29.5-3-30 0C-32 5-36-1-38 12.500C-38.500 15-35 16-32.500 16.500C-32 18-35 19.500-35 21.200C-35 22.800-32.500 23-31.500 23.500C-32.500 24.500-34.500 25.800-34 27.800C-33.500 29.800-30 30-29.500 32'
          f'C-29.500 34-31.500 37-30 40.500C-28 44.500-22 45-17 43.500C-6 40 6 34 14 22L20-34Z" fill="{SKIN}"/>').replace("36-1-38", "36.500 9-38").replace("00", "")
    b += f'<ellipse cx="-16" cy="16" rx="7" ry="3.4" fill="#c9694a" opacity=".17"/><path d="M-33.500 16.300Q-31 17-30 14.500" fill="none" stroke="{BLUSH}" stroke-width="1.2" stroke-linecap="round"/>'.replace("500", "5").replace("300", "3")
    b += '<path d="M-34.6 21.4Q-34 19.2-31.6 20.2L-27 22.8L-31.6 23.4ZM-33.8 27.2Q-34 25-31.4 24L-27 22.8Q-28.6 27.4-31.6 28.2Z" fill="#b0583f"/><path d="M-31.6 23.4Q-28.4 23.6-26 22" fill="none" stroke="#6b3128" stroke-width=".9" stroke-linecap="round"/>'
    # Eye, seen from the side, and the lid that closes over it.
    b += '<path d="M-27.500-3Q-25.200 1-26.600 5.500Q-20 6-14.500 1.500Q-19-5-27.500-3Z" fill="#f6f0e0"/><ellipse cx="-24.600" cy="1.200" rx="2.500" ry="4.200" fill="#6d8791"/><ellipse cx="-25" cy="1.200" rx="1.300" ry="2.200" fill="#17282b"/><circle cx="-24.200" cy="-.800" r=".900" fill="#fff"/>'.replace("00", "")
    lash = '<path d="M-29.800-2.800Q-20-7.500-12.500 1.500Q-20-3.800-27-2.200Z" fill="#17282b"/>'.replace("00", "")
    b += lash + f'<g class="lid"><path d="M-29.500-5Q-19-8-12 2Q-18 8-27.500 7Z" fill="{SKIN}"/><path d="M-28.500 4Q-20 7.500-12.500 2" fill="none" stroke="#17282b" stroke-width="1.7" stroke-linecap="round"/></g>'.replace("500", "5")
    b += f'<path d="M-29-11.500Q-21-16.500-11-11.500Q-21-14-29-11.500Z" fill="#66797a" stroke="#66797a" stroke-width=".8"/>'.replace("500", "5")
    b += f'<path d="M3-3Q12-7 12 3Q11 11 6 13Q2 9 3-3Z" fill="{SKIN}"/><path d="M6 0Q10-1 9 4L6 8" fill="none" stroke="{BLUSH}" stroke-width="1.2" stroke-linecap="round"/>'
    # Hair swept back over the crown, tucked behind the ear, with one loose lock by the cheek.
    b += lock(((-21, -37), (-14, -58), (30, -62), (38, -18)), ((-21, -37), (-12, -26), (2, -18), (10, -6)), r, 9)
    b += lock(((38, -20), (42, 0), (30, 22), (40, 46)), ((9, -8), (16, 6), (14, 26), (22, 48)), r, 7)
    b += '<g class="hair slow">' + lock(((-20, -37), (-20, -20), (-4, -8), (-6, 34)), ((-15, -40), (-6, -24), (6, -8), (-6, 34)), r, 3) + "</g>"
    return b + '<g class="sway"><path d="M7 12V18" stroke="#f3dfae" stroke-width="1"/><path d="M8.500 18A5.500 5.500 0 1 0 12 26.500A4.800 4.800 0 0 1 8.500 18Z" fill="#edc877"/></g>'.replace("500", "5").replace("800", "8")


def keeper():
    """Deepa at the window table. Origin is by her ear; the table edge sits 112 below."""
    b = tresses() + f'<path d="M-16 58Q-34 70-40 112H84Q80 74 46 62Q32 58 22 52Q4 72-16 58Z" fill="{SHAWL}"/>'
    b += f'<path d="M22 52Q32 58 46 62Q80 74 84 112H62Q58 82 22 52Z" fill="{FOLD}"/><path d="M-16 58Q4 72 22 52Q26 60 20 68Q2 82-22 66Z" fill="{FOLD}"/><path d="M20 68Q28 88 24 112M-22 70Q-26 90-24 112M42 72Q50 90 50 112" fill="none" stroke="{FOLD}" stroke-width="1.8"/>'
    for n in range(7):  # silver embroidery along the shawl's edge
        x, y = 23 + n * 6.2, 57 + n * 8 + n * n * .15
        b += f'<path d="M{x:.1f} {y:.1f}l3.500 4-3.500 4-3.500-4z" fill="none" stroke="{SILVER}" stroke-width="1.1"/>'.replace("500", "5")
    return b + f'<g class="head">{head()}</g>'


def hands():
    """Forearm and cup, lifted together for a sip. The elbow stays hidden behind the table."""
    b = f'<path d="M14 172Q-6 122-42 98" fill="none" stroke="{SHAWL}" stroke-width="25" stroke-linecap="round"/><path d="M22 160Q4 122-34 92" fill="none" stroke="{FOLD}" stroke-width="2"/><path d="M-33 85L-51 107" stroke="{SILVER}" stroke-width="2.4"/><path d="M-37 82L-55 104" stroke="{OCHRE}" stroke-width="1.6"/>'
    b += '<path d="M-78 70H-52V90Q-52 97-59 97H-71Q-78 97-78 90Z" fill="#ece2cb"/><path d="M-78 77H-52" stroke="#bf4f2e" stroke-width="2.6"/><ellipse cx="-65" cy="70" rx="13" ry="2.800" fill="#3b2a20" stroke="#f4ead2" stroke-width="1.500"/>'.replace("800", "8").replace("500", "5")
    return b + f'<path d="M-44 88Q-50 78-58 80L-69 82Q-73 84-69 86L-60 86L-70 88Q-73 91-69 92L-60 91L-68 94Q-70 97-66 97L-54 98Q-47 98-42 100Z" fill="{SKIN}"/><path d="M-69 87L-58 86M-69 92.500L-58 91" stroke="{BLUSH}" stroke-width="1"/>'.replace("500", "5")


def cat():
    """Asleep on the table, as always."""
    b = '<ellipse cy="13" rx="42" ry="4" fill="#120f0c" opacity=".45"/><g class="breath"><path d="M-34 12C-38-12-6-22 14-16C36-10 42 6 34 12Q0 17-34 12Z" fill="#ece2cb"/><path d="M4-17.500Q18-20 28-8Q14-4 4-17.500ZM-12-14Q-2-19 4-17Q0-6-9-7Z" fill="#5f7674"/></g>'
    b += '<path d="M33 10Q44 16 22 15Q0 18-14 14" fill="none" stroke="#5f7674" stroke-width="6" stroke-linecap="round"/>'
    b += '<path d="M-41-4L-40-16L-31-10H-25L-17-16L-15-3Q-15 11-28 11T-41-4Z" fill="#ece2cb" stroke="#b9b195" stroke-width="1"/><path d="M-25-10L-17-16L-15-4Q-20-5-25-10Z" fill="#5f7674"/><path d="M-41-4L-40-16L-31-10Q-32-4-41-2Z" fill="#5f7674"/><path d="M-36 0Q-33.500 2.500-31 0M-25 0Q-22.500 2.500-20 0" fill="none" stroke="#17282b" stroke-width="1.400" stroke-linecap="round"/><path d="M-29.500 4H-26.500L-28 5.500Z" fill="#c4603c"/>'
    return re.sub(r"(\.\d)00\b", r"\1", b)


def cafe():
    """Deepa's window seat on a rainy night, with coffee, the cat and a white flower."""
    r = random.Random(11)
    w, h, sill = 400, 250, 200
    css = LIT + LADY + """@keyframes fall{from{transform:translateY(-60px)}to{transform:translateY(230px)}}.fall{animation:fall 1s linear infinite}
@keyframes slide{0%{transform:none}35%{transform:translateY(8px)}45%{transform:translateY(46px)}70%{transform:translateY(54px)}100%{transform:translateY(130px);opacity:0}}.slide{animation:slide 9s infinite ease-in}
@keyframes steam{0%{stroke-dashoffset:60;opacity:0}30%{opacity:.4}100%{stroke-dashoffset:-60;opacity:0}}.steam{fill:none;stroke:#f4ead2;stroke-width:2;stroke-linecap:round;stroke-dasharray:20 90;animation:steam 5s infinite linear both}
@keyframes nod{50%{transform:rotate(2.5deg)}}.nod{transform-origin:352px 176px;animation:nod 6s infinite ease-in-out}
@keyframes sip{0%,72%,96%,100%{transform:none}78%,90%{transform:translate(19px,-43px) rotate(7deg)}}.sip{transform-origin:-65px 80px;animation:sip 12s infinite ease-in-out}
@keyframes head{0%,72%,96%,100%{transform:none}78%,90%{transform:rotate(3deg)}}.head{transform-origin:6px 50px;animation:head 12s infinite ease-in-out}
@keyframes breath{50%{transform:scaleY(1.05)}}.breath{transform-origin:0 13px;animation:breath 4s infinite ease-in-out}"""
    b = (f'<defs>{LANTERN}{SCENE}<clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath><clipPath id="pane"><rect x="14" y="12" width="{w - 28}" height="{sill - 12}"/></clipPath>'
         '<filter id="far"><feGaussianBlur stdDeviation="1.8"/></filter><linearGradient id="wood" x2="0" y2="1"><stop stop-color="#5a4430"/><stop offset="1" stop-color="#2a2119"/></linearGradient></defs>'
         f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="#12242a"/><g clip-path="url(#pane)"><g filter="url(#far)"><rect width="{w}" height="150" fill="url(#sky)"/>'
         f'<circle cx="196" cy="44" r="21" fill="#f1e8d2"/>{mountains(w, 140, .7)}<rect y="140" width="{w}" height="60" fill="url(#water)"/>')
    for _ in range(16):  # town lights, out of focus
        b += f'<circle cx="{r.uniform(20, 380):.0f}" cy="{r.uniform(128, 140):.0f}" r="{r.uniform(2, 5):.1f}" fill="#edc877" opacity="{r.uniform(.25, .6):.2f}"/>'
    b += '</g>'
    for _ in range(46):
        x, y = r.uniform(10, 390), r.uniform(-20, 20)
        b += f'<path class="fall" style="animation-delay:-{r.uniform(0, 1):.2f}s;animation-duration:{r.uniform(.7, 1.2):.2f}s" d="M{x:.0f} {y:.0f}l-2 {r.uniform(10, 20):.0f}" stroke="#dfe6da" stroke-opacity="{r.uniform(.12, .35):.2f}"/>'
    for _ in range(60):
        b += f'<circle cx="{r.uniform(16, 384):.0f}" cy="{r.uniform(14, 184):.0f}" r="{r.uniform(.6, 1.7):.1f}" fill="#e6e8da" opacity="{r.uniform(.2, .5):.2f}"/>'
    for _ in range(9):
        x, y = r.uniform(24, 376), r.uniform(14, 90)
        b += f'<g class="slide" style="animation-delay:-{r.uniform(0, 9):.1f}s"><path d="M{x:.0f} {y:.0f}v-22" stroke="#e6e8da" stroke-opacity=".16" stroke-width="1.6"/><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="1.8" ry="2.6" fill="#f1efe0" opacity=".75"/></g>'
    b += '</g><path d="M14 12H386V200H14ZM138 12V200M262 12V200M14 78H386" fill="none" stroke="#2b231b" stroke-width="7"/>'
    b += '<path d="M141 15V200M265 15V200M17 81H386" stroke="#8a7048" stroke-opacity=".5"/>' + lamp(76, 8, 1.4)
    b += f'<g transform="translate(284 88)">{keeper()}<g class="sip">{hands()}'
    b += "".join(f'<path class="steam" style="animation-delay:-{i * 1.7:.1f}s" d="{d}"/>' for i, d in enumerate(("M-70 64c-5-5 2-8-2-14", "M-60 64c5-5-2-8 2-14"))) + "</g></g>"
    b += f'<rect y="{sill}" width="{w}" height="{h - sill}" fill="url(#wood)"/><path d="M0 {sill}H{w}" stroke="#a88a5a" stroke-opacity=".6"/><ellipse cx="100" cy="220" rx="110" ry="14" fill="#e0a94a" opacity=".12"/>'
    b += '<path d="M0 222H400M0 240H400" stroke="#120f0c" stroke-opacity=".5"/>'
    b += '<g transform="translate(-318 14)">'
    b += '<g class="nod"><path d="M352 206Q350 170 358 132" fill="none" stroke="#7f9a7c" stroke-width="2.5"/><path d="M353 172q14-14 22-12-6 14-22 14Z" fill="#6d8a70"/><g transform="translate(358 128)">'
    b += "".join(f'<ellipse cy="-10" rx="5" ry="10" fill="{"#f6efdd" if n % 2 else "#dcd6c0"}" transform="rotate({n * 45})"/>' for n in range(8))
    b += '<circle r="5" fill="#e0a94a"/></g></g><path d="M337 166H369L365 214H341Z" fill="#d5dfd0" fill-opacity=".2" stroke="#e6e8da" stroke-opacity=".55"/><path d="M339 184H367L365 213H341Z" fill="#a9c2b4" fill-opacity=".22"/><path d="M343 171l2 36" stroke="#fff" stroke-opacity=".5"/>' + '</g>'
    b += f'<g transform="translate(122 219)">{cat()}</g>'
    b += f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".2"/></g>'
    save("cafe.svg", w, h, "Deepa the lantern keeper looking out at the moon over coffee, with her cat asleep on the table", css, b)


def portrait():
    """Divyansh's own picture (portrait.webp) in a print frame. The drawing is untouched: the view drifts, lights twinkle, petals fall and the prompt blinks."""
    r = random.Random(3)
    w, h = 420, 384
    data = base64.b64encode((OUT / "portrait.webp").read_bytes()).decode()
    css = "@keyframes petal{from{transform:translate(0,0) rotate(0)}to{transform:translate(-190px,470px) rotate(400deg)}}.petal{animation:petal 14s linear infinite}"
    css += "@keyframes view{50%{transform:scale(1.07) translate(-5px,4px)}}.view{transform-origin:210px 190px;animation:view 16s infinite ease-in-out}@keyframes cur{0%,50%{opacity:0}51%,100%{opacity:1}}.cur{opacity:0;animation:cur 1.2s infinite}@keyframes tw{0%,100%{opacity:.05}50%{opacity:.75}}.tw{opacity:.2;animation:tw 4s infinite ease-in-out}"
    b = f'<clipPath id="r"><rect x="9" y="9" width="{w - 18}" height="{h - 18}" rx="3"/></clipPath><rect width="{w}" height="{h}" rx="7" fill="{PAPER}"/>'
    b += f'<g clip-path="url(#r)"><g class="view"><image href="data:image/webp;base64,{data}" x="9" y="9" width="{w - 18}" height="{h - 18}" preserveAspectRatio="xMidYMid slice"/>'
    b += '<rect class="cur" x="365.5" y="173" width="13" height="7.5" fill="#27457d"/>'
    for x, y in ((32, 98), (48, 120), (81, 121), (24, 28), (100, 35), (366, 44), (402, 92), (380, 115), (399, 120), (372, 146), (64, 30), (330, 24)):
        b += f'<circle class="tw" style="animation-delay:-{r.uniform(0, 4):.1f}s;animation-duration:{r.uniform(3, 6):.1f}s" cx="{x}" cy="{y}" r="{r.uniform(2, 4.5):.1f}" fill="#eef5ff"/>'
    b += "</g>"
    for _ in range(18):
        long = r.uniform(11, 19)
        b += (f'<g transform="translate({r.uniform(40, w + 170):.0f} -30) scale({r.choice((.7, 1, 1.3, 2)):.1f})"><path class="petal" style="animation-delay:-{r.uniform(0, long):.1f}s;animation-duration:{long:.1f}s" '
              f'd="M0-6Q6-2 0 6Q-4 0 0-6Z" fill="#f6faff" opacity="{r.uniform(.6, .95):.2f}"/></g>')
    save("portrait.svg", w, h, "A dark-haired, green-eyed character resting her chin on her hands in a field of white flowers", css, b + "</g>")


if __name__ == "__main__":
    night()
    cards()
    lanterns()
    cafe()
    portrait()
