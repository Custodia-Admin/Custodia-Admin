"""Draws the animated profile header. Every dot is a made-up person, and policy/decide.rego decides where it goes.

uv run --with fonttools --with brotli python make_header.py     (needs Docker for Open Policy Agent)
"""
import base64, io, json, os, random, subprocess
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT = os.environ.get("FONT", os.path.expanduser("~/Projects/Portfolio/assets/fonts/instrument-sans.woff2"))
FIELD, HOLD, INK, WAIT = "#1238e0", "#ffc53d", "#10151c", "#a9b8ff"
NAME, TAG = "Federico Brooks", ["Privacy-minded product builder.", "Founder of Custodia, Sentinel and idgraph."]
CHECKS = ["Safety", "Answer", "Region"]
STOPS = {"protections": 0, "answer": 1, "region": 2}
PILLS = ["Personalized ads", "General ads", "Betting offers", "AI training"]
LANE = {"personalized_ads": 0, "betting_offers": 2, "ai_training": 3}
ALT = ("Federico Brooks. Privacy-minded product builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use one person's data, pass three checks: safety, "
       "their answer and their region. Some reach personalized ads, betting offers or AI training. Some are turned away, and some move to general ads instead.")

def people(n):
    rnd = random.Random(11); out = []
    for i in range(n):
        out.append({"use": rnd.choices(list(LANE), (46, 28, 26))[0], "answer": rnd.choices(["yes", "no", "unanswered"], (58, 17, 25))[0],
                    "age": rnd.choice([15, 16, 17] + list(range(18, 71, 3))), "region": rnd.choice(["US", "Europe"]), "self_excluded": rnd.random() < .22})
    here = os.path.dirname(os.path.abspath(__file__))
    r = subprocess.run(["docker", "run", "--rm", "-i", "-v", f"{here}/policy:/policy:ro", "openpolicyagent/opa:1.23.3", "eval", "-d", "/policy", "-I", "-f", "json",
                        "[r | some c in input.cases; r := data.decide.result with input as c]"], input=json.dumps({"cases": out}), capture_output=True, text=True, check=True)
    return list(zip(out, json.loads(r.stdout)["result"][0]["expressions"][0]["value"]))

def font(weight, width, text):
    f = instantiateVariableFont(TTFont(FONT), {"wght": weight, "wdth": width})
    s = subset.Subsetter(subset.Options(layout_features=["kern"])); s.populate(text=text); s.subset(f)
    f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return "data:font/woff2;base64," + base64.b64encode(b.getvalue()).decode()

def draw(path, W, H, crowd, lanes, gates, gate, pill, ph, label, checks, r, texts, radius):
    rnd = random.Random(5); L, R = pill; end = round(L - r * 2.5); gw, gh = gate; dots = []; frames = {}
    pct = lambda x: 88 * (x + 12) / (end + 12)
    def at(p, x, y, fill=None, scale=None): return f"{p:.1f}%{{transform:translate({x},{y}){f' scale({scale})' if scale is not None else ''}{f';fill:{fill}' if fill else ''}}}"
    merge = gates[0] - gw * 5
    for who, res in crowd:
        lane = LANE[who["use"]]; k = STOPS.get(res["stopped_by"]); y = lanes[lane]
        a = rnd.uniform(lanes[0] - gh * .7, lanes[3] + gh * .7); l = y + rnd.uniform(-gh * .3, gh * .3); d = rnd.uniform(5.2, 7.4)
        v = {"a": a, "l": l}
        if k is None: name = "ok"
        elif lane == 0: name = f"move{k}"; v["b"] = lanes[1] + rnd.uniform(-gh * .22, gh * .22)
        else:
            name = f"back{k}"; v["b"] = y + rnd.choice((-1, 1)) * gh * rnd.uniform(.58, .72)
            v["k"] = gates[k] - gw - (rnd.uniform(.35, .95) * (gates[0] * .75) if k == 0 else rnd.uniform(.4, .8) * (gates[1] - gates[0]))
        if name not in frames:
            f = [at(0, "-12px", "var(--a)", WAIT), at(pct(merge), f"{merge:.0f}px", "var(--l)", WAIT)]
            if name == "ok": f += [at(pct(gates[2]), f"{gates[2]:.0f}px", "var(--l)", WAIT), at(pct(gates[2]) + 4, f"{gates[2] + (end + 12) * .045:.0f}px", "var(--l)", "#fff"), at(88, f"{end}px", "var(--l)", "#fff", 1), at(90, f"{end}px", "var(--l)", "#fff", 0), at(100, f"{end}px", "var(--l)", "#fff", 0)]
            else:
                g = gates[k] - gw / 2 - r - 1; p = pct(g)
                f += [at(p - 1, f"{g - (end + 12) / 88:.0f}px", "var(--l)", WAIT), at(p, f"{g:.0f}px", "var(--l)", HOLD)]
                if name.startswith("move"): f += [at(p + 6, f"{g - gw:.0f}px", "calc(var(--b) - 12px)", HOLD), at(p + 8, f"{g + gw:.0f}px", "var(--b)", HOLD), at(min(96, p + 8 + pct(end) - pct(g + gw)), f"{end}px", "var(--b)", HOLD, 1), at(98, f"{end}px", "var(--b)", HOLD, 0), at(100, f"{end}px", "var(--b)", HOLD, 0)]
                else: f += [at(p + 4, f"{g - gw:.0f}px", "var(--b)", HOLD), at(min(95, p + 24), "calc(var(--k) + 14px)", "var(--b)", HOLD, 1), at(min(98, p + 28), "var(--k)", "var(--b)", HOLD, 0), at(100, "var(--k)", "var(--b)", HOLD, 0)]
            frames[name] = "@keyframes " + name + "{" + "".join(f) + "}"
        style = ";".join(f"--{q}:{z:.0f}px" for q, z in v.items())
        dots.append(f'<circle r="{r}" style="{style};animation:{name} {d:.2f}s linear -{rnd.uniform(0, d):.2f}s infinite"/>')
    art = ""
    for x, name in zip(gates, CHECKS):
        art += f'<text x="{x}" y="{checks[0]}" text-anchor="middle" class="t" font-size="{checks[1]}">{name}</text>'
        for i in (0, 2, 3): art += f'<rect x="{x - gw / 2}" y="{lanes[i] - gh / 2}" width="{gw}" height="{gh}" rx="{gw / 2}" fill="#fff"/>'
    for i, (y, name) in enumerate(zip(lanes, PILLS)):
        bg, fg = (HOLD, INK) if i == 1 else ("#fff", FIELD)
        art += f'<rect x="{L}" y="{y - ph / 2}" width="{R - L}" height="{ph}" rx="{ph / 2}" fill="{bg}"/><text x="{(L + R) / 2}" y="{y + label * .35:.1f}" text-anchor="middle" class="p" font-size="{label}" fill="{fg}">{name}</text>'
    head = "".join(f'<text x="{x}" y="{y}" text-anchor="{an}" class="{c}" font-size="{s}">{t}</text>' for x, y, an, c, s, t in texts)
    css = (f"@font-face{{font-family:H;src:url({font(600, 76, NAME)})}}@font-face{{font-family:T;src:url({font(500, 100, ''.join(TAG + CHECKS) + ' ')})}}@font-face{{font-family:P;src:url({font(600, 86, ''.join(PILLS))})}}"
           ".h{font-family:H,sans-serif;fill:#fff;letter-spacing:-.04em}.t{font-family:T,sans-serif;fill:#fff}.p{font-family:P,sans-serif}" + f"circle{{fill:{WAIT}}}" + "".join(frames.values()) +
           "@media (prefers-reduced-motion:reduce){circle{animation-play-state:paused!important}}")
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{ALT}"><style>{css}</style><clipPath id="c"><rect width="{W}" height="{H}" rx="{radius}"/></clipPath><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{FIELD}"/>{"".join(dots)}{art}{head}</g></svg>\n')
    print(path, os.path.getsize(path) // 1024, "KB", sorted(frames))

crowd = people(280)
draw("assets/policy-wide.svg", 1280, 500, crowd, [238, 306, 374, 442], [520, 670, 820], (10, 50), (980, 1232), 46, 21, (194, 20), 3.6,
     [(44, 122, "start", "h", 112, NAME), (1232, 86, "end", "t", 28, TAG[0]), (1232, 122, "end", "t", 28, TAG[1])], 12)
draw("assets/policy-phone.svg", 720, 764, crowd[:150], [354, 460, 566, 672], [146, 260, 374], (12, 76), (452, 688), 70, 28, (290, 28), 5,
     [(34, 108, "start", "h", 108, NAME), (36, 162, "start", "t", 32, TAG[0]), (36, 204, "start", "t", 32, TAG[1])], 20)
