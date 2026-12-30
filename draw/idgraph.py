"""The idgraph picture: one made-up household from idgraph.app, before and after Aurora buys a TV.

uv run --with fonttools --with brotli python draw/idgraph.py
"""
from kit import FIELD, HOLD, INK, font, save, width

MUTED, LINE, WASH, LINK = "#55606d", "#d3dae3", "#eef2f7", "#8ea3f0"
# name, what it links to on the right
AURORA = [("iPad app session", ["ipad"]), ("Loyalty card", ["home"]), ("Store register", ["home"]), ("Mobile app", ["home"]), ("Web store", ["home"]), ("Support call", ["phone"])]
RICK = [("Loyalty card", ["home"]), ("Store register", ["home"]), ("Mobile app", ["home"]), ("Web store", ["home"]), ("TV app sign-in", ["tv"]), ("Phone order", ["phone"])]
BEFORE, AFTER = "Before: both are in the TV ad audience", "Aurora buys the TV, so the whole home leaves the TV ads"
ALT = ("idgraph linking twelve made-up records, such as a loyalty card, a store register and a TV sign-in, to two people, Aurora and Rick Sato, and to their household. "
       "When Aurora buys a TV at the store, the whole household leaves the TV ad audience. Her pharmacy record is kept apart, with no links.")

def draw(name, W, H, top, pitch, gap, px, rx, sx, size, small, title, state, square, stack, radius):
    ys = [top + pitch * i for i in range(6)], [top + pitch * (6 + i) + gap for i in range(6)]
    mid = [sum(y) / 6 for y in ys]; r = size * .27
    first, last = ys[0][0], ys[1][-1]; span = last - first
    spots = {"ipad": first + span * .06, "home": first + span * .36, "tv": first + span * .66, "phone": first + span * .95}
    base, live, body = "", "", ""
    def curve(x0, y0, x1, y1): c = (x1 - x0) * .5; return f"M{x0:.0f} {y0:.0f}C{x0 + c:.0f} {y0:.0f} {x1 - c:.0f} {y1:.0f} {x1:.0f} {y1:.0f}"
    n = 0
    for who, (records, rows) in enumerate(((AURORA, ys[0]), (RICK, ys[1]))):
        for (text, to), y in zip(records, rows):
            end = rx + size * 1.25 + width(text, size, 450, 96)
            for d in [curve(px, mid[who], rx - r, y)] + [curve(end, y, sx - square / 2, spots[t]) for t in to]:
                base += f'<path d="{d}"/>'; live += f'<path d="{d}" pathLength="100" style="animation-delay:-{(n * 1.37) % 4:.2f}s"/>'; n += 1
            buy = who == 0 and text == "Store register"
            body += f'<circle cx="{rx}" cy="{y:.0f}" r="{r:.1f}" fill="{FIELD}"/>' + (f'<circle class="after" cx="{rx}" cy="{y:.0f}" r="{r * 1.9:.1f}" fill="{HOLD}"/>' if buy else "")
            body += f'<text x="{rx + size * .8:.0f}" y="{y + size * .35:.0f}" class="t" font-size="{size}" fill="{INK}">{text}</text>'
        label = ["Aurora Sato", "Rick Sato"][who]
        body += f'<circle cx="{px}" cy="{mid[who]:.0f}" r="{r * 2.6:.1f}" fill="{FIELD}"/><text x="{px}" y="{mid[who] + r * 2.6 + size * 1.25:.0f}" text-anchor="middle" class="b" font-size="{size}" fill="{INK}">{label}</text>'
    trail = curve(rx + size * 1.25 + width("Store register", size, 450, 96), ys[0][2], sx - square / 2, spots["home"]) + f"M{sx} {spots['home'] + square / 2:.0f}L{sx} {spots['tv'] - square / 2:.0f}"
    side = sx + square / 2 + size * .7
    for key, text, sub in (("ipad", "Shared iPad", ""), ("home", "Sato household", "2 people, 12 records" if not stack else "2 people"), ("tv", "Living-room TV", None), ("phone", "Home phone", "")):
        y = spots[key]; two = sub is None or sub
        body += f'<rect x="{sx - square / 2}" y="{y - square / 2:.0f}" width="{square}" height="{square}" rx="{square * .22:.0f}" fill="{FIELD}"/>'
        if key in ("home", "tv"): body += f'<rect class="after" x="{sx - square / 2}" y="{y - square / 2:.0f}" width="{square}" height="{square}" rx="{square * .22:.0f}" fill="{HOLD}"/>'
        body += f'<text x="{side:.0f}" y="{y + (size * .35 if not two else -size * .12):.0f}" class="b" font-size="{size}" fill="{INK}">{text}</text>'
        if sub: body += f'<text x="{side:.0f}" y="{y + small * 1.12:.0f}" class="t" font-size="{small}" fill="{MUTED}">{sub}</text>'
        if sub is None:
            for c, t in (("before", "In the TV ads"), ("after", "Out of the TV ads")): body += f'<text x="{side:.0f}" y="{y + small * 1.12:.0f}" class="t {c}" font-size="{small}" fill="{MUTED if c == "before" else INK}">{t}</text>'
    m = px if not stack else 36
    # the pharmacy record: drawn, never linked
    ry = last + pitch * 1.55
    body += (f'<circle cx="{rx}" cy="{ry:.0f}" r="{r:.1f}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="3 3"/><text x="{rx + size * .8:.0f}" y="{ry + size * .35:.0f}" class="t" font-size="{size}" fill="{MUTED}">Pharmacy record: kept apart, no links</text>')
    tx, ty, ts = title; sx0, sy0, ss = state
    body += f'<text x="{tx}" y="{ty}" class="h" font-size="{ts}" fill="{INK}">Two people, one home</text>'
    anchor = "end" if not stack else "start"
    for c, t in (("before", BEFORE), ("after", AFTER)): body += f'<text x="{sx0}" y="{sy0}" text-anchor="{anchor}" class="t {c}" font-size="{ss}" fill="{FIELD if c == "before" else INK}">{t}</text>'
    words = "".join(a[0] for a in AURORA + RICK) + BEFORE + AFTER + "Pharmacy record: kept apart, no links2 people, 12 recordsIn the TV adsOut of the TV ads"
    css = (font("H", 600, 78, "Two people, one home") + font("T", 450, 96, words) + font("B", 600, 92, "Aurora SatoRick SatoShared iPadSato householdLiving-room TVHome phone") +
           ".h{font-family:H,sans-serif;letter-spacing:-.03em}.t{font-family:T,sans-serif}.b{font-family:B,sans-serif;paint-order:stroke;stroke:#fff;stroke-width:7px;stroke-linejoin:round}"
           f".base path{{fill:none;stroke:{LINE};stroke-width:1.6}}.live path{{fill:none;stroke:{FIELD};stroke-width:2.6;stroke-linecap:round;stroke-dasharray:7 93;animation:run 4s linear infinite}}"
           f".trail{{fill:none;stroke:{HOLD};stroke-width:6;stroke-linecap:round;stroke-dasharray:100 100;animation:trail 12s linear infinite}}"
           ".before{animation:before 12s linear infinite}.after{opacity:0;animation:after 12s linear infinite}"
           "@keyframes run{from{stroke-dashoffset:7}to{stroke-dashoffset:-93}}@keyframes trail{0%,42%{stroke-dashoffset:100;opacity:0}43%{opacity:1}52%,94%{stroke-dashoffset:0;opacity:1}97%,100%{stroke-dashoffset:0;opacity:0}}"
           "@keyframes before{0%,42%{opacity:1}44%,96%{opacity:0}98%,100%{opacity:1}}@keyframes after{0%,43%{opacity:0}46%,94%{opacity:1}96%,100%{opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.live{display:none}.before{animation:none;opacity:0}.after{animation:none;opacity:1}.trail{animation:none;stroke-dashoffset:0}}")
    save(name, W, H, radius, css, f'<rect width="{W}" height="{H}" fill="#fff"/><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{radius - 1}" fill="none" stroke="{LINE}" stroke-width="2"/>'
         f'<g class="base">{base}</g><g class="live">{live}</g><path class="trail" pathLength="100" d="{trail}"/>{body}', ALT)

draw("idgraph-wide", 1280, 644, 128, 34, 26, 130, 440, 950, 20, 17, (48, 66, 40), (1232, 64, 21), 38, False, 12)
draw("idgraph-phone", 720, 940, 196, 48, 34, 98, 214, 474, 25, 23, (36, 68, 48), (36, 116, 26), 42, True, 20)
