#!/usr/bin/env python3
"""Vrai ou faux : on pète 15 fois par jour, style Microgame Frenzy."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_mg import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds(["T'as", ("FAUX", 6), "Pendant", "Ouais", ("Mais", 13), "Résultat", ("Et", 22.5), ("Le", 24), ("Et", 27.3), "Alors"])
B = v.B
x0, y0, x1, y1 = TV
CX, CY = (x0 + x1) // 2, (y0 + y1) // 2
GAS = "#9BE15D"; SKIN = "#F2C9A0"; PANTS = "#4FA3FF"


def cloud(cx, cy, s=1.0, idp="gc", mood="happy"):
    """nuage de gaz vert avec une tête"""
    puffs = [(-70, 10, 62), (0, -30, 78), (75, 5, 60), (-20, 45, 60), (45, 45, 55)]
    body = "".join(f'<circle cx="{cx+dx*s:.0f}" cy="{cy+dy*s:.0f}" r="{r*s:.0f}" fill="{GAS}" stroke="{BLK}" stroke-width="{8*s:.0f}"/>' for dx, dy, r in puffs)
    body += "".join(f'<circle cx="{cx+dx*s:.0f}" cy="{cy+dy*s:.0f}" r="{(r-8)*s:.0f}" fill="{GAS}"/>' for dx, dy, r in puffs)
    if mood == "wow":
        eyes = (f'<circle cx="{cx-30*s:.0f}" cy="{cy-5*s:.0f}" r="{18*s:.0f}" fill="{WHITE}" stroke="{BLK}" stroke-width="{5*s:.0f}"/><circle cx="{cx-28*s:.0f}" cy="{cy-3*s:.0f}" r="{8*s:.0f}" fill="{BLK}"/>'
                f'<circle cx="{cx+30*s:.0f}" cy="{cy-5*s:.0f}" r="{18*s:.0f}" fill="{WHITE}" stroke="{BLK}" stroke-width="{5*s:.0f}"/><circle cx="{cx+32*s:.0f}" cy="{cy-3*s:.0f}" r="{8*s:.0f}" fill="{BLK}"/>'
                f'<ellipse cx="{cx:.0f}" cy="{cy+38*s:.0f}" rx="{14*s:.0f}" ry="{18*s:.0f}" fill="{BLK}"/>')
    else:
        eyes = (f'<path d="M{cx-45*s:.0f} {cy-5*s:.0f} q15 -18 30 0 M{cx+15*s:.0f} {cy-5*s:.0f} q15 -18 30 0" stroke="{BLK}" stroke-width="{7*s:.0f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{cx-30*s:.0f} {cy+25*s:.0f} Q{cx:.0f} {cy+55*s:.0f} {cx+30*s:.0f} {cy+25*s:.0f} Z" fill="{BLK}"/>')
    return f'<g id="{idp}">{body}{eyes}</g>'


def briefs(cx, cy, s=1.0, idp="br", sensor=True):
    d = (f"M{cx-150*s} {cy-80*s} L{cx+150*s} {cy-80*s} L{cx+140*s} {cy+10*s} Q{cx+60*s} {cy+30*s} {cx+30*s} {cy+110*s} "
         f"L{cx-30*s} {cy+110*s} Q{cx-60*s} {cy+30*s} {cx-140*s} {cy+10*s} Z")
    band = f'<path d="M{cx-150*s} {cy-80*s} L{cx+150*s} {cy-80*s} L{cx+148*s} {cy-55*s} L{cx-148*s} {cy-55*s} Z" fill="{WHITE}" stroke="{BLK}" stroke-width="{6*s:.0f}"/>'
    sen = ""
    if sensor:
        sen = (f'<g id="{idp}-s"><rect x="{cx-38*s}" y="{cy+10*s}" width="{76*s}" height="{52*s}" rx="{12*s}" fill="{GOLD}" stroke="{BLK}" stroke-width="{6*s:.0f}"/>'
               f'<circle id="{idp}-led" cx="{cx}" cy="{cy+36*s}" r="{10*s:.0f}" fill="{KO}" stroke="{BLK}" stroke-width="{3*s:.0f}"/></g>')
    return f'<g id="{idp}">{ink(d, PANTS, 8 * s)}{band}{sen}</g>'


def book(cx, cy, s=1.0):
    return (ink(f"M{cx-170*s} {cy-120*s} L{cx} {cy-100*s} L{cx+170*s} {cy-120*s} L{cx+170*s} {cy+120*s} L{cx} {cy+140*s} L{cx-170*s} {cy+120*s} Z", WHITE, 7 * s)
            + f'<path d="M{cx} {cy-100*s} V{cy+140*s}" stroke="{BLK}" stroke-width="{6*s:.0f}"/>'
            + "".join(f'<path d="M{cx-140*s} {cy-70*s+k*36*s} H{cx-30*s} M{cx+30*s} {cy-70*s+k*36*s} H{cx+140*s}" stroke="#9A9AB0" stroke-width="{6*s:.0f}" stroke-linecap="round"/>' for k in range(5)))


# --- S0 couverture
html = f"""<div class="cam" id="s0-cam">{hud("s0", "MANCHE 1")}
<div class="badge" style="left:330px;top:258px;background:{MAG};color:{WHITE};font-size:40px">VRAI OU FAUX ?</div>
<div class="ttl" style="top:345px;font-size:62px">ON PÈTE 15 FOIS<br>PAR JOUR ?</div>
{tv("s0", cloud(CX, CY + 40, 1.6, "s0c") + f'<text x="{x1-90}" y="{y0+150}" text-anchor="end" font-family="Titan" font-size="110" fill="{GOLD}" stroke="{BLK}" stroke-width="8" paint-order="stroke">15×</text>', screen=CYAN)}
<div class="btn" id="s0-v" style="left:150px;top:1040px;background:{OK};font-size:64px;padding:8px 34px">VRAI</div>
<div class="btn" id="s0-f" style="left:600px;top:1040px;background:{KO};font-size:64px;padding:8px 34px">FAUX</div></div>"""
js = f"""{sun_js("s0", B[1]+0.4)}
tl.to("#s0c",{{scale:1.06,svgOrigin:"{CX} {CY+40}",duration:0.2,yoyo:true,repeat:9,ease:"sine.inOut"}},0.3);
tl.to("#s0-v",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.4);
tl.to("#s0-f",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.65);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.05,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 compte à rebours (mèche)
i = 1
knots = [(220, 1060), (420, 1060), (620, 1060), (820, 1060)]
fuse = (f'<path d="M180 1060 L860 1060" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
        f'<path id="s1-fz" d="M180 1060 L860 1060" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{MAG}" stroke="{BLK}" stroke-width="5"/>' for x, y in knots)
        + f'<g id="s1-sp">{ink(burst_pts(860, 1060, 34, 16, 8), GOLD, 5)}</g>')
html = f"""{hud("s1", "MANCHE 1")}
{cmd("s1-c", "3 SECONDES !", top=300, size=110)}
<div class="cmd" id="s1-n3" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {CYAN}">3</div>
<div class="cmd" id="s1-n2" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {GOLD}">2</div>
<div class="cmd" id="s1-n1" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {MAG}">1</div>
<svg class="abs">{fuse}</svg>"""
t3 = L(W("Trois", 4), i); t2 = L(W("deux", 4.5), i); t1 = L(W("un", 5.5), i)
js = f"""{sun_js("s1", 4)}
{cmd_js("s1-c", 0.05, hold=0.6, corner=False, top=300)}
tl.fromTo("#s1-sp",{{x:0}},{{x:-680,duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.fromTo("#s1-fz",{{attr:{{d:"M180 1060 L860 1060"}}}},{{attr:{{d:"M180 1060 L180 1060"}},duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.to("#s1-sp",{{scale:1.3,svgOrigin:"860 1060",duration:0.1,yoyo:true,repeat:30}},0.2);
""" + "".join(f'tl.fromTo("#s1-n{n}",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"power3.in"}},{t:.2f});tl.to("#s1-n{n}",{{opacity:0,duration:0.08}},{t+0.65:.2f});'
              for n, t in [(3, t3), (2, t2), (1, t1)])
v.scene("s1", html, js, enter="cut")

# --- S2 FAUX !
i = 2
html = f"""<div class="cam" id="s2-cam">{hud("s2", "MANCHE 1")}
<svg class="abs">{stamp_ok("s2-ko", 540, 760, 170, good=False)}</svg>
{cmd("s2-c", "FAUX !", top=300, size=190, color=KO, shadow=GOLD)}
<div class="card" id="s2-k" style="left:280px;top:990px;transform:rotate(-3deg);opacity:0;font-size:52px">c'est <b>BIEN PIRE</b></div></div>
<div id="s2-fl" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:90"></div>"""
js = f"""{sun_js("s2", 2)}
{cmd_js("s2-c", 0.05, corner=False, top=300)}
{stamp_js("s2-ko", 0.1, 540, 760, cam="s2-cam")}
tl.fromTo("#s2-fl",{{opacity:0.55}},{{opacity:0,duration:0.3,immediateRender:false}},0.05);
tl.fromTo("#s2-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("pire"),i)-0.2:.2f});
"""
v.scene("s2", html, js, enter="cut")

# --- S3 les manuels de médecine disaient 14
i = 3
grid = "".join(f'<path d="M{x} {y0} V{y1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for x in range(x0, x1, 40)) + \
       "".join(f'<path d="M{x0} {y} H{x1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for y in range(y0, y1, 40))
bp = (grid + f'<text x="{x0+60}" y="{y0+100}" font-family="Mono" font-weight="800" font-size="32" fill="#fff">MANUEL DE MÉDECINE · p.14</text>'
      f'<g id="s3-bk">{book(CX - 90, CY + 60, 0.9)}</g>'
      f'<text x="{x1-80}" y="{CY+120}" text-anchor="end" font-family="Titan" font-size="170" fill="{GOLD}" stroke="{BLK}" stroke-width="8" paint-order="stroke"><tspan id="s3-n">0</tspan></text>')
html = f"""<div class="cam" id="s3-cam">{hud("s3", "AVANT")}
{tv("s3", bp, screen="#1D4FA8")}
<div class="ttl" id="s3-t" style="top:300px;font-size:72px">LES MANUELS DISAIENT</div>
<div class="card" id="s3-k" style="left:300px;top:1030px;opacity:0">≈ 14 <b>par jour</b></div></div>"""
t14 = L(W("quatorze"), i)
js = f"""{sun_js("s3", 3.5)}
tl.fromTo("#s3-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s3-bk",{{y:300,rotation:-20,svgOrigin:"{CX-90} {CY+60}"}},{{y:0,rotation:0,svgOrigin:"{CX-90} {CY+60}",duration:0.4,ease:"back.out(1.8)"}},{L(W("manuels"),i)-0.3:.2f});
{counter("s3", "s3-n", 14, 0.6, max(0.2, t14-0.5))}
tl.fromTo("#s3-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{t14+0.1:.2f});
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s3", html, js)

# --- S4 imbécile (des gens ont compté)
i = 4
html = f"""{hud("s4", "AVANT")}
<div class="ttl" id="s4-t" style="top:300px;font-size:70px">DES GENS ONT COMPTÉ</div>
<div class="insult" id="s4-i" style="top:430px;opacity:0">IMBÉCILE</div>
{mascot("blase", "s4-m")}"""
ti = L(W("imbécile"), i)
js = f"""{sun_js("s4", 2.6)}
tl.fromTo("#s4-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s4-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s4-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("gens"),i)-0.1:.2f});
tl.fromTo("#s4-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s4-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s4", html, js, enter="pop")

# --- S5 preuve : capteur sur le slip (terminal)
i = 5
term = (f'<text x="{x0+60}" y="{y0+100}" font-family="Mono" font-weight="800" font-size="30" fill="{OK}">&gt; UNIV. OF MARYLAND</text>'
        f'<text x="{x0+60}" y="{y0+145}" font-family="Mono" font-weight="800" font-size="30" fill="{OK}">&gt; SMART_UNDERWEAR.exe</text>'
        f'<g transform="translate(0 70)">{briefs(CX, CY + 40, 1.25, "s5b")}</g>'
        + "".join(f'<path class="s5-wv" d="M{CX-60+k*30} {CY+50} q-30 -40 0 -80" stroke="{OK}" stroke-width="6" fill="none" stroke-linecap="round" opacity="0"/>' for k in range(0)))
html = f"""<div class="cam" id="s5-cam">{hud("s5", "PREUVE 1/2")}
{tv("s5", term, screen="#0B0B14")}
{cmd("s5-c", "LA PREUVE !", top=640, color=WHITE, shadow=CYAN)}
<div class="card" id="s5-k" style="left:200px;top:1030px;opacity:0">un capteur sur ton <b>SLIP</b></div></div>"""
ts = L(W("SLIP"), i)
js = f"""{sun_js("s5", 5.5)}
{cmd_js("s5-c", 0.05, hold=0.45, top=640)}
tl.fromTo("#s5b",{{y:400}},{{y:0,duration:0.4,ease:"back.out(1.6)"}},{L(W("truc"),i)-0.2:.2f});
tl.fromTo("#s5b-s",{{scale:0,svgOrigin:"{CX} {CY+110}"}},{{scale:1,svgOrigin:"{CX} {CY+110}",duration:0.3,ease:"back.out(3)"}},{L(W("capteur"),i):.2f});
tl.to("#s5b-led",{{opacity:0.2,duration:0.15,yoyo:true,repeat:9}},{L(W("capteur"),i)+0.3:.2f});
tl.fromTo("#s5-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{ts:.2f});
tl.to("#s5-cam",{{x:10,duration:0.04,yoyo:true,repeat:5}},{ts:.2f});
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:5.5,ease:"none"}},0);
"""
v.scene("s5", html, js)

# --- S6 résultat : 32 par jour, le double
i = 6
html = f"""<div class="cam" id="s6-cam">{hud("s6", "PREUVE 1/2")}
<svg class="abs">{ink(burst_pts(510, 700, 330, 260, 18), MAG, 9, 'id="s6-bu"')}</svg>
<div class="cmd" id="s6-n" style="top:500px;font-size:360px;color:{GOLD};text-shadow:12px 14px 0 {BLK}">0</div>
<div class="ttl" id="s6-t" style="top:300px;font-size:76px">EN MOYENNE</div>
<div class="card" id="s6-k" style="left:330px;top:960px;font-size:56px">PETS <b>/ JOUR</b></div>
{cmd("s6-x", "LE DOUBLE !", top=1010, size=100, color=WHITE, shadow=KO)}
<div class="src" style="top:405px">Source : Univ. du Maryland, Biosensors and Bioelectronics X</div></div>"""
t32 = L(W("TRENTE"), i)
js = f"""{sun_js("s6", 4)}
tl.fromTo("#s6-bu",{{scale:0,svgOrigin:"510 700"}},{{scale:1,rotation:20,svgOrigin:"510 700",duration:0.35,ease:"back.out(2)"}},{t32-0.4:.2f});
{counter("s6", "s6-n", 32, 0.6, max(0.1, t32-0.4))}
tl.fromTo("#s6-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s6-k",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("pets"),i):.2f});
tl.to("#s6-k",{{opacity:0,duration:0.1}},{L(W("double"),i)-0.15:.2f});
{cmd_js("s6-x", L(W("double"), i) - 0.1, corner=False, top=1010)}
tl.to("#s6-cam",{{x:12,duration:0.04,yoyo:true,repeat:5}},{t32+0.2:.2f});
"""
v.scene("s6", html, js, enter="pop")

# --- S7 ça devient chelou
i = 7
html = f"""{hud("s7", "PREUVE 2/2", 2)}
<div class="ttl" id="s7-t" style="top:300px;font-size:84px;color:{GOLD}">ÇA DEVIENT<br>CHELOU</div>
{mascot("choque", "s7-m")}"""
js = f"""{sun_js("s7", 2)}
tl.fromTo("#s7-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s7-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("devient"),i)-0.2:.2f});
tl.to("#s7-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("chelou"),i):.2f});
"""
v.scene("s7", html, js, enter="pop")

# --- S8 4 contre 59
i = 8
base = y1 - 140
chart = (grid + f'<path d="M{x0+90} {base} H{x1-90}" stroke="#fff" stroke-width="5"/>'
         f'<rect id="s8-b1" x="{CX-210}" y="{base-26}" width="160" height="26" fill="{CYAN}" stroke="#fff" stroke-width="5"/>'
         f'<rect id="s8-b2" x="{CX+50}" y="{base-300}" width="160" height="300" fill="{KO}" stroke="#fff" stroke-width="5"/>'
         f'<text x="{CX-130}" y="{base+60}" text-anchor="middle" font-family="Mono" font-weight="800" font-size="32" fill="#fff">LE + CALME</text>'
         f'<text x="{CX+130}" y="{base+60}" text-anchor="middle" font-family="Mono" font-weight="800" font-size="32" fill="#fff">LE RECORD</text>'
         f'<text id="s8-t1" x="{CX-130}" y="{base-50}" text-anchor="middle" font-family="Titan" font-size="90" fill="#fff" opacity="0">4</text>'
         f'<text x="{CX+130}" y="{base-320}" text-anchor="middle" font-family="Titan" font-size="90" fill="{GOLD}"><tspan id="s8-n2">0</tspan></text>')
html = f"""<div class="cam" id="s8-cam">{hud("s8", "PREUVE 2/2", 2)}
<div class="ttl" style="top:300px;font-size:76px">PAR JOUR</div>
{tv("s8", chart, screen="#1D4FA8")}
<div class="src">Source : Univ. du Maryland (2026)</div></div>"""
t4 = L(W("quatre", 24), i); t59 = L(W("CINQUANTE"), i)
js = f"""{sun_js("s8", 3.5)}
tl.fromTo("#s8-b1",{{scaleY:0,svgOrigin:"{CX-130} {base}"}},{{scaleY:1,svgOrigin:"{CX-130} {base}",duration:0.3,ease:"power3.out"}},{t4-0.1:.2f});
tl.fromTo("#s8-t1",{{opacity:0}},{{opacity:1,duration:0.1}},{t4:.2f});
tl.fromTo("#s8-b2",{{scaleY:0,svgOrigin:"{CX+130} {base}"}},{{scaleY:1,svgOrigin:"{CX+130} {base}",duration:0.6,ease:"power3.out"}},{t59-0.3:.2f});
{counter("s8", "s8-n2", 59, 0.6, t59-0.3)}
tl.to("#s8-cam",{{x:12,duration:0.04,yoyo:true,repeat:5}},{t59+0.3:.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s8", html, js, enter="cut")

# --- S9 t'en rates la moitié + bouffon
i = 9
html = f"""{hud("s9", "PREUVE 2/2", 2)}
<div class="ttl" id="s9-t" style="top:300px;font-size:64px">T'EN RATES LA MOITIÉ</div>
<div class="insult" id="s9-i" style="top:430px;opacity:0">BOUFFON</div>
{mascot("moqueur", "s9-m", "left:420px")}<svg class="abs"><g id="s9-c">{cloud(830, 860, 0.8, "s9g")}</g></svg>"""
ti = L(W("bouffon"), i)
js = f"""{sun_js("s9", 4)}
tl.fromTo("#s9-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s9-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:7,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s9-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("rates"),i)-0.1:.2f});
tl.fromTo("#s9-c",{{x:200,opacity:0}},{{x:0,opacity:1,duration:0.6,ease:"power2.out"}},{L(W("passer"),i)-0.6:.2f});
tl.fromTo("#s9-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s9-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s9", html, js, enter="pop")

# --- S10 CTA 4 ou 59
i = 10
html = f"""{hud("s10", "TON TOUR")}
<div class="ttl" id="s10-t" style="top:300px;font-size:70px">T'ES PLUTÔT…</div>
<div class="btn" id="s10-a" style="left:150px;top:420px;background:{CYAN}">4</div>
<div class="btn" id="s10-b" style="left:640px;top:420px;background:{KO}">59</div>
<div class="ttl" id="s10-c" style="top:580px;font-size:54px;color:{GOLD}">EN COMMENTAIRE ↓</div>
<img class="masc" id="s10-m" src="assets/mascot/pouce.png" style="top:700px;height:640px"/>"""
js = f"""{sun_js("s10", 4)}
tl.fromTo("#s10-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s10-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s10-a",{{scale:0,rotation:-6}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("quatre", 31), i):.2f});
tl.fromTo("#s10-b",{{scale:0,rotation:6}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("cinquante", 32), i):.2f});
tl.fromTo("#s10-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
tl.to("#s10-a,#s10-b",{{y:-10,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(W("commentaire"),i):.2f});
"""
v.scene("s10", html, js, enter="pop")

v.write(insults=["imbécile", "bouffon"])
json.dump({"f1": W("Pendant"), "f2": W("Mais", 13), "f3": W("Le", 24), "pop": [W("quatorze"), W("SLIP")],
           "countdown": [W("Trois", 4), W("deux", 4.5), W("un", 5.5)],
           "reveal": W("CINQUANTE"), "cta": W("Alors")}, open("marks.json", "w"))
