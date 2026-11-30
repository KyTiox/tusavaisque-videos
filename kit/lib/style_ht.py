"""Style Halftone Dossier (Lemo-Opuscar) : papier crème, trames de points, gros titres décalés, tampons."""
import math, random
from tsqlib import ellipse, burst_pts

PAPER = "#F1E6CC"; INK = "#1E2A4A"; PINK = "#E94F8A"; YEL = "#F6C531"; RED = "#D7322E"; COBALT = "#2E5AAC"; SKY = "#8FB3E0"
FONTS = """@font-face{font-family:'Alfa';src:url('assets/fonts/AlfaSlabOne-Regular.ttf');font-display:block}
@font-face{font-family:'Bagel';src:url('assets/fonts/BagelFatOne-Regular.ttf');font-display:block}
@font-face{font-family:'Mono';src:url('assets/fonts/JetBrainsMono.ttf');font-weight:100 900;font-display:block}
@font-face{font-family:'Jost';src:url('assets/fonts/Jost.ttf');font-weight:100 900;font-display:block}"""
CSS = FONTS + f"""
#root{{position:absolute;inset:0;overflow:hidden}}
.cam{{position:absolute;inset:0;transform-origin:510px 760px}}
svg.abs{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.hl{{position:absolute;left:120px;width:780px;font:400 96px/1.02 'Alfa';color:{INK};text-transform:uppercase;text-shadow:8px 8px 0 {PINK}}}
.hl span{{display:inline-block;white-space:pre}} .hl span.w{{white-space:nowrap}}
.dsp{{position:absolute;left:110px;width:800px;text-align:center;font:400 150px/1 'Bagel';color:{YEL};-webkit-text-stroke:7px {INK};paint-order:stroke fill;text-shadow:9px 9px 0 {PINK}}}
.hud{{position:absolute;top:200px;font:800 26px 'Mono';color:{INK};letter-spacing:1px;padding:6px 14px;border:3px solid {INK};background:{PAPER}}}
.hud.dk{{color:{PAPER};border-color:{PAPER};background:{INK}}}
.rec{{position:absolute;top:206px;left:760px;font:800 26px 'Mono';color:{INK}}}
.rec i{{display:inline-block;width:18px;height:18px;border-radius:50%;background:{RED};margin-right:8px;vertical-align:-1px}}
.note{{position:absolute;padding:14px 22px;background:{YEL};border:4px solid {INK};font:700 38px/1.1 'Jost';color:{INK};box-shadow:7px 7px 0 {PINK};white-space:nowrap}}
.note b{{color:{RED}}}
.plate{{position:absolute;padding:10px 26px;background:{INK};color:{PAPER};font:800 34px 'Mono';letter-spacing:2px;white-space:nowrap;box-shadow:6px 6px 0 {PINK}}}
.src{{position:absolute;left:110px;width:800px;top:1068px;text-align:center;font:700 24px 'Mono';color:{INK};opacity:.8}}
.insult{{position:absolute;left:60px;width:900px;text-align:center;font:400 118px/1 'Bagel';color:{RED};text-transform:uppercase;-webkit-text-stroke:6px {INK};paint-order:stroke fill;text-shadow:9px 9px 0 {YEL}}}
.masc{{position:absolute;left:510px;top:640px;height:780px;transform:translateX(-50%);filter:drop-shadow(14px 14px 0 {PINK})}}
.stamp{{position:absolute;font:400 84px/1 'Alfa';color:{RED};padding:14px 34px;border:9px double {RED};border-radius:22px;opacity:.93;text-transform:uppercase;white-space:nowrap;filter:url(#rough)}}
"""

_cache = {}


def halftone(field="edge", color=INK, step=24, angle=15, k=0.68, seed=1, cx=540, cy=760):
    """trame de points en un seul path ; rayon = densité × step × k"""
    key = (field, color, step, angle, k, cx, cy)
    if key in _cache:
        return _cache[key]
    a = math.radians(angle); ca, sa = math.cos(a), math.sin(a)
    parts = []
    rng = range(-40, 140)
    for i in rng:
        for j in range(-40, 140):
            u, v = i * step, j * step
            x = u * ca - v * sa + 0; y = u * sa + v * ca - 400
            if not (-20 < x < 1100 and -20 < y < 1940):
                continue
            if field == "edge":
                dx = min(x, 1080 - x) / 300; dy = min(y, 1920 - y) / 420
                dens = max(0.0, 1 - min(dx, dy)) ** 1.6
            elif field == "radial":
                r = math.hypot(x - cx, (y - cy) * 0.8) / 520
                dens = max(0.0, 1 - r) ** 1.3
            elif field == "top":
                dens = max(0.0, 1 - y / 900) ** 1.5
            elif field == "bottom":
                dens = max(0.0, (y - 1000) / 920) ** 1.2
            else:
                dens = 0.35
            rad = dens * step * k
            if rad < 1.2:
                continue
            parts.append(f"M{x-rad:.1f} {y:.1f}a{rad:.1f} {rad:.1f} 0 1 0 {2*rad:.1f} 0a{rad:.1f} {rad:.1f} 0 1 0 {-2*rad:.1f} 0")
    out = f'<path d="{"".join(parts)}" fill="{color}" style="mix-blend-mode:multiply"/>'
    _cache[key] = out
    return out


def ground(bg):
    """bg = (fond, [(champ, couleur, angle), ...])"""
    if bg is None:
        bg = "paper"
    presets = {
        "paper": (PAPER, [("edge", SKY, 15), ("edge", PINK, 45)]),
        "halo": (PAPER, [("radial", YEL, 15), ("edge", SKY, 45)]),
        "pink": (PAPER, [("radial", PINK, 30), ("edge", SKY, 75)]),
        "dark": (INK, [("radial", COBALT, 15), ("edge", "#0F1730", 45)]),
        "deep": (INK, [("bottom", COBALT, 15), ("top", "#0F1730", 45)]),
        "yel": ("#F3D98B", [("edge", PINK, 15), ("radial", "#F1E6CC", 45)]),
    }
    base, layers = presets[bg] if isinstance(bg, str) else bg
    dots = "".join(halftone(f, c, angle=a) for f, c, a in layers)
    return f'<svg class="abs"><rect width="1080" height="1920" fill="{base}"/>{dots}</svg>'


def entries(sid, enter):
    if enter == "dots":
        circ = []
        for r in range(17):
            for c in range(10):
                circ.append(f'<circle cx="{c*112}" cy="{r*120}" r="90" fill="{INK if (r+c)%2 else COBALT}"/>')
        extra = f'<svg class="abs" id="{sid}-wipe" style="z-index:99">{"".join(circ)}</svg>'
        js = (f'tl.fromTo("#{sid}-wipe circle",{{scale:1,transformOrigin:"50% 50%"}},{{scale:0,duration:0.24,ease:"power2.in",'
              f'stagger:{{amount:0.22,grid:[17,10],from:"start"}}}},0);')
        return js, extra
    if enter == "cut":
        return "", ""
    return "", ""


def hud(sid, chap, dark=False):
    c = " dk" if dark else ""
    rec_col = PAPER if dark else INK
    return (f'<div class="hud{c}" style="left:120px">DOSSIER N°4700</div><div class="hud{c}" style="left:420px">{chap}</div>'
            f'<div class="rec" style="color:{rec_col}"><i id="{sid}-rec"></i>REC</div>')


def hud_js(sid, dur=6):
    return f'tl.to("#{sid}-rec",{{opacity:0.15,duration:0.01,repeat:{int(dur*2)},yoyo:true,repeatDelay:0.49}},0);'


def headline(hid, text, top, size=96, color=INK, shadow=PINK, left=120, width=780, align="left"):
    out = []
    for li, line in enumerate(text.split("|")):
        words = []
        for wd in line.split(" "):
            words.append('<span class="w" style="white-space:nowrap">' + "".join(f'<span class="{hid}-c">{ch}</span>' for ch in wd) + '</span>')
        out.append(" ".join(words))
    return (f'<div class="hl" id="{hid}" style="top:{top}px;font-size:{size}px;color:{color};text-shadow:8px 8px 0 {shadow};'
            f'left:{left}px;width:{width}px;text-align:{align}">{"<br>".join(out)}</div>')


def pop(hid, at, each=0.03):
    return (f'tl.fromTo(".{hid}-c",{{y:-70,scaleY:0.6,opacity:0}},{{y:0,scaleY:1,opacity:1,duration:0.3,ease:"back.out(2.4)",stagger:{each}}},{at:.2f});')


ROUGH = ('<svg width="0" height="0" style="position:absolute"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="n"/>'
         '<feDisplacementMap in="SourceGraphic" in2="n" scale="5"/><feComponentTransfer><feFuncA type="discrete" tableValues="0 1 1 1 1 0.85"/></feComponentTransfer></filter></svg>')


def stamp(sid, text, left, top, rot=-8, color=RED, size=84):
    return f'<div class="stamp" id="{sid}" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);color:{color};border-color:{color};font-size:{size}px;opacity:0">{text}</div>'


def slam(sid, at, cam=None, flash=None):
    js = (f'tl.fromTo("#{sid}",{{scale:2.6,opacity:0}},{{scale:1,opacity:0.93,duration:0.09,ease:"power2.in"}},{at:.2f});'
          f'tl.to("#{sid}",{{scale:1.06,duration:0.08,yoyo:true,repeat:1}},{at+0.09:.2f});')
    if cam:
        js += f'tl.to("#{cam}",{{x:14,duration:0.04,yoyo:true,repeat:5,ease:"none"}},{at+0.05:.2f});'
    if flash:
        js += f'tl.fromTo("#{flash}",{{opacity:0.5}},{{opacity:0,duration:0.25,immediateRender:false}},{at:.2f});'
    return js


def flash(fid):
    return f'<div id="{fid}" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:90"></div>'


def boil(fid):
    return (f'<filter id="{fid}"><feTurbulence id="{fid}-t" type="fractalNoise" baseFrequency="0.035" numOctaves="1" seed="1" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter>')


def boil_js(fid, dur):
    return f'for(var q=0;q<{int(dur*10)+1};q++){{tl.set("#{fid}-t",{{attr:{{seed:(q%7)+1}}}},q/10);}}'


def ink(d, fill, sw=7, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def eye(cx, cy, r, cls=""):
    return (f'<g class="{cls}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*1.15:.1f}" fill="{INK}"/>'
            f'<circle cx="{cx+r*0.35:.1f}" cy="{cy-r*0.4:.1f}" r="{r*0.32:.1f}" fill="#fff"/><circle cx="{cx-r*0.3:.1f}" cy="{cy+r*0.35:.1f}" r="{r*0.15:.1f}" fill="#fff"/></g>')


CAP = dict(css=f""".cg{{position:absolute;left:504px;top:1150px;transform:translateX(-50%) rotate(-1deg);white-space:nowrap;opacity:0;
padding:14px 34px;background:{INK};border-radius:44px;box-shadow:8px 8px 0 {PINK};
font:800 44px/1.15 'Jost';color:{PAPER};text-transform:uppercase}}
.cg span{{display:inline-block;margin:0 6px}}
.ins{{color:{PINK}}}""", on=YEL, off=PAPER, ins=PINK)

OVERLAY = f"""<svg width="1080" height="1920" style="position:absolute;inset:0">
<filter id="mot"><feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 0.45 0 0 0 0 0.36 0 0 0 0 0.22 0 0 0 0.9 0"/></filter>
<filter id="gn2"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="1" seed="5"/><feColorMatrix values="0 0 0 0 0.12 0 0 0 0 0.1 0 0 0 0 0.08 0 0 0 0.7 0"/></filter>
<rect width="1080" height="1920" filter="url(#mot)" opacity="0.18" style="mix-blend-mode:multiply"/>
<rect width="1080" height="1920" filter="url(#gn2)" opacity="0.28"/>
<line x1="540" y1="0" x2="540" y2="1920" stroke="#7a6440" stroke-width="3" opacity="0.10"/>
<radialGradient id="vg2" cx="50%" cy="45%" r="75%"><stop offset="62%" stop-color="#3a2a10" stop-opacity="0"/><stop offset="100%" stop-color="#3a2a10" stop-opacity="0.32"/></radialGradient>
<rect width="1080" height="1920" fill="url(#vg2)"/></svg>{ROUGH}"""

STYLE = dict(fonts=FONTS, css=CSS, bg=PAPER, ground=ground, entries=entries, enter="dots", cap=CAP, overlay=OVERLAY, jitter=False, capmax=19)
