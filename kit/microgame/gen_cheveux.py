#!/usr/bin/env python3
"""Vrai ou faux : cheveux mouillés, style Microgame Frenzy."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
from tsqlib import Video, ellipse, mascot, counter
from style_mg import *

v = Video(STYLE, tail=1.4)
W, L = v.W, v.L
v.bounds(["Et", "T'as", "FAUX", ("Ce", 12), ("Preuve", 13), "Mais", ("Preuve", 20), ("ont", 23), "Résultat", ("Trois", 32),
          ("Preuve", 33), ("et", 36), "Donc", ("c'est", 41.5), "Alors"])
B = v.B
x0, y0, x1, y1 = TV
CX, CY = (x0 + x1) // 2, (y0 + y1) // 2


def bucket(cx, by, s=1.0, idp="bk"):
    b = ink(f"M{cx-120*s} {by-150*s} L{cx+120*s} {by-150*s} L{cx+95*s} {by} L{cx-95*s} {by} Z", "none", 0)
    return b


# --- S0 couverture
i = 0
html = f"""<div class="cam" id="s0-cam">{hud("s0", "MANCHE 1")}
<div class="badge" style="left:330px;top:258px;background:{MAG};color:{WHITE};font-size:40px">VRAI OU FAUX ?</div>
<div class="ttl" id="s0-t" style="top:326px;font-size:62px">LES CHEVEUX MOUILLÉS<br>RENDENT MALADE ?</div>
{tv("s0", wethead(CX, CY + 60, 1.05, "s0w"), screen=CYAN)}
<div class="btn" id="s0-v" style="left:150px;top:1040px;background:{OK};font-size:64px;padding:8px 34px">VRAI</div>
<div class="btn" id="s0-f" style="left:600px;top:1040px;background:{KO};font-size:64px;padding:8px 34px">FAUX</div></div>"""
js = f"""{sun_js("s0", B[1]+0.4)}
tl.fromTo(".s0w-d",{{y:0}},{{y:120,opacity:0,duration:0.8,repeat:4,stagger:0.2,ease:"power1.in"}},0.3);
tl.to("#s0-v",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.4);
tl.to("#s0-f",{{y:-12,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.65);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.05,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 ta mère va rager
i = 1
html = f"""{hud("s1", "MANCHE 1")}
<div class="ttl" id="s1-t" style="top:300px;font-size:74px">ÇA VA ÉNERVER<br>TA MÈRE</div>
{mascot("moqueur", "s1-m")}"""
js = f"""{sun_js("s1", 3)}
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.6);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("énerver"),i)-0.2:.2f});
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
t3 = L(W("Trois", 6.5), i); t2 = L(W("deux"), i); t1 = L(W("un", 7.5), i)
js = f"""{sun_js("s2", 4)}
{cmd_js("s2-c", 0.1, hold=0.6, corner=False, top=300)}
tl.fromTo("#s2-sp",{{x:0}},{{x:-680,duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.fromTo("#s2-fz",{{attr:{{d:"M180 1060 L860 1060"}}}},{{attr:{{d:"M180 1060 L180 1060"}},duration:{t1+0.6:.2f},ease:"none"}},0.2);
tl.to("#s2-sp",{{scale:1.3,svgOrigin:"860 1060",duration:0.1,yoyo:true,repeat:30}},0.2);
""" + "".join(f'tl.fromTo("#s2-n{n}",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"power3.in"}},{t:.2f});tl.to("#s2-n{n}",{{opacity:0,duration:0.08}},{t+0.7:.2f});'
              for n, t in [(3, t3), (2, t2), (1, t1)])
v.scene("s2", html, js, enter="cut")

# --- S3 FAUX ! + imbécile
i = 3
therm = (ink(f"M{CX-30} {y0+100} L{CX+30} {y0+100} L{CX+30} {y0+330} A60 60 0 1 1 {CX-30} {y0+330} Z", WHITE, 8)
         + f'<rect x="{CX-14}" y="{y0+260}" width="28" height="90" fill="{CYAN}"/><circle cx="{CX}" cy="{y0+380}" r="44" fill="{CYAN}"/>'
         + f'<text x="{CX+60}" y="{y0+180}" font-family="Titan" font-size="60" fill="{WHITE}" stroke="{BLK}" stroke-width="8" paint-order="stroke">FROID</text>')
html = f"""<div class="cam" id="s3-cam">{hud("s3", "MANCHE 1")}
{tv("s3", therm, screen=VIO2)}
<svg class="abs">{stamp_ok("s3-x", 760, 560, 110, good=False)}</svg>
{cmd("s3-c", "FAUX !", top=300, size=170, color=KO, shadow=GOLD)}
<div class="card" id="s3-k" style="left:200px;top:880px;transform:rotate(-3deg);opacity:0">le froid <b>tout seul</b> = pas de rhume</div>
<div class="insult" id="s3-i" style="top:640px;opacity:0">IMBÉCILE</div>
{mascot("blase", "s3-m", "left:840px;top:900px;height:420px")}</div>
<div id="s3-fl" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:90"></div>"""
ti = L(W("imbécile"), i)
js = f"""{sun_js("s3", 4)}
{cmd_js("s3-c", 0.05, corner=False, top=300)}
{stamp_js("s3-x", 0.1, 760, 560, cam="s3-cam")}
tl.fromTo("#s3-fl",{{opacity:0.55}},{{opacity:0,duration:0.3,immediateRender:false}},0.05);
tl.to("#s3-h2",{{scale:1.6,opacity:0,duration:0.3}},0.15);
tl.fromTo("#s3-k",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("froid",10),i):.2f});
tl.fromTo("#s3-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(1.8)"}},{ti-0.4:.2f});
tl.to("#s3-k",{{opacity:0,duration:0.1}},{ti-0.1:.2f});
tl.fromTo("#s3-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{ti:.2f});
tl.to("#s3-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.16:.2f});
"""
v.scene("s3", html, js, enter="cut")

# --- S4 ce sont des virus
i = 4
vs = virus(300, 820, 80, OK, "s4v1") + virus(560, 700, 110, MAG, "s4v2") + virus(800, 860, 70, CYAN, "s4v3")
html = f"""{hud("s4", "MANCHE 1", 2)}
{cmd("s4-c", "DES VIRUS !", top=330, size=130, color=GOLD, shadow=MAG)}
<svg class="abs">{vs}</svg>"""
tv_ = L(W("virus", 12), i)
js = f"""{sun_js("s4", 2)}
{cmd_js("s4-c", tv_-0.15, corner=False, top=330)}
tl.fromTo("#s4v1,#s4v2,#s4v3",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(3)",stagger:0.08}},0.05);
tl.to("#s4v1,#s4v2,#s4v3",{{y:-14,rotation:8,transformOrigin:"50% 50%",duration:0.2,yoyo:true,repeat:5,stagger:0.07}},0.4);
"""
v.scene("s4", html, js, enter="pop")

# --- S5 preuve 1 (médium terminal)
i = 5
lines = ["> SCAN DU NEZ...", "> VIRUS TROUVÉS : 0", "> CHEVEUX : TREMPÉS", "> RHUME : IMPOSSIBLE"]
term = (f'<g class="term">' + "".join(f'<text id="s5-l{k}" x="{x0+70}" y="{y0+130+k*90}" font-family="Mono" font-weight="800" font-size="40" fill="#39FF7A" opacity="0">{t}</text>' for k, t in enumerate(lines))
        + "".join(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="3" fill="#000" opacity=".35"/>' for y in range(y0, y1, 8))
        + f'<rect id="s5-cur" x="{x0+70}" y="{y0+420}" width="26" height="40" fill="#39FF7A"/></g>')
html = f"""<div class="cam" id="s5-cam">{hud("s5", "PREUVE 1/3", 2)}
{tv("s5", term, screen="#06140A")}
{cmd("s5-c", "PREUVE 1 !", top=640)}</div>"""
tz = L(W("virus", 14), i); tt = L(W("trempé"), i); tr = L(W("rien"), i)
js = f"""{sun_js("s5", 5)}
{cmd_js("s5-c", 0.05, hold=0.45, top=640)}
tl.fromTo("#s5-l0",{{opacity:0}},{{opacity:1,duration:0.01}},0.8);
tl.fromTo("#s5-l1",{{opacity:0}},{{opacity:1,duration:0.01}},{max(1.0,tz):.2f});
tl.fromTo("#s5-l2",{{opacity:0}},{{opacity:1,duration:0.01}},{tt:.2f});
tl.fromTo("#s5-l3",{{opacity:0}},{{opacity:1,duration:0.01}},{tr:.2f});
tl.to("#s5-cur",{{opacity:0,duration:0.01,repeat:9,yoyo:true,repeatDelay:0.24}},0);
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
v.scene("s5", html, js)

# --- S6 mais attends
i = 6
html = f"""{hud("s6", "MANCHE 2", 2)}
<div class="ttl" id="s6-t" style="top:310px;font-size:96px;color:{GOLD}">ÇA DEVIENT<br>CHELOU</div>
{mascot("choque", "s6-m")}"""
js = f"""{sun_js("s6", 3)}
tl.fromTo("#s6-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s6-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("devient"),i)-0.2:.2f});
tl.to("#s6-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("chelou"),i):.2f});
"""
v.scene("s6", html, js, enter="pop")

# --- S7 preuve 2 (médium plan bleu) : Cardiff 2005
i = 7
grid = "".join(f'<path d="M{x} {y0} V{y1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for x in range(x0, x1, 40)) + \
       "".join(f'<path d="M{x0} {y} H{x1}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>' for y in range(y0, y1, 40))
bp = (grid + f'<text x="{x0+70}" y="{y0+110}" font-family="Mono" font-weight="800" font-size="34" fill="#fff">ÉTUDE N°1 — FAMILY PRACTICE</text>'
      f'<text id="s7-a" x="{CX}" y="{y0+260}" text-anchor="middle" font-family="Titan" font-size="110" fill="#fff" opacity="0">CARDIFF</text>'
      f'<text id="s7-b" x="{CX}" y="{y0+400}" text-anchor="middle" font-family="Titan" font-size="130" fill="{GOLD}" opacity="0">2005</text>'
      f'<path d="M{x0+80} {y0+300} H{x1-80} M{x0+80} {y0+285} V{y0+315} M{x1-80} {y0+285} V{y1-0}" stroke="#fff" stroke-width="3" opacity=".7"/>')
html = f"""<div class="cam" id="s7-cam">{hud("s7", "PREUVE 2/3", 2)}
{tv("s7", bp, screen="#1D4FA8")}
{cmd("s7-c", "PREUVE 2 !", top=640, color=WHITE, shadow=CYAN)}</div>"""
js = f"""{sun_js("s7", 3.5)}
{cmd_js("s7-c", 0.05, hold=0.45, top=640)}
tl.fromTo("#s7-b",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{L(W("2005"),i):.2f});
tl.fromTo("#s7-a",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{L(W("Cardiff"),i):.2f});
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s7", html, js)

# --- S8 pieds dans l'eau glacée (plan bleu)
i = 8
feet = "".join(ink(f"M{cx-30} {y0+140} L{cx-30} {y0+330} Q{cx-30} {y0+370} {cx+20} {y0+370} L{cx+60} {y0+370} Q{cx+80} {y0+345} {cx+30} {y0+330} L{cx+30} {y0+140} Z", "#F2C9A0", 6)
               for cx in (CX - 60, CX + 40))
bucket_s = (f'<path d="M{CX-190} {y0+250} L{CX+190} {y0+250} L{CX+150} {y1-40} L{CX-150} {y1-40} Z" fill="#7FD8F2" opacity=".85"/>'
            + f'<path d="M{CX-190} {y0+250} L{CX+190} {y0+250} L{CX+150} {y1-40} L{CX-150} {y1-40} Z" fill="none" stroke="#fff" stroke-width="6"/>'
            + "".join(f'<rect class="s8-ice" x="{x}" y="{y}" width="46" height="46" rx="8" fill="#fff" stroke="#1D4FA8" stroke-width="4" transform="rotate(15 {x+23} {y+23})"/>' for x, y in [(CX - 160, y0 + 270), (CX + 110, y0 + 280), (CX - 20, y0 + 300)]))
bp2 = (grid + f'<g id="s8-feet">{feet}</g>{bucket_s}'
       f'<text id="s8-n" x="{x0+60}" y="{y0+110}" font-family="Titan" font-size="70" fill="{GOLD}">90 PERS.</text>'
       f'<text id="s8-m" x="{x1-60}" y="{y0+110}" text-anchor="end" font-family="Titan" font-size="70" fill="#fff" opacity="0">20 MIN</text>')
html = f"""<div class="cam" id="s8-cam">{hud("s8", "PREUVE 2/3", 2)}
{tv("s8", bp2, screen="#1D4FA8")}
<div class="card" id="s8-k" style="left:230px;top:1030px;transform:rotate(-2deg)">pieds dans l'eau <b>glacée</b></div>
<div class="src" style="top:400px">Source : Johnson & Eccles, Family Practice 2005</div></div>"""
js = f"""{sun_js("s8", 5)}
tl.fromTo("#s8-feet",{{y:-180}},{{y:0,duration:0.5,ease:"power2.in"}},{L(W("pieds"),i)-0.1:.2f});
tl.fromTo("#s8-n",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("90"),i):.2f});
tl.fromTo("#s8-k",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("glacée"),i):.2f});
tl.fromTo("#s8-m",{{opacity:0}},{{opacity:1,duration:0.05}},{L(W("vingt"),i):.2f});
tl.to(".s8-ice",{{y:-8,duration:0.3,yoyo:true,repeat:9,stagger:0.1}},0);
tl.to("#s8-feet",{{x:6,duration:0.05,yoyo:true,repeat:20}},{L(W("glacée"),i)+0.2:.2f});
"""
v.scene("s8", html, js, enter="cut")

# --- S9 résultat 29 % vs 9 %
i = 9
base = y1 - 140
chart = (grid + f'<path d="M{x0+90} {base} H{x1-90}" stroke="#fff" stroke-width="5"/>'
         f'<rect id="s9-b1" x="{CX-210}" y="{base-250}" width="160" height="250" fill="{KO}" stroke="#fff" stroke-width="5"/>'
         f'<rect id="s9-b2" x="{CX+50}" y="{base-78}" width="160" height="78" fill="{CYAN}" stroke="#fff" stroke-width="5"/>'
         f'<text x="{CX-130}" y="{base+60}" text-anchor="middle" font-family="Mono" font-weight="800" font-size="32" fill="#fff">PIEDS GLACÉS</text>'
         f'<text x="{CX+130}" y="{base+60}" text-anchor="middle" font-family="Mono" font-weight="800" font-size="32" fill="#fff">AU SEC</text>'
         f'<text x="{CX-130}" y="{base-270}" text-anchor="middle" font-family="Titan" font-size="80" fill="{GOLD}"><tspan id="s9-n1">0</tspan>%</text>'
         f'<text id="s9-t2" x="{CX+130}" y="{base-98}" text-anchor="middle" font-family="Titan" font-size="80" fill="#fff" opacity="0">9%</text>')
html = f"""<div class="cam" id="s9-cam">{hud("s9", "PREUVE 2/3", 2)}
<div class="ttl" style="top:300px;font-size:80px">RHUME EN 5 JOURS</div>
{tv("s9", chart, screen="#1D4FA8")}
<div class="src">Source : Johnson & Eccles, Family Practice 2005</div></div>"""
t29 = L(W("29"), i); t9 = L(W("9", 30), i)
js = f"""{sun_js("s9", 5.5)}
tl.fromTo("#s9-b1",{{scaleY:0,svgOrigin:"{CX-130} {base}"}},{{scaleY:1,svgOrigin:"{CX-130} {base}",duration:0.6,ease:"power3.out"}},{t29-0.2:.2f});
{counter("s9", "s9-n1", 29, 0.6, t29-0.2)}
tl.fromTo("#s9-b2",{{scaleY:0,svgOrigin:"{CX+130} {base}"}},{{scaleY:1,svgOrigin:"{CX+130} {base}",duration:0.4,ease:"power3.out"}},{t9-0.1:.2f});
tl.fromTo("#s9-t2",{{opacity:0}},{{opacity:1,duration:0.1}},{t9+0.2:.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.05,duration:5.5,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="cut")

# --- S10 trois fois plus
i = 10
html = f"""<div class="cam" id="s10-cam">{hud("s10", "PREUVE 2/3", 2)}
<svg class="abs">{ink(burst_pts(510, 720, 330, 260, 18), MAG, 9, 'id="s10-bu"')}</svg>
{cmd("s10-c", "×3", top=520, size=380, color=GOLD, shadow=BLK)}
<div class="ttl" id="s10-t" style="top:980px;font-size:76px">PLUS DE RHUMES</div></div>"""
js = f"""{sun_js("s10", 2)}
{cmd_js("s10-c", 0.05, corner=False, top=520)}
tl.fromTo("#s10-bu",{{scale:0,svgOrigin:"510 720"}},{{scale:1,rotation:20,svgOrigin:"510 720",duration:0.35,ease:"back.out(2)"}},0.02);
tl.to("#s10-cam",{{x:12,duration:0.04,yoyo:true,repeat:5}},0.12);
tl.fromTo("#s10-t",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("plus",32),i):.2f});
"""
v.scene("s10", html, js, enter="pop")

# --- S11 preuve 3 (médium riso) : vaisseaux du nez qui se resserrent
i = 11
PAP = "#F4EBDC"; RPINK = "#FF5E9A"; RBLUE = "#3F7BFF"
nose = (f'<path d="M{CX-220} {y0+80} C{CX-80} {y0+60} {CX+40} {y0+200} {CX+190} {y0+380} C{CX+120} {y0+420} {CX-40} {y0+430} {CX-220} {y0+420} Z" fill="{RPINK}" opacity=".85" style="mix-blend-mode:multiply"/>'
        f'<path d="M{CX-210} {y0+90} C{CX-70} {y0+70} {CX+50} {y0+210} {CX+200} {y0+390} C{CX+130} {y0+430} {CX-30} {y0+440} {CX-210} {y0+430} Z" fill="none" stroke="{RBLUE}" stroke-width="10" style="mix-blend-mode:multiply"/>')
vessels = "".join(f'<path class="s11-ves" d="M{CX-200} {y} C{CX-100} {y-30} {CX} {y+30} {CX+100} {y}" stroke="{RBLUE}" stroke-width="22" fill="none" stroke-linecap="round" style="mix-blend-mode:multiply"/>' for y in (y0 + 220, y0 + 300, y0 + 370))
riso = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{PAP}"/>{nose}{vessels}' + \
       f'<text x="{x1-70}" y="{y0+110}" text-anchor="end" font-family="Titan" font-size="54" fill="{RBLUE}" style="mix-blend-mode:multiply">TON NEZ</text>'
html = f"""<div class="cam" id="s11-cam">{hud("s11", "PREUVE 3/3", 2)}
{tv("s11", riso, screen=PAP)}
{cmd("s11-c", "PREUVE 3 !", top=640, color=WHITE, shadow=GOLD)}
<div class="card" id="s11-k" style="left:250px;top:1030px">le froid <b>serre</b> les vaisseaux</div></div>"""
tres = L(W("resserre"), i)
js = f"""{sun_js("s11", 3.5)}
{cmd_js("s11-c", 0.05, hold=0.45, top=640)}
tl.fromTo(".s11-ves",{{strokeWidth:22}},{{strokeWidth:6,duration:0.6,ease:"power2.inOut",stagger:0.1}},{tres:.2f});
tl.fromTo("#s11-k",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tres:.2f});
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s11", html, js)

# --- S12 virus déjà là qui se réveille + neuneu
i = 12
riso2 = (f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{PAP}"/>{nose}'
         f'<g id="s12-zz"><g id="s12-sl">{virus(CX-20, y0+300, 80, OK, "s12v0", sleepy=True)}</g>'
         f'<text id="s12-z" x="{CX+80}" y="{y0+200}" font-family="Titan" font-size="70" fill="{RBLUE}">Zzz</text></g>'
         f'<g id="s12-aw" opacity="0">{virus(CX-20, y0+300, 95, KO, "s12v1")}</g>')
html = f"""<div class="cam" id="s12-cam">{hud("s12", "PREUVE 3/3", 2)}
{tv("s12", riso2, screen=PAP)}
<div class="card" id="s12-k" style="left:230px;top:330px;transform:rotate(-3deg);font-size:50px">il était <b>DÉJÀ</b> là</div>
<div class="insult" id="s12-i" style="top:1020px;font-size:110px;opacity:0">NEUNEU</div></div>"""
tr = L(W("réveille"), i); td = L(W("DÉJÀ"), i); tn = L(W("neuneu"), i)
js = f"""{sun_js("s12", 4)}
tl.to("#s12-z",{{y:-30,opacity:0.3,duration:0.6,repeat:2,yoyo:true}},0);
tl.to("#s12-zz",{{opacity:0,duration:0.05}},{tr:.2f});
tl.fromTo("#s12-aw",{{opacity:0,scale:0.6,svgOrigin:"{CX-20} {y0+300}"}},{{opacity:1,scale:1,svgOrigin:"{CX-20} {y0+300}",duration:0.3,ease:"back.out(3)"}},{tr:.2f});
tl.to("#s12-aw",{{x:10,duration:0.05,yoyo:true,repeat:9}},{tr+0.3:.2f});
tl.fromTo("#s12-k",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{td-0.1:.2f});
tl.fromTo("#s12-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{tn:.2f});
tl.to("#s12-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{tn+0.16:.2f});
"""
v.scene("s12", html, js, enter="cut")

# --- S13 écran partagé : cheveux innocents
i = 13
html = f"""<div class="cam" id="s13-cam">{hud("s13", "VERDICT", 2)}
<div class="ttl" style="top:300px;font-size:76px">LES CHEVEUX<br>MOUILLÉS ?</div>
{tv("s13", wethead(CX, CY + 60, 0.95, "s13w"), screen=CYAN)}
<svg class="abs">{stamp_ok("s13-ok", 760, 900, 100, good=True)}</svg>
<div class="card" id="s13-k" style="left:200px;top:1030px;font-size:50px;background:{OK}">INNOCENTS</div></div>"""
tm = L(W("malade", 41), i)
js = f"""{sun_js("s13", 3)}
{stamp_js("s13-ok", tm-0.1, 760, 900, cam="s13-cam")}
tl.fromTo("#s13-k",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tm:.2f});
tl.fromTo(".s13w-d",{{y:0}},{{y:120,opacity:0,duration:0.8,repeat:3,stagger:0.2,ease:"power1.in"}},0.2);
"""
v.scene("s13", html, js)

# --- S14 le virus coupable + crétin
i = 14
html = f"""<div class="cam" id="s14-cam">{hud("s14", "VERDICT", 2)}
<div class="ttl" id="s14-t" style="top:300px;font-size:84px;color:{KO}">LE COUPABLE</div>
<svg class="abs">{virus(330, 720, 120, KO, "s14v")}{stamp_ok("s14-x", 330, 720, 0, good=False)}</svg>
<div class="insult" id="s14-i" style="top:470px;left:440px;width:560px;font-size:104px;opacity:0">CRÉTIN</div>
{mascot("moqueur", "s14-m", "left:700px;top:620px;height:640px")}</div>"""
tcr = L(W("crétin"), i)
js = f"""{sun_js("s14", 3.5)}
tl.fromTo("#s14v",{{scale:0,svgOrigin:"330 720"}},{{scale:1,svgOrigin:"330 720",duration:0.3,ease:"back.out(3)"}},0.1);
tl.to("#s14v",{{rotation:10,svgOrigin:"330 720",duration:0.2,yoyo:true,repeat:9}},0.4);
tl.fromTo("#s14-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{L(W("virus",41),i):.2f});
tl.fromTo("#s14-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},{tcr-0.5:.2f});
tl.fromTo("#s14-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{tcr:.2f});
tl.to("#s14-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{tcr+0.16:.2f});
"""
v.scene("s14", html, js, enter="cut")

# --- S15 CTA
i = 15
html = f"""{hud("s15", "À TOI !", 2)}
<div class="ttl" id="s15-t" style="top:290px;font-size:72px">TA MÈRE AVAIT<br>RAISON OU PAS ?</div>
<div class="btn" id="s15-o" style="left:140px;top:500px;background:{OK}">OUI</div>
<div class="btn" id="s15-n" style="left:560px;top:500px;background:{KO}">NON</div>
<div class="card" id="s15-c" style="left:300px;top:680px">en commentaire ↓</div>
<img class="masc" id="s15-m" src="assets/mascot/pouce.png" style="top:780px;height:620px"/>"""
js = f"""{sun_js("s15", 5)}
tl.fromTo("#s15-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s15-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s15-o",{{scale:0,rotation:-10}},{{scale:1,rotation:-4,duration:0.3,ease:"back.out(3)"}},{L(W("Oui"),i):.2f});
tl.fromTo("#s15-n",{{scale:0,rotation:10}},{{scale:1,rotation:4,duration:0.3,ease:"back.out(3)"}},{L(W("non",46),i):.2f});
tl.fromTo("#s15-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
tl.to("#s15-o,#s15-n",{{y:-12,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{L(W("commentaire"),i)+0.2:.2f});
"""
v.scene("s15", html, js, enter="pop")

v.write(insults=["imbécile", "neuneu", "crétin"])
json.dump({"f1": W("Preuve", 13), "f2": W("Preuve", 20), "f3": W("Preuve", 33), "pop": [W("29"), W("9", 30), W("Trois", 32)],
           "reveal": W("Trois", 32), "cta": W("Alors"), "countdown": [W("Trois", 6.5), W("deux"), W("un", 7.5)]}, open("marks.json", "w"))
