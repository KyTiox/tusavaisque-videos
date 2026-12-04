#!/usr/bin/env python3
"""Top 3 des éboueurs de la nature (pourquoi on ne voit pas de cadavres), style Mid-century Cartoon."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_mc import *

v = Video(STYLE, words="words_tight.json", tail=1.5)
W, L = v.W, v.L
v.bounds([("Des", 2), ("Voici", 6), ("Numéro", 8.8), ("Elles", 10.3), ("Une", 12.7), ("Elles", 15), ("Numéro", 18.8), ("Des", 20.6),
          ("lui", 22.5), ("Ensuite", 25), ("Mais", 28.9), ("Numéro", 30.1), ("Ils", 32), ("Et", 35.4), ("Toi", 39.9), ("Alors", 42.8)])
B = v.B
BARK = "#7A5A3E"; LEAF = "#6E8F4A"; LEAF2 = "#9AB063"; FLY = "#3E5C6B"; WING = "#DCEFF5"; BEET = "#2B2420"; BAND = "#E8873A"
MOUSE = "#A89A8C"; VUL = "#4A3A30"; VULH = "#D98C7A"; ROT = "#8FA14A"; MEAT = "#B5553F"; EGG = "#FFF7E0"


def tree(x, base, h=420, s=1.0):
    trunk = toon(f"M{x-22*s} {base} L{x-14*s} {base-h*0.55} L{x+14*s} {base-h*0.55} L{x+22*s} {base} Z", BARK, 5)
    crown = toon(ellipse(x, base - h * 0.7, 120 * s, 150 * s), LEAF, 5) + toon(ellipse(x - 40 * s, base - h * 0.78, 60 * s, 60 * s), LEAF2, 4)
    return trunk + crown


def dead_bird(cx, cy, s=1.0):
    body = toon(ellipse(cx, cy, 70 * s, 42 * s), CORAL, 5)
    head = toon(ellipse(cx + 70 * s, cy - 20 * s, 32 * s, 30 * s), CORAL, 5)
    beak = toon(f"M{cx+98*s} {cy-24*s} L{cx+130*s} {cy-14*s} L{cx+98*s} {cy-6*s} Z", MUSTARD, 4)
    eye = f'<path d="M{cx+64*s} {cy-30*s} l{12*s} {12*s} M{cx+76*s} {cy-30*s} l{-12*s} {12*s}" stroke="{INK}" stroke-width="{5*s:.0f}" stroke-linecap="round"/>'
    legs = f'<path d="M{cx-10*s} {cy-38*s} v{-40*s} M{cx+20*s} {cy-38*s} v{-40*s}" stroke="{INK}" stroke-width="{5*s:.0f}" stroke-linecap="round"/>'
    return f'<g transform="rotate(180 {cx} {cy})">{""}</g>' + legs + body + head + beak + eye


def fly(cx, cy, s=1.0, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<g{c}><ellipse cx="{cx-14*s}" cy="{cy-26*s}" rx="{22*s}" ry="{14*s}" fill="{WING}" stroke="{INK}" stroke-width="{3*s:.0f}" opacity=".9"/>'
            f'<ellipse cx="{cx+14*s}" cy="{cy-26*s}" rx="{22*s}" ry="{14*s}" fill="{WING}" stroke="{INK}" stroke-width="{3*s:.0f}" opacity=".9"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{26*s}" ry="{18*s}" fill="{FLY}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
            f'<circle cx="{cx+22*s}" cy="{cy-4*s}" r="{12*s}" fill="{RED}" stroke="{INK}" stroke-width="{3*s:.0f}"/></g>')


def beetle(cx, cy, s=1.0, cls="", rot=0):
    c = f' class="{cls}"' if cls else ""
    legs = "".join(f'<path d="M{cx+dx*s} {cy} l{-30*s if dx<0 else 30*s} {d*40*s}" stroke="{INK}" stroke-width="{5*s:.0f}"/>' for dx in (-20, 0, 20) for d in (-1, 1))
    body = toon(ellipse(cx, cy, 70 * s, 44 * s), BEET, 5)
    bands = (f'<path d="M{cx-40*s} {cy-38*s} Q{cx-50*s} {cy} {cx-40*s} {cy+38*s}" stroke="{BAND}" stroke-width="{16*s:.0f}" fill="none"/>'
             f'<path d="M{cx+5*s} {cy-42*s} Q{cx-5*s} {cy} {cx+5*s} {cy+42*s}" stroke="{BAND}" stroke-width="{16*s:.0f}" fill="none"/>')
    head = toon(ellipse(cx + 78 * s, cy, 22 * s, 20 * s), BEET, 4)
    ant = f'<path d="M{cx+92*s} {cy-10*s} q{20*s} {-20*s} {34*s} {-16*s} M{cx+92*s} {cy+10*s} q{20*s} {20*s} {34*s} {16*s}" stroke="{INK}" stroke-width="{4*s:.0f}" fill="none"/>'
    eyes = f'<circle cx="{cx+84*s}" cy="{cy-7*s}" r="{6*s}" fill="{PAPER}"/><circle cx="{cx+84*s}" cy="{cy+7*s}" r="{6*s}" fill="{PAPER}"/>'
    return f'<g{c} transform="rotate({rot} {cx} {cy})">{legs}{body}{bands}{head}{ant}{eyes}</g>'


def mouse(cx, cy, s=1.0, bald=False):
    col = "#E9B9A8" if bald else MOUSE
    tail = f'<path d="M{cx-90*s} {cy+10*s} q{-60*s} {10*s} {-80*s} {-40*s}" stroke="{INK}" stroke-width="{5*s:.0f}" fill="none" stroke-linecap="round"/>'
    body = toon(ellipse(cx, cy, 95 * s, 55 * s), col, 5)
    head = toon(ellipse(cx + 95 * s, cy - 10 * s, 45 * s, 36 * s), col, 5)
    ear = toon(ellipse(cx + 80 * s, cy - 50 * s, 22 * s, 22 * s), "#E9B9A8", 4)
    eye = f'<path d="M{cx+100*s} {cy-24*s} l{12*s} {12*s} M{cx+112*s} {cy-24*s} l{-12*s} {12*s}" stroke="{INK}" stroke-width="{4*s:.0f}" stroke-linecap="round"/>'
    return tail + body + ear + head + eye


def vulture(cx, cy, s=1.0, eat=False):
    wing = toon(f"M{cx-40*s} {cy-60*s} Q{cx-260*s} {cy-120*s} {cx-300*s} {cy+40*s} Q{cx-160*s} {cy+20*s} {cx-40*s} {cy+60*s} Z", VUL, 6)
    body = toon(ellipse(cx, cy + 20 * s, 120 * s, 150 * s), VUL, 6)
    ruff = toon(ellipse(cx + 20 * s, cy - 120 * s, 90 * s, 40 * s), PAPER, 5)
    if eat:
        neck = toon(f"M{cx+40*s} {cy-120*s} Q{cx+150*s} {cy-80*s} {cx+170*s} {cy+60*s} L{cx+200*s} {cy+60*s} Q{cx+180*s} {cy-120*s} {cx+60*s} {cy-150*s} Z", VULH, 5)
        hx, hy = cx + 190 * s, cy + 90 * s
    else:
        neck = toon(f"M{cx+10*s} {cy-130*s} Q{cx+10*s} {cy-240*s} {cx+40*s} {cy-270*s} L{cx+70*s} {cy-260*s} Q{cx+50*s} {cy-220*s} {cx+50*s} {cy-130*s} Z", VULH, 5)
        hx, hy = cx + 60 * s, cy - 290 * s
    head = toon(ellipse(hx, hy, 46 * s, 40 * s), VULH, 5)
    beak = toon(f"M{hx+36*s} {hy-14*s} Q{hx+100*s} {hy-10*s} {hx+92*s} {hy+30*s} Q{hx+70*s} {hy+10*s} {hx+36*s} {hy+14*s} Z", "#E8D9B8", 4)
    eye = f'<circle cx="{hx+10*s}" cy="{hy-10*s}" r="{10*s}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/><circle cx="{hx+13*s}" cy="{hy-10*s}" r="{5*s}" fill="{INK}"/>'
    legs = f'<path d="M{cx-30*s} {cy+160*s} v{50*s} M{cx+30*s} {cy+160*s} v{50*s}" stroke="{INK}" stroke-width="{8*s:.0f}" stroke-linecap="round"/>'
    return legs + wing + body + ruff + neck + head + beak + eye


def stink(x, y, n=3, cls="stk"):
    return "".join(f'<path class="{cls}" d="M{x+k*50} {y} q-24 -40 0 -80 q24 -40 0 -80" stroke="{ROT}" stroke-width="10" fill="none" stroke-linecap="round"/>' for k in range(n))


def bact(cx, cy, r, cls="bac"):
    return f'<g class="{cls}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.6}" fill="{ROT}" stroke="{INK}" stroke-width="4"/><circle cx="{cx-r*0.3}" cy="{cy}" r="{r*0.15}" fill="{INK}"/><circle cx="{cx+r*0.3}" cy="{cy}" r="{r*0.15}" fill="{INK}"/></g>'


TT = f"color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;"

# --- S0 couverture
html = f"""<div class="cam" id="s0-cam">
<div class="kick" style="top:290px;{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" style="top:380px;font-size:60px;left:40px;width:1000px;{plate(PAPER)}">POURQUOI LA NATURE<br>N'EST PAS REMPLIE<br>DE CADAVRES ?</div>
<svg class="abs">{tree(190, 1180, 520, 0.9)}{tree(890, 1180, 560, 0.95)}
{burst(540, 960, 200, 165, 18, SAND, 'id="s0-b"')}<g id="s0-d">{dead_bird(500, 1010, 1.2)}</g>
{medallion(860, 840, 80, "TOP 3", RED, PAPER, 44)}{star4(130,700,22)}{star4(960,640,18)}</svg></div>"""
js = f"""
tl.to("#s0-b",{{rotation:15,svgOrigin:"540 960",duration:2.5,ease:"none"}},0);
tl.to(".med",{{scale:1.08,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none", bg="olive")

# --- S1 forêt sans cadavre
i = 1
html = f"""<div class="cam" id="s1-cam">
<div class="ttl" id="s1-t" style="top:290px;font-size:82px;{plate(PAPER)}">ILS MEURENT<br>TOUT LE TEMPS…</div>
<svg class="abs"><g id="s1-tr">{tree(200, 1180, 480, 0.85)}{tree(540, 1180, 600, 1.05)}{tree(880, 1180, 500, 0.9)}</g></svg>
<div class="tag" id="s1-a" style="left:250px;top:1050px;transform:rotate(-3deg);font:400 50px 'Alfa'">0 <b>CADAVRE</b> ?</div></div>"""
js = f"""
tl.fromTo("#s1-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.1);
tl.fromTo("#s1-tr g",{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:0.35,stagger:0.05,ease:"back.out(2)"}},0.15);
tl.fromTo("#s1-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("cadavre"),i)-0.1:.2f});
tl.fromTo("#s1-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s1", html, js, enter="wipe", bg="turq")

# --- S2 mascotte : top 3, le n°1 est dégueu
i = 2
html = f"""<div class="kick" style="top:290px;font-size:66px">le n°1 est…</div>
<div class="ttl" id="s2-t" style="top:380px;font-size:120px;{TT}{plate(PAPER,8,8)}">DÉGUEU</div>
{mascot("montre", "s2-m")}"""
js = f"""
tl.fromTo("#s2-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.05);
tl.to("#s2-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s2-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("DÉGUEU"),i):.2f});
"""
v.scene("s2", html, js, bg=("mustard", 1180, 1000))

# --- S3 N°3 les mouches
i = 3
html = f"""<div class="cam" id="s3-cam"><div class="cnt">TOP 3</div>
<svg class="abs">{medallion(540, 560, 150, "N°3", INK, PAPER, 110)}<g id="s3-f">{fly(540, 880, 3.2)}</g></svg>
<div class="ttl" id="s3-t" style="top:1010px;font-size:92px;{plate(PAPER)}">LES MOUCHES</div></div>"""
js = f"""
tl.fromTo("#s3-cam .med",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:0.4,ease:"back.out(2)"}},0.05);
tl.fromTo("#s3-f",{{y:400,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"back.out(2)"}},{L(W("mouches"),i)-0.3:.2f});
tl.to("#s3-f ellipse:nth-child(-n+2)",{{scaleY:0.4,transformOrigin:"50% 100%",duration:0.04,yoyo:true,repeat:15}},{L(W("mouches"),i):.2f});
tl.fromTo("#s3-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("mouches"),i):.2f});
"""
v.scene("s3", html, js, enter="wipe", bg=("powder", 1180, 560))

# --- S4 elles arrivent en quelques minutes
i = 4
flies = "".join(fly(x, y, 1.0, "s4-fl") for x, y in [(160, 420), (920, 470), (240, 640), (860, 700), (520, 380), (700, 560)])
clock = (f'<circle cx="800" cy="420" r="0" fill="none"/>')
html = f"""<div class="cam" id="s4-cam">
<svg class="abs">{tree(140, 1180, 420, 0.7)}<g id="s4-d">{dead_bird(540, 1080, 1.1)}</g>{flies}</svg>
<div class="ttl" id="s4-t" style="top:290px;font-size:84px;{plate(PAPER)}">EN QUELQUES</div>
<div class="ttl" id="s4-m" style="top:400px;font-size:130px;{TT}{plate(PAPER,8,8)};opacity:0">MINUTES</div></div>"""
tm = L(W("MINUTES"), i)
js = f"""
tl.fromTo("#s4-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},{L(W("arrivent"),i)-0.3:.2f});
tl.to(".s4-fl",{{x:function(k){{return [380,-380,300,-320,20,-160][k]}},y:function(k){{return [620,570,420,360,660,480][k]}},scale:0.8,duration:1.2,stagger:0.08,ease:"power2.in"}},{L(W("sentent"),i)-0.2:.2f});
tl.fromTo("#s4-m",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tm:.2f});
tl.to("#s4-cam",{{x:10,duration:0.04,yoyo:true,repeat:5}},{tm+0.1:.2f});
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.06,duration:2.5,ease:"none"}},0);
"""
v.scene("s4", html, js, enter="wipe", bg=("sand", 1180))

# --- S5 1 à 3 h : déjà pondu
i = 5
eggs = "".join(f'<ellipse class="s5-e" cx="{x}" cy="{y}" rx="12" ry="20" fill="{EGG}" stroke="{INK}" stroke-width="3" transform="rotate({r} {x} {y})"/>'
               for x, y, r in [(500, 760, -20), (525, 755, 10), (550, 765, -5), (600, 730, 20), (620, 740, -10), (460, 790, 5), (640, 760, 15)])
html = f"""<div class="cam" id="s5-cam"><div class="cnt">N°3</div>
<div class="ttl" id="s5-t" style="top:290px;font-size:92px;color:{CORAL};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,7,7)}"><span id="s5-n">0</span> À 3 H</div>
<svg class="abs"><g id="s5-d">{dead_bird(540, 820, 1.6)}</g>{eggs}{fly(820, 620, 1.3)}</svg>
<div class="tag" id="s5-a" style="left:300px;top:960px;transform:rotate(-3deg)">★ déjà <b>pondu</b> dessus</div>
<div class="src">Source : Nature Education</div></div>"""
js = f"""
tl.fromTo("#s5-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.05);
{counter("s5", "s5-n", 1, 0.2, 0.1)}
tl.fromTo(".s5-e",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.2,stagger:0.08,ease:"back.out(3)"}},{L(W("pondu"),i)-0.4:.2f});
tl.fromTo("#s5-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("pondu"),i):.2f});
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.07,duration:2.4,ease:"none"}},0);
"""
v.scene("s5", html, js, bg="coral")

# --- S6 le sel dans ton placard + crétin
i = 6
plac = (toon("M620 620 L980 620 L980 1000 L620 1000 Z", SAND, 6) + toon("M640 790 L960 790", "none", 5)
        + toon("M660 700 L720 700 L720 780 L660 780 Z", POWDER, 4) + toon("M760 720 L820 720 L820 780 L760 780 Z", CORAL, 4)
        + toon("M860 690 L920 690 L920 780 L860 780 Z", OLIVE, 4) + toon("M680 880 L760 880 L760 980 L680 980 Z", MUSTARD, 4))
q = f'<text id="s6-q" x="820" y="940" font-family="Alfa" font-size="110" fill="{RED}" stroke="{INK}" stroke-width="4">?</text>'
html = f"""<div class="kick" style="top:290px;font-size:62px">et toi, le sel…</div>
<div class="insult" id="s6-i" style="top:420px;opacity:0">CRÉTIN</div>
{mascot("moqueur", "s6-m", "left:330px")}<svg class="abs"><g id="s6-p">{plac}{q}</g></svg>"""
ti = L(W("crétin"), i)
js = f"""
tl.fromTo("#s6-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s6-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:7,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s6-p",{{x:500}},{{x:0,duration:0.35,ease:"back.out(1.6)"}},{L(W("sel"),i)-0.4:.2f});
tl.fromTo("#s6-q",{{scale:0,svgOrigin:"850 900"}},{{scale:1,svgOrigin:"850 900",duration:0.3,ease:"back.out(3)"}},{L(W("placard"),i):.2f});
tl.fromTo("#s6-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s6-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s6", html, js, enter="wipe", bg=("plum", 1180, 1000))

# --- S7 N°2 les nécrophores
i = 7
html = f"""<div class="cam" id="s7-cam"><div class="cnt">TOP 3</div>
<svg class="abs">{medallion(540, 560, 150, "N°2", INK, PAPER, 110)}<g id="s7-b">{beetle(500, 880, 2.0)}</g></svg>
<div class="ttl" id="s7-t" style="top:1020px;font-size:68px;white-space:nowrap;left:40px;width:1000px;{plate(PAPER)}">LES NÉCROPHORES</div></div>"""
js = f"""
tl.fromTo("#s7-cam .med",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:0.4,ease:"back.out(2)"}},0.05);
tl.fromTo("#s7-b",{{x:-800}},{{x:0,duration:0.45,ease:"power3.out"}},0.3);
tl.fromTo("#s7-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("nécrophores"),i):.2f});
"""
v.scene("s7", html, js, enter="wipe", bg=("turq", 1180, 560))

# --- S8 des scarabées qui enterrent une souris
i = 8
html = f"""<div class="cam" id="s8-cam">
<div class="ttl" id="s8-t" style="top:290px;font-size:96px;{TT}{plate(PAPER,7,7)}">ILS L'ENTERRENT</div>
<svg class="abs"><clipPath id="s8-cp"><rect x="0" y="0" width="1080" height="1000"/></clipPath>
<g clip-path="url(#s8-cp)"><g id="s8-m">{mouse(520, 930, 1.6)}</g></g>
<rect x="0" y="1000" width="1080" height="120" fill="{BARK}"/><path d="M0 1000 H1080" stroke="{INK}" stroke-width="6"/>
<g id="s8-b1">{beetle(260, 1040, 0.8, rot=-20)}</g><g id="s8-b2">{beetle(800, 1050, 0.8, rot=200)}</g></svg></div>"""
te = L(W("ENTERRENT"), i)
js = f"""
tl.fromTo("#s8-t",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{te:.2f});
tl.to("#s8-b1,#s8-b2",{{y:-8,duration:0.08,yoyo:true,repeat:13}},0.1);
tl.to("#s8-m",{{y:200,duration:1.4,ease:"power1.in"}},{te-0.1:.2f});
tl.to("#s8-m",{{x:6,duration:0.06,yoyo:true,repeat:21}},{te-0.1:.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.06,duration:2,ease:"none"}},0);
"""
v.scene("s8", html, js, enter="wipe", bg=("sand", 1000))

# --- S9 poils arrachés + antibactérien
i = 9
tube = toon("M720 520 L900 470 L930 560 L750 610 Z", PAPER, 5) + toon("M900 470 L960 455 L985 545 L930 560 Z", RED, 5)
hairs = "".join(f'<path class="s9-h" d="M{x} {y} l{dx} -30" stroke="{MOUSE}" stroke-width="8" stroke-linecap="round"/>' for x, y, dx in [(420, 760, -10), (480, 740, 5), (540, 735, -5), (600, 745, 10), (650, 760, 0), (380, 790, -15)])
html = f"""<div class="cam" id="s9-cam"><div class="cnt">N°2</div>
<svg class="abs"><g id="s9-ms">{mouse(500, 830, 1.5, bald=True)}</g>{hairs}<g transform="translate(-40 200)"><g id="s9-tb">{tube}</g></g>
<g id="s9-goo" opacity="0">{toon(ellipse(500, 830, 170, 100), "rgba(124,195,188,.55)", 4)}</g></svg>
<div class="ttl" id="s9-t" style="top:290px;font-size:84px;{plate(PAPER)}">POILS ARRACHÉS</div>
<div class="tag" id="s9-a" style="left:200px;top:990px;transform:rotate(-3deg);font:400 46px 'Alfa'">+ <b>ANTIBACTÉRIEN</b></div>
<div class="src" style="top:1080px">Source : Université de Cambridge</div></div>"""
js = f"""
tl.fromTo("#s9-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.05);
tl.to(".s9-h",{{y:-500,x:function(k){{return (k-3)*90}},rotation:200,opacity:0,duration:0.6,stagger:0.05,ease:"power2.in"}},{L(W("arrachent"),i):.2f});
tl.fromTo("#s9-tb",{{x:400,rotation:30,svgOrigin:"850 520"}},{{x:0,rotation:0,svgOrigin:"850 520",duration:0.4,ease:"back.out(2)"}},{L(W("tartinent"),i)-0.3:.2f});
tl.to("#s9-goo",{{opacity:1,duration:0.3}},{L(W("tartinent"),i)+0.1:.2f});
tl.fromTo("#s9-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("d'antibactérien"),i):.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.06,duration:2.6,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="wipe", bg="powder")

# --- S10 ils nourrissent leurs bébés en recrachant
i = 10
larvae = "".join(f'<g class="s10-l">{toon(ellipse(x, 900, 46, 30), EGG, 4)}<path d="M{x-20} 880 v40 M{x} 875 v50 M{x+20} 880 v40" stroke="{SAND}" stroke-width="4"/>'
                 f'<circle cx="{x+40}" cy="888" r="12" fill="{INK}"/></g>' for x in (300, 470, 640))
drop = f'<g id="s10-dr"><circle cx="760" cy="790" r="16" fill="{MEAT}" stroke="{INK}" stroke-width="4"/></g>'
html = f"""<div class="cam" id="s10-cam"><div class="cnt">N°2</div>
<div class="ttl" id="s10-t" style="top:290px;font-size:80px;{plate(PAPER)}">LEURS BÉBÉS</div>
<svg class="abs">{larvae}<g id="s10-b">{beetle(820, 760, 1.2, rot=200)}</g>{drop}</svg>
<div class="tag" id="s10-a" style="left:200px;top:1000px;transform:rotate(2deg)">★ viande <b>recrachée</b> dans la bouche</div></div>"""
tr = L(W("recrachant"), i)
js = f"""
tl.fromTo(".s10-l",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,stagger:0.12,ease:"back.out(3)"}},{L(W("pondent"),i):.2f});
tl.fromTo("#s10-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("bébés"),i)-0.2:.2f});
tl.fromTo("#s10-b",{{x:400}},{{x:0,duration:0.4,ease:"power2.out"}},{L(W("nourrissent"),i)-0.2:.2f});
tl.fromTo("#s10-dr",{{x:0,y:0,scale:0,svgOrigin:"760 790"}},{{x:-120,y:90,scale:1,svgOrigin:"760 790",duration:0.5,ease:"power2.in"}},{tr:.2f});
tl.to(".s10-l",{{scaleY:1.15,transformOrigin:"50% 100%",duration:0.12,yoyo:true,repeat:9,stagger:0.05}},{tr-0.2:.2f});
tl.fromTo("#s10-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tr+0.2:.2f});
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.06,duration:3.8,ease:"none"}},0);
"""
v.scene("s10", html, js, enter="wipe", bg="olive")

# --- S11 c'est pire
i = 11
html = f"""<div class="ttl" id="s11-t" style="top:330px;font-size:120px;{TT}{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque", "s11-m")}"""
js = f"""
tl.to(".rays",{{rotation:25,svgOrigin:"540 1000",duration:1.4,ease:"none"}},0);
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.03);
tl.fromTo("#s11-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",28.9),i):.2f});
"""
v.scene("s11", html, js, enter="wipe", bg=("coral", 1180, 1000))

# --- S12 N°1 les vautours
i = 12
html = f"""<div class="cam" id="s12-cam"><div class="cnt">TOP 3</div>
<svg class="abs">{medallion(220, 600, 100, "N°1", RED, PAPER, 76)}<g id="s12-v">{vulture(560, 820, 1.25)}</g></svg>
<div class="ttl" id="s12-t" style="top:280px;font-size:96px;white-space:nowrap;left:40px;width:1000px;{plate(PAPER)}">LES VAUTOURS</div></div>"""
tv = L(W("vautours"), i)
js = f"""
tl.to(".rays",{{rotation:20,svgOrigin:"540 760",duration:2,ease:"none"}},0);
tl.fromTo("#s12-cam .med",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:0.4,ease:"back.out(2)"}},0.05);
tl.fromTo("#s12-v",{{y:900}},{{y:0,duration:0.4,ease:"back.out(1.5)"}},{tv-0.4:.2f});
tl.fromTo("#s12-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tv:.2f});
tl.to("#s12-cam",{{x:12,duration:0.04,yoyo:true,repeat:7}},{tv+0.1:.2f});
"""
v.scene("s12", html, js, enter="wipe", bg=("mustard", 1180, 760))

# --- S13 viande pourrie pleine de bactéries
i = 13
carc = toon("M620 1000 Q640 900 760 890 Q880 880 940 960 L960 1010 Z", MEAT, 6) + toon("M700 960 L700 900 M760 960 L760 890 M820 960 L820 895", "none", 8)
bacs = "".join(bact(x, y, r, "s13-bc") for x, y, r in [(170, 560, 34), (330, 480, 26), (880, 520, 30), (760, 640, 22), (200, 760, 26), (930, 760, 28)])
skull = toon(ellipse(0, 0, 40, 36), PAPER, 4) + f'<circle cx="-14" cy="-4" r="9" fill="{INK}"/><circle cx="14" cy="-4" r="9" fill="{INK}"/>'
html = f"""<div class="cam" id="s13-cam"><div class="cnt">N°1</div>
<svg class="abs"><g id="s13-v">{vulture(330, 860, 0.95, eat=True)}</g>{carc}{stink(700, 860)}{bacs}</svg>
<div class="ttl" id="s13-t" style="top:290px;font-size:110px;color:{OLIVE};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">POURRIE</div>
<div class="tag" id="s13-a" style="left:250px;top:1020px;transform:rotate(-2deg)">☠ de quoi <b>tuer un humain</b></div></div>"""
js = f"""
tl.fromTo("#s13-v",{{x:-600}},{{x:0,duration:0.4,ease:"power3.out"}},0.05);
tl.to("#s13-v",{{rotation:4,svgOrigin:"330 1060",duration:0.15,yoyo:true,repeat:11}},0.5);
tl.fromTo(".stk",{{opacity:0,y:30}},{{opacity:1,y:-20,duration:0.5,stagger:0.12,yoyo:true,repeat:3}},0.4);
tl.fromTo("#s13-t",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("POURRIE"),i):.2f});
tl.fromTo(".s13-bc",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.25,stagger:0.07,ease:"back.out(3)"}},{L(W("bactéries"),i)-0.2:.2f});
tl.to(".s13-bc",{{rotation:20,transformOrigin:"50% 50%",duration:0.2,yoyo:true,repeat:5}},{L(W("bactéries"),i)+0.4:.2f});
tl.fromTo("#s13-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("tuer"),i)-0.1:.2f});
tl.fromTo("#s13-cam",{{scale:1}},{{scale:1.06,duration:3.3,ease:"none"}},0);
"""
v.scene("s13", html, js, enter="wipe", bg=("sand", 1100))

# --- S14 estomac acide, même l'ADN ne ressort pas
i = 14
stom = toon("M360 520 Q300 520 300 620 Q300 840 480 900 Q700 960 760 800 Q800 680 700 640 Q600 620 600 540 Q600 470 540 470 Q480 470 470 520 Z", "#E59A8C", 7)
acid = f'<clipPath id="s14-cp"><path d="M360 520 Q300 520 300 620 Q300 840 480 900 Q700 960 760 800 Q800 680 700 640 Q600 620 600 540 Q600 470 540 470 Q480 470 470 520 Z"/></clipPath><g clip-path="url(#s14-cp)"><rect id="s14-ac" x="280" y="700" width="520" height="300" fill="#B8D65A" opacity=".85"/></g>'
helix = "".join(f'<g class="s14-dn"><circle cx="{760+int(40*math.sin(k*0.9))}" cy="{460+k*34}" r="10" fill="{CORAL}" stroke="{INK}" stroke-width="3"/>'
                f'<circle cx="{760-int(40*math.sin(k*0.9))}" cy="{460+k*34}" r="10" fill="{TURQ}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M{760+int(40*math.sin(k*0.9))} {460+k*34} H{760-int(40*math.sin(k*0.9))}" stroke="{INK}" stroke-width="4"/></g>' for k in range(9))
bub = "".join(f'<circle class="s14-bu" cx="{x}" cy="880" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>' for x, r in [(400, 14), (480, 10), (560, 16), (640, 12)])
html = f"""<div class="cam" id="s14-cam"><div class="cnt">N°1</div>
<div class="ttl" id="s14-t" style="top:290px;font-size:76px;{plate(PAPER)}">ULTRA ACIDE</div>
<svg class="abs">{stom}{acid}{bub}<g id="s14-h">{helix}</g></svg>
<div class="ttl" id="s14-d" style="top:960px;font-size:62px;white-space:nowrap;left:40px;width:940px;{TT}{plate(PAPER,6,6)};opacity:0">MÊME L'ADN Y PASSE</div>
<div class="src" style="top:1080px">Source : Nature Communications (2014)</div></div>{""}"""
td = L(W("l'ADN"), i)
js = f"""
tl.fromTo("#s14-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},{L(W("estomac"),i)-0.3:.2f});
tl.fromTo("#s14-ac",{{y:200}},{{y:-80,duration:1.2,ease:"power1.out"}},{L(W("acide"),i)-0.4:.2f});
tl.fromTo(".s14-bu",{{y:0,opacity:1}},{{y:-200,opacity:0,duration:0.8,stagger:0.15,repeat:2}},{L(W("acide"),i):.2f});
tl.fromTo("#s14-h",{{x:0,y:0}},{{x:-220,y:220,duration:0.5,ease:"power2.in"}},{td-0.4:.2f});
tl.to(".s14-dn",{{opacity:0,scale:0.2,transformOrigin:"50% 50%",duration:0.25,stagger:0.05}},{td+0.1:.2f});
tl.fromTo("#s14-d",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{td:.2f});
tl.fromTo("#s14-cam",{{scale:1}},{{scale:1.06,duration:4.4,ease:"none"}},0);
"""
v.scene("s14", html, js, enter="wipe", bg="turq")

# --- S15 kebab tiède + boloss
i = 15
keb = (toon("M330 600 Q540 520 750 600 L700 760 Q540 800 380 760 Z", "#E9C88C", 6) + toon("M380 640 Q540 600 700 640 L680 700 Q540 730 400 700 Z", MEAT, 5)
       + toon("M420 620 l30 -30 M520 600 l10 -40 M620 610 l30 -30", "none", 6))
therm = toon("M820 520 L860 520 L860 760 L820 760 Z", PAPER, 5) + toon(ellipse(840, 790, 34, 34), RED, 5) + f'<rect id="s15-mq" x="830" y="680" width="20" height="90" fill="{RED}"/>'
html = f"""<div class="kick" style="top:290px;font-size:66px">toi, un kebab tiède…</div>
<svg class="abs"><g id="s15-k">{keb}</g>{therm}</svg>
<div class="insult" id="s15-i" style="top:820px;left:20px;width:760px;opacity:0">BOLOSS</div>
{mascot("rigole", "s15-m", "left:860px;top:880px;height:460px")}"""
ti = L(W("boloss"), i)
js = f"""
tl.fromTo("#s15-k",{{y:-600}},{{y:0,duration:0.4,ease:"bounce.out"}},0.05);
tl.fromTo("#s15-mq",{{scaleY:1,svgOrigin:"840 770"}},{{scaleY:0.5,svgOrigin:"840 770",duration:0.5}},{L(W("tiède"),i)-0.2:.2f});
tl.to("#s15-k",{{rotation:-4,svgOrigin:"540 700",duration:0.08,yoyo:true,repeat:9}},{L(W("malade"),i)-0.2:.2f});
tl.fromTo("#s15-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{L(W("malade"),i)-0.3:.2f});
tl.fromTo("#s15-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s15-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s15", html, js, enter="wipe", bg=("olive", 1180, 1000))

# --- S16 CTA
i = 16
html = f"""<div class="ttl" id="s16-t" style="top:290px;font-size:72px;{plate(PAPER)}">LE PLUS DÉGUEU ?</div>
<div class="tag" id="s16-a" style="left:110px;top:420px;font:400 44px 'Alfa';padding:16px 24px;background:{POWDER}">1 MOUCHES</div>
<div class="tag" id="s16-b" style="left:560px;top:420px;font:400 44px 'Alfa';padding:16px 24px;background:{TURQ}">2 SCARABÉES</div>
<div class="tag" id="s16-c" style="left:330px;top:540px;font:400 44px 'Alfa';padding:16px 24px;background:{CORAL}">3 VAUTOURS</div>
<div class="kick" id="s16-d" style="top:660px;font-size:56px">en commentaire ↓</div>
<img class="masc" id="s16-m" src="assets/mascot/hausse.png" style="top:770px;height:600px"/>"""
js = f"""
tl.fromTo("#s16-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s16-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s16-a",{{scale:0,rotation:-6}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("un",43.9),i):.2f});
tl.fromTo("#s16-b",{{scale:0,rotation:6}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("deux",44.4),i):.2f});
tl.fromTo("#s16-c",{{scale:0,rotation:-4}},{{scale:1,rotation:-2,duration:0.3,ease:"back.out(3)"}},{L(W("trois",44.8),i):.2f});
tl.fromTo("#s16-d",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
"""
v.scene("s16", html, js, bg=("turq", 1180, 1000))

v.write(insults=["crétin", "boloss"])
json.dump({"f1": W("Numéro", 8.8), "f2": W("Numéro", 18.8), "f3": W("Numéro", 30.1), "pop": [W("MINUTES"), W("ENTERRENT"), W("l'ADN")],
           "reveal": W("vautours"), "cta": W("Alors")}, open("marks.json", "w"))
