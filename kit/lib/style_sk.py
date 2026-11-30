"""Style Sketchnote (Lemo-Opuscar) : page de notes sur papier pointillé, feutre noir qui dessine, marqueur gris,
un seul jaune (bannières, flèches, le fil rouge). Traits révélés au feutre (stroke-dashoffset), aplats en hachures de marqueur."""
import math

PAPER = "#FBFAF6"; INK = "#1E1E22"; NOTE = "#5B5852"; YEL = "rgba(255,205,40,.80)"; DYEL = "#F5AA00"
G1 = "rgba(100,100,110,.16)"; G2 = "rgba(80,80,92,.28)"; G3 = "rgba(52,52,64,.45)"
FONTS = """@font-face{font-family:'Kalam';src:url('assets/fonts/Kalam-Bold.ttf');font-display:block}
@font-face{font-family:'PH';src:url('assets/fonts/PatrickHand-Regular.ttf');font-display:block}"""
CSS = FONTS + f"""
#root{{position:absolute;inset:0;overflow:hidden}}
.cam{{position:absolute;inset:0;transform-origin:540px 760px}}
svg.abs{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.hw{{position:absolute;font:700 84px/1.05 'Kalam';color:{INK};white-space:nowrap}}
.hw span{{display:inline-block}}
.nt{{position:absolute;font:400 40px/1.1 'PH';color:{NOTE};white-space:nowrap}}
.cnt{{position:absolute;left:120px;top:214px;font:700 34px 'Kalam';color:{INK};padding:2px 18px;border:4px solid {INK};border-radius:30px;background:{PAPER}}}
.src{{position:absolute;left:110px;width:860px;top:1076px;text-align:center;font:400 28px 'PH';color:{NOTE}}}
.insult{{position:absolute;left:60px;width:960px;text-align:center;font:700 140px/1 'Kalam';color:#D7322E;text-transform:uppercase}}
.masc{{position:absolute;left:540px;top:650px;height:760px;transform:translateX(-50%);filter:drop-shadow(10px 12px 0 rgba(52,52,64,.25))}}
"""


def ground(bg=None):
    dots = (f'<pattern id="dg" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="13" cy="13" r="1.4" fill="#CFCBC2"/></pattern>')
    return (f'<svg class="abs"><defs>{dots}<filter id="wob"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="7"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="4"/></filter></defs>'
            f'<rect width="1080" height="1920" fill="{PAPER}"/><rect width="1080" height="1920" fill="url(#dg)"/></svg>')


def ln(d, w=6, col=INK, cls="ln", extra=""):
    """trait de feutre, dessiné par le timeline (classe ln + pathLength 1)"""
    return (f'<path class="{cls}" d="{d}" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" fill="none" stroke="{col}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" filter="url(#wob)" {extra}/>')


def hatch(sid, d, x0, y0, x1, y1, col=G1, ang=-30, gap=16, w=24):
    """aplat de marqueur : hachures parallèles découpées par la forme d"""
    a = math.radians(ang)
    L = math.hypot(x1 - x0, y1 - y0) + 40
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    n = int(L / gap) + 2
    lines = []
    for k in range(n):
        off = -L / 2 + k * gap
        px, py = cx + off * math.cos(a + math.pi / 2), cy + off * math.sin(a + math.pi / 2)
        lines.append(f'<path class="{sid}-mk" d="M{px - L/2*math.cos(a):.0f} {py - L/2*math.sin(a):.0f} L{px + L/2*math.cos(a):.0f} {py + L/2*math.sin(a):.0f}" '
                     f'pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" stroke="{col}" stroke-width="{w}" stroke-linecap="round" style="mix-blend-mode:multiply"/>')
    return f'<clipPath id="{sid}-cp"><path d="{d}"/></clipPath><g clip-path="url(#{sid}-cp)">{"".join(lines)}</g>'


def draw(sel, at, dur=0.5, stagger=0.0):
    st = f",stagger:{stagger}" if stagger else ""
    return f'tl.to("{sel}",{{strokeDashoffset:0,duration:{dur},ease:"power1.inOut"{st}}},{at:.2f});'


def mark(sid, at, dur=0.5):
    return f'tl.to(".{sid}-mk",{{strokeDashoffset:0,duration:0.12,ease:"none",stagger:{{amount:{dur}}}}},{at:.2f});'


def write(wid, text, left, top, size=84, color=INK, center=False, width=860, font="Kalam"):
    """lettrage à la main : chaque lettre a un léger angle, apparaît lettre par lettre"""
    import random
    rnd = random.Random(sum(map(ord, wid)))
    lines = []
    for line in text.split("|"):
        spans = "".join(f'<span class="{wid}-c" style="opacity:0;transform:rotate({rnd.uniform(-3,3):.1f}deg) translateY({rnd.uniform(-3,3):.0f}px)">{ch if ch != " " else "&nbsp;"}</span>' for ch in line)
        lines.append(spans)
    al = f"text-align:center;width:{width}px;" if center else ""
    fam = "'Kalam'" if font == "Kalam" else "'PH'"
    return f'<div class="hw" id="{wid}" style="left:{left}px;top:{top}px;font-size:{size}px;color:{color};font-family:{fam};{al}">{"<br>".join(lines)}</div>'


def write_js(wid, at, cps=28):
    return f'tl.to(".{wid}-c",{{opacity:1,duration:0.01,stagger:{1/cps:.3f}}},{at:.2f});'


def banner(sid, x, y, w, h, text, size=56):
    """bannière : contour feutre + hachures jaunes + texte"""
    d = f"M{x} {y} L{x+w} {y} L{x+w-24} {y+h/2} L{x+w} {y+h} L{x} {y+h} L{x+24} {y+h/2} Z"
    return (f'<svg class="abs">{hatch(sid, d, x, y, x+w, y+h, YEL, -20, 14, 22)}{ln(d, 6, INK, f"{sid}-ln")}</svg>'
            + write(f"{sid}-t", text, x, y + h / 2 - size * 0.62, size, INK, center=True, width=w))


def banner_js(sid, at):
    return draw(f".{sid}-ln", at, 0.4) + mark(sid, at + 0.25, 0.3) + write_js(f"{sid}-t", at + 0.3, 40)


def fat_arrow(sid, x0, y0, x1, y1, w=40):
    a = math.atan2(y1 - y0, x1 - x0); n = a + math.pi / 2
    L = math.hypot(x1 - x0, y1 - y0); hl = w * 1.6
    bx, by = x1 - hl * math.cos(a), y1 - hl * math.sin(a)
    p = lambda X, Y, s: f"{X + s*w/2*math.cos(n):.0f} {Y + s*w/2*math.sin(n):.0f}"
    q = lambda X, Y, s: f"{X + s*w*1.2*math.cos(n):.0f} {Y + s*w*1.2*math.sin(n):.0f}"
    d = f"M{p(x0,y0,1)} L{p(bx,by,1)} L{q(bx,by,1)} L{x1:.0f} {y1:.0f} L{q(bx,by,-1)} L{p(bx,by,-1)} L{p(x0,y0,-1)} Z"
    xs = [x0, x1]; ys = [y0, y1]
    return (f'{hatch(sid, d, min(xs)-w*2, min(ys)-w*2, max(xs)+w*2, max(ys)+w*2, YEL, -25, 14, 22)}{ln(d, 5, INK, f"{sid}-ln")}')


def entries(sid, enter):
    if enter == "whip":
        return (f'tl.fromTo("#{sid}-root",{{x:1080}},{{x:0,duration:0.32,ease:"expo.out"}},0);', "")
    if enter == "dive":
        return (f'tl.fromTo("#{sid}-root",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"expo.out"}},0);', "")
    return ("", "")


TAPE = '<span style="position:absolute;left:-26px;top:-16px;width:90px;height:30px;background:rgba(160,160,170,.45);transform:rotate(-12deg)"></span>'
CAP = dict(css=f""".cg{{position:absolute;left:540px;top:1150px;transform:translateX(-50%) rotate(-1deg);white-space:nowrap;opacity:0;
padding:10px 34px;background:#FFFFFF;box-shadow:6px 8px 0 rgba(52,52,64,.25);
font:400 52px/1.1 'PH';color:{INK};text-transform:uppercase}}
.cg span{{display:inline-block;margin:0 6px}}
.ins{{color:#D7322E}}""", on=DYEL, off=INK, ins="#D7322E", pre=TAPE)

OVERLAY = """<svg width="1080" height="1920" style="position:absolute;inset:0"><filter id="gnk"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 0.3 0 0 0 0 0.28 0 0 0 0 0.25 0 0 0 0.35 0"/></filter>
<rect width="1080" height="1920" filter="url(#gnk)" opacity="0.25"/></svg>"""

STYLE = dict(fonts=FONTS, css=CSS, bg=PAPER, ground=ground, entries=entries, enter="whip", cap=CAP, overlay=OVERLAY, jitter=False, capmax=20)
