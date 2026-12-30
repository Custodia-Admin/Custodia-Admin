"""Shared by the drawings: colours and small embedded fonts, the same as on the portfolio."""
import base64, io, os
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIELD, HOLD, INK, WAIT = "#1238e0", "#ffc53d", "#10151c", "#a9b8ff"

def font(name, weight, width, text):
    f = instantiateVariableFont(TTFont(f"{HERE}/instrument-sans.woff2"), {"wght": weight, "wdth": width})
    s = subset.Subsetter(subset.Options(layout_features=["kern"])); s.populate(text=text + " "); s.subset(f)
    f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}"

def width(text, size, weight, wdth):
    """How wide the text will be, so lines can start right after a label."""
    key = (weight, wdth)
    if key not in _fonts: _fonts[key] = instantiateVariableFont(TTFont(f"{HERE}/instrument-sans.woff2"), {"wght": weight, "wdth": wdth})
    f = _fonts[key]; cmap = f.getBestCmap()
    return sum(f["hmtx"][cmap[ord(c)]][0] for c in text) * size / f["head"].unitsPerEm

_fonts = {}

def save(name, W, H, radius, css, body, alt):
    path = f"{ROOT}/assets/{name}.svg"
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}"><style>{css}</style>'
                          f'<clipPath id="c"><rect width="{W}" height="{H}" rx="{radius}"/></clipPath><g clip-path="url(#c)">{body}</g></svg>\n')
    print(name, os.path.getsize(path) // 1024, "KB")
