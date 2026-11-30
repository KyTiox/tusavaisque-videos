#!/usr/bin/env python3
"""Vrai ou faux : retenir un éternuement peut trouer la gorge, style Microgame Frenzy."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_mg import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds([("Et", 2.9), "T'as", "VRAI", ("En", 10), ("Il", 14.5), ("Une", 18), "Mais", ("En", 23.5), "Résultat", "Parce", "Donc", "Alors"])
B = v.B
x0, y0, x1, y1 = TV
CX, CY = (x0 + x1) // 2, (y0 + y1) // 2
SKIN = "#F2C9A0"; PINKT = "#FF8FB1"


def pinch(cx, cy, s=1.0, idp="pf"):
    """visage qui retient un éternuement : joues gonflées, yeux plissés, main qui pince le nez"""
    face = ink(ellipse(cx, cy, 150 * s, 170 * s), SKIN, 8 * s)
    cheeks = ink(ellipse(cx - 110 * s, cy + 50 * s, 55 * s, 50 * s), SKIN, 6 * s) + ink(ellipse(cx + 110 * s, cy + 50 * s, 55 * s, 50 * s), SKIN, 6 * s)
    blush = f'<circle cx="{cx-110*s}" cy="{cy+55*s}" r="{26*s:.0f}" fill="{MAG}" opacity=".45"/><circle cx="{cx+110*s}" cy="{cy+55*s}" r="{26*s:.0f}" fill="{MAG}" opacity=".45"/>'
    eyes = (f'<path d="M{cx-80*s} {cy-40*s} L{cx-35*s} {cy-25*s} L{cx-80*s} {cy-10*s}" stroke="{BLK}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{cx+80*s} {cy-40*s} L{cx+35*s} {cy-25*s} L{cx+80*s} {cy-10*s}" stroke="{BLK}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    mouth = f'<path d="M{cx-40*s} {cy+95*s} L{cx+40*s} {cy+95*s}" stroke="{BLK}" stroke-width="{10*s:.0f}" stroke-linecap="round"/>'
    hand = (ink(f"M{cx-30*s} {cy+10*s} Q{cx} {cy-20*s} {cx+30*s} {cy+10*s} L{cx+45*s} {cy+60*s} Q{cx} {cy+75*s} {cx-45*s} {cy+60*s} Z", "#E8B086", 7 * s)
            + ink(f"M{cx-45*s} {cy+60*s} L{cx-70*s} {cy+180*s} L{cx+70*s} {cy+180*s} L{cx+45*s} {cy+60*s} Z", "#E8B086", 7 * s))
    hair = ink(f"M{cx-150*s} {cy-40*s} C{cx-160*s} {cy-210*s} {cx+160*s} {cy-210*s} {cx+150*s} {cy-40*s} C{cx+80*s} {cy-120*s} {cx-80*s} {cy-120*s} {cx-150*s} {cy-40*s} Z", "#5A3A2A", 7 * s)
    return f'<g id="{idp}">{face}{cheeks}{blush}{hair}{eyes}{mouth}{hand}</g>'


def throat(cx, top, bot, s=1.0, idp="th", hole=False):
    """trachée : tube à anneaux"""
    rings = "".join(f'<path d="M{cx-60*s} {y} Q{cx} {y+18*s} {cx+60*s} {y}" stroke="{BLK}" stroke-width="{7*s:.0f}" fill="none"/>' for y in range(int(top + 40), int(bot - 20), int(46 * s)))
    tube = ink(f"M{cx-60*s} {top} L{cx+60*s} {top} L{cx+60*s} {bot} L{cx-60*s} {bot} Z", PINKT, 8 * s)
    h = ""
    if hole:
        h = (f'<g id="{idp}-h"><ellipse cx="{cx+30*s}" cy="{(top+bot)/2}" rx="{18*s}" ry="{12*s}" fill="{BLK}"/>'
             + "".join(f'<path class="{idp}-air" d="M{cx+50*s} {(top+bot)/2} q{40*s} {-20+k*20} {90*s} {-10+k*20}" stroke="{WHITE}" stroke-width="{7*s:.0f}" fill="none" stroke-linecap="round" stroke-dasharray="14 12"/>' for k in range(3))
             + '</g>')
    return f'<g id="{idp}">{tube}{rings}{h}</g>'


# --- S0 couverture
i = 0
html = f"""<div class="cam" id="s0-cam">{hud("s0", "MANCHE 1")}
<div class="badge" style="left:330px;top:258px;background:{MAG};color:{WHITE};font-size:40px">VRAI OU FAUX ?</div>
<div class="ttl" style="top:345px;font-size:54px">RETENIR UN ÉTERNUEMENT<br>PEUT TROUER TA GORGE ?</div>
{tv("s0", pinch(CX, CY + 30, 1.05, "s0p"), screen=CYAN)}
<div class="btn" id="s0-v" style="left:150px;top:1040px;background:{OK};font-size:64px;padding:8px 34px">VRAI</div>
<div class="btn" id="s0-f" style="left:600px;top:1040px;background:{KO};font-size:64px;padding:8px 34px">FAUX</div></div>"""
js = f"""{sun_js("s0", B[1]+0.4)}
tl.to("#s0p",{{scale:1.04,svgOrigin:"{CX} {CY+30}",duration:0.18,yoyo:true,repeat:11,ease:"sine.inOut"}},0.3);
tl.to("#s0-v",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.4);
tl.to("#s0-f",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.65);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.05,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 mascotte : la fin est la plus chelou
i = 1
html = f"""{hud("s1", "MANCHE 1")}
<div class="ttl" id="s1-t" style="top:300px;font-size:74px">ATTENDS LA FIN<br>C'EST CHELOU</div>
{mascot("moqueur", "s1-m")}"""
js = f"""{sun_js("s1", 3)}
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("fin"),i)-0.2:.2f});
"""
v.scene("s1", html, js, enter="pop")

# --- S2 compte à rebours (mèche)
i = 2
knots = [(220, 1060), (420, 1060), (620, 1060), (820, 1060)]
fuse = (f'<path d="M180 1060 L860 1060" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
        f'<path id="s2-fz" d="M180 1060 L860 1060" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{MAG}" stroke="{BLK}" stroke-width="5"/>' for x, y in knots)
        + f'<g id="s2-sp">{ink(burst_pts(860, 1060, 34, 16, 8), GOLD, 5)}</g>')
html = f"""{hud("s2", "MANCHE 1")}
{cmd("s2-c", "RÉPONDS !", top=300, size=120)}
<div class="cmd" id="s2-n3" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {CYAN}">3</div>
<div class="cmd" id="s2-n2" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {GOLD}">2</div>
<div class="cmd" id="s2-n1" style="top:520px;font-size:380px;opacity:0;text-shadow:12px 14px 0 {MAG}">1</div>
<svg class="abs">{fuse}</svg>"""
t3 = L(W("Trois", 5.5), i); t2 = L(W("deux", 6.5), i); t1 = L(W("un", 7.5), i)
js = f"""{sun_js("s2", 4)}
{cmd_js("s2-c", 0.1, hold=0.6, corner=False, top=300)}
tl.fromTo("#s2-sp",{{x:0}},{{x:-680,duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.fromTo("#s2-fz",{{attr:{{d:"M180 1060 L860 1060"}}}},{{attr:{{d:"M180 1060 L180 1060"}},duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.to("#s2-sp",{{scale:1.3,svgOrigin:"860 1060",duration:0.1,yoyo:true,repeat:30}},0.2);
""" + "".join(f'tl.fromTo("#s2-n{n}",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"power3.in"}},{t:.2f});tl.to("#s2-n{n}",{{opacity:0,duration:0.08}},{t+0.7:.2f});'
              for n, t in [(3, t3), (2, t2), (1, t1)])
v.scene("s2", html, js, enter="cut")

# --- S3 VRAI !
i = 3
html = f"""<div class="cam" id="s3-cam">{hud("s3", "MANCHE 1")}
<svg class="abs">{stamp_ok("s3-ok", 540, 760, 170, good=True)}</svg>
{cmd("s3-c", "VRAI !", top=300, size=190, color=OK, shadow=GOLD)}
<div class="card" id="s3-k" style="left:250px;top:990px;transform:rotate(-3deg);opacity:0">c'est <b>déjà arrivé</b></div></div>
<div id="s3-fl" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:90"></div>"""
js = f"""{sun_js("s3", 2)}
{cmd_js("s3-c", 0.05, corner=False, top=300)}
{stamp_js("s3-ok", 0.1, 540, 760, cam="s3-cam")}
tl.fromTo("#s3-fl",{{opacity:0.55}},{{opacity:0,duration:0.3,immediateRender:false}},0.05);
tl.fromTo("#s3-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("arrivé"),i)-0.2:.2f});
"""
v.scene("s3", html, js, enter="cut")

# --- S4 preuve 1 : Angleterre, 34 ans, nez pincé
i = 4
grid = "".join(f'<path d="M{x} {y0} V{y1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for x in range(x0, x1, 40)) + \
       "".join(f'<path d="M{x0} {y} H{x1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for y in range(y0, y1, 40))
bp = (grid + f'<text x="{x0+60}" y="{y0+100}" font-family="Mono" font-weight="800" font-size="32" fill="#fff">CAS N°1 · ANGLETERRE · 2018</text>'
      f'<g transform="translate(0 40)">{pinch(CX, CY + 20, 0.85, "s4p")}</g>'
      f'<text id="s4-a" x="{x0+60}" y="{y0+190}" font-family="Titan" font-size="72" fill="{GOLD}" opacity="0">34 ANS</text>')
html = f"""<div class="cam" id="s4-cam">{hud("s4", "PREUVE 1/2")}
{tv("s4", bp, screen="#1D4FA8")}
{cmd("s4-c", "PREUVE 1 !", top=640, color=WHITE, shadow=CYAN)}
<div class="card" id="s4-k" style="left:200px;top:1030px;opacity:0">nez <b>pincé</b> + bouche <b>fermée</b></div></div>"""
js = f"""{sun_js("s4", 4.5)}
{cmd_js("s4-c", 0.05, hold=0.45, top=640)}
tl.fromTo("#s4-a",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{L(W("trente"),i):.2f});
tl.fromTo("#s4-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("pincé"),i):.2f});
tl.to("#s4p",{{scale:1.06,svgOrigin:"{CX} {CY+20}",duration:0.15,yoyo:true,repeat:7}},{L(W("bloquer"),i):.2f});
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
v.scene("s4", html, js)

# --- S5 POP dans le cou, gorge déchirée
i = 5
html = f"""<div class="cam" id="s5-cam">{hud("s5", "PREUVE 1/2")}
<svg class="abs">{ink(burst_pts(540, 620, 260, 190, 14), GOLD, 9, 'id="s5-bu"')}
<text id="s5-pop" x="540" y="670" text-anchor="middle" font-family="Titan" font-size="150" fill="{MAG}" stroke="{BLK}" stroke-width="10" paint-order="stroke">POP !</text>
<g id="s5-th" opacity="0">{throat(540, 560, 1000, 1.3, "s5t", hole=True)}</g></svg>
<div class="ttl" id="s5-t" style="top:300px;font-size:70px;opacity:0">GORGE DÉCHIRÉE</div></div>"""
tp = L(W("POP"), i); td = L(W("déchiré"), i)
js = f"""{sun_js("s5", 3.5)}
tl.fromTo("#s5-bu,#s5-pop",{{scale:0,svgOrigin:"540 620"}},{{scale:1,svgOrigin:"540 620",duration:0.15,ease:"back.out(3)"}},{tp:.2f});
tl.to("#s5-cam",{{x:14,duration:0.04,yoyo:true,repeat:5}},{tp+0.1:.2f});
tl.to("#s5-bu,#s5-pop",{{scale:0,svgOrigin:"540 620",duration:0.2}},{L(W("fond"),i)-0.1:.2f});
tl.to("#s5-th",{{opacity:1,duration:0.2}},{L(W("fond"),i):.2f});
tl.fromTo(".s5t-air",{{strokeDashoffset:60}},{{strokeDashoffset:0,duration:0.4,repeat:4,ease:"none"}},{td:.2f});
tl.fromTo("#s5-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{td-0.2:.2f});
"""
v.scene("s5", html, js, enter="pop")

# --- S6 hôpital 1 semaine + imbécile
i = 6
bed = (ink("M200 900 L880 900 L880 960 L200 960 Z", WHITE, 7) + ink("M200 820 L260 820 L260 1040 L200 1040 Z", CYAN, 6)
       + ink(ellipse(330, 860, 60, 50), SKIN, 6) + f'<path d="M370 860 Q470 760 560 700" stroke="{CYAN}" stroke-width="10" fill="none" stroke-dasharray="18 10"/>'
       + ink("M540 600 L620 600 L620 720 L540 720 Z", WHITE, 6))
html = f"""<div class="cam" id="s6-cam">{hud("s6", "PREUVE 1/2", 2)}
<div class="ttl" id="s6-t" style="top:300px;font-size:84px;color:{GOLD}">1 SEMAINE<br>À L'HÔPITAL</div>
<svg class="abs" id="s6-bed">{bed}</svg>
<div class="card" id="s6-k" style="left:560px;top:760px;transform:rotate(4deg);opacity:0">nourri par <b>un tube</b></div>
<div class="insult" id="s6-i" style="top:640px;opacity:0">IMBÉCILE</div>
{mascot("facepalm", "s6-m", "left:840px;top:900px;height:420px")}</div>"""
ti = L(W("l'imbécile"), i)
js = f"""{sun_js("s6", 4)}
tl.fromTo("#s6-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s6-bed",{{y:300,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"back.out(1.6)"}},0.2);
tl.fromTo("#s6-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("tube"),i):.2f});
tl.fromTo("#s6-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{ti-0.6:.2f});
tl.to("#s6-k,#s6-bed",{{opacity:0,duration:0.1}},{ti-0.1:.2f});
tl.fromTo("#s6-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{ti:.2f});
tl.to("#s6-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.16:.2f});
tl.to("#s6-h2",{{scale:1.6,opacity:0,duration:0.3}},{ti:.2f});
"""
v.scene("s6", html, js, enter="cut")

# --- S7 mais attends c'est pire
i = 7
html = f"""{hud("s7", "MANCHE 2", 2)}
<div class="ttl" id="s7-t" style="top:310px;font-size:110px;color:{GOLD}">C'EST PIRE</div>
{mascot("choque", "s7-m")}"""
js = f"""{sun_js("s7", 2)}
tl.fromTo("#s7-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s7-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",22.6),i)-0.1:.2f});
tl.to("#s7-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("pire",22.6),i):.2f});
"""
v.scene("s7", html, js, enter="pop")

# --- S8 preuve 2 : Écosse, en conduisant (terminal)
i = 8
wheel = (f'<g id="s8-w"><circle cx="{CX}" cy="{y0+330}" r="150" fill="none" stroke="#39FF7A" stroke-width="22"/>'
         f'<path d="M{CX-150} {y0+330} H{CX+150} M{CX} {y0+330} V{y0+480}" stroke="#39FF7A" stroke-width="18"/>'
         f'<circle cx="{CX}" cy="{y0+330}" r="34" fill="#39FF7A"/></g>')
term = (f'<text x="{x0+60}" y="{y0+100}" font-family="Mono" font-weight="800" font-size="36" fill="#39FF7A">&gt; CAS N°2 : ÉCOSSE</text>'
        f'<text id="s8-l2" x="{x0+60}" y="{y0+160}" font-family="Mono" font-weight="800" font-size="36" fill="#39FF7A" opacity="0">&gt; IL CONDUISAIT...</text>'
        + wheel + "".join(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="3" fill="#000" opacity=".35"/>' for y in range(y0, y1, 8)))
html = f"""<div class="cam" id="s8-cam">{hud("s8", "PREUVE 2/2", 2)}
{tv("s8", term, screen="#06140A")}
{cmd("s8-c", "PREUVE 2 !", top=640, color=WHITE, shadow=GOLD)}</div>"""
js = f"""{sun_js("s8", 3)}
{cmd_js("s8-c", 0.05, hold=0.4, top=640)}
tl.fromTo("#s8-l2",{{opacity:0}},{{opacity:1,duration:0.01}},{L(W("conduisant"),i):.2f});
tl.to("#s8-w",{{rotation:25,svgOrigin:"{CX} {y0+330}",duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut"}},0.6);
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s8", html, js)

# --- S9 trou de 2 mm dans la trachée
i = 9
html = f"""<div class="cam" id="s9-cam">{hud("s9", "PREUVE 2/2", 2)}
<div class="ttl" style="top:300px;font-size:76px">DANS LA TRACHÉE</div>
<svg class="abs">{throat(400, 480, 1060, 1.4, "s9t", hole=True)}
<circle id="s9-ring" cx="442" cy="770" r="70" fill="none" stroke="{GOLD}" stroke-width="10"/>
<path d="M510 760 L650 700" stroke="{GOLD}" stroke-width="8"/></svg>
{cmd("s9-c", "2 MM", top=620, size=160, color=GOLD, shadow=MAG)}
<div class="src" style="top:1075px">Source : Misirovs et al., BMJ Case Reports 2023</div></div>"""
t2 = L(W("DEUX", 27), i)
js = f"""{sun_js("s9", 3)}
tl.fromTo("#s9-ring",{{scale:0,svgOrigin:"442 770"}},{{scale:1,svgOrigin:"442 770",duration:0.3,ease:"back.out(3)"}},{t2-0.3:.2f});
tl.fromTo("#s9-c",{{scale:3,opacity:0,x:230}},{{scale:1,opacity:1,x:230,duration:0.12,ease:"power3.in"}},{t2:.2f});
tl.fromTo(".s9t-air",{{strokeDashoffset:60}},{{strokeDashoffset:0,duration:0.4,repeat:6,ease:"none"}},0.2);
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.06,duration:3,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="cut")

# --- S10 pression x20 (manomètre)
i = 10
R = 230; GX, GY = 540, 880
ticks = "".join(f'<path d="M{GX+(R-10)*math.cos(math.radians(a)):.0f} {GY-(R-10)*math.sin(math.radians(a)):.0f} L{GX+(R-50)*math.cos(math.radians(a)):.0f} {GY-(R-50)*math.sin(math.radians(a)):.0f}" stroke="{BLK}" stroke-width="8"/>' for a in range(0, 181, 30))
gauge = (ink(f"M{GX-R} {GY} A{R} {R} 0 0 1 {GX+R} {GY} Z", WHITE, 10)
         + f'<path d="M{GX+R*math.cos(math.radians(40)):.0f} {GY-R*math.sin(math.radians(40)):.0f} A{R} {R} 0 0 1 {GX+R} {GY}" stroke="{KO}" stroke-width="30" fill="none"/>'
         + ticks + f'<g id="s10-nd"><path d="M{GX-12} {GY} L{GX} {GY-R+40} L{GX+12} {GY} Z" fill="{BLK}"/></g><circle cx="{GX}" cy="{GY}" r="28" fill="{BLK}"/>')
html = f"""<div class="cam" id="s10-cam">{hud("s10", "BONUS", 2)}
<div class="ttl" style="top:300px;font-size:64px">PRESSION<br>DANS TA GORGE</div>
<svg class="abs">{ink(burst_pts(GX, GY-60, 300, 240, 18), MAG, 9, 'id="s10-bu" opacity="0"')}{gauge}</svg>
{cmd("s10-c", "×20", top=900, size=200, color=GOLD, shadow=BLK)}
<div class="src" style="top:1150px;opacity:0">.</div></div>"""
t20 = L(W("VINGT", 33), i)
js = f"""{sun_js("s10", 5)}
tl.fromTo("#s10-nd",{{rotation:-85,svgOrigin:"{GX} {GY}"}},{{rotation:-40,svgOrigin:"{GX} {GY}",duration:2.5,ease:"power1.inOut"}},0.3);
tl.to("#s10-nd",{{rotation:80,svgOrigin:"{GX} {GY}",duration:0.25,ease:"power4.in"}},{t20-0.2:.2f});
tl.to("#s10-nd",{{rotation:72,svgOrigin:"{GX} {GY}",duration:0.05,yoyo:true,repeat:9}},{t20+0.05:.2f});
tl.fromTo("#s10-bu",{{opacity:0,scale:0.4,svgOrigin:"{GX} {GY-60}"}},{{opacity:1,scale:1,rotation:15,svgOrigin:"{GX} {GY-60}",duration:0.3,ease:"back.out(2)"}},{t20:.2f});
{cmd_js("s10-c", t20, corner=False, top=900)}
tl.to("#s10-cam",{{x:14,duration:0.04,yoyo:true,repeat:7}},{t20+0.1:.2f});
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.06,duration:5,ease:"none"}},0);
"""
v.scene("s10", html, js, enter="cut")

# --- S11 éternue dans ton coude + tocard
i = 11
arm = (ink("M250 980 Q420 760 640 820 L640 900 Q440 860 330 1040 Z", SKIN, 8)
       + "".join(f'<circle class="s11-dr" cx="{680+k*30}" cy="{800+(k%3)*30}" r="{10+k%3*4}" fill="{CYAN}" stroke="{BLK}" stroke-width="4"/>' for k in range(6)))
html = f"""<div class="cam" id="s11-cam">{hud("s11", "VERDICT", 2)}
<div class="ttl" id="s11-t" style="top:300px;font-size:84px;color:{GOLD}">DANS TON COUDE</div>
<svg class="abs" id="s11-arm">{arm}</svg><div class="card" style="left:130px;top:980px;transform:rotate(-3deg)">★ éternue <b>ICI</b></div>
<div class="insult" id="s11-i" style="top:450px;opacity:0">TOCARD</div>
{mascot("moqueur", "s11-m", "left:840px;top:880px;height:440px")}</div>"""
ti = L(W("tocard"), i)
js = f"""{sun_js("s11", 3)}
tl.fromTo("#s11-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("coude"),i)-0.3:.2f});
tl.fromTo("#s11-arm",{{x:-500}},{{x:0,duration:0.4,ease:"back.out(1.6)"}},0.15);
tl.fromTo(".s11-dr",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,x:40,duration:0.3,stagger:0.05}},{L(W("éternue",35),i):.2f});
tl.fromTo("#s11-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{ti-0.5:.2f});
tl.fromTo("#s11-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{ti:.2f});
tl.to("#s11-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.16:.2f});
"""
v.scene("s11", html, js, enter="cut")

# --- S12 CTA
i = 12
html = f"""{hud("s12", "À TOI", 2)}
<div class="ttl" id="s12-t" style="top:300px;font-size:74px">TOI, TU LE<br>RETIENS ?</div>
<div class="btn" id="s12-v" style="left:150px;top:520px;background:{OK}">OUI</div>
<div class="btn" id="s12-f" style="left:600px;top:520px;background:{KO}">NON</div>
<div class="card" id="s12-k" style="left:330px;top:700px">en commentaire ↓</div>
<img class="masc" id="s12-m" src="assets/mascot/pouce.png" style="top:820px;height:600px"/>"""
js = f"""{sun_js("s12", 3)}
tl.fromTo("#s12-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s12-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s12-v",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("oui",38),i):.2f});
tl.fromTo("#s12-f",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("non",38),i):.2f});
tl.fromTo("#s12-k",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
tl.to("#s12-v,#s12-f",{{y:-10,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(W("non",38),i)+0.3:.2f});
"""
v.scene("s12", html, js, enter="pop")

v.write(insults=["l'imbécile", "tocard"])
json.dump({"f1": W("En", 10), "f2": W("En", 23.5), "pop": [W("POP"), W("DEUX", 27)],
           "countdown": [W("Trois", 5.5), W("deux", 6.5), W("un", 7.5)],
           "reveal": W("VINGT", 33), "cta": W("Alors")}, open("marks.json", "w"))
