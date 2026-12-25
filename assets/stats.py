"""Draws the cards that change daily. Run by .github/workflows/contribution-graph-art.yml.

Usage: GITHUB_TOKEN=... python3 assets/stats.py USERNAME OUTPUT_DIR
"""
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request
from collections import Counter
from pathlib import Path

import art
from art import C, END, MID, t

# Repositories to leave out of "Latest work", and nicer names for the rest.
HIDDEN = {"achievements-vault", "ok", "aisp", "sanjay", "neetcode-submissions", "tempcsebase"}
NAMES = {"Watchtower": "Lookout", "PLANT-OS": "PLANT//OS", "linux": "LinuxQuest", "atlas": "Atlas",
         "pipedream": "Pipedream", "pulse": "Pulse", "AGEIS-F": "Aegis-F"}


def query(q):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in data:
        sys.exit(str(data["errors"]))
    return data["data"]["user"]


def fetch(user):
    who = f'user(login:"{user}")'
    info = query(f"""{{{who}{{createdAt merged:pullRequests(states:MERGED){{totalCount}}
        repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,orderBy:{{field:PUSHED_AT,direction:DESC}})
        {{nodes{{name pushedAt primaryLanguage{{name}} defaultBranchRef{{target{{... on Commit{{messageHeadline}}}}}}}}}}}}}}""")
    today = dt.datetime.now(dt.timezone.utc).date()
    years = "".join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z")'
                    "{contributionCalendar{weeks{contributionDays{date contributionCount}}}}"
                    for y in range(int(info["createdAt"][:4]), today.year + 1))
    days = {d["date"]: d["contributionCount"] for y in query(f"{{{who}{{{years}}}}}").values()
            for w in y["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
    # The calendar follows the profile's timezone, which can be a day ahead of UTC.
    return info, [(dt.date.fromisoformat(d), n) for d, n in sorted(days.items()) if d <= today.isoformat() or n]


def streaks(counts):
    longest = run = current = 0
    for n in counts:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # Today may still be empty, and that doesn't end a streak.
    for n in reversed(counts if counts[-1] else counts[:-1]):
        if not n:
            break
        current += 1
    return current, longest


def panel(w, h, title=""):
    b = f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="8" fill="{C["bg"]}" stroke="{C["line"]}"/>'
    return b + (t(18, 32, title, 15, C["fg"], "", 'font-weight="600"') if title else "")


def skyline(info, days):
    """One building per week. The taller the building, the more contributions."""
    w, h, ground = 860, 330, 282
    r = random.Random(3)
    counts = [n for _, n in days]
    current, longest = streaks(counts)
    best = max(days, key=lambda d: d[1])
    facts = ((f"{sum(counts):,}", "contributions"), (info["merged"]["totalCount"], "merged pull requests"), (current, "day streak"),
             (longest, "longest streak"), (best[1], f"best day, {best[0].day} {best[0]:%b}"))
    last = days[-364:]
    weeks = [last[i:i + 7] for i in range(0, len(last), 7)]
    sums = [sum(n for _, n in wk) for wk in weeks]
    css = "@keyframes up{from{transform:translateY(170px)}}.up{animation:up 1.1s cubic-bezier(.2,.8,.3,1) both}@keyframes win{50%{opacity:.25}}.win{animation:win 5s infinite}"
    b = (f'<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#0a1024"/><stop offset=".6" stop-color="#1c2547"/><stop offset="1" stop-color="#5a3f5c"/></linearGradient>'
         f'<clipPath id="c"><rect width="{w}" height="{ground}"/></clipPath><clipPath id="r"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs>'
         f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="#0a1024"/><rect width="{w}" height="{ground}" fill="url(#s)"/>')
    for _ in range(60):
        b += f'<circle cx="{r.uniform(0, w):.0f}" cy="{r.uniform(4, 200):.0f}" r="{r.uniform(.4, 1.1):.1f}" fill="#dfe6ff" opacity="{r.uniform(.2, .8):.1f}"/>'
    b += '<g clip-path="url(#c)">'
    step, month = (w - 40) / len(sums), None
    labels = ""
    for i, (wk, v) in enumerate(zip(weeks, sums)):
        x, bw = 20 + i * step, step - 2
        # Square root keeps quiet weeks visible next to the busiest one.
        tall = 5 + 145 * math.sqrt(v / (max(sums) or 1))
        b += f'<g class="up" style="animation-delay:{i * .015:.2f}s"><rect x="{x:.1f}" y="{ground - tall:.1f}" width="{bw:.1f}" height="{tall:.1f}" fill="{"#0d1330" if i % 2 else "#121a3d"}"/>'
        for k in range(int((tall - 6) // 9)):
            for side in (2.6, 8.2):
                if r.random() < .72:
                    cls = f' class="win" style="animation-delay:-{r.uniform(0, 5):.1f}s"' if r.random() < .15 else ""
                    b += f'<rect{cls} x="{x + side:.1f}" y="{ground - tall + 5 + k * 9:.1f}" width="3" height="4" fill="{r.choice(("#ffb074", "#ffd9a0", "#ffe9b8"))}"/>'
        b += "</g>"
        if wk[0][0].month != month:
            if month is not None and i < len(sums) - 1:
                labels += t(round(x, 1), 303, f"{wk[0][0]:%b}", 11.5, C["dim"])
            month = wk[0][0].month
    b += "</g>" + f'<path d="M0 {ground}H{w}" stroke="#6d5570"/>' + labels
    for i, (value, label) in enumerate(facts):
        x = 24 + i * 166
        b += t(x, 48, str(value), 29, C["hot"] if i == 2 else C["fg"], "", 'font-weight="600"') + t(x, 69, label, 13, C["dim"])
    b += t(w / 2, 321, "each building is one week of contributions", 11.5, C["dim"], "", MID) + "</g>"
    art.save("skyline.svg", w, h, ", ".join(f"{v} {l}" for v, l in facts), css, b)


def languages(info):
    langs = Counter(x["primaryLanguage"]["name"] for x in info["repositories"]["nodes"] if x["primaryLanguage"])
    top = langs.most_common(5)
    rest = sum(langs.values()) - sum(n for _, n in top)
    if rest:
        top.append(("Other", rest))
    total, tones = sum(langs.values()), ("#ffb074", "#ee6f5e", "#ffe0a8", "#b78fd6", "#7d8fe0", "#4b568c")
    b, at, size = panel(420, 210, "Languages, by repository"), 0, 2 * math.pi * 52
    for i, (name, n) in enumerate(top):
        part = n / total * size
        b += (f'<circle cx="312" cy="118" r="52" fill="none" stroke="{tones[i]}" stroke-width="22" transform="rotate(-90 312 118)" '
              f'stroke-dasharray="{max(part - 2, .5):.1f} {size:.1f}" stroke-dashoffset="{-at:.1f}"/>')
        at += part
        y = 66 + i * 23
        b += f'<rect x="18" y="{y - 10}" width="11" height="11" rx="3" fill="{tones[i]}"/>' + t(38, y, name, 13.5, C["fg"]) + t(200, y, str(n), 13.5, C["dim"], "", END)
    b += t(312, 116, str(total), 22, C["fg"], "", MID + ' font-weight="600"') + t(312, 133, "repos", 11.5, C["dim"], "", MID)
    art.save("languages.svg", 420, 210, "Languages by repository: " + ", ".join(f"{a} {n}" for a, n in top), "", b)


def weekdays(days):
    sums = [0] * 7
    for d, n in days[-364:]:
        sums[d.weekday()] += n
    b, top = panel(420, 210, "Busiest days of the week"), max(sums) or 1
    for i, (name, v) in enumerate(zip("Mon Tue Wed Thu Fri Sat Sun".split(), sums)):
        x, tall = 24 + i * 54.5, max(2, 98 * v / top)
        b += f'<rect x="{x}" y="{176 - tall:.1f}" width="42" height="{tall:.1f}" rx="4" fill="{C["hot"] if v == top else "#59649c"}"/>'
        b += t(x + 21, round(169 - tall, 1), str(v), 12, C["fg"], "", MID) + t(x + 21, 195, name, 12, C["dim"], "", MID)
    art.save("weekdays.svg", 420, 210, "Contributions by weekday over the last year", "", b)


def latest(user, info):
    repos = [x for x in info["repositories"]["nodes"] if x["name"] not in HIDDEN | {user} and x["defaultBranchRef"]][:4]
    b = panel(860, 48 + 32 * len(repos), "Latest work")
    for i, x in enumerate(repos):
        y, d = 63 + i * 32, dt.date.fromisoformat(x["pushedAt"][:10])
        note = x["defaultBranchRef"]["target"]["messageHeadline"]
        note = note if len(note) <= 72 else note[:71].rstrip() + "…"
        b += f'<circle cx="24" cy="{y - 5}" r="4" fill="{C["hot"]}"/>' + t(40, y, NAMES.get(x["name"], x["name"]), 14, C["fg"], "", 'font-weight="600"')
        b += t(190, y, note, 13.5, C["dim"]) + t(840, y, f"{d.day} {d:%b}", 13, C["dim"], "", END)
    art.save("latest.svg", 860, 48 + 32 * len(repos), "Latest work: " + ", ".join(NAMES.get(x["name"], x["name"]) for x in repos), "", b)


if __name__ == "__main__":
    login, art.OUT = sys.argv[1], Path(sys.argv[2])
    profile, calendar = fetch(login)
    skyline(profile, calendar)
    languages(profile)
    weekdays(calendar)
    latest(login, profile)
