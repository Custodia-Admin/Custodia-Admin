"""The header. Every dot is a made-up person, and policy/header.rego decides where it goes.

uv run --with fonttools --with brotli python draw/header.py     (needs Docker for Open Policy Agent)
"""
import json, random, subprocess
from kit import FIELD, HOLD, INK, ROOT, WAIT, font, save

NAME = "Federico Brooks"
TAG = ["Privacy-minded, AI-native", "product director and builder.", "Founder of Custodia, Sentinel and idgraph."]
HEADS = ["What they agreed to", "What the policy allows"]
PURPOSES = [("marketing", "Marketing", True), ("personalization", "Personalization", True), ("analytics", "Analytics", True), ("ai_training", "AI training", False)]
RULES = [("marketing_us", "US, 16 or over"), ("marketing_europe", "Europe, 18 or over"), ("football", "Follows football"), ("tennis", "Follows tennis"), ("analytics", "Anywhere, 16 or over")]
LINKS = [(0, 0), (0, 1), (1, 2), (1, 3), (2, 4)]
ROW1, ROW2 = [p[0] for p in PURPOSES], [r[0] for r in RULES]
ALT = " ".join([NAME + "."] + TAG) + (" Dots, each a request to use one person's data, first meet four switches: marketing, personalization, analytics and AI training. "
       "Those with a yes split again and meet the policy's rules on region, age and interests. Some pass and some are turned away.")

def people(n):
    rnd = random.Random(4); out = []
    for _ in range(n):
        out.append({"purpose": rnd.choices(ROW1, (38, 32, 16, 14))[0], "agreed_to": [p for p in ROW1 if rnd.random() < .74], "age": rnd.choice([14, 15, 16, 17] + list(range(18, 66, 5))),
                    "region": rnd.choice(["US", "Europe"]), "interests": [rnd.choices(["football", "tennis", "cycling"], (42, 34, 24))[0]]})
    r = subprocess.run(["docker", "run", "--rm", "-i", "-v", f"{ROOT}/policy:/policy:ro", "openpolicyagent/opa:1.23.3", "eval", "-d", "/policy", "-I", "-f", "json",
                        "[r | some c in input.cases; r := data.header.result with input as c]"], input=json.dumps({"cases": out}), capture_output=True, text=True, check=True)
    return list(zip(out, json.loads(r.stdout)["result"][0]["expressions"][0]["value"]))

def draw(name, W, H, crowd, rows, h1, h2, a_col, b_col, label, heads, r, texts, radius):
    rnd = random.Random(5); (a0, a1), (b0, b1) = a_col, b_col; dots = []
    y1 = [rows[0] + (rows[-1] - rows[0]) * i / 3 for i in range(4)]; full = W + 24; gap = b0 - a1; near = a0 - min(56, a0 * .4)
    pct = lambda x: 100 * (x + 12) / full
    def at(p, x, y, fill, scale=1): return f"{p:.1f}%{{transform:translate({x},{y}) scale({scale});fill:{fill}}}"
    def px(x, y, fill, scale=1): return at(pct(x), f"{x:.0f}px", y, fill, scale)
    # Dots shrink away just before a pill and come back on its other side, so white never bleeds into white.
    def through(x0, x1, y, before): return [px(x0 - r * 5, y, before), px(x0 - r * 1.6, y, before, 0), px(x1 + r * 1.6, y, "#fff", 0), px(x1 + r * 5, y, "#fff")]
    def bounce(hit, y):
        p = pct(hit)
        return [at(p - .6, f"{hit - full * .006:.0f}px", y, HOLD), at(p + 3, f"{hit - r * 4:.0f}px", "var(--b)", HOLD), at(min(95, p + 20), "calc(var(--k) + 10px)", "var(--b)", HOLD),
                at(min(98, p + 24), "var(--k)", "var(--b)", HOLD, 0), at(100, "var(--k)", "var(--b)", HOLD, 0)]
    start = [at(0, "-12px", "var(--a)", WAIT), px(near, "var(--l)", WAIT)]
    cross = through(a0, a1, "var(--l)", WAIT) + [px(b0 - gap * .26, "var(--m)", "#fff")]
    frames = {"pass": start + cross + through(b0, b1, "var(--m)", "#fff") + [at(100, f"{W + 12}px", "var(--m)", "#fff")],
              "no": start + bounce(a0 - r - 2, "var(--l)"), "rule": start + cross + bounce(b0 - r - 2, "var(--m)")}
    for who, res in crowd:
        l0 = y1[ROW1.index(who["purpose"])]; m0 = rows[ROW2.index(res["branch"])] if res["branch"] else l0; side = rnd.choice((-1, 1))
        v = {"a": rnd.uniform(rows[0] - h1 * .7, rows[-1] + h1 * .7), "l": l0 + rnd.uniform(-h1 * .24, h1 * .24), "m": m0 + rnd.uniform(-h2 * .2, h2 * .2)}
        kind = {"": "pass", "choice": "no", "policy": "rule"}[res["stopped_at"]]
        if kind == "no": v["b"] = l0 + side * h1 * rnd.uniform(.56, .7); v["k"] = a0 * rnd.uniform(.12, .72)
        if kind == "rule": v["b"] = m0 + side * h2 * rnd.uniform(.54, .68); v["k"] = b0 - gap * rnd.uniform(.3, .6)
        d = rnd.uniform(6.2, 8.6)
        dots.append(f'<circle r="{r}" style="{";".join(f"--{q}:{z:.0f}px" for q, z in v.items())};animation:{kind} {d:.2f}s linear -{rnd.uniform(0, d):.2f}s infinite"/>')
    art = "".join(f'<text x="{x}" y="{heads[0]}" text-anchor="middle" class="t" font-size="{heads[1]}">{t}</text>' for x, t in zip(((a0 + a1) / 2, (b0 + b1) / 2), HEADS))
    for y, (_, text, on) in zip(y1, PURPOSES):
        bg, fg = ("#fff", FIELD) if on else (HOLD, INK); th = h1 * .44; tw = th * 1.68; tx = a1 - tw - h1 * .28; kx = tx + tw - th / 2 if on else tx + th / 2
        art += (f'<rect x="{a0}" y="{y - h1 / 2:.1f}" width="{a1 - a0}" height="{h1}" rx="{h1 / 2}" fill="{bg}"/><text x="{a0 + h1 * .38:.1f}" y="{y + label * .35:.1f}" class="p" font-size="{label}" fill="{fg}">{text}</text>'
                f'<rect x="{tx:.1f}" y="{y - th / 2:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="{th / 2:.1f}" fill="{fg}"/><circle cx="{kx:.1f}" cy="{y:.1f}" r="{th * .35:.1f}" style="fill:{bg}"/>')
    for y, (_, text) in zip(rows, RULES):
        art += f'<rect x="{b0}" y="{y - h2 / 2}" width="{b1 - b0}" height="{h2}" rx="{h2 / 2}" fill="#fff"/><text x="{(b0 + b1) / 2}" y="{y + label * .35:.1f}" text-anchor="middle" class="p" font-size="{label}" fill="{FIELD}">{text}</text>'
    lines = "".join(f'<path d="M{a1} {y1[i]:.0f}C{a1 + gap / 2:.0f} {y1[i]:.0f} {b0 - gap / 2:.0f} {rows[k]} {b0} {rows[k]}"/>' for i, k in LINKS)
    head = "".join(f'<text x="{x}" y="{y}" text-anchor="{an}" class="{c}" font-size="{s}">{t}</text>' for x, y, an, c, s, t in texts)
    css = (font("H", 600, 76, NAME) + font("T", 500, 96, "".join(TAG + HEADS)) + font("P", 600, 86, "".join(p[1] for p in PURPOSES) + "".join(q[1] for q in RULES)) +
           ".h{font-family:H,sans-serif;fill:#fff;letter-spacing:-.04em}.t{font-family:T,sans-serif;fill:#fff}.p{font-family:P,sans-serif}" + f"circle{{fill:{WAIT}}}" +
           "".join(f"@keyframes {n}{{{''.join(f)}}}" for n, f in frames.items()) + "@media (prefers-reduced-motion:reduce){circle{animation-play-state:paused!important}}")
    save(name, W, H, radius, css, f'<rect width="{W}" height="{H}" fill="{FIELD}"/><g fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.5">{lines}</g>{"".join(dots)}{art}{head}', ALT)

crowd = people(400)
draw("flow-wide", 1280, 560, crowd, [232 + 66 * i for i in range(5)], 48, 48, (330, 560), (810, 1040), 20, (184, 19), 3.5,
     [(44, 122, "start", "h", 112, NAME)] + [(1232, 60 + 31 * i, "end", "t", 26, t) for i, t in enumerate(TAG)], 12)
draw("flow-phone", 720, 800, crowd[:230], [394 + 86 * i for i in range(5)], 64, 64, (46, 312), (432, 692), 26, (332, 25), 4.6,
     [(34, 108, "start", "h", 108, NAME)] + [(36, 162 + 42 * i, "start", "t", 32, t) for i, t in enumerate(TAG)], 20)
