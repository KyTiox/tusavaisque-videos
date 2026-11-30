#!/usr/bin/env python3
"""Araignée sous un verre, style Mid-century Cartoon."""
import sys, math
sys.path.insert(0, "/home/claude/work")
from tsqlib import Video, ellipse, mascot, counter
from style_mc import *

v = Video(STYLE, tail=1.4)
W, L = v.W, v.L
v.bounds(["Et", "Fait", ("Un", 8.5), ("Elle", 11.5), ("Fait", 14), ("Elle", 17), ("Une", 19.5), "Certaines", ("Toi", 24.5),
          ("Mais", 27.5), ("Ce", 29.5), ("Dans", 31), ("Fait", 35), ("Les", 40.5), ("Selon", 43), "Bravo", "Avoue"])
B = v.B
BROWN = "#6B4A3A"; GLASS = "#DDEEF3"


def spider(cx, cy, s=1.0, idp="sp", sad=False, dry=False):
    """araignée géométrique, gros yeux, 8 pattes coudées"""
    legs = []
    for side in (-1, 1):
        for k, (a, l1, l2) in enumerate([(-50, 90, 110), (-20, 100, 120), (15, 100, 120), (45, 90, 110)]):
            ar = math.radians(a)
            x0, y0 = cx + side * 40 * s, cy + (k - 1.5) * 16 * s
            x1 = x0 + side * l1 * s * math.cos(ar); y1 = y0 - 70 * s + l1 * s * math.sin(ar) * 0.6
            x2 = x1 + side * l2 * 0.55 * s; y2 = cy + 120 * s
            legs.append(f'<path class="{idp}-leg" d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{INK}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    body_c = "#8E7B6A" if dry else BROWN
    ab = toon(ellipse(cx, cy + 10 * s, 95 * s, 80 * s * (0.75 if dry else 1)), body_c, 5 * s)
    head = toon(ellipse(cx, cy - 55 * s, 62 * s, 52 * s), body_c, 5 * s)
    ey = cy - 62 * s
    pup = 6 if sad else 0
    eyes = (f'<g class="{idp}-eyes"><ellipse cx="{cx-24*s}" cy="{ey}" rx="{20*s}" ry="{24*s}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s}"/>'
            f'<ellipse cx="{cx+24*s}" cy="{ey}" rx="{20*s}" ry="{24*s}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s}"/>'
            f'<circle cx="{cx-20*s}" cy="{ey+(4+pup)*s}" r="{9*s}" fill="{INK}"/><circle cx="{cx+28*s}" cy="{ey+(4+pup)*s}" r="{9*s}" fill="{INK}"/></g>')
    mouth = (f'<path d="M{cx-18*s} {cy-22*s} Q{cx} {cy-34*s if sad else cy-10*s} {cx+18*s} {cy-22*s}" stroke="{INK}" stroke-width="{5*s}" fill="none" stroke-linecap="round"/>')
    spots = f'<circle cx="{cx-30*s}" cy="{cy+20*s}" r="{10*s}" fill="{MUSTARD}"/><circle cx="{cx+28*s}" cy="{cy+35*s}" r="{8*s}" fill="{MUSTARD}"/>'
    return f'<g id="{idp}">{"".join(legs)}{ab}{spots}{head}{eyes}{mouth}</g>'


def glass(x0, y0, x1, y1, top_inset=50, idp="gl"):
    """verre retourné : large en bas (y1), étroit en haut (y0)"""
    d = f"M{x0} {y1} L{x0+top_inset} {y0} L{x1-top_inset} {y0} L{x1} {y1}"
    return (f'<g id="{idp}"><path d="{d} Z" fill="{GLASS}" opacity=".55"/>'
            f'<path d="M{x0+top_inset} {y0} L{x1-top_inset} {y0} L{x1-top_inset+8} {y0+30} L{x0+top_inset-8} {y0+30} Z" fill="{POWDER}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-dasharray="300 14 90 10"/>'
            f'<path d="M{x0+top_inset+30} {y0+60} L{x0+40} {y1-40}" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" opacity=".8"/></g>')


def table(y=1080):
    return toon(f"M60 {y} L1020 {y} L1020 {y+40} L60 {y+40} Z", "#B07A4F", 6)


# --- S0 couverture : araignée sous le verre
i = 0
html = f"""<div class="cam" id="s0-cam">
<div class="kick" style="top:290px;{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" id="s0-t" style="top:380px;font-size:74px;{plate(PAPER)}">TU PIÈGES UNE ARAIGNÉE<br>SOUS UN VERRE…</div>
<svg class="abs"><g transform="translate(81 210) scale(0.85)">{burst(540, 860, 330, 280, 18, SAND, 'id="s0-burst" style="transform-origin:540px 860px"')}
{table(1050)}<g id="s0-sp">{spider(540, 900, 0.85, "s0s")}</g>{glass(330, 620, 750, 1050)}</g>
{star4(170,700,26)}{star4(860,760,22)}{star4(840,1060,18)}</svg>
<div class="tag" id="s0-tag" style="left:440px;top:640px;transform:rotate(6deg);font:400 52px 'Alfa';color:{RED};opacity:0">…ET TU L'OUBLIES</div>
</div>"""
t_ou = L(W("l'oublies"), i)
js = f"""
tl.to("#s0-burst",{{rotation:15,transformOrigin:"540px 860px",duration:4,ease:"none"}},0);
tl.to(".s0s-leg",{{y:-6,duration:0.18,yoyo:true,repeat:9,ease:"sine.inOut",stagger:0.03}},0.35);
tl.fromTo("#gl",{{y:0}},{{y:-10,duration:0.25,yoyo:true,repeat:1,ease:"power2.out"}},0.3);
tl.fromTo("#s0-tag",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{t_ou-0.1:.2f});
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none", bg="mustard")

# --- S1 mascotte moqueuse : le dernier truc
i = 1
html = f"""<div class="kick" id="s1-k" style="top:300px;font-size:70px">et le dernier truc…</div>
<div class="ttl" id="s1-t" style="top:390px;{plate(PAPER)}">PERSONNE<br>LE SAIT</div>
{mascot("moqueur","s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.15);
tl.to("#s1-m",{{rotation:-3,duration:0.5,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.6);
tl.fromTo("#s1-k",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0.1);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("personne"),i):.2f});
"""
v.scene("s1", html, js, bg=("turq", 1180, 1000))

# --- S2 fait 1 : pas étouffée
i = 2
html = f"""<div class="cam" id="s2-cam"><div class="cnt">FAIT 1/3</div>
<div class="ttl" id="s2-t" style="top:290px;font-size:76px;{plate(PAPER)}">ELLE MEURT PAS<br>ÉTOUFFÉE</div>
<svg class="abs">{table(1050)}<g id="s2-sp">{spider(540, 920, 0.75, "s2s")}</g>{glass(340, 640, 740, 1050, idp="gl2")}
{medallion(790, 590, 66, "O₂", fill=TURQ, fs=60)}</svg></div>"""
js = f"""
tl.fromTo("#s2-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.15);
tl.fromTo(".med",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("étouffée"),i):.2f});
tl.to(".s2s-eyes",{{scaleY:0.1,transformOrigin:"50% 50%",duration:0.08,yoyo:true,repeat:1}},1.2);
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.05,duration:2.6,ease:"none"}},0);
"""
v.scene("s2", html, js, bg="powder")

# --- S3 l'air passe : gros plan du bord
i = 3
arrows = "".join(f'<path class="s3-a" d="M{x} 1080 C{x+60} 1060 {x+120} 1030 {x+200} 990" stroke="{WATER}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="26 18"/>' for x in (120, 200, 280))
html = f"""<div class="cam" id="s3-cam">
<div class="ttl" id="s3-t" style="top:300px;font-size:90px;{plate(PAPER)}">C'EST PAS ÉTANCHE</div>
<svg class="abs"><g transform="translate(-200 -120) scale(1.4)">{table(1050)}{glass(330, 640, 760, 1050, idp="gl3")}</g>
<rect x="0" y="1046" width="1080" height="10" fill="{INK}" opacity=".0"/>{arrows}
{burst(830, 760, 120, 90, 12, CORAL, 'id="s3-b" style="transform-origin:830px 760px"')}
<text id="s3-bt" x="830" y="785" text-anchor="middle" font-family="Alfa" font-size="62" fill="{PAPER}">AIR</text></svg>
<div class="tag" id="s3-tag" style="left:120px;top:880px">★ un micro-espace sous le bord</div></div>"""
tp = L(W("passe", 11), i)
js = f"""
tl.fromTo("#s3-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("étanche"),i)-0.2:.2f});
tl.fromTo("#s3-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},0.3);
tl.fromTo(".s3-a",{{strokeDashoffset:120,opacity:0}},{{strokeDashoffset:0,opacity:1,duration:0.6,ease:"none",stagger:0.12}},{tp-0.4:.2f});
tl.to(".s3-a",{{strokeDashoffset:-160,duration:1.2,ease:"none"}},{tp+0.3:.2f});
tl.fromTo("#s3-b,#s3-bt",{{scale:0,transformOrigin:"830px 760px"}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tp:.2f});
tl.fromTo("#s3-cam",{{scale:1.08}},{{scale:1,duration:3,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="wipe", bg="sand")

# --- S4 insulte gros teubé (escaliers)
i = 4
html = f"""<div class="kick" style="top:290px;font-size:66px">elle respire mieux que toi…</div>
<div class="ttl" id="s4-t" style="top:370px;font-size:96px;{plate(PAPER)}">APRÈS 2 ÉTAGES</div>
<div class="insult" id="s4-i" style="top:480px;opacity:0">GROS TEUBÉ</div>
{mascot("blase","s4-m")}"""
ti = L(W("gros", 13), i)
js = f"""
tl.fromTo("#s4-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s4-m",{{rotation:2,duration:0.4,yoyo:true,repeat:3,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s4-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("deux",12.5),i)-0.1:.2f});
tl.fromTo("#s4-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s4-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s4", html, js, enter="wipe", bg=("olive", 1180, 1000))

# --- S5 fait 2 : des semaines sans manger (calendrier)
i = 5
pages = "".join(
    f'<g class="s5-pg" id="s5-p{k}" style="transform-origin:540px 560px">'
    + toon("M380 560 L700 560 L700 900 L380 900 Z", PAPER, 5, dash="900 1")
    + f'<rect x="380" y="560" width="320" height="90" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
    + f'<text x="540" y="625" text-anchor="middle" font-family="Jost" font-weight="700" font-size="50" fill="{PAPER}">SEMAINE</text>'
    + f'<text x="540" y="840" text-anchor="middle" font-family="Alfa" font-size="170" fill="{INK}">{k}</text></g>'
    for k in range(8, 0, -1))
plate_svg = toon(ellipse(760, 1010, 150, 40), PAPER, 5) + toon(ellipse(760, 1005, 100, 24), SAND, 4)
html = f"""<div class="cam" id="s5-cam"><div class="cnt">FAIT 2/3</div>
<div class="ttl" id="s5-t" style="top:290px;font-size:76px;{plate(PAPER)}">DES SEMAINES<br>SANS MANGER</div>
<svg class="abs">{pages}{plate_svg}<g transform="translate(-260 40)">{spider(560, 960, 0.6, "s5s", sad=True)}</g></svg></div>"""
ts = L(W("SEMAINES"), i)
js = f"""
tl.fromTo("#s5-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.15);
""" + "".join(f'tl.to("#s5-p{k}",{{rotationX:-95,y:-60,opacity:0,duration:0.22,ease:"power2.in"}},{ts + (k-1)*0.28:.2f});' for k in range(1, 8)) + f"""
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s5", html, js, bg="coral")

# --- S6 ralentit son corps jusqu'à 80 %
i = 6
R = 220
html = f"""<div class="cam" id="s6-cam">
<div class="ttl" style="top:290px;font-size:80px;{plate(PAPER)}">MODE ÉCONOMIE</div>
<svg class="abs">
<path d="M{540-R} 820 A{R} {R} 0 0 1 {540+R} 820" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round"/>
<path d="M{540-R} 820 A{R} {R} 0 0 1 {540+R} 820" fill="none" stroke="{PAPER}" stroke-width="44" stroke-linecap="round"/>
<path d="M{540-R} 820 A{R} {R} 0 0 1 {540-R*math.cos(math.radians(36)):.0f} {820-R*math.sin(math.radians(36)):.0f}" fill="none" stroke="{RED}" stroke-width="44"/>
<path d="M{540+R*math.cos(math.radians(36)):.0f} {820-R*math.sin(math.radians(36)):.0f} A{R} {R} 0 0 1 {540+R} 820" fill="none" stroke="{TURQ}" stroke-width="44"/>
<g id="s6-nd"><path d="M530 820 L540 {820-R+30} L550 820 Z" fill="{INK}"/></g><circle cx="540" cy="820" r="26" fill="{INK}"/>
{star4(220,520,24)}{star4(860,560,20)}</svg>
<div class="ttl" style="top:880px;font-size:120px;color:{PAPER};-webkit-text-stroke:6px {INK};paint-order:stroke fill">-<span id="s6-n">0</span> %</div>
<div class="src" style="top:1075px">Source : jeûne des araignées, -30 à -80 %</div></div>"""
t80 = L(W("80"), i)
js = f"""
tl.fromTo("#s6-nd",{{rotation:80,svgOrigin:"540 820"}},{{rotation:-70,svgOrigin:"540 820",duration:1.1,ease:"power2.inOut"}},{max(0.2,t80-0.9):.2f});
{counter("s6", "s6-n", 80, 1.0, max(0.2, t80-0.8))}
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="wipe", bg="turq")

# --- S7 2 mois (tégénaire)
i = 7
html = f"""<div class="cam" id="s7-cam">
<div class="kick" style="top:290px;font-size:64px">araignée de maison</div>
<div class="ttl" id="s7-t" style="top:370px;font-size:150px;color:{CORAL};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">2 MOIS</div>
<svg class="abs">{spider(540, 820, 1.0, "s7s")}</svg>
<div class="tag" id="s7-tag" style="left:330px;top:965px">★ sans <b>rien</b> avaler</div>
<div class="src">Source : Tegenaria domestica (2 mois sans manger)</div></div>"""
js = f"""
tl.fromTo("#s7-t",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"power4.in"}},{L(W("deux",21),i)-0.05:.2f});
tl.fromTo("#s7s",{{y:300}},{{y:0,duration:0.4,ease:"back.out(1.8)"}},0.05);
tl.to(".s7s-leg",{{y:-5,duration:0.15,yoyo:true,repeat:11,stagger:0.02}},0.5);
tl.fromTo("#s7-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("rien",21.5),i):.2f});
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s7", html, js, bg="sand")

# --- S8 NEUF mois (grosse araignée loup)
i = 8
html = f"""<div class="cam" id="s8-cam">
<div class="kick" style="top:290px;font-size:64px">certaines grosses araignées</div>
<div class="ttl" id="s8-t" style="top:370px;font-size:170px;color:{MUSTARD};-webkit-text-stroke:6px {INK};paint-order:stroke fill;{plate(RED,9,9)}">9 MOIS</div>
<svg class="abs">{burst(540, 820, 300, 250, 16, PAPER, 'id="s8-b" style="transform-origin:540px 820px"')}<g id="s8-big">{spider(540, 830, 1.45, "s8s")}</g></svg>
<div class="src">Source : Lycosa lenta (9 mois sans manger)</div></div>"""
t9 = L(W("NEUF"), i)
js = f"""
tl.fromTo("#s8-big",{{scale:0.3,transformOrigin:"540px 830px"}},{{scale:1,duration:0.5,ease:"back.out(2)"}},0.1);
tl.fromTo("#s8-t",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{t9-0.05:.2f});
tl.to("#s8-cam",{{x:-12,duration:0.05,yoyo:true,repeat:5}},{t9+0.15:.2f});
tl.to("#s8-b",{{rotation:25,duration:3,ease:"none"}},0);
"""
v.scene("s8", html, js, enter="wipe", bg=("plum", 1180, 820))

# --- S9 insulte idiot (grignoter)
i = 9
chips = toon("M640 760 L800 760 L820 1000 L620 1000 Z", RED, 5) + f'<text x="720" y="900" text-anchor="middle" font-family="Alfa" font-size="44" fill="{PAPER}">CHIPS</text>'
html = f"""<div class="kick" style="top:290px;font-size:66px">toi, sans grignoter…</div>
<div class="ttl" id="s9-t" style="top:370px;font-size:110px;{plate(PAPER)}">2 HEURES MAX</div>
<div class="insult" id="s9-i" style="top:500px;opacity:0">IDIOT</div>
{mascot("moqueur","s9-m","left:420px")}<svg class="abs"><g id="s9-ch" style="transform-origin:720px 880px">{chips}</g></svg>"""
ti = L(W("idiot"), i)
js = f"""
tl.fromTo("#s9-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.fromTo("#s9-ch",{{scale:0,rotation:-20}},{{scale:1,rotation:8,duration:0.35,ease:"back.out(2.5)"}},0.3);
tl.fromTo("#s9-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("deux",25.5),i)-0.1:.2f});
tl.fromTo("#s9-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s9-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s9", html, js, enter="wipe", bg=("mustard", 1180, 1000))

# --- S10 mais attends c'est pire
i = 10
html = f"""<div class="ttl" id="s10-t" style="top:330px;font-size:120px;color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque","s10-m")}"""
js = f"""
tl.to(".rays",{{rotation:25,transformOrigin:"540px 1000px",duration:2,ease:"none"}},0);
tl.fromTo("#s10-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s10-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",28),i):.2f});
"""
v.scene("s10", html, js, enter="wipe", bg=("coral", 1180, 1000))

# --- S11 c'est la soif
i = 11
drop = toon("M540 470 C540 470 420 640 420 720 C420 800 480 850 540 850 C600 850 660 800 660 720 C660 640 540 470 540 470 Z", WATER, 6)
html = f"""<div class="cam" id="s11-cam">
<div class="kick" style="top:290px;font-size:64px">ce qui la tue vraiment</div>
<div class="ttl" id="s11-t" style="top:370px;font-size:150px;color:{WATER};-webkit-text-stroke:6px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">LA SOIF</div>
<svg class="abs"><g id="s11-dr" style="transform-origin:540px 700px" transform="translate(0 80)">{drop}</g>
<g id="s11-x" opacity="0"><path d="M400 600 L680 900 M680 600 L400 900" stroke="{RED}" stroke-width="30" stroke-linecap="round"/></g></svg></div>"""
ts = L(W("soif"), i)
js = f"""
tl.fromTo("#s11-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{ts-0.05:.2f});
tl.fromTo("#s11-dr",{{scale:0}},{{scale:1,duration:0.35,ease:"back.out(2.5)"}},0.15);
tl.fromTo("#s11-x",{{opacity:0,scale:2,transformOrigin:"540px 750px"}},{{opacity:1,scale:1,duration:0.2,ease:"power4.in"}},{ts+0.35:.2f});
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.06,duration:2.6,ease:"none"}},0);
"""
v.scene("s11", html, js, bg="powder")

# --- S12 se dessèche en quelques jours
i = 12
sun = burst(780, 560, 100, 72, 14, MUSTARD, 'id="s12-sun" style="transform-origin:780px 560px"')
html = f"""<div class="cam" id="s12-cam">
<div class="ttl" id="s12-t" style="top:290px;font-size:80px;width:600px;left:120px;text-align:left;{plate(PAPER)}">AIR SEC<br>= DANGER</div>
<svg class="abs">{sun}<g id="s12-a">{spider(540, 860, 0.95, "s12a")}</g><g id="s12-b" opacity="0">{spider(540, 880, 0.82, "s12b", sad=True, dry=True)}</g></svg>
<div class="tag" id="s12-tag" style="left:250px;top:1010px;font:400 56px 'Alfa';color:{RED}">QUELQUES JOURS</div>
<div class="src" style="top:1090px">Source : scienceinsights.org</div></div>"""
tq = L(W("quelques", 34), i); tde = L(W("dessécher"), i)
js = f"""
tl.fromTo("#s12-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.15);
tl.to("#s12-sun",{{rotation:60,duration:4,ease:"none"}},0);
tl.to("#s12-a",{{opacity:0,duration:0.3}},{tde:.2f});
tl.to("#s12-b",{{opacity:1,duration:0.3}},{tde:.2f});
tl.fromTo("#s12-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tq:.2f});
tl.fromTo("#s12-cam",{{scale:1}},{{scale:1.05,duration:4,ease:"none"}},0);
"""
v.scene("s12", html, js, enter="wipe", bg="sand")

# --- S13 fait 3 : tu la relâches dehors
i = 13
win = (toon("M170 480 L620 480 L620 1000 L170 1000 Z", "#9CC3D5", 7, dash="900 1")
       + f'<path d="M395 480 L395 1000 M170 740 L620 740" stroke="{INK}" stroke-width="7"/>'
       + toon("M120 1000 L670 1000 L670 1040 L120 1040 Z", "#B07A4F", 5))
html = f"""<div class="cam" id="s13-cam"><div class="cnt">FAIT 3/3</div>
<div class="ttl" id="s13-t" style="top:290px;font-size:78px;{plate(PAPER)}">TU LA RELÂCHES<br>DEHORS ?</div>
<svg class="abs">{win}<g id="s13-sp">{spider(400, 760, 0.6, "s13s")}</g></svg>
<div class="tag" id="s13-tag" style="left:500px;top:640px;transform:rotate(-5deg);font:400 46px 'Alfa'">« sois libre ! »</div>
<div class="insult" id="s13-c" style="top:830px;font-size:100px;opacity:0">CONDAMNÉE</div></div>"""
tg = L(W("gentil"), i); tc = L(W("condamnes"), i)
js = f"""
tl.fromTo("#s13-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.2);
tl.fromTo("#s13-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tg-0.2:.2f});
tl.to("#s13-sp",{{x:480,y:-260,rotation:300,svgOrigin:"400 760",duration:0.8,ease:"power2.out"}},{tg:.2f});
tl.to("#s13-tag",{{opacity:0,duration:0.15}},{tc-0.3:.2f});
tl.fromTo("#s13-c",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tc:.2f});
tl.to("#s13-cam",{{x:-12,duration:0.05,yoyo:true,repeat:5}},{tc+0.2:.2f});
"""
v.scene("s13", html, js, bg=("olive", 1180, 1000))

# --- S14 maison vs dehors
i = 14
house = (toon("M120 700 L330 520 L540 700 L540 1000 L120 1000 Z", PAPER, 6) + toon("M280 840 L380 840 L380 1000 L280 1000 Z", CORAL, 4))
tree = (toon("M790 1000 L790 820", "none", 14, dash="999 1") + toon(ellipse(790, 720, 140, 150), OLIVE, 6))
html = f"""<div class="cam" id="s14-cam">
<div class="ttl" id="s14-t" style="top:290px;font-size:76px;{plate(PAPER)}">FAITES POUR<br>L'INTÉRIEUR</div>
<svg class="abs">{house}<g transform="translate(0 0)">{spider(330, 760, 0.45, "s14s")}</g>
{tree}<g id="s14-q" style="transform-origin:790px 700px">{medallion(790, 700, 70, "?", fill=RED, fs=90)}</g></svg>
<div class="tag" style="left:150px;top:1015px">★ maison : <b>stable</b></div>
<div class="tag" style="left:560px;top:1015px">★ dehors : <b>froid</b></div></div>"""
js = f"""
tl.fromTo("#s14-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.15);
tl.fromTo("#s14-q",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("l'intérieur"),i):.2f});
tl.fromTo("#s14-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s14", html, js, enter="wipe", bg="turq")

# --- S15 arachnologue : grandes chances de mourir
i = 15
html = f"""<div class="cam" id="s15-cam">
<svg class="abs">{medallion(540, 400, 90, "!", fill=INK, fs=110)}</svg>
<div class="kick" style="top:520px;font-size:64px">selon un arachnologue</div>
<div class="ttl" id="s15-t" style="top:610px;font-size:80px;color:{RED};-webkit-text-stroke:4px {INK};paint-order:stroke fill;{plate(PAPER)}">DEHORS, ELLE<br>RISQUE DE MOURIR</div>
<svg class="abs"><g transform="translate(0 30)">{spider(540, 900, 0.6, "s15s", sad=True)}</g></svg>
<div class="src" style="top:1085px">Source : R. Crawford, Burke Museum</div></div>"""
js = f"""
tl.fromTo(".med",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},0.1);
tl.fromTo("#s15-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("dehors",44),i):.2f});
tl.fromTo("#s15-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s15", html, js, bg="powder")

# --- S16 insulte débile (bravo)
i = 16
html = f"""<div class="ttl" id="s16-t" style="top:300px;font-size:110px;{plate(PAPER)}">BRAVO 👏</div>
<div class="insult" id="s16-i" style="top:430px;opacity:0">DÉBILE</div>
{mascot("rigole","s16-m")}"""
html = html.replace(" 👏", "")
td = L(W("débile"), i)
js = f"""
tl.fromTo("#s16-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s16-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s16-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.to("#s16-t",{{opacity:0,duration:0.1}},{td-0.1:.2f});
tl.fromTo("#s16-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{td:.2f});
tl.to("#s16-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{td+0.18:.2f});
"""
v.scene("s16", html, js, enter="wipe", bg=("plum", 1180, 1000))

# --- S17 CTA
i = 17
html = f"""<div class="ttl" id="s17-t" style="top:290px;font-size:66px;{plate(PAPER)}">T'AS DÉJÀ OUBLIÉ<br>UNE ARAIGNÉE<br>SOUS UN VERRE ?</div>
<div class="tag" id="s17-oui" style="left:150px;top:600px;font:400 96px 'Alfa';padding:18px 46px;background:{CORAL}">OUI</div>
<div class="tag" id="s17-non" style="left:560px;top:600px;font:400 96px 'Alfa';padding:18px 46px;background:{POWDER}">NON</div>
<div class="kick" id="s17-c" style="top:790px;font-size:60px">en commentaire ↓</div>
<img class="masc" id="s17-m" src="assets/mascot/pouce.png" style="top:880px;height:600px"/>"""
js = f"""
tl.fromTo("#s17-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s17-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.15);
tl.fromTo("#s17-oui",{{scale:0,rotation:-10}},{{scale:1,rotation:-4,duration:0.3,ease:"back.out(3)"}},{L(W("Oui",52),i):.2f});
tl.fromTo("#s17-non",{{scale:0,rotation:10}},{{scale:1,rotation:4,duration:0.3,ease:"back.out(3)"}},{L(W("non",52),i):.2f});
tl.fromTo("#s17-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire",49),i):.2f});
tl.to("#s17-oui,#s17-non",{{y:-10,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{L(W("Oui",52),i)+0.3:.2f});
"""
v.scene("s17", html, js, bg=("turq", 1180, 1000))

v.write(insults=["gros", "teubé", "idiot", "débile"])
import json
json.dump({"f1": W("Fait"), "f2": W("Fait", 14), "f3": W("Fait", 35), "pop": [W("NEUF"), W("80"), W("soif")],
           "reveal": W("condamnes"), "cta": W("Avoue")}, open("marks.json", "w"))
