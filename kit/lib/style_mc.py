"""Style Mid-century Cartoon (Lemo-Opuscar), repris de gen_midcentury.py (gleeking)."""
import math
from tsqlib import ellipse, burst_pts, rays

INK = "#2B2420"; PAPER = "#F4E9D2"; CORAL = "#E8735A"; MUSTARD = "#E2B33C"
TURQ = "#3FA7A0"; POWDER = "#9CC3D5"; OLIVE = "#9AA457"; PLUM = "#8C5A7A"; SAND = "#E9D3A8"; RED = "#C8412D"
WATER = "#5FC6E0"
GROUNDS = {
    "mustard": ("#EBC768", "#C99A2E"), "turq": ("#7CC3BC", "#3E9189"), "powder": ("#B9D6E2", "#83AFC4"),
    "coral": ("#F0A08A", "#D5664D"), "olive": ("#C2C98A", "#8E9748"), "plum": ("#B98FA9", "#835372"),
    "sand": ("#F0DFBC", "#D7B985"),
}
FONTS = """@font-face{font-family:'Alfa';src:url('assets/fonts/AlfaSlabOne-Regular.ttf');font-display:block}
@font-face{font-family:'Oleo';src:url('assets/fonts/OleoScript-Bold.ttf');font-display:block}
@font-face{font-family:'Jost';src:url('assets/fonts/Jost.ttf');font-weight:100 900;font-display:block}"""
CSS = FONTS + f"""
#root{{position:absolute;inset:0;overflow:hidden}}
.cam{{position:absolute;inset:0;transform-origin:540px 760px}}
svg.abs{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.ttl{{position:absolute;left:110px;width:800px;text-align:center;font:400 104px/1.02 'Alfa';color:{INK};text-transform:uppercase}}
.kick{{position:absolute;left:110px;width:800px;text-align:center;font:400 78px/1 'Oleo';color:{INK}}}
.tag{{position:absolute;padding:14px 26px 14px 22px;background:{PAPER};border:4px solid {INK};border-radius:18px;font:600 40px/1.1 'Jost';color:{INK};white-space:nowrap;box-shadow:7px 7px 0 rgba(43,36,32,.35)}}
.tag b{{color:{RED}}}
.cnt{{position:absolute;left:510px;top:206px;transform:translateX(-50%);padding:8px 26px;background:{INK};color:{PAPER};border-radius:40px;font:600 34px 'Jost';letter-spacing:3px;white-space:nowrap}}
.src{{position:absolute;left:110px;width:800px;top:1060px;text-align:center;font:500 26px 'Jost';color:{INK};opacity:.75}}
.insult{{position:absolute;left:60px;width:900px;text-align:center;font:400 124px/1 'Alfa';color:{RED};text-transform:uppercase;-webkit-text-stroke:5px {INK};paint-order:stroke fill;text-shadow:8px 8px 0 {PAPER}}}
.masc{{position:absolute;left:510px;top:650px;height:780px;transform:translateX(-50%);filter:drop-shadow(14px 14px 0 rgba(43,36,32,.28))}}
"""


def plate(c, dx=7, dy=7):
    return f"text-shadow:{dx}px {dy}px 0 {c}"


def toon(d, fill, sw=5, extra="", dash="140 16 70 12"):
    f = f'<path class="cel" d="{d}" fill="{fill}" transform="translate(7 6)"/>' if fill != "none" else ""
    return (f'<g {extra}>{f}<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/></g>')


def star4(cx, cy, r, c=PAPER, cls="spk"):
    k = r * 0.28
    d = f"M{cx} {cy-r} L{cx+k} {cy-k} L{cx+r} {cy} L{cx+k} {cy+k} L{cx} {cy+r} L{cx-k} {cy+k} L{cx-r} {cy} L{cx-k} {cy-k} Z"
    return f'<path class="{cls}" d="{d}" fill="{c}" stroke="{INK}" stroke-width="3"/>'


def burst(cx, cy, r1, r2, n, c, extra=""):
    return toon(burst_pts(cx, cy, r1, r2, n), c, 4, extra, dash="400 10")


def medallion(cx, cy, r, txt, fill=INK, col=PAPER, fs=None):
    fs = fs or int(r * 0.9)
    return (f'<g class="med" style="transform-origin:{cx}px {cy}px">'
            f'<circle cx="{cx+7}" cy="{cy+6}" r="{r}" fill="{CORAL}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy+fs*0.36}" text-anchor="middle" font-family="Alfa" font-size="{fs}" fill="{col}">{txt}</text></g>')


def ground(name, horizon=1180, raysat=None):
    wall, floor = GROUNDS[name]
    r = rays(540, raysat, 30) if raysat else ""
    return (f'<svg class="abs"><rect width="1080" height="1920" fill="{wall}"/>'
            f'<g class="rays">{r}</g>'
            f'<rect y="{horizon}" width="1080" height="{1920-horizon}" fill="{floor}"/>'
            f'<path d="M-10 {horizon} H300 M340 {horizon} H760 M796 {horizon} H1090" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'</svg>')


def _ground(bg):
    if bg is None:
        return ""
    if isinstance(bg, tuple):
        return ground(*bg)
    return ground(bg)


def entries(sid, enter):
    if enter == "iris":
        return ('tl.fromTo("#%s-root",{clipPath:"circle(0%% at 540px 760px)"},{clipPath:"circle(150%% at 540px 760px)",duration:0.4,ease:"power2.in"},0);' % sid, "")
    if enter == "wipe":
        return ('tl.fromTo("#%s-root",{clipPath:"inset(100%% 0 0 0)"},{clipPath:"inset(0%% 0 0 0)",duration:0.3,ease:"power2.out"},0);' % sid, "")
    return ("", "")


CAP = dict(css=f""".cg{{position:absolute;left:504px;top:1150px;transform:translateX(-50%);max-width:780px;white-space:nowrap;opacity:0;
padding:16px 34px;background:{PAPER};border:4px solid {INK};border-radius:28px;box-shadow:8px 7px 0 {CORAL};
font:600 46px/1.15 'Jost';color:{INK};text-transform:uppercase}}
.cg span{{display:inline-block;margin:0 7px}} .st{{font-size:30px;color:{MUSTARD};vertical-align:middle}}
.ins{{color:{RED}}}""", on=CORAL, off=INK, ins=RED, pre='<span class="st">✦</span> ', post=' <span class="st">✦</span>')

OVERLAY = """<svg width="1080" height="1920" style="position:absolute;inset:0"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0.17 0 0 0 0 0.14 0 0 0 0 0.12 0 0 0 0.55 0"/></filter>
<rect width="1080" height="1920" filter="url(#gn)" opacity="0.35"/>
<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#3a2410" stop-opacity="0"/><stop offset="100%" stop-color="#3a2410" stop-opacity="0.35"/></radialGradient>
<rect width="1080" height="1920" fill="url(#vg)"/></svg>"""

STYLE = dict(fonts=FONTS, css=CSS, bg=PAPER, ground=_ground, entries=entries, enter="iris", cap=CAP, overlay=OVERLAY, jitter=True, capmax=19)
