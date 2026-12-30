"""Draws the animated profile header. Same idea, colours and type as the portfolio's first screen.

uv run --with fonttools --with brotli python make_header.py
"""
import base64, io, os, random
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT = os.environ.get("FONT", os.path.expanduser("~/Projects/Portfolio/assets/fonts/instrument-sans.woff2"))
FIELD, HOLD, INK, WAIT = "#1238e0", "#ffc53d", "#10151c", "#a9b8ff"
LANES = [("Analytics", .86, True), ("Personalization", .63, True), ("Advertising", .46, True), ("AI training", 0, False)]
NAME = "Federico Brooks"
TAG = ["Privacy-minded, AI-native", "product director and builder.", "Founder of Custodia, Sentinel and idgraph."]

def font(weight, width, text):
    f = instantiateVariableFont(TTFont(FONT), {"wght": weight, "wdth": width})
    s = subset.Subsetter(subset.Options(layout_features=["kern"])); s.populate(text=text); s.subset(f)
    f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return "data:font/woff2;base64," + base64.b64encode(b.getvalue()).decode()

def draw(path, W, H, name, title, top, pitch, pill_w, pill_h, label, dots, r, mx, stack):
    rnd = random.Random(7); gx = W * (.5 if not stack else .54); L = gx - pill_w / 2; R = gx + pill_w / 2; out = []
    for i, (_, rate, on) in enumerate(LANES):
        y = top + i * pitch
        for k in range(dots):
            ok = rnd.random() < rate; d = rnd.uniform(3.4, 5.2); delay = -rnd.uniform(0, d)
            y0 = rnd.uniform(top - pitch * .45, top + pitch * 3.45); ly = y + rnd.uniform(-pill_h * .2, pill_h * .2)
            side = rnd.choice((-1, 1)); by = y + side * pill_h * rnd.uniform(.60, .68); back = L - rnd.uniform(.35, 1) * L * .8
            v = f"--a:{y0:.0f}px;--l:{ly:.0f}px;--b:{by:.0f}px;--k:{back:.0f}px;animation-duration:{d:.2f}s;animation-delay:{delay:.2f}s"
            out.append(f'<circle class="{"y" if ok else "n"}" r="{r}" style="{v}"/>')
    pills = ""
    for i, (t, _, on) in enumerate(LANES):
        y = top + i * pitch; bg, fg, knob = ("#fff", FIELD, "#fff") if on else (HOLD, INK, HOLD)
        tw, th = pill_h * .77, pill_h * .46; tx = R - tw - pill_h * .28; kr = th * .35
        kx = tx + tw - th / 2 if on else tx + th / 2
        pills += (f'<rect x="{L:.1f}" y="{y-pill_h/2:.1f}" width="{pill_w}" height="{pill_h}" rx="{pill_h/2}" fill="{bg}"/>'
                  f'<text x="{L+pill_h*.4:.1f}" y="{y+label*.35:.1f}" class="p" font-size="{label}" fill="{fg}">{t}</text>'
                  f'<rect x="{tx:.1f}" y="{y-th/2:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="{th/2:.1f}" fill="{fg}"/><circle cx="{kx:.1f}" cy="{y}" r="{kr:.1f}" fill="{knob}"/>')
    if stack: head = f'<text x="{mx}" y="{name*.98:.0f}" class="h" font-size="{name}">{NAME}</text>' + "".join(f'<text x="{mx}" y="{name*1.5+title*1.3*i:.0f}" class="t" font-size="{title}">{t}</text>' for i, t in enumerate(TAG))
    else: head = f'<text x="{mx-4}" y="{name*1.08:.0f}" class="h" font-size="{name}">{NAME}</text>' + "".join(f'<text x="{W-mx}" y="{name*1.08-title*1.2*(2-i):.0f}" text-anchor="end" class="t" font-size="{title}">{t}</text>' for i, t in enumerate(TAG))
    css = f"""@font-face{{font-family:H;src:url({font(600,76,NAME)})}}@font-face{{font-family:T;src:url({font(500,100,''.join(TAG)+''.join(l[0] for l in LANES))})}}
.h{{font-family:H,sans-serif;fill:#fff;letter-spacing:-.04em}}.t{{font-family:T,sans-serif;fill:#fff}}.p{{font-family:T,sans-serif}}
circle.y,circle.n{{fill:{WAIT};animation:y linear infinite}}circle.n{{animation-name:n}}
@keyframes y{{0%{{transform:translate(-12px,var(--a))}}34%{{transform:translate({L*.86:.0f}px,var(--l));fill:{WAIT}}}40%{{transform:translate({L:.0f}px,var(--l));fill:#fff}}58%{{transform:translate({R:.0f}px,var(--l));fill:#fff}}100%{{transform:translate({W+12}px,var(--l));fill:#fff}}}}
@keyframes n{{0%{{transform:translate(-12px,var(--a))}}40%{{transform:translate({L*.86:.0f}px,var(--l));fill:{WAIT}}}47%{{transform:translate({L-r-1:.0f}px,var(--l));fill:{HOLD}}}56%{{transform:translate({L-r*4:.0f}px,var(--b));fill:{HOLD}}}84%{{transform:translate(calc(var(--k) + 24px),var(--b)) scale(1)}}100%{{transform:translate(var(--k),var(--b)) scale(0);fill:{HOLD}}}}}
@media (prefers-reduced-motion:reduce){{circle.y,circle.n{{animation-play-state:paused}}}}"""
    alt = "Federico Brooks. Privacy-minded, AI-native product director and builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use someone's data, move toward four switches. Some pass and some are turned away."
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}"><style>{css}</style><rect width="{W}" height="{H}" rx="{12 if not stack else 20}" fill="{FIELD}"/><clipPath id="c"><rect width="{W}" height="{H}" rx="{12 if not stack else 20}"/></clipPath><g clip-path="url(#c)">{"".join(out)}{pills}{head}</g></svg>\n')
    print(path, os.path.getsize(path) // 1024, "KB")

draw("assets/consent-wide.svg", 1280, 440, 112, 26, 196, 62, 236, 46, 20, 54, 3, 48, False)
draw("assets/consent-phone.svg", 720, 716, 104, 32, 340, 98, 368, 72, 31, 34, 4.5, 36, True)
