"""Style Microgame Frenzy (Lemo-Opuscar) : plateau télé violet, soleil tournant, TV au centre, mot d'ordre qui claque,
chaque preuve dessinée dans un médium différent (terminal, plan bleu, riso)."""
import math
from tsqlib import ellipse, burst_pts, rays

VIO = "#2A0F5C"; VIO2 = "#4A1A8C"; MAG = "#FF2E88"; GOLD = "#FFC928"; CYAN = "#1FD1D1"; BLK = "#14081F"; WHITE = "#FFFFFF"
OK = "#2FD16B"; KO = "#FF3B3B"
FONTS = """@font-face{font-family:'Titan';src:url('assets/fonts/TitanOne-Regular.ttf');font-display:block}
@font-face{font-family:'Lilita';src:url('assets/fonts/LilitaOne-Regular.ttf');font-display:block}
@font-face{font-family:'Mono';src:url('assets/fonts/JetBrainsMono.ttf');font-weight:100 900;font-display:block}
@font-face{font-family:'Jost';src:url('assets/fonts/Jost.ttf');font-weight:100 900;font-display:block}"""
CSS = FONTS + f"""
#root{{position:absolute;inset:0;overflow:hidden}}
.cam{{position:absolute;inset:0;transform-origin:510px 740px}}
svg.abs{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.ttl{{position:absolute;left:110px;width:800px;text-align:center;font:400 84px/1.04 'Titan';color:{WHITE};-webkit-text-stroke:12px {BLK};paint-order:stroke fill;text-shadow:0 9px 0 {BLK}}}
.cmd{{position:absolute;left:0;width:1020px;text-align:center;font:400 150px/1 'Titan';color:{WHITE};-webkit-text-stroke:16px {BLK};paint-order:stroke fill;text-shadow:10px 12px 0 {MAG};transform:skewX(-7deg);white-space:nowrap}}
.badge{{position:absolute;top:206px;left:120px;padding:8px 22px;background:{GOLD};border:5px solid {BLK};border-radius:16px;font:400 34px 'Titan';color:{BLK};box-shadow:6px 6px 0 {BLK}}}
.lives{{position:absolute;top:206px;left:700px;font:400 46px 'Titan';color:{MAG};-webkit-text-stroke:5px {BLK};paint-order:stroke fill;letter-spacing:4px}}
.card{{position:absolute;padding:12px 26px;background:{WHITE};border:5px solid {BLK};border-radius:20px;font:400 40px/1.1 'Lilita';color:{BLK};box-shadow:7px 7px 0 {BLK};white-space:nowrap}}
.card b{{color:{MAG};font-weight:400}}
.src{{position:absolute;left:110px;width:800px;top:1062px;text-align:center;font:700 24px 'Mono';color:{WHITE};opacity:.85}}
.insult{{position:absolute;left:60px;width:900px;text-align:center;font:400 124px/1 'Titan';color:{KO};text-transform:uppercase;-webkit-text-stroke:14px {BLK};paint-order:stroke fill;text-shadow:9px 11px 0 {GOLD};transform:skewX(-7deg)}}
.masc{{position:absolute;left:510px;top:640px;height:780px;transform:translateX(-50%);filter:drop-shadow(12px 12px 0 {BLK})}}
.btn{{position:absolute;padding:16px 44px;border:7px solid {BLK};border-radius:30px;font:400 84px 'Titan';color:{WHITE};-webkit-text-stroke:8px {BLK};paint-order:stroke fill;box-shadow:0 12px 0 {BLK}}}
.term{{font-family:'Mono';font-weight:800}}
"""

TV = (150, 470, 870, 1010)  # x0 y0 x1 y1


def stage(bg=None):
    sun = rays(510, 740, 24, MAG, 0.28)
    return (f'<svg class="abs"><rect width="1080" height="1920" fill="{VIO}"/>'
            f'<g class="sun" style="transform-origin:510px 740px">{sun}</g>'
            f'<radialGradient id="spot" cx="50%" cy="38%" r="60%"><stop offset="0%" stop-color="{VIO2}" stop-opacity=".9"/><stop offset="100%" stop-color="{VIO}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1080" height="1920" fill="url(#spot)"/>'
            f'<rect y="1240" width="1080" height="680" fill="{BLK}" opacity=".55"/></svg>')


def tv(sid, inner, screen="#000"):
    x0, y0, x1, y1 = TV
    return (f'<svg class="abs" id="{sid}-tv"><rect x="{x0+14}" y="{y0+16}" width="{x1-x0}" height="{y1-y0}" rx="46" fill="{BLK}"/>'
            f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="46" fill="{GOLD}" stroke="{BLK}" stroke-width="9"/>'
            f'<clipPath id="{sid}-scr"><rect x="{x0+34}" y="{y0+34}" width="{x1-x0-68}" height="{y1-y0-68}" rx="26"/></clipPath>'
            f'<g clip-path="url(#{sid}-scr)"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{screen}"/>{inner}</g>'
            f'<rect x="{x0+34}" y="{y0+34}" width="{x1-x0-68}" height="{y1-y0-68}" rx="26" fill="none" stroke="{BLK}" stroke-width="7"/>'
            f'<circle cx="{x1-60}" cy="{y1+0}" r="0"/></svg>')


def hud(sid, manche, lives=3):
    hearts = "".join(f'<span id="{sid}-h{k}">♥</span>' for k in range(lives))
    return f'<div class="badge">{manche}</div><div class="lives">{hearts}</div>'


def cmd(cid, text, top=640, color=WHITE, size=150, shadow=MAG):
    return f'<div class="cmd" id="{cid}" style="top:{top}px;color:{color};font-size:{size}px;text-shadow:10px 12px 0 {shadow};opacity:0">{text}</div>'


def cmd_js(cid, at, hold=0.6, corner=True, top=640):
    js = (f'tl.fromTo("#{cid}",{{scale:3,opacity:0}},{{scale:1,opacity:1,duration:0.1,ease:"power3.in"}},{at:.2f});'
          f'tl.to("#{cid}",{{scale:1.08,duration:0.07,yoyo:true,repeat:1}},{at+0.1:.2f});')
    if corner:
        js += f'tl.to("#{cid}",{{x:-300,y:{330-top},scale:0.34,duration:0.25,ease:"power2.inOut"}},{at+0.1+hold:.2f});'
    return js


def entries(sid, enter):
    x0, y0, x1, y1 = TV
    if enter == "tv":
        return ('tl.fromTo("#%s-root",{clipPath:"inset(%dpx %dpx %dpx %dpx round 46px)"},{clipPath:"inset(0px 0px 0px 0px round 0px)",duration:0.25,ease:"power2.in"},0);'
                % (sid, y0, 1080 - x1, 1920 - y1, x0), "")
    if enter == "pop":
        return ('tl.fromTo("#%s-root",{scale:0.6,opacity:0.0},{scale:1,opacity:1,duration:0.22,ease:"back.out(2)"},0);' % sid, "")
    return ("", "")


def sun_js(sid, dur):
    return f'tl.to("#{sid}-root .sun",{{rotation:{int(dur*12)},svgOrigin:"510 740",duration:{dur:.2f},ease:"none"}},0);'


def stamp_ok(sid, cx, cy, r, good=True):
    col = OK if good else KO
    mark = (f'<path d="M{cx-r*0.45} {cy} L{cx-r*0.1} {cy+r*0.38} L{cx+r*0.5} {cy-r*0.4}" stroke="{WHITE}" stroke-width="{r*0.2:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            if good else
            f'<path d="M{cx-r*0.4} {cy-r*0.4} L{cx+r*0.4} {cy+r*0.4} M{cx+r*0.4} {cy-r*0.4} L{cx-r*0.4} {cy+r*0.4}" stroke="{WHITE}" stroke-width="{r*0.22:.0f}" stroke-linecap="round"/>')
    return (f'<g id="{sid}" opacity="0"><circle cx="{cx+8}" cy="{cy+10}" r="{r}" fill="{BLK}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{BLK}" stroke-width="9"/>{mark}</g>')


def stamp_js(sid, at, cx, cy, cam=None):
    js = f'tl.fromTo("#{sid}",{{scale:2.6,opacity:0,svgOrigin:"{cx} {cy}"}},{{scale:1,opacity:1,svgOrigin:"{cx} {cy}",duration:0.1,ease:"power3.in"}},{at:.2f});'
    if cam:
        js += f'tl.to("#{cam}",{{x:14,duration:0.04,yoyo:true,repeat:5,ease:"none"}},{at+0.08:.2f});'
    return js


def ink(d, fill, sw=8, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{BLK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def virus(cx, cy, r, col=OK, idp="v", sleepy=False):
    spikes = "".join(
        f'<line x1="{cx+r*math.cos(a):.0f}" y1="{cy+r*math.sin(a):.0f}" x2="{cx+(r+r*0.35)*math.cos(a):.0f}" y2="{cy+(r+r*0.35)*math.sin(a):.0f}" stroke="{BLK}" stroke-width="{r*0.12:.0f}" stroke-linecap="round"/>'
        f'<circle cx="{cx+(r+r*0.38)*math.cos(a):.0f}" cy="{cy+(r+r*0.38)*math.sin(a):.0f}" r="{r*0.13:.0f}" fill="{col}" stroke="{BLK}" stroke-width="{r*0.07:.0f}"/>'
        for a in [k * math.pi / 4 for k in range(8)])
    if sleepy:
        eyes = (f'<path d="M{cx-r*0.45} {cy-r*0.1} Q{cx-r*0.28} {cy+r*0.05} {cx-r*0.1} {cy-r*0.1}" stroke="{BLK}" stroke-width="{r*0.1:.0f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{cx+r*0.1} {cy-r*0.1} Q{cx+r*0.28} {cy+r*0.05} {cx+r*0.45} {cy-r*0.1}" stroke="{BLK}" stroke-width="{r*0.1:.0f}" fill="none" stroke-linecap="round"/>')
    else:
        eyes = (f'<circle cx="{cx-r*0.28}" cy="{cy-r*0.12}" r="{r*0.2:.0f}" fill="{WHITE}" stroke="{BLK}" stroke-width="{r*0.07:.0f}"/><circle cx="{cx-r*0.24}" cy="{cy-r*0.1}" r="{r*0.09:.0f}" fill="{BLK}"/>'
                f'<circle cx="{cx+r*0.28}" cy="{cy-r*0.12}" r="{r*0.2:.0f}" fill="{WHITE}" stroke="{BLK}" stroke-width="{r*0.07:.0f}"/><circle cx="{cx+r*0.32}" cy="{cy-r*0.1}" r="{r*0.09:.0f}" fill="{BLK}"/>'
                f'<path d="M{cx-r*0.5} {cy-r*0.45} L{cx-r*0.1} {cy-r*0.3} M{cx+r*0.5} {cy-r*0.45} L{cx+r*0.1} {cy-r*0.3}" stroke="{BLK}" stroke-width="{r*0.09:.0f}" stroke-linecap="round"/>')
    mouth = (f'<path d="M{cx-r*0.3} {cy+r*0.3} Q{cx} {cy+r*0.55} {cx+r*0.3} {cy+r*0.3}" stroke="{BLK}" stroke-width="{r*0.09:.0f}" fill="{BLK}"/>')
    return f'<g id="{idp}">{spikes}<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{BLK}" stroke-width="{r*0.09:.0f}"/>{eyes}{mouth}</g>'


def wethead(cx, cy, s=1.0, idp="wh"):
    """tête de profil face caméra, cheveux bleus mouillés + gouttes"""
    face = ink(ellipse(cx, cy, 120 * s, 145 * s), "#F2C9A0", 8 * s)
    hair = ink(f"M{cx-130*s} {cy-10*s} C{cx-140*s} {cy-200*s} {cx+140*s} {cy-200*s} {cx+130*s} {cy-10*s} "
               f"L{cx+110*s} {cy+60*s} L{cx+95*s} {cy-40*s} L{cx+60*s} {cy+30*s} L{cx+40*s} {cy-60*s} L{cx} {cy+10*s} "
               f"L{cx-40*s} {cy-60*s} L{cx-60*s} {cy+30*s} L{cx-95*s} {cy-40*s} L{cx-110*s} {cy+60*s} Z", "#3B6FD8", 7 * s)
    eyes = (f'<circle cx="{cx-40*s}" cy="{cy+20*s}" r="{12*s}" fill="{BLK}"/><circle cx="{cx+40*s}" cy="{cy+20*s}" r="{12*s}" fill="{BLK}"/>'
            f'<path d="M{cx-30*s} {cy+85*s} Q{cx} {cy+70*s} {cx+30*s} {cy+85*s}" stroke="{BLK}" stroke-width="{7*s}" fill="none" stroke-linecap="round"/>')
    drops = "".join(f'<path class="{idp}-d" d="M{x} {y} q-14 24 0 34 q14 -10 0 -34 Z" fill="{CYAN}" stroke="{BLK}" stroke-width="4"/>'
                    for x, y in [(cx - 110 * s, cy + 70 * s), (cx + 100 * s, cy + 80 * s), (cx - 70 * s, cy + 50 * s), (cx + 60 * s, cy + 45 * s)])
    return f'<g id="{idp}">{face}{hair}{eyes}{drops}</g>'


SPEAK = f'<svg width="34" height="30" viewBox="0 0 34 30" style="vertical-align:-3px;margin-right:12px"><path d="M2 10 H9 L18 2 V28 L9 20 H2 Z" fill="{BLK}"/><path d="M23 9 Q28 15 23 21 M27 5 Q35 15 27 25" stroke="{BLK}" stroke-width="3" fill="none" stroke-linecap="round"/></svg>'
CAP = dict(css=f""".cg{{position:absolute;left:504px;top:1150px;transform:translateX(-50%);white-space:nowrap;opacity:0;
padding:12px 30px;background:{GOLD};border:6px solid {BLK};border-radius:26px;box-shadow:8px 8px 0 {BLK};
font:400 50px/1.1 'Lilita';color:{BLK};text-transform:uppercase}}
.cg span{{display:inline-block;margin:0 6px}}
.ins{{color:{KO}}}""", on=MAG, off=BLK, ins=KO, pre=SPEAK)

OVERLAY = f"""<svg width="1080" height="1920" style="position:absolute;inset:0">
<filter id="gn3"><feTurbulence type="fractalNoise" baseFrequency="0.95" numOctaves="1" seed="2"/><feColorMatrix values="0 0 0 0 0.1 0 0 0 0 0 0 0 0 0 0.15 0 0 0 0.5 0"/></filter>
<rect width="1080" height="1920" filter="url(#gn3)" opacity="0.18"/>
<radialGradient id="vg3" cx="50%" cy="42%" r="78%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity="0.4"/></radialGradient>
<rect width="1080" height="1920" fill="url(#vg3)"/></svg>"""

STYLE = dict(fonts=FONTS, css=CSS, bg=VIO, ground=stage, entries=entries, enter="tv", cap=CAP, overlay=OVERLAY, jitter=False, capmax=19)
