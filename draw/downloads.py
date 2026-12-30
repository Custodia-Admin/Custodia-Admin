"""The pagebolt-mcp download chart. A GitHub Action redraws it every day from npm's public numbers.

uv run --with fonttools --with brotli python draw/downloads.py
"""
import datetime as dt, json, urllib.request
from kit import FIELD, INK, font, save

START = dt.date(2026, 2, 2); MUTED, LINE = "#55606d", "#d3dae3"

def fetch():
    days, a, today = {}, START, dt.date.today()
    while a <= today:   # npm answers at most a year at a time
        b = min(a + dt.timedelta(300), today)
        with urllib.request.urlopen(f"https://api.npmjs.org/downloads/range/{a}:{b}/pagebolt-mcp", timeout=30) as r: days |= {x["day"]: x["downloads"] for x in json.load(r)["downloads"]}
        a = b + dt.timedelta(1)
    while days and days[max(days)] == 0: days.pop(max(days))   # the last day or two are not counted yet
    return days

def draw(name, W, H, big, size, m, x0, top, base, radius, step):
    weeks = {}
    for day, count in days.items(): d = dt.date.fromisoformat(day); k = d - dt.timedelta(d.weekday()); weeks[k] = weeks.get(k, 0) + count
    keys = sorted(weeks); peak = max(weeks.values()); w = (W - m - x0) / len(keys); total = f"{sum(days.values()):,}"; last = dt.date.fromisoformat(max(days))
    bars = labels = words = ""; seen = None
    for i, k in enumerate(keys):
        h = max(3, (base - top) * weeks[k] / peak); x = x0 + i * w
        bars += f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{w * .72:.1f}" height="{h:.1f}" rx="{min(3, h / 2):.1f}" fill="{FIELD}"/>'
        if k.month != seen:
            seen = k.month
            if (k.month - 2) % step == 0 and x < W - m - size * 1.6: labels += f'<text x="{x:.1f}" y="{base + size * 1.5:.0f}" class="t" font-size="{size}" fill="{MUTED}">{k:%b}</text>'; words += f"{k:%b}"
    if name.endswith("wide"): lines = [(m, H / 2 + 6, "h", big, INK, total), (m, H / 2 + 6 + size * 1.7, "t", size, INK, "total npm downloads of pagebolt-mcp"), (m, H / 2 + 6 + size * 3.1, "t", size, MUTED, f"By week, February to {last.day} {last:%B %Y}")]
    else: lines = [(m, big * .98, "h", big, INK, total), (m, big * .98 + size * 1.6, "t", size, INK, "total npm downloads of pagebolt-mcp"), (m, big * .98 + size * 2.9, "t", size, MUTED, f"By week, February to {last.day} {last:%B %Y}")]
    text = "".join(f'<text x="{x}" y="{y:.0f}" class="{c}" font-size="{s}" fill="{f}">{t}</text>' for x, y, c, s, f, t in lines)
    css = (font("H", 600, 78, "0123456789,") + font("T", 450, 96, words + "".join(q[5] for q in lines[1:])) + ".h{font-family:H,sans-serif;letter-spacing:-.02em}.t{font-family:T,sans-serif}")
    save(name, W, H, radius, css, f'<rect width="{W}" height="{H}" fill="#fff"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{radius - 1}" fill="none" stroke="{LINE}" stroke-width="2"/><path d="M{x0} {base + 1}H{W - m}" stroke="{LINE}" stroke-width="2"/><g class="bars">{bars}</g>{labels}{text}',
         f"{total} npm downloads of pagebolt-mcp since February 2026, shown per week.")

days = fetch()
draw("downloads-wide", 1280, 300, 104, 21, 48, 476, 44, 236, 12, 1)
draw("downloads-phone", 720, 500, 108, 27, 36, 36, 232, 430, 20, 2)
