#!/usr/bin/env python3
"""Le ténia, ver solitaire de 10 m, style Halftone Dossier."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_ht import *

v = Video(STYLE, words="words_tight.json", tail=1.5)
W, L = v.W, v.L
v.bounds([("Et", 3), ("C'est", 5), ("Il", 7), ("Plus", 10.5), ("et", 12.9), ("Comment", 15.9), ("Oui", 18.9), ("Mais", 20),
          ("Il", 21.4), ("Même", 25), ("Des", 26.5), ("Et", 30), ("Si", 31.8), ("Rassure", 36), ("Alors", 39)])
B = v.B
WORM = "#F6E3C4"; WORM2 = "#E9C9A0"; MEAT = "#C8524A"; MEAT2 = "#E07A6E"; FAT = "#F3D7C9"


def seg_path(x0, x1, y, amp, waves, n, phase=0.0):
    """liste de (x, y, angle) le long d'une sinusoïde"""
    pts = []
    for k in range(n):
        t = k / max(1, n - 1)
        x = x0 + (x1 - x0) * t
        yy = y + amp * math.sin(2 * math.pi * waves * t + phase)
        dy = amp * 2 * math.pi * waves / max(1, (x1 - x0)) * math.cos(2 * math.pi * waves * t + phase)
        pts.append((x, yy, math.degrees(math.atan(dy))))
    return pts


def worm(x0, x1, y, amp=40, waves=1.5, n=26, cls="wm", w0=10, w1=34, head=True, idp=""):
    """ténia : chaîne d'anneaux de plus en plus larges, petite tête (scolex) à gauche"""
    pts = seg_path(x0, x1, y, amp, waves, n)
    segs = []
    step = (x1 - x0) / max(1, n - 1)
    for k, (x, yy, a) in enumerate(pts):
        h = w0 + (w1 - w0) * k / max(1, n - 1)
        segs.append(f'<g class="{cls}" transform="translate({x:.0f} {yy:.0f}) rotate({a:.0f})">'
                    f'<rect x="{-step*0.55:.0f}" y="{-h/2:.0f}" width="{step*1.1:.0f}" height="{h:.0f}" rx="{min(8,h/3):.0f}" fill="{WORM}" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M{-step*0.2:.0f} {-h/4:.0f} V{h/4:.0f}" stroke="{WORM2}" stroke-width="4"/></g>')
    hd = ""
    if head:
        hx, hy, _ = pts[0]
        hx -= step * 0.9
        hd = (f'<g class="{cls}-hd">{ink(ellipse(hx, hy, 20, 20), WORM, 4)}'
              f'<circle cx="{hx-6}" cy="{hy-7}" r="5" fill="{INK}"/><circle cx="{hx-6}" cy="{hy+7}" r="5" fill="{INK}"/></g>')
    i = f' id="{idp}"' if idp else ""
    return f'<g{i}>{"".join(reversed(segs))}{hd}</g>'


def coil(cx, cy, r0, turns, n, cls="cw", w0=8, w1=30):
    """ver enroulé en spirale (vue de dessus du ventre)"""
    segs = []
    for k in range(n):
        t = k / max(1, n - 1)
        a = 2 * math.pi * turns * t
        r = r0 * (1 - 0.75 * t)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 0.8
        h = w1 - (w1 - w0) * t
        segs.append(f'<g class="{cls}" transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(a)+90:.0f})">'
                    f'<rect x="-12" y="{-h/2:.0f}" width="24" height="{h:.0f}" rx="6" fill="{WORM}" stroke="{INK}" stroke-width="4"/></g>')
    return "".join(segs)


def belly(cx, cy, s=1.0):
    return ink(f"M{cx-230*s} {cy-260*s} C{cx-300*s} {cy-60*s} {cx-280*s} {cy+200*s} {cx-120*s} {cy+270*s} "
               f"C{cx} {cy+310*s} {cx+140*s} {cy+300*s} {cx+230*s} {cy+220*s} C{cx+310*s} {cy+60*s} {cx+300*s} {cy-120*s} {cx+230*s} {cy-260*s}",
               "#F2C9B2", 8)


def steak(cx, cy, s=1.0, cooked=False):
    c1 = "#8A5A3A" if cooked else MEAT
    d = (f"M{cx-170*s} {cy-40*s} C{cx-170*s} {cy-120*s} {cx-40*s} {cy-140*s} {cx+60*s} {cy-110*s} "
         f"C{cx+190*s} {cy-80*s} {cx+200*s} {cy+60*s} {cx+110*s} {cy+100*s} C{cx} {cy+150*s} {cx-170*s} {cy+90*s} {cx-170*s} {cy-40*s} Z")
    marb = "".join(f'<path d="M{cx+dx*s} {cy+dy*s} q{30*s} {-20*s} {60*s} 0" stroke="{FAT}" stroke-width="{7*s:.0f}" fill="none" stroke-linecap="round"/>'
                   for dx, dy in [(-120, -40), (-40, 20), (40, -60), (-60, 70), (80, 30)])
    return ink(d, c1, 7) + marb


def bus(x, y, w=420, h=150):
    body = ink(f"M{x} {y} H{x+w} Q{x+w+30} {y} {x+w+30} {y+40} V{y+h} H{x} Z", YEL, 6)
    win = "".join(f'<rect x="{x+20+k*78}" y="{y+18}" width="60" height="48" rx="6" fill="{SKY}" stroke="{INK}" stroke-width="4"/>' for k in range(5))
    wh = ink(ellipse(x + 80, y + h, 30, 30), INK, 4) + ink(ellipse(x + w - 60, y + h, 30, 30), INK, 4)
    return body + win + wh


# --- S0 couverture
html = f"""{ROUGH}<div class="cam" id="s0-cam">{hud("s0", "PIÈCE 0")}
<div class="plate" style="left:120px;top:290px;background:{RED}">TU SAVAIS QUE ?</div>
{headline("s0-h", "UN VER DE 10 M|DANS TON VENTRE ?", 370, 76)}
<svg class="abs">{belly(540, 860, 0.95)}<g id="s0-c">{coil(540, 860, 210, 2.6, 46)}</g></svg>
{stamp("s0-st", "VER SOLITAIRE", 300, 1000, -7, size=58)}</div>"""
js = f"""{hud_js("s0", 4)}
tl.set("#s0-st",{{opacity:0.93}},0);
tl.to(".cw",{{y:6,duration:0.25,yoyo:true,repeat:11,stagger:0.02,ease:"sine.inOut"}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="cut", bg="halo")

# --- S1 mascotte : le pire à la fin
i = 1
html = f"""{hud("s1", "LE DOSSIER")}
{headline("s1-h", "LE PIRE ?|À LA FIN.", 290, 96)}
<div class="note" id="s1-n" style="left:560px;top:520px;transform:rotate(4deg);opacity:0">reste <b>jusqu'au bout</b></div>
{mascot("reflechit", "s1-m")}"""
js = f"""{hud_js("s1", 2)}
{pop("s1-h", 0.05, 0.02)}
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.05);
tl.fromTo("#s1-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("fin"),i)-0.3:.2f});
"""
v.scene("s1", html, js, bg="pink")

# --- S2 fiche suspect : le ténia
i = 2
html = f"""{ROUGH}<div class="cam" id="s2-cam">{hud("s2", "SUSPECT")}
{headline("s2-h", "LE TÉNIA", 300, 120)}
<svg class="abs"><g id="s2-w">{worm(250, 900, 760, 70, 1.3, 24, "s2s")}</g></svg>
<div class="plate" id="s2-np" style="left:150px;top:960px;font-size:36px">TAENIA SAGINATA</div>
<div class="note" id="s2-n" style="left:520px;top:520px;transform:rotate(4deg);opacity:0">« le ver <b>solitaire</b> »</div></div>{flash("s2-fl")}"""
js = f"""{hud_js("s2", 2)}
tl.fromTo("#s2-fl",{{opacity:0.5}},{{opacity:0,duration:0.3,immediateRender:false}},0.05);
{pop("s2-h", 0.1, 0.03)}
tl.fromTo(".s2s",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,stagger:0.03,ease:"back.out(2)"}},0.15);
tl.fromTo("#s2-np",{{y:200}},{{y:0,duration:0.35,ease:"back.out(2)"}},0.4);
tl.fromTo("#s2-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("solitaire"),i)-0.1:.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.05,duration:2.2,ease:"none"}},0);
"""
v.scene("s2", html, js, enter="dots", bg="paper")

# --- S3 4 à 12 m, jusqu'à 25 m
i = 3
ticks = "".join(f'<path d="M{150+k*31} 1010 V{985 if k%5 else 965}" stroke="{INK}" stroke-width="4"/>' for k in range(26))
html = f"""{ROUGH}<div class="cam" id="s3-cam">{hud("s3", "MESURES")}
{headline("s3-h", "IL MESURE…", 290, 90)}
<div class="dsp" id="s3-d" style="top:440px;font-size:200px"><span id="s3-n">4</span> M</div>
<svg class="abs">{ink("M140 1010 L940 1010 L940 1060 L140 1060 Z", YEL, 5)}{ticks}
<g id="s3-w">{worm(160, 900, 860, 26, 2.5, 30, "s3s", 6, 26)}</g></svg>
{stamp("s3-st", "RECORD : 25 M", 200, 600, -6, size=76)}
<div class="src">Source : Manuel MSD</div></div>{flash("s3-fl")}"""
t25 = L(W("VINGT-CINQ"), i)
js = f"""{hud_js("s3", 4)}
{pop("s3-h", 0.05, 0.02)}
tl.fromTo("#s3-d",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("quatre"),i)-0.1:.2f});
{counter("s3", "s3-n", 12, 0.5, L(W("douze"),i)-0.4)}
tl.fromTo(".s3s",{{opacity:0}},{{opacity:1,duration:0.05,stagger:0.03}},{L(W("quatre"),i):.2f});
tl.to("#s3-d",{{opacity:0,duration:0.15}},{t25-0.2:.2f});
{slam("s3-st", t25, cam="s3-cam", flash="s3-fl")}
"""
v.scene("s3", html, js, enter="cut", bg="paper")

# --- S4 plus long qu'un bus
i = 4
html = f"""{ROUGH}<div class="cam" id="s4-cam">{hud("s4", "COMPARAISON")}
{headline("s4-h", "PLUS LONG|QU'UN BUS", 290, 92)}
<svg class="abs"><g id="s4-b">{bus(250, 620)}</g>
<g id="s4-w">{worm(60, 1020, 900, 30, 3, 40, "s4s", 8, 28)}</g></svg></div>"""
js = f"""{hud_js("s4", 2.5)}
{pop("s4-h", 0.05, 0.02)}
tl.fromTo("#s4-b",{{x:-900}},{{x:0,duration:0.45,ease:"power3.out"}},0.1);
tl.fromTo(".s4s",{{opacity:0}},{{opacity:1,duration:0.04,stagger:0.02}},{L(W("enroulé"),i)-0.2:.2f});
tl.fromTo("#s4-cam",{{scale:1.08}},{{scale:1,duration:2.2,ease:"power1.out"}},0);
"""
v.scene("s4", html, js, enter="dots", bg="yel")

# --- S5 câble de chargeur + gros teubé
i = 5
cable = (f'<path id="s5-cb" d="M330 820 C420 700 520 960 600 820 C680 690 760 940 820 800 C870 700 700 660 640 760 C580 860 460 700 400 780" '
         f'stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>' + ink("M300 800 L350 800 L350 850 L300 850 Z", PAPER, 5))
html = f"""{hud("s5", "TÉMOIN")}
<div class="note" id="s5-n" style="left:160px;top:290px;transform:rotate(-3deg)">toi, ton <b>câble de chargeur</b> :</div>
<svg class="abs"><g id="s5-c">{cable}</g></svg>
<div class="insult" id="s5-i" style="top:470px;opacity:0">GROS TEUBÉ</div>
{mascot("moqueur", "s5-m", "left:780px;top:820px;height:520px")}"""
ti = L(W("gros", 15), i)
js = f"""{hud_js("s5", 3)}
tl.fromTo("#s5-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("câble"),i)-0.4:.2f});
tl.fromTo("#s5-cb",{{strokeDasharray:"2400 2400",strokeDashoffset:2400}},{{strokeDashoffset:0,duration:1.0,ease:"power1.inOut"}},{L(W("enrouler"),i)-0.2:.2f});
tl.fromTo("#s5-m",{{y:600}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s5-c",{{opacity:0,duration:0.12}},{ti-0.1:.2f});
tl.fromTo("#s5-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s5-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
tl.to("#s5-m",{{rotation:-3,duration:0.2,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},{ti:.2f});
"""
v.scene("s5", html, js, enter="cut", bg="pink")

# --- S6 bœuf cru ou pas assez cuit
i = 6
html = f"""{ROUGH}<div class="cam" id="s6-cam">{hud("s6", "MODE D'ENTRÉE")}
{headline("s6-h", "COMMENT IL|ARRIVE LÀ ?", 290, 86)}
<svg class="abs"><g id="s6-s">{steak(540, 800, 1.3)}</g>
<g id="s6-cy" opacity="0">{coil(560, 790, 70, 1.5, 14, "s6c", 6, 16)}</g></svg>
{stamp("s6-st", "BŒUF CRU", 140, 960, -8, size=70)}
<div class="note" id="s6-n" style="left:560px;top:990px;transform:rotate(3deg);opacity:0">ou <b>pas assez cuit</b></div></div>{flash("s6-fl")}"""
js = f"""{hud_js("s6", 3)}
{pop("s6-h", 0.05, 0.02)}
tl.fromTo("#s6-s",{{scale:0,svgOrigin:"540 800"}},{{scale:1,svgOrigin:"540 800",duration:0.4,ease:"back.out(2)"}},{L(W("mangeant"),i)-0.2:.2f});
{slam("s6-st", L(W("cru"),i), cam="s6-cam", flash="s6-fl")}
tl.to("#s6-cy",{{opacity:1,duration:0.2}},{L(W("cru"),i)+0.2:.2f});
tl.fromTo("#s6-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("assez"),i)-0.1:.2f});
"""
v.scene("s6", html, js, enter="dots", bg="paper")

# --- S7 oui, ton tartare
i = 7
yolk = ink(ellipse(540, 760, 60, 52), YEL, 6) + f'<circle cx="520" cy="742" r="14" fill="#FFF6C8"/>'
plate_ = ink(ellipse(540, 820, 300, 120), PAPER, 7) + ink(ellipse(540, 800, 200, 85), MEAT2, 6)
grains = "".join(f'<circle cx="{540+dx}" cy="{800+dy}" r="7" fill="{MEAT}"/>' for dx, dy in [(-120, 10), (-80, -30), (-30, 40), (60, -40), (110, 20), (0, -50), (-150, -10), (150, -20)])
html = f"""{ROUGH}<div class="cam" id="s7-cam">{hud("s7", "PIÈCE À CONVICTION")}
<svg class="abs"><g id="s7-p">{plate_}{grains}{yolk}</g></svg>
{stamp("s7-st", "TON TARTARE", 230, 380, -6, size=86)}</div>{flash("s7-fl")}"""
js = f"""{hud_js("s7", 1.5)}
tl.fromTo("#s7-p",{{y:600}},{{y:0,duration:0.35,ease:"back.out(1.6)"}},0.02);
{slam("s7-st", L(W("tartare"),i), cam="s7-cam", flash="s7-fl")}
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.08,duration:1.4,ease:"none"}},0);
"""
v.scene("s7", html, js, enter="cut", bg="halo")

# --- S8 c'est pire
i = 8
html = f"""{hud("s8", "ALERTE")}
{headline("s8-h", "C'EST PIRE", 320, 120, color=RED, shadow=YEL, align="center", left=110, width=800)}
{mascot("facepalm", "s8-m")}"""
js = f"""{hud_js("s8", 1.5)}
tl.fromTo("#s8-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.03);
{pop("s8-h", L(W("c'est",20),i)-0.1, 0.03)}
tl.to("#s8-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("pire",20),i):.2f});
"""
v.scene("s8", html, js, enter="dots", bg="deep")

# --- S9 anneaux qui sortent tout seuls
i = 9
rings = "".join(f'<g class="s9-r"><rect x="{170+k*74}" y="700" width="70" height="{60+k*4}" rx="10" fill="{WORM}" stroke="{INK}" stroke-width="5"/>'
                f'<path d="M{190+k*74} {715} V{745+k*4}" stroke="{WORM2}" stroke-width="5"/></g>' for k in range(10))
html = f"""{ROUGH}<div class="cam" id="s9-cam">{hud("s9", "FAIT 2")}
{headline("s9-h", "FAIT|D'ANNEAUX", 290, 96)}
<svg class="abs">{rings}</svg>
<div class="note" id="s9-n" style="left:160px;top:880px;transform:rotate(-2deg);opacity:0">mûrs = ils <b>sortent seuls</b></div>
{stamp("s9-st", "PAR TES FESSES", 150, 560, -7, size=72)}</div>{flash("s9-fl")}"""
tf = L(W("fesses"), i)
js = f"""{hud_js("s9", 4)}
{pop("s9-h", 0.05, 0.03)}
tl.fromTo(".s9-r",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:0.25,stagger:0.05,ease:"back.out(2)"}},{L(W("d'anneaux"),i)-0.2:.2f});
tl.fromTo("#s9-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("mûrs"),i)-0.1:.2f});
tl.to(".s9-r:nth-child(n+7)",{{x:420,y:260,rotation:40,duration:0.6,stagger:0.08,ease:"power2.in"}},{L(W("sortent"),i):.2f});
tl.to(".s9-r",{{x:"+=6",duration:0.05,yoyo:true,repeat:9}},{L(W("sortent"),i)-0.3:.2f});
tl.to("#s9-h",{{opacity:0,duration:0.15}},{tf-0.25:.2f});
{slam("s9-st", tf, cam="s9-cam", flash="s9-fl")}
"""
v.scene("s9", html, js, enter="dots", bg="paper")

# --- S10 même pas aux toilettes
i = 10
wc = (ink("M420 640 L660 640 L660 760 L420 760 Z", PAPER, 6) + ink(f"M400 780 Q400 900 540 920 Q680 900 680 780 Z", PAPER, 6)
      + ink(ellipse(540, 780, 140, 34), SKY, 6) + ink("M480 920 L470 1010 L610 1010 L600 920 Z", PAPER, 6))
cross = f'<g id="s10-x" opacity="0"><path d="M360 600 L720 1030 M720 600 L360 1030" stroke="{RED}" stroke-width="22" stroke-linecap="round"/></g>'
html = f"""{ROUGH}<div class="cam" id="s10-cam">{hud("s10", "FAIT 2")}
{headline("s10-h", "MÊME PAS|AUX TOILETTES", 290, 84)}
<svg class="abs"><g id="s10-wc">{wc}</g>{cross}</svg></div>"""
js = f"""{hud_js("s10", 1.5)}
{pop("s10-h", 0.03, 0.02)}
tl.fromTo("#s10-wc",{{scale:0,svgOrigin:"540 820"}},{{scale:1,svgOrigin:"540 820",duration:0.3,ease:"back.out(2)"}},0.1);
tl.fromTo("#s10-x",{{opacity:0,scale:1.6,svgOrigin:"540 815"}},{{opacity:1,scale:1,svgOrigin:"540 815",duration:0.18,ease:"power4.in"}},{L(W("toilettes"),i):.2f});
tl.to("#s10-cam",{{x:12,duration:0.04,yoyo:true,repeat:5,ease:"none"}},{L(W("toilettes"),i)+0.1:.2f});
"""
v.scene("s10", html, js, enter="cut", bg="yel")

# --- S11 slip + imbécile
i = 11
slip = ink("M300 600 L780 600 L760 700 Q660 720 600 860 L480 860 Q420 720 320 700 Z", SKY, 7) + f'<path d="M300 630 H780" stroke="{INK}" stroke-width="6"/>'
bits = "".join(f'<g class="s11-b"><rect x="{x}" y="{y}" width="46" height="26" rx="8" fill="{WORM}" stroke="{INK}" stroke-width="4"/></g>' for x, y in [(420, 700), (560, 740), (500, 800), (640, 670)])
html = f"""{hud("s11", "TÉMOIN")}
<div class="note" id="s11-n" style="left:180px;top:290px;transform:rotate(-3deg)">« c'était une <b>peluche</b> »</div>
<svg class="abs"><g id="s11-s">{slip}{bits}</g></svg>
<div class="insult" id="s11-i" style="top:900px;opacity:0">IMBÉCILE</div>
{mascot("rigole", "s11-m", "left:860px;top:900px;height:440px")}"""
ti = L(W("imbécile"), i)
js = f"""{hud_js("s11", 3)}
tl.fromTo("#s11-s",{{y:-600}},{{y:0,duration:0.4,ease:"bounce.out"}},0.05);
tl.to(".s11-b",{{rotation:12,transformOrigin:"50% 50%",duration:0.12,yoyo:true,repeat:15,stagger:0.05}},0.4);
tl.fromTo("#s11-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("peluche"),i)-0.5:.2f});
tl.fromTo("#s11-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{L(W("croyais"),i):.2f});
tl.fromTo("#s11-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s11-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s11", html, js, enter="cut", bg="pink")

# --- S12 le dernier, personne y croit
i = 12
html = f"""{hud("s12", "PIÈCE FINALE", dark=True)}
{headline("s12-h", "PERSONNE|Y CROIT", 300, 110, color=YEL, shadow=PINK, align="center", left=110, width=800)}
{mascot("choque", "s12-m")}"""
js = f"""{hud_js("s12", 2)}
tl.fromTo("#s12-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
{pop("s12-h", L(W("personne",30),i)-0.1, 0.03)}
tl.to("#s12-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("croit"),i):.2f});
"""
v.scene("s12", html, js, enter="dots", bg="dark")

# --- S13 la tête reste, il repousse
i = 13
full = worm(200, 900, 820, 40, 1.2, 22, "s13s", 10, 32, head=True) + worm(200, 900, 820, 40, 1.2, 22, "s13n", 10, 32, head=False)
html = f"""{ROUGH}<div class="cam" id="s13-cam">{hud("s13", "FAIT 3")}
{headline("s13-h", "LA TÊTE RESTE…", 290, 86)}
<svg class="abs"><g id="s13-w">{full}</g>
<g id="s13-x" opacity="0"><path d="M300 700 L900 940 M900 700 L300 940" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g>
<circle id="s13-hl" cx="155" cy="790" r="70" fill="none" stroke="{RED}" stroke-width="8" stroke-dasharray="20 12" opacity="0"/></svg>
{stamp("s13-st", "IL REPOUSSE", 200, 500, -7, size=90)}
<div class="src">Source : Manuel MSD</div></div>{flash("s13-fl")}"""
tk = L(W("tue"), i); tt = L(W("tête"), i); tr = L(W("REPOUSSE"), i)
js = f"""{hud_js("s13", 4.5)}
{pop("s13-h", tt-0.3, 0.02)}
tl.fromTo("#s13-x",{{opacity:0,scale:1.5,svgOrigin:"600 820"}},{{opacity:1,scale:1,svgOrigin:"600 820",duration:0.2,ease:"power4.in"}},{tk:.2f});
tl.set(".s13n",{{opacity:0}},0);
tl.to(".s13s",{{opacity:0,y:120,duration:0.3,stagger:{{each:0.03,from:"end"}}}},{tk+0.4:.2f});
tl.to("#s13-x",{{opacity:0,duration:0.2}},{tt-0.1:.2f});
tl.to("#s13-hl",{{opacity:1,duration:0.15}},{tt:.2f});
tl.to("#s13-hl",{{scale:1.15,svgOrigin:"155 790",duration:0.2,yoyo:true,repeat:5}},{tt+0.15:.2f});
tl.fromTo(".s13n",{{opacity:0,scale:0.2}},{{opacity:1,scale:1,duration:0.12,stagger:{{each:0.035}},ease:"back.out(2)",immediateRender:false}},{tr-0.4:.2f});
tl.to("#s13-h",{{opacity:0,duration:0.15}},{tr-0.2:.2f});
{slam("s13-st", tr, cam="s13-cam", flash="s13-fl")}
tl.fromTo("#s13-cam",{{scale:1}},{{scale:1.07,duration:4.3,ease:"none"}},0);
"""
v.scene("s13", html, js, enter="dots", bg="halo")

# --- S14 rassure-toi : très rare en France
i = 14
fr = ink("M540 480 L700 540 L800 520 L860 620 L800 760 L860 880 L760 1000 L600 1010 L520 960 L380 1000 L300 920 L340 780 L240 660 L320 560 L440 560 Z", SKY, 7)
html = f"""{ROUGH}<div class="cam" id="s14-cam">{hud("s14", "RAPPORT")}
<svg class="abs"><g id="s14-f">{fr}</g></svg>
{stamp("s14-st", "TRÈS RARE", 290, 300, -6, size=96)}
<div class="note" id="s14-n" style="left:300px;top:960px;transform:rotate(-2deg);opacity:0">on <b>cuit</b> la viande</div>
<div class="src" style="top:1068px">Source : ANSES, Vidal</div></div>{flash("s14-fl")}"""
js = f"""{hud_js("s14", 3)}
tl.fromTo("#s14-f",{{scale:0,svgOrigin:"540 760"}},{{scale:1,svgOrigin:"540 760",duration:0.4,ease:"back.out(2)"}},0.05);
{slam("s14-st", L(W("rare"),i), cam="s14-cam", flash="s14-fl")}
tl.fromTo("#s14-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("cuit"),i)-0.2:.2f});
tl.fromTo("#s14-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s14", html, js, enter="cut", bg="paper")

# --- S15 CTA
i = 15
html = f"""{hud("s15", "TA RÉPONSE")}
{headline("s15-h", "LE TARTARE ?", 280, 92, align="center", left=110, width=800)}
<div class="note" id="s15-a" style="left:130px;top:450px;font:400 52px 'Bagel';background:{PINK}">1 = JE CONTINUE</div>
<div class="note" id="s15-b" style="left:430px;top:545px;font:400 52px 'Bagel';background:{SKY}">2 = J'ARRÊTE</div>
<div class="plate" id="s15-c" style="left:230px;top:670px">DIS-LE EN COMMENTAIRE ↓</div>
<img class="masc" id="s15-m" src="assets/mascot/pouce.png" style="top:780px;height:620px"/>"""
js = f"""{hud_js("s15", 4)}
tl.fromTo("#s15-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{pop("s15-h", 0.1, 0.03)}
tl.fromTo("#s15-a",{{scale:0,rotation:-8}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("un",40.8),i):.2f});
tl.fromTo("#s15-b",{{scale:0,rotation:8}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("deux",41.5),i):.2f});
tl.fromTo("#s15-c",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3}},{L(W("commentaire"),i):.2f});
"""
v.scene("s15", html, js, bg="paper")

v.write(insults=["gros", "teubé", "imbécile"])
json.dump({"f1": W("Il", 7), "f2": W("Il", 21.4), "f3": W("Si", 31.8), "pop": [W("VINGT-CINQ"), W("tartare"), W("fesses")],
           "reveal": W("REPOUSSE"), "cta": W("Alors")}, open("marks.json", "w"))
