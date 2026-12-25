"""Draws the GitHub stats card. Run daily by .github/workflows/contribution-graph-art.yml.

Usage: GITHUB_TOKEN=... python3 assets/stats.py USERNAME OUTPUT_DIR
"""
import datetime
import json
import os
import sys
import urllib.request
from pathlib import Path

import art


def query(q):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in data:
        sys.exit(str(data["errors"]))
    return data["data"]["user"]


def fetch(user):
    who = f'user(login:"{user}")'
    first = query(f"{{{who}{{createdAt all:pullRequests{{totalCount}} merged:pullRequests(states:MERGED){{totalCount}}}}}}")
    today = datetime.datetime.now(datetime.timezone.utc).date()
    years = "".join(
        f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z")'
        "{contributionCalendar{weeks{contributionDays{date contributionCount}}}}"
        for y in range(int(first["createdAt"][:4]), today.year + 1))
    days = {d["date"]: d["contributionCount"] for y in query(f"{{{who}{{{years}}}}}").values()
            for w in y["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
    # GitHub's calendar follows the profile's timezone, which can already be a day ahead of UTC.
    counts = [n for date, n in sorted(days.items()) if date <= today.isoformat() or n]
    longest = run = 0
    for n in counts:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # Today may still be empty, and that doesn't end a streak.
    current = 0
    for n in reversed(counts if counts[-1] else counts[:-1]):
        if not n:
            break
        current += 1
    last = counts[-364:]
    return dict(total=sum(counts), all=first["all"]["totalCount"], merged=first["merged"]["totalCount"],
                current=current, longest=longest, weeks=[sum(last[i:i + 7]) for i in range(0, len(last), 7)])


def draw(s, out):
    w, h = 786, 208
    numbers = ((f'{s["total"]:,}', "contributions"), (s["all"], "pull requests"), (s["merged"], "merged"),
               (s["current"], "day streak"), (s["longest"], "longest streak"))
    css = ("@keyframes up{from{transform:scaleY(0)}}.b{transform-box:fill-box;transform-origin:bottom;"
           "animation:up .8s cubic-bezier(.2,.8,.3,1) both}")
    top, n = max(s["weeks"]) or 1, len(s["weeks"])
    step = (w - 40) / n
    for theme, c in art.THEMES.items():
        b = f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="8" fill="{c["art"]}" stroke="{c["line"]}"/>'
        for i, (value, label) in enumerate(numbers):
            x = 20 + i * (w - 40) / 5
            b += art.t(x, 50, str(value), 30, c["hot"] if i == 3 else c["fg"], "", 'font-weight="600"')
            b += art.t(x, 72, label, 13.5, c["dim"])
        for i, v in enumerate(s["weeks"]):
            bar = max(2, 72 * v / top)
            b += (f'<rect class="b" style="animation-delay:{i * .025:.2f}s" x="{20 + i * step:.1f}" y="{170 - bar:.1f}" '
                  f'width="{step - 4:.1f}" height="{bar:.1f}" rx="2" fill="{c["hot"] if v else c["line"]}"/>')
        b += art.t(20, 191, "a year ago", 11.5, c["dim"]) + art.t(w - 20, 191, "this week", 11.5, c["dim"], "", art.END)
        b += art.t(w / 2, 191, "contributions per week", 11.5, c["dim"], "", art.MID)
        art.OUT = Path(out)
        art.save(f"stats-{theme}.svg", w, h, ", ".join(f"{v} {l}" for v, l in numbers), css, b)


if __name__ == "__main__":
    stats = fetch(sys.argv[1])
    print(stats)
    draw(stats, sys.argv[2])
