#!/usr/bin/env python3
"""Le wombat fait des crottes carrées, style Mid-century Cartoon."""
import sys, json
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_mc import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds([("Et", 2), ("Ce", 4), ("Des", 8), ("Fait", 9.5), ("Toi", 12), ("Fait", 15), ("La", 18), ("Mais", 23),
          ("Fait", 24.3), ("Et", 29.3), "Alors"])
B = v.B
FUR = "#9B7653"; FUR2 = "#7A5A3E"; POO = "#7B5634"; POO2 = "#5E3F24"; POOT = "#94693F"; ROCK = "#A9A39A"; GUT = "#E59A8C"


def wombat(cx, cy, s=1.0, idp="wb", mood="calm"):
    """wombat de face, trapu, gros nez"""
    body = toon(ellipse(cx, cy + 40 * s, 175 * s, 130 * s), FUR, 6 * s)
    ears = toon(ellipse(cx - 95 * s, cy - 95 * s, 30 * s, 34 * s), FUR2, 5 * s) + toon(ellipse(cx + 95 * s, cy - 95 * s, 30 * s, 34 * s), FUR2, 5 * s)
    head = toon(ellipse(cx, cy - 25 * s, 120 * s, 95 * s), FUR, 6 * s)
    nose = toon(ellipse(cx, cy + 5 * s, 46 * s, 32 * s), INK, 4 * s)
    r = 14 if mood == "wide" else 10
    eyes = (f'<g class="{idp}-eyes"><circle cx="{cx-50*s}" cy="{cy-45*s}" r="{r*s:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
            f'<circle cx="{cx+50*s}" cy="{cy-45*s}" r="{r*s:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
            f'<circle cx="{cx-48*s}" cy="{cy-43*s}" r="{5*s:.0f}" fill="{INK}"/><circle cx="{cx+52*s}" cy="{cy-43*s}" r="{5*s:.0f}" fill="{INK}"/></g>')
    mouth = f'<path d="M{cx-22*s} {cy+50*s} Q{cx} {cy+64*s} {cx+22*s} {cy+50*s}" stroke="{INK}" stroke-width="{5*s:.0f}" fill="none" stroke-linecap="round"/>'
    feet = toon(ellipse(cx - 100 * s, cy + 165 * s, 50 * s, 22 * s), FUR2, 5 * s) + toon(ellipse(cx + 100 * s, cy + 165 * s, 50 * s, 22 * s), FUR2, 5 * s)
    return f'<g id="{idp}">{feet}{body}{ears}{head}{nose}{mouth}{eyes}</g>'


def cube(cx, cy, a, idp="", face=False):
    """petit cube de crotte en perspective (a = côté)"""
    h = a * 0.45
    top = f"M{cx-a/2} {cy-a/2} L{cx-a/2+h} {cy-a/2-h} L{cx+a/2+h} {cy-a/2-h} L{cx+a/2} {cy-a/2} Z"
    front = f"M{cx-a/2} {cy-a/2} L{cx+a/2} {cy-a/2} L{cx+a/2} {cy+a/2} L{cx-a/2} {cy+a/2} Z"
    side = f"M{cx+a/2} {cy-a/2} L{cx+a/2+h} {cy-a/2-h} L{cx+a/2+h} {cy+a/2-h} L{cx+a/2} {cy+a/2} Z"
    sw = max(3, a / 14)
    f = ""
    if face:
        f = (f'<circle cx="{cx-a*0.18}" cy="{cy-a*0.05}" r="{a*0.07:.1f}" fill="{INK}"/><circle cx="{cx+a*0.18}" cy="{cy-a*0.05}" r="{a*0.07:.1f}" fill="{INK}"/>'
             f'<path d="M{cx-a*0.15} {cy+a*0.18} Q{cx} {cy+a*0.3} {cx+a*0.15} {cy+a*0.18}" stroke="{INK}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round"/>')
    i = f' id="{idp}"' if idp else ""
    return (f'<g{i}><path d="{top}" fill="{POOT}" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
            f'<path d="{front}" fill="{POO}" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
            f'<path d="{side}" fill="{POO2}" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>{f}</g>')


def rock(cx, cy, w, h):
    return toon(f"M{cx-w} {cy} Q{cx-w} {cy-h} {cx-w*0.3} {cy-h*1.05} Q{cx+w*0.4} {cy-h*1.15} {cx+w} {cy-h*0.6} L{cx+w} {cy} Z", ROCK, 6)


# --- S0 couverture
html = f"""<div class="cam" id="s0-cam">
<div class="kick" style="top:290px;{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" style="top:380px;font-size:80px;{plate(PAPER)}">LE WOMBAT FAIT<br>DES CROTTES<br>CARRÉES</div>
<svg class="abs">{burst(540, 900, 260, 215, 18, SAND, 'id="s0-b"')}
<g id="s0-w">{wombat(450, 880, 0.95, "s0w")}</g>
<g id="s0-c1">{cube(760, 1020, 90, face=True)}</g><g id="s0-c2">{cube(860, 1060, 60)}</g><g id="s0-c3">{cube(690, 1080, 52)}</g>
{star4(160,720,24)}{star4(920,700,20)}</svg></div>"""
js = f"""
tl.to("#s0-b",{{rotation:15,svgOrigin:"540 900",duration:3,ease:"none"}},0);
tl.to("#s0-w",{{y:-8,duration:0.25,yoyo:true,repeat:7,ease:"sine.inOut"}},0.35);
tl.to("#s0-c1",{{rotation:-8,svgOrigin:"760 1060",duration:0.3,yoyo:true,repeat:6,ease:"sine.inOut"}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none", bg="mustard")

# --- S1 mascotte : le dernier, personne y croit
i = 1
html = f"""<div class="kick" style="top:300px;font-size:70px">attends le dernier…</div>
<div class="ttl" id="s1-t" style="top:390px;font-size:92px;{plate(PAPER)}">PERSONNE<br>Y CROIT</div>
{mascot("reflechit", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("personne"),i)-0.1:.2f});
"""
v.scene("s1", html, js, bg=("turq", 1180, 1000))

# --- S2 petit tank poilu d'Australie, seul animal connu
i = 2
aus = toon("M300 520 Q330 470 420 480 L470 440 Q520 430 560 470 L620 450 Q700 470 740 540 Q790 600 770 680 Q740 760 650 770 Q600 790 540 760 Q470 790 420 740 Q330 740 300 680 Q260 600 300 520 Z", OLIVE, 6)
html = f"""<div class="cam" id="s2-cam">
<svg class="abs"><g id="s2-aus">{aus}<circle cx="640" cy="720" r="14" fill="{RED}" stroke="{INK}" stroke-width="4"/></g>
<g id="s2-w">{wombat(540, 900, 0.9, "s2w")}</g></svg>
<div class="tag" id="s2-a" style="left:620px;top:830px;transform:rotate(-3deg)">★ petit <b>tank</b> poilu</div>
<div class="tag" id="s2-b" style="left:300px;top:300px;transform:rotate(2deg);font:400 46px 'Alfa'">LE <b>SEUL</b> ANIMAL</div></div>"""
js = f"""
tl.fromTo("#s2-aus",{{scale:0,svgOrigin:"540 620"}},{{scale:1,svgOrigin:"540 620",duration:0.35,ease:"back.out(2)"}},0.1);
tl.fromTo("#s2-w",{{y:600}},{{y:0,duration:0.4,ease:"back.out(1.6)"}},{L(W("tank"),i)-0.3:.2f});
tl.fromTo("#s2-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("tank"),i):.2f});
tl.fromTo("#s2-b",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("SEUL"),i):.2f});
tl.to("#s2-w",{{scaleX:1.05,scaleY:0.95,svgOrigin:"540 1065",duration:0.2,yoyo:true,repeat:5}},{L(W("cubes"),i):.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s2", html, js, enter="wipe", bg="sand")

# --- S3 des petits dés de 2 cm
i = 3
ticks = "".join(f'<path d="M{260+k*28} 1010 V{990 if k%5 else 975}" stroke="{INK}" stroke-width="4"/>' for k in range(21))
html = f"""<div class="cam" id="s3-cam">
<div class="ttl" id="s3-t" style="top:290px;font-size:84px;{plate(PAPER)}">DES PETITS DÉS</div>
<svg class="abs"><g id="s3-c">{cube(520, 690, 230, face=True)}</g>
<g id="s3-r">{toon("M240 1010 L840 1010 L840 1060 L240 1060 Z", MUSTARD, 5)}{ticks}</g>
<path id="s3-ar" d="M390 950 H690 M390 935 V965 M690 935 V965" stroke="{RED}" stroke-width="8" fill="none"/></svg>
<div class="ttl" id="s3-n" style="top:860px;font-size:110px;color:{CORAL};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,7,7)}">2 CM</div></div>"""
js = f"""
tl.fromTo("#s3-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.08);
tl.fromTo("#s3-c",{{scale:0,rotation:-30,svgOrigin:"520 690"}},{{scale:1,rotation:0,svgOrigin:"520 690",duration:0.45,ease:"back.out(2)"}},0.1);
tl.fromTo("#s3-r,#s3-ar",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3}},{L(W("deux",8),i)-0.2:.2f});
tl.fromTo("#s3-n",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("deux",8),i):.2f});
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.07,duration:2.5,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="wipe", bg="coral")

# --- S4 fait 1 : jusqu'à 100 par nuit
i = 4
pile = ""
k = 0
for row, n in enumerate([6, 5, 4, 3, 2]):
    for c in range(n):
        x = 540 - (n - 1) * 45 + c * 90
        y = 990 - row * 78
        pile += f'<g class="s4-pc">{cube(x, y, 70)}</g>'
        k += 1
moon = f'<circle cx="840" cy="560" r="70" fill="{PAPER}" stroke="{INK}" stroke-width="5"/><circle cx="870" cy="540" r="62" fill="{GROUNDS["plum"][0]}"/>'
html = f"""<div class="cam" id="s4-cam"><div class="cnt">FAIT 1/3</div>
<svg class="abs">{moon}{star4(200,560,20)}{star4(330,480,14)}{star4(720,700,16)}{pile}</svg>
<div class="ttl" id="s4-t" style="top:290px;font-size:190px;color:{CORAL};-webkit-text-stroke:6px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}"><span id="s4-n">0</span></div>
<div class="tag" id="s4-a" style="left:380px;top:540px;transform:rotate(-3deg);font:400 50px 'Alfa'">PAR <b>NUIT</b></div>
<div class="src">Source : Georgia Tech, Smithsonian</div></div>"""
t100 = L(W("CENT"), i)
js = f"""
{counter("s4", "s4-n", 100, 1.0, max(0.15, t100-0.8))}
tl.fromTo(".s4-pc",{{y:-500,opacity:0}},{{y:0,opacity:1,duration:0.25,stagger:0.06,ease:"bounce.out"}},0.15);
tl.fromTo("#s4-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("nuit"),i)-0.1:.2f});
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.06,duration:3,ease:"none"}},0);
"""
v.scene("s4", html, js, bg=("plum", 1180))

# --- S5 insulte abruti (ton lit)
i = 5
bed = (toon("M700 900 L1000 900 L1000 1000 L700 1000 Z", POWDER, 5) + toon("M700 860 L760 860 L760 1000 L700 1000 Z", CORAL, 5)
       + toon("M760 880 Q840 850 920 890 Q960 920 1000 900", "none", 6) + toon(ellipse(820, 885, 40, 18), PAPER, 4))
html = f"""<div class="kick" style="top:290px;font-size:66px">et toi pendant ce temps…</div>
<div class="ttl" id="s5-t" style="top:370px;font-size:62px;white-space:nowrap;left:40px;width:940px;{plate(PAPER)}">MÊME PAS TON LIT</div>
<div class="insult" id="s5-i" style="top:500px;opacity:0">ABRUTI</div>
{mascot("moqueur", "s5-m", "left:360px")}<svg class="abs"><g id="s5-bed">{bed}</g></svg>"""
ti = L(W("d'abruti"), i)
js = f"""
tl.fromTo("#s5-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s5-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s5-bed",{{scale:0,svgOrigin:"850 1000"}},{{scale:1,svgOrigin:"850 1000",duration:0.3,ease:"back.out(2.5)"}},{L(W("lit"),i)-0.3:.2f});
tl.fromTo("#s5-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("fais",12),i):.2f});
tl.fromTo("#s5-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s5-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s5", html, js, enter="wipe", bg=("olive", 1180, 1000))

# --- S6 fait 2 : la toute fin de l'intestin
i = 6
gut = toon("M160 560 Q160 470 260 470 L820 470 Q920 470 920 560 Q920 650 820 650 L300 650 Q220 650 220 740 Q220 830 300 830 L760 830 Q820 830 830 890 L830 960", GUT, 34, dash="999 1")
gutc = f'<path id="s6-path" d="M160 560 Q160 470 260 470 L820 470 Q920 470 920 560 Q920 650 820 650 L300 650 Q220 650 220 740 Q220 830 300 830 L760 830 Q820 830 830 890 L830 960" stroke="{GUT}" stroke-width="58" fill="none" stroke-linecap="round"/>'
outline = f'<path d="M160 560 Q160 470 260 470 L820 470 Q920 470 920 560 Q920 650 820 650 L300 650 Q220 650 220 740 Q220 830 300 830 L760 830 Q820 830 830 890 L830 960" stroke="{INK}" stroke-width="72" fill="none" stroke-linecap="round"/>'
blobs = "".join(f'<circle class="s6-bl" cx="0" cy="0" r="18" fill="{POO}" stroke="{INK}" stroke-width="4"/>' for _ in range(3))
zone = f'<rect id="s6-z" x="740" y="790" width="150" height="190" rx="20" fill="none" stroke="{RED}" stroke-width="8" stroke-dasharray="22 14"/>'
html = f"""<div class="cam" id="s6-cam"><div class="cnt">FAIT 2/3</div>
<div class="ttl" id="s6-t" style="top:290px;font-size:76px;{plate(PAPER)}">LA TOUTE FIN<br>DE L'INTESTIN</div>
<svg class="abs" style="top:120px">{outline}{gutc}{zone}<g id="s6-cb">{cube(830, 1040, 80, face=True)}</g></svg></div>"""
js = f"""
tl.fromTo("#s6-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.1);
tl.fromTo("#s6-path",{{strokeDasharray:"3000 3000",strokeDashoffset:3000}},{{strokeDashoffset:0,duration:1.0,ease:"power1.inOut"}},0.15);
tl.fromTo("#s6-z",{{opacity:0,scale:1.6,svgOrigin:"815 885"}},{{opacity:1,scale:1,svgOrigin:"815 885",duration:0.25,ease:"back.out(2)"}},{L(W("fin",16),i):.2f});
tl.to("#s6-z",{{opacity:0.3,duration:0.2,yoyo:true,repeat:5}},{L(W("fin",16),i)+0.3:.2f});
tl.fromTo("#s6-cb",{{y:-120,scale:0,svgOrigin:"830 1040"}},{{y:0,scale:1,svgOrigin:"830 1040",duration:0.4,ease:"back.out(2.5)"}},{L(W("intestin"),i):.2f});
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.06,duration:3.2,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="wipe", bg="powder")

# --- S7 zones dures et molles -> coins
i = 7
bands = ""
for k in range(4):
    col = MUSTARD if k % 2 == 0 else CORAL
    bands += f'<rect class="s7-wall" x="{240+k*150}" y="560" width="150" height="70" fill="{col}" stroke="{INK}" stroke-width="5"/>'
    bands += f'<rect class="s7-wall2" x="{240+k*150}" y="930" width="150" height="70" fill="{CORAL if k%2==0 else MUSTARD}" stroke="{INK}" stroke-width="5"/>'
html = f"""<div class="cam" id="s7-cam">
<div class="tag" id="s7-a" style="left:120px;top:400px;transform:rotate(-3deg);background:{MUSTARD}">★ zones <b>dures</b></div>
<div class="tag" id="s7-b" style="left:560px;top:400px;transform:rotate(2deg);background:{CORAL}">★ zones <b>molles</b></div>
<svg class="abs">{bands}<g id="s7-blob">{toon(ellipse(540, 780, 130, 120), POO, 6)}</g>
<g id="s7-cb" opacity="0">{cube(520, 800, 190, face=True)}</g></svg>
<div class="ttl" id="s7-t" style="top:290px;font-size:72px;white-space:nowrap;left:40px;width:940px;color:{RED};-webkit-text-stroke:4px {INK};paint-order:stroke fill;{plate(PAPER,7,7)};opacity:0">ÇA TAILLE DES COINS</div></div>"""
tc = L(W("COINS"), i)
js = f"""
tl.fromTo("#s7-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("dures"),i)-0.1:.2f});
tl.fromTo("#s7-b",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("molles"),i)-0.1:.2f});
tl.to(".s7-wall",{{y:60,duration:0.25,stagger:0.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(W("contractent"),i)-0.2:.2f});
tl.to(".s7-wall2",{{y:-60,duration:0.25,stagger:0.12,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(W("contractent"),i)-0.1:.2f});
tl.to("#s7-blob",{{scaleX:1.15,scaleY:0.85,svgOrigin:"540 780",duration:0.25,yoyo:true,repeat:5}},{L(W("contractent"),i)-0.2:.2f});
tl.to("#s7-blob",{{opacity:0,duration:0.1}},{tc-0.05:.2f});
tl.fromTo("#s7-cb",{{opacity:0,scale:1.6,svgOrigin:"540 780"}},{{opacity:1,scale:1,svgOrigin:"540 780",duration:0.2,ease:"power4.in"}},{tc-0.05:.2f});
tl.fromTo("#s7-t",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tc:.2f});
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.06,duration:5,ease:"none"}},0);
"""
v.scene("s7", html, js, bg="sand")

# --- S8 c'est pire
i = 8
html = f"""<div class="ttl" id="s8-t" style="top:330px;font-size:120px;color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque", "s8-m")}"""
js = f"""
tl.to(".rays",{{rotation:25,svgOrigin:"540 1000",duration:1.6,ease:"none"}},0);
tl.fromTo("#s8-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s8-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",23),i):.2f});
"""
v.scene("s8", html, js, enter="wipe", bg=("coral", 1180, 1000))

# --- S9 fait 3 : cubes sur un caillou, chez moi
i = 9
flag = (f'<path d="M560 600 V760" stroke="{INK}" stroke-width="8"/>'
        + toon("M560 600 L720 630 L560 665 Z", RED, 5)
        + f'<text x="600" y="645" font-family="Jost" font-weight="800" font-size="26" fill="{PAPER}"></text>')
html = f"""<div class="cam" id="s9-cam"><div class="cnt">FAIT 3/3</div>
<div class="ttl" id="s9-t" style="top:290px;font-size:78px;{plate(PAPER)}">SUR UN CAILLOU</div>
<svg class="abs">{rock(540, 1000, 260, 220)}
<g id="s9-cs">{cube(470, 735, 80)}{cube(570, 745, 70)}{cube(520, 670, 66)}</g><g id="s9-fl">{flag}</g>
<g id="s9-w">{wombat(220, 1010, 0.55, "s9w")}</g></svg>
<div class="tag" id="s9-a" style="left:440px;top:440px;transform:rotate(3deg);font:400 54px 'Alfa'">« CHEZ <b>MOI</b> »</div></div>"""
js = f"""
tl.fromTo("#s9-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s9-cs g",{{y:-400,opacity:0}},{{y:0,opacity:1,duration:0.3,stagger:0.15,ease:"bounce.out"}},{L(W("pose"),i)-0.1:.2f});
tl.fromTo("#s9-w",{{x:-300}},{{x:0,duration:0.5,ease:"power2.out"}},{L(W("cailloux"),i)-0.3:.2f});
tl.fromTo("#s9-fl",{{scaleY:0,svgOrigin:"560 760"}},{{scaleY:1,svgOrigin:"560 760",duration:0.3,ease:"back.out(2)"}},{L(W("ici"),i)-0.2:.2f});
tl.fromTo("#s9-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("chez"),i)-0.1:.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.07,duration:5,ease:"none"}},0);
"""
v.scene("s9", html, js, bg="turq")

# --- S10 ça roule pas + gros teubé
i = 10
slope = toon("M120 1000 L960 760 L960 1060 L120 1060 Z", OLIVE, 6)
ball = f'<g id="s10-ball">{toon(ellipse(380, 880, 50, 50), POO, 5)}</g>'
html = f"""<div class="cam" id="s10-cam">
<div class="ttl" id="s10-t" style="top:290px;font-size:84px;{plate(PAPER)}">ÇA ROULE PAS</div>
<svg class="abs">{slope}{ball}<g id="s10-cb">{cube(700, 760, 90, face=True)}</g>
<g id="s10-ok" opacity="0"><circle cx="700" cy="620" r="46" fill="{TURQ}" stroke="{INK}" stroke-width="5"/><path d="M680 620 L695 637 L722 603" stroke="{PAPER}" stroke-width="10" fill="none" stroke-linecap="round"/></g></svg>
<div class="insult" id="s10-i" style="top:470px;opacity:0">GROS TEUBÉ</div></div>"""
ti = L(W("gros", 31), i)
js = f"""
tl.fromTo("#s10-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("roule"),i)-0.4:.2f});
tl.fromTo("#s10-ball",{{x:0,rotation:0}},{{x:-420,y:120,rotation:-540,svgOrigin:"380 880",duration:1.0,ease:"power2.in"}},{L(W("roule"),i)-0.3:.2f});
tl.to("#s10-cb",{{rotation:-6,svgOrigin:"700 805",duration:0.15,yoyo:true,repeat:3}},{L(W("roule"),i)-0.2:.2f});
tl.fromTo("#s10-ok",{{opacity:0,scale:2,svgOrigin:"700 620"}},{{opacity:1,scale:1,svgOrigin:"700 620",duration:0.2,ease:"back.out(2)"}},{L(W("pas",31),i):.2f});
tl.to("#s10-t",{{opacity:0,duration:0.1}},{ti-0.12:.2f});
tl.fromTo("#s10-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s10-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s10", html, js, enter="wipe", bg="mustard")

# --- S11 CTA
i = 11
html = f"""<div class="ttl" id="s11-t" style="top:290px;font-size:70px;{plate(PAPER)}">T'Y CROYAIS ?</div>
<div class="tag" id="s11-a" style="left:150px;top:420px;font:400 60px 'Alfa';padding:18px 40px;background:{TURQ}">OUI</div>
<div class="tag" id="s11-b" style="left:640px;top:420px;font:400 60px 'Alfa';padding:18px 40px;background:{CORAL}">NON</div>
<div class="kick" id="s11-c" style="top:570px;font-size:60px">en commentaire ↓</div>
<img class="masc" id="s11-m" src="assets/mascot/pouce.png" style="top:700px;height:640px"/>"""
js = f"""
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s11-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s11-a",{{scale:0,rotation:-6}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("Oui"),i):.2f});
tl.fromTo("#s11-b",{{scale:0,rotation:6}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("non",33),i):.2f});
tl.fromTo("#s11-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
"""
v.scene("s11", html, js, bg=("turq", 1180, 1000))

v.write(insults=["d'abruti", "abruti", "gros", "teubé"])
json.dump({"f1": W("Fait", 9.5), "f2": W("Fait", 15), "f3": W("Fait", 24.3), "pop": [W("CENT"), W("deux", 8)],
           "reveal": W("ici", 27), "cta": W("Alors")}, open("marks.json", "w"))
