"""The faces and hair of the lantern keepers. All look left; origin is by the ear, about 96 units from crown to chin."""
import random

import art

THIN = '<path d="M-28.5-2.4Q-20.5-5-14 1Q-20-2.8-27-1.6Z" fill="#17282b"/>'


def face(iris, brow, lip, soft=True):
    b = art.features().replace("#6d8791", iris).replace("#66797a", brow).replace("#b0583f", lip)
    if not soft:  # no lashes or blush
        b = b.replace(art.LASH, THIN).replace('fill="#c9694a" opacity=".17"', 'fill="none"')
    return b


def curls(spots, tone, shine):
    b = "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{tone}"/>' for x, y, q in spots)
    return b + "".join(f'<path d="M{x - q * .5:.1f} {y + q * .2:.1f}a{q * .55:.1f} {q * .55:.1f} 0 1 1 {q * .9:.1f} {q * .25:.1f}" fill="none" stroke="{shine}" stroke-width="1.5" stroke-linecap="round"/>' for x, y, q in spots)


def bahar_back():
    return '<g class="hair slow">' + curls(((46, -34, 17), (56, -12, 17), (54, 12, 18), (44, 34, 17), (30, 48, 14), (58, 30, 12), (30, -52, 15)), "#331a18", "#5e352c") + "</g>"


def bahar():
    b = face("#6a4428", "#331a18", "#b8485a")
    b += '<g class="hair">' + curls(((36, 0, 15), (40, 20, 14), (30, 36, 11), (40, -20, 16)), "#43241f", "#7a4a3a") + "</g>"
    b += curls(((-17, -42, 9), (-6, -52, 12), (10, -56, 14), (27, -48, 15), (-9, -38, 9), (6, -40, 13), (22, -30, 14), (14, -20, 9), (25, -10, 11), (-19, -33, 5.5)), "#43241f", "#7a4a3a")
    for x, y, k, c in ((20, -30, 1.1, "#ffc4d3"), (34, -18, .9, "#f59ab4"), (6, -46, .85, "#ffe3ea"), (38, 6, .75, "#ffc4d3"), (28, -48, .7, "#f59ab4")):
        b += f'<g transform="translate({x} {y}) scale({k})">' + "".join(f'<ellipse cy="-6" rx="4" ry="6" fill="{c}" transform="rotate({n * 72})"/>' for n in range(5)) + '<circle r="2.6" fill="#ffd95a"/></g>'
    return b + '<g class="sway"><circle cx="7" cy="20" r="6.5" fill="none" stroke="#edc877" stroke-width="1.8"/></g>'


def suraj():
    b = face("#4f6b3c", "#5a371d", "#a85a45", soft=False)
    b += '<path d="M-31 34Q-22 44-6 38Q6 34 13 20Q8 36-6 43Q-22 50-31 40Z" fill="#7a4a2c" opacity=".3"/>'  # stubble
    b += '<path d="M-22-36Q-10-46 10-46Q38-44 39-14Q38 6 30 20Q24 16 20 8Q19-8 10-10Q4-10 2-2L0 10Q-5 2-5-10Q-6-24-22-32Z" fill="#6e4322"/><path d="M8-38Q30-34 33-10M14-30Q26-24 28-2M-14-37Q-4-34 0-22" fill="none" stroke="#a87038" stroke-width="1.5" stroke-linecap="round"/>'
    b += '<path d="M-22-36q-9 1-12 8q7-2 10 0q-2 3-2 6q5-5 11-6Z" fill="#6e4322"/>'
    return b + ('<g transform="rotate(7 6 -34)"><path d="M-20-38Q-19-70 8-70T38-38Z" fill="#f0cf82"/><path d="M-20-47Q8-39 38-47V-37H-20Z" fill="#2f7f8c"/><path d="M-60-34Q6-50 70-33Q40-26 6-28Q-30-26-60-34Z" fill="#f7dd9b"/>'
                '<path d="M-48-34Q6-44 60-33M-12-64Q6-59 30-62M-16-55Q8-49 35-54" fill="none" stroke="#c9a052" stroke-width="1.4"/></g>')


def megha():
    b = face("#3d8a86", "#1a2430", "#9c3f48")
    # Wet fringe, then the hood that frames her face.
    b += '<path d="M-24-40Q-37-26-35-9Q-31-17-27-20Q-29-10-27-5Q-23-17-18-22Q-17-14-14-9Q-13-22-6-30Q-3-16-4 12Q4 0 6-26L0-44Z" fill="#1d2b3a"/><path d="M-24-34Q-32-24-32-15M-16-34Q-22-24-23-14M-6-36Q-10-26-12-18" fill="none" stroke="#4a6f86" stroke-width="1.4" stroke-linecap="round"/>'
    b += '<path d="M-33-40Q-22-72 16-70Q56-64 57-14Q56 30 48 64Q20 78-14 62Q-2 48 0 26Q6-4-4-26Q-14-40-33-40Z" fill="#e0a52f"/><path d="M-33-40Q-14-46-1-30Q12-6 6 26Q2 50-8 64L-14 62Q-2 48 0 26Q6-4-4-26Q-14-40-33-40Z" fill="#a8741c"/>'
    b += '<path d="M10-60Q42-52 46-12Q46 20 40 58M-8-60Q20-56 28-24" fill="none" stroke="#c58a22" stroke-width="2" stroke-linecap="round"/><path d="M-18-55Q0-66 22-62" fill="none" stroke="#f7dd9b" stroke-width="2.4" stroke-linecap="round"/>'
    return b + "".join(f'<path d="M{x} {y}q3 5 0 7q-3-2 0-7Z" fill="#d5e4e4"/>' for x, y in ((-32, -36), (36, -30), (24, 6), (44, 28), (8, -50)))


def chinar():
    r = random.Random(4)
    b = face("#5b4a3a", "#e6e1d5", "#94503f", soft=False)
    b += '<path d="M-30-11.500Q-21-19-10-11Q-20-13-29-8Z" fill="#efeae0"/><path d="M-11 4l6 3M-11 1l7 0M-24-22q7-3 14 0M-22-27q6-2 12 0M-19 14Q-17 20-20 25" fill="none" stroke="#a87451" stroke-width="1.2" stroke-linecap="round"/>'.replace("500", "5")
    b += '<path d="M2-24Q30-26 38-14Q40 10 28 28Q20 20 18 6Q14-8 4-6L-2 6Q-5-10 2-24Z" fill="#d9d4c8"/><path d="M14-18Q30-12 30 12M20-20Q36-10 34 8" fill="none" stroke="#a9a396" stroke-width="1.3"/>'
    b += '<path d="M-1 2Q4 14 10 20Q8 44-6 62Q-18 82-30 78Q-40 64-36 44Q-34 34-30 31Q-22 36-16 29Q-8 20-1 2Z" fill="#ece7db"/>'
    for n in range(9):
        x = -32 + n * 4.4
        b += f'<path d="M{x:.1f} {36 - n * 1.6:.1f}Q{x - 2:.1f} {54 - n:.1f} {-30 + n * 2.6:.1f} {r.uniform(66, 76) - n * 2:.1f}" fill="none" stroke="#b9b2a3" stroke-width="1.2" stroke-linecap="round"/>'
    b += '<path d="M-34 17Q-40 21-41 28Q-34 28-29 24Q-22 28-13 24Q-18 15-28 15Z" fill="#f6f2e8"/><path d="M-33 20l-5 5M-27 19l5 5" stroke="#b9b2a3" stroke-width="1"/>'
    # A Himachali topi: grey wool with a bright woven band.
    b += '<path d="M-22-46Q-18-64 12-64Q42-62 42-36L40-26Z" fill="#8b8578"/><path d="M-27-34Q-28-50-21-50Q12-52 43-40Q46-28 41-20Q8-32-27-34Z" fill="#8f2f3a"/><path d="M-27-38Q10-37 43-25M-25-47Q10-48 44-36" fill="none" stroke="#edc877" stroke-width="1.8"/>'
    return b + "".join(f'<path d="M{-18 + n * 8.6:.1f} {-46.5 + n * n * .22 + n * .3:.1f}l3.4 4-3.4 4-3.4-4z" fill="{("#e2a23c", "#3f8a6a", "#ece7db")[n % 3]}"/>' for n in range(7))


HEADS = {"spring": bahar, "summer": suraj, "monsoon": megha, "autumn": chinar}
BACKS = {"spring": bahar_back}
FRONTS = {  # collars and buttons, over the shoulders
    "winter": '<path d="M-15 46Q2 58 22 44Q30 50 27 60Q6 78-19 63Q-22 53-15 46Z" fill="#c8553d"/><path d="M-17 55Q4 68 27 53" fill="none" stroke="#8f3326" stroke-width="2"/><path d="M-8 62L-14 98L2 100L6 64Z" fill="#c8553d"/><path d="M-11 82L4 84M-12 90L3 92" stroke="#8f3326" stroke-width="2.4"/>',
    "spring": '<path d="M-15 58Q4 74 23 53" fill="none" stroke="#ffd3dd" stroke-width="4"/><path d="M-15 58Q4 74 23 53" fill="none" stroke="#b8485a" stroke-width="1.4" stroke-dasharray="3 4"/>',
    "summer": '<path d="M-13 57Q2 70 21 53L8 92L-10 112H-24Z" fill="#fbf3e2"/><path d="M-15 55L-30 74L-14 90L-8 68ZM21 50L32 70L14 92L4 68Z" fill="#f28a68"/>',
    "monsoon": '<circle cx="0" cy="84" r="2.8" fill="#f7dd9b"/><circle cx="-3" cy="100" r="2.8" fill="#f7dd9b"/><path d="M8 70Q4 92 4 112" fill="none" stroke="#a8741c" stroke-width="2"/>',
    "autumn": '<path d="M-16 56Q-34 78-34 112H-18Q-18 84-6 64ZM22 50Q44 66 40 112H22Q26 80 12 62Z" fill="#8f2f3a"/><path d="M-25 74V112M32 72V112" stroke="#e2a23c" stroke-width="2.4" stroke-dasharray="4 5"/>',
}
