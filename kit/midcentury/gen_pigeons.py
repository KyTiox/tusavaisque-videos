#!/usr/bin/env python3
"""Pourquoi on ne voit jamais de bébés pigeons, style Mid-century Cartoon."""
import sys, math, json
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter
from style_mc import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds(["Et", ("Fait", 4), ("Sous", 7), "Exactement", ("Fait", 13), ("Et", 16.5), "Donc", ("Le", 23), "Mais",
          ("Fait", 28), ("Du", 31.8), ("Un", 36), "Alors"])
B = v.B
GREY = "#9AA0A8"; DGREY = "#6E747C"; BEAK = "#3B3330"; FEET = "#E07A6A"; YELLOW = "#F2D36B"; ORANGE = "#F08A2C"


def pigeon(cx, cy, s=1.0, idp="pg", eye=ORANGE, flip=False, extra=""):
    """pigeon géométrique de profil, tête à droite"""
    f = -1 if flip else 1
    X = lambda dx: cx + f * dx * s
    Y = lambda dy: cy + dy * s
    body = f"M{X(-150)} {Y(10)} C{X(-120)} {Y(-90)} {X(60)} {Y(-110)} {X(110)} {Y(-40)} C{X(140)} {Y(20)} {X(80)} {Y(90)} {X(-30)} {Y(85)} C{X(-110)} {Y(80)} {X(-170)} {Y(50)} {X(-150)} {Y(10)} Z"
    tail = f"M{X(-140)} {Y(20)} L{X(-260)} {Y(-10)} L{X(-250)} {Y(50)} Z"
    wing = f"M{X(-110)} {Y(-10)} C{X(-60)} {Y(-70)} {X(40)} {Y(-60)} {X(60)} {Y(10)} C{X(0)} {Y(40)} {X(-80)} {Y(40)} {X(-110)} {Y(-10)} Z"
    neck = f"M{X(60)} {Y(-50)} C{X(70)} {Y(-110)} {X(110)} {Y(-140)} {X(140)} {Y(-130)} L{X(150)} {Y(-40)} Z"
    head = ellipse(X(150), Y(-150), 52 * s, 48 * s)
    beak = f"M{X(195)} {Y(-160)} L{X(245)} {Y(-145)} L{X(195)} {Y(-135)} Z"
    legs = (f'<path d="M{X(0)} {Y(85)} L{X(-10)} {Y(150)} M{X(40)} {Y(80)} L{X(45)} {Y(150)}" stroke="{FEET}" stroke-width="{10*s:.0f}" stroke-linecap="round"/>'
            f'<path d="M{X(-35)} {Y(150)} L{X(15)} {Y(150)} M{X(25)} {Y(150)} L{X(75)} {Y(150)}" stroke="{FEET}" stroke-width="{9*s:.0f}" stroke-linecap="round"/>')
    eyeg = (f'<g class="{idp}-eye"><circle cx="{X(165)}" cy="{Y(-160)}" r="{14*s:.0f}" fill="{eye}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
            f'<circle cx="{X(168)}" cy="{Y(-160)}" r="{6*s:.0f}" fill="{INK}"/></g>')
    return (f'<g id="{idp}" {extra}>{legs}{toon(tail, DGREY, 5*s)}{toon(body, GREY, 5*s)}{toon(wing, DGREY, 4*s)}'
            f'{toon(neck, TURQ, 4*s)}<path d="{neck}" fill="{PLUM}" opacity=".45"/>{toon(head, GREY, 5*s)}{toon(beak, BEAK, 4*s)}'
            f'<path d="M{X(185)} {Y(-168)} q{8*f*s} -10 {16*f*s} 0" stroke="#F4F1EA" stroke-width="{8*s:.0f}" fill="none" stroke-linecap="round"/>{eyeg}</g>')


def squab(cx, cy, s=1.0, idp="sq"):
    """pigeonneau : boule jaune duveteuse, gros bec, yeux mi-clos"""
    fluff = "".join(f'<path d="M{cx+(70*math.cos(a))*s:.0f} {cy+(60*math.sin(a))*s:.0f} l{12*math.cos(a)*s:.0f} {12*math.sin(a)*s:.0f}" stroke="{INK}" stroke-width="{4*s:.0f}" stroke-linecap="round"/>'
                    for a in [k * math.pi / 7 for k in range(14)])
    return (f'<g id="{idp}">{fluff}{toon(ellipse(cx, cy, 72*s, 62*s), YELLOW, 5*s)}{toon(ellipse(cx+40*s, cy-55*s, 40*s, 36*s), YELLOW, 5*s)}'
            f'{toon(f"M{cx+70*s} {cy-62*s} L{cx+125*s} {cy-50*s} L{cx+70*s} {cy-35*s} Z", BEAK, 4*s)}'
            f'<path d="M{cx+38*s} {cy-62*s} q10 6 20 0" stroke="{INK}" stroke-width="{5*s:.0f}" fill="none" stroke-linecap="round"/></g>')


def nest(cx, cy, s=1.0):
    twigs = "".join(f'<path d="M{cx-110*s+k*22*s} {cy+(k%3)*8*s} l{60*s} {-10*s+(k%2)*20*s}" stroke="#8A5A3A" stroke-width="{7*s:.0f}" stroke-linecap="round"/>' for k in range(9))
    return toon(f"M{cx-130*s} {cy-10*s} Q{cx} {cy+90*s} {cx+130*s} {cy-10*s} Z", "#B07A4F", 5 * s) + twigs


def building(x, y, w, h, c=SAND):
    wins = "".join(f'<rect x="{x+30+c2*90}" y="{y+40+r*120}" width="50" height="70" fill="{POWDER}" stroke="{INK}" stroke-width="4"/>'
                   for r in range(int((h - 60) // 120)) for c2 in range(int((w - 40) // 90)))
    return toon(f"M{x} {y} L{x+w} {y} L{x+w} {y+h} L{x} {y+h} Z", c, 6, dash="999 1") + wins


# --- S0 couverture
i = 0
html = f"""<div class="cam" id="s0-cam">
<div class="kick" style="top:290px;{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" style="top:380px;font-size:82px;{plate(PAPER)}">T'AS JAMAIS VU<br>UN BÉBÉ PIGEON</div>
<svg class="abs">{burst(540, 860, 330, 280, 18, SAND, 'id="s0-b" style="transform-origin:540px 860px"')}
{pigeon(500, 900, 1.15, "s0p")}{medallion(820, 650, 80, "?", fill=RED, fs=110)}
{star4(180,700,26)}{star4(880,980,22)}</svg></div>"""
js = f"""
tl.to("#s0-b",{{rotation:15,svgOrigin:"540 860",duration:3,ease:"none"}},0);
tl.to("#s0p",{{y:-8,duration:0.25,yoyo:true,repeat:7,ease:"sine.inOut"}},0.35);
tl.to(".med",{{rotation:12,transformOrigin:"820px 650px",duration:0.3,yoyo:true,repeat:5}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none", bg="mustard")

# --- S1 mascotte : personne y croit
i = 1
html = f"""<div class="kick" style="top:300px;font-size:70px">et le dernier fait…</div>
<div class="ttl" id="s1-t" style="top:390px;{plate(PAPER)}">PERSONNE<br>Y CROIT</div>
{mascot("moqueur", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("personne"),i)-0.1:.2f});
"""
v.scene("s1", html, js, bg=("turq", 1180, 1000))

# --- S2 fait 1 : cachés là où tu regardes jamais
i = 2
html = f"""<div class="cam" id="s2-cam"><div class="cnt">FAIT 1/3</div>
<div class="ttl" id="s2-t" style="top:290px;font-size:78px;{plate(PAPER)}">NID CACHÉ<br>TOUT EN HAUT</div>
<svg class="abs">{building(120, 520, 420, 640)}{building(600, 470, 360, 690, CORAL)}
<g id="s2-n">{toon("M600 600 L960 600 L960 630 L600 630 Z", INK, 3)}{nest(800, 595, 0.55)}{squab(790, 560, 0.45, "s2s")}</g>
<g id="s2-eye" transform="translate(330 880)">{toon(ellipse(0, 0, 90, 55), PAPER, 6)}<circle cx="0" cy="0" r="30" fill="{INK}"/>
<path d="M-110 70 L110 -70" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g></svg></div>"""
js = f"""
tl.fromTo("#s2-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.12);
tl.fromTo("#s2-n",{{scale:0,svgOrigin:"800 600"}},{{scale:1,svgOrigin:"800 600",duration:0.35,ease:"back.out(2.5)"}},{L(W("nid",5),i):.2f});
tl.fromTo("#s2-eye",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,transformOrigin:"50% 50%",duration:0.3,ease:"back.out(3)"}},{L(W("regardes"),i):.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:3.5,ease:"none"}},0);
"""
v.scene("s2", html, js, bg="powder")

# --- S3 sous les ponts, corniches, trous
i = 3
bridge = (toon("M60 760 Q540 520 1020 760 L1020 820 L60 820 Z", "#B07A4F", 6, dash="999 1")
          + "".join(toon(f"M{x} 820 L{x+60} 820 L{x+60} 1100 L{x} 1100 Z", "#C99A6E", 5) for x in (180, 510, 840)))
html = f"""<div class="cam" id="s3-cam">
<svg class="abs">{bridge}<g id="s3-n">{nest(540, 830, 0.5)}{squab(530, 800, 0.4, "s3s")}</g></svg>
<div class="tag" id="s3-a" style="left:130px;top:330px;transform:rotate(-4deg)">★ sous les <b>ponts</b></div>
<div class="tag" id="s3-b" style="left:430px;top:430px;transform:rotate(3deg)">★ les <b>corniches</b></div>
<div class="tag" id="s3-c" style="left:200px;top:930px;transform:rotate(-2deg)">★ les <b>trous</b> d'immeubles</div></div>"""
js = f"""
tl.fromTo("#s3-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("ponts"),i):.2f});
tl.fromTo("#s3-b",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("corniches"),i):.2f});
tl.fromTo("#s3-c",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("trous"),i):.2f});
tl.fromTo("#s3-n",{{y:200,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"back.out(2)"}},0.2);
tl.fromTo("#s3-cam",{{scale:1.08}},{{scale:1,duration:3,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="wipe", bg="sand")

# --- S4 ancêtres : pigeon des falaises
i = 4
cliff = toon("M560 1180 L600 900 L660 820 L640 700 L720 560 L860 520 L1100 500 L1100 1180 Z", "#B8A48A", 7, dash="999 1")
html = f"""<div class="cam" id="s4-cam">
<div class="kick" style="top:290px;font-size:66px">comme leurs ancêtres</div>
<div class="ttl" id="s4-t" style="top:370px;font-size:86px;{plate(PAPER)}">PIGEONS<br>DES FALAISES</div>
<svg class="abs">{cliff}<g transform="translate(0 0)">{pigeon(800, 430, 0.55, "s4p", flip=True)}</g>
<g id="s4-w">{''.join(f'<path d="M{x} {y} q30 -18 60 0" stroke="{PAPER}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y in [(80, 1000), (180, 1080), (300, 1030)])}</g>
{medallion(260, 760, 80, "≈", fill=TURQ, fs=110)}</svg></div>"""
js = f"""
tl.fromTo("#s4-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("falaises"),i)-0.3:.2f});
tl.fromTo("#s4p",{{x:300,y:-200}},{{x:0,y:0,duration:0.6,ease:"power2.out"}},0.1);
tl.fromTo(".med",{{scale:0,svgOrigin:"260 760"}},{{scale:1,svgOrigin:"260 760",duration:0.3,ease:"back.out(3)"}},0.5);
tl.to("#s4-w",{{x:40,duration:2,ease:"sine.inOut"}},0);
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s4", html, js, enter="wipe", bg=("powder", 1180, 700))

# --- S5 fait 2 : 5 semaines au nid
i = 5
html = f"""<div class="cam" id="s5-cam"><div class="cnt">FAIT 2/3</div>
<div class="ttl" style="top:290px;font-size:80px;{plate(PAPER)}">PLANQUÉ AU NID</div>
<svg class="abs">{nest(540, 900, 1.3)}{squab(530, 820, 1.25, "s5s")}</svg>
<div class="ttl" id="s5-n" style="top:430px;font-size:170px;color:{CORAL};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}"><span id="s5-c">0</span></div>
<div class="tag" id="s5-tag" style="left:330px;top:630px;font:400 52px 'Alfa'">SEMAINES</div>
<div class="src">Source : Audubon, Live Science (3 à 6 semaines)</div></div>"""
t5 = L(W("CINQ"), i)
js = f"""
{counter("s5", "s5-c", 5, 0.6, max(0.2, t5-0.4))}
tl.fromTo("#s5-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{t5+0.2:.2f});
tl.to("#s5s",{{y:-10,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},0.3);
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.06,duration:3.6,ease:"none"}},0);
"""
v.scene("s5", html, js, bg="coral")

# --- S6 il sort à taille adulte
i = 6
html = f"""<div class="cam" id="s6-cam">
<div class="ttl" id="s6-t" style="top:290px;font-size:78px;{plate(PAPER)}">IL SORT<br>TAILLE ADULTE</div>
<svg class="abs"><g id="s6-a">{pigeon(330, 860, 0.85, "s6a")}</g><g id="s6-b">{pigeon(780, 860, 0.85, "s6b", eye=GREY)}</g>
<text id="s6-eq" x="560" y="840" text-anchor="middle" font-family="Alfa" font-size="140" fill="{INK}">=</text></svg>
<div class="tag" style="left:140px;top:1040px">papa</div><div class="tag" style="left:640px;top:1040px">le « bébé »</div></div>"""
js = f"""
tl.fromTo("#s6-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.1);
tl.fromTo("#s6-b",{{scale:0.3,svgOrigin:"780 1000"}},{{scale:1,svgOrigin:"780 1000",duration:0.6,ease:"back.out(1.6)"}},{L(W("taille"),i)-0.3:.2f});
tl.fromTo("#s6-eq",{{scale:0,svgOrigin:"560 800"}},{{scale:1,svgOrigin:"560 800",duration:0.25,ease:"back.out(3)"}},{L(W("adulte"),i):.2f});
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="wipe", bg="olive")

# --- S7 insulte gros teubé
i = 7
html = f"""<div class="kick" style="top:290px;font-size:66px">tu l'as déjà croisé…</div>
<div class="ttl" id="s7-t" style="top:370px;font-size:96px;{plate(PAPER)}">RIEN REMARQUÉ</div>
<div class="insult" id="s7-i" style="top:500px;opacity:0">GROS TEUBÉ</div>
{mascot("blase", "s7-m")}"""
ti = L(W("gros"), i)
js = f"""
tl.fromTo("#s7-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s7-m",{{rotation:2,duration:0.4,yoyo:true,repeat:3,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s7-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("rien"),i)-0.1:.2f});
tl.fromTo("#s7-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s7-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s7", html, js, enter="wipe", bg=("mustard", 1180, 1000))

# --- S8 l'indice : les yeux gris -> orange
i = 8
html = f"""<div class="cam" id="s8-cam">
<div class="kick" style="top:400px;left:600px;width:400px;font-size:56px;display:none">le seul indice</div>
<div class="ttl" style="top:390px;font-size:100px;{plate(PAPER)}">SES YEUX</div>
<svg class="abs"><g transform="translate(-1067 -344) scale(2.3)">{pigeon(560, 640, 1.0, "s8p", eye=GREY)}</g>
<circle id="s8-ring" cx="575" cy="0" r="0"/></svg>
<div class="tag" id="s8-a" style="left:150px;top:300px;transform:rotate(-3deg)">★ jeune : <b style="color:#6E747C">gris</b></div>
<div class="tag" id="s8-b" style="left:520px;top:960px;opacity:0;transform:rotate(3deg)">★ adulte : <b style="color:{ORANGE}">orange</b></div>
<div class="src" style="top:1075px">Source : Popular Science</div></div>"""
to = L(W("l'orange"), i)
js = f"""
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.08,duration:3.8,ease:"none"}},0);
tl.fromTo("#s8-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("gris"),i):.2f});
tl.to(".s8p-eye circle:first-child",{{attr:{{fill:"{ORANGE}"}},duration:0.4}},{to-0.4:.2f});
tl.fromTo("#s8-b",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{to:.2f});
"""
v.scene("s8", html, js, bg="sand")

# --- S9 mais attends c'est pire
i = 9
html = f"""<div class="ttl" id="s9-t" style="top:330px;font-size:120px;color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque", "s9-m")}"""
js = f"""
tl.to(".rays",{{rotation:25,transformOrigin:"540px 1000px",duration:2,ease:"none"}},0);
tl.fromTo("#s9-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s9-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",27),i):.2f});
"""
v.scene("s9", html, js, enter="wipe", bg=("coral", 1180, 1000))

# --- S10 fait 3 : le bébé boit du lait
i = 10
bottle = (toon("M500 620 L580 620 L580 680 L620 720 L620 1000 L460 1000 L460 720 L500 680 Z", PAPER, 6)
          + toon("M515 560 L565 560 L575 620 L505 620 Z", CORAL, 5)
          + "".join(f'<path d="M470 {y} H520" stroke="{INK}" stroke-width="4"/>' for y in (780, 840, 900, 960)))
html = f"""<div class="cam" id="s10-cam"><div class="cnt">FAIT 3/3</div>
<div class="ttl" style="top:290px;font-size:80px;{plate(PAPER)}">LE BÉBÉ BOIT…</div>
<svg class="abs">{burst(540, 820, 300, 250, 16, PAPER, 'id="s10-bu" style="transform-origin:540px 820px"')}
<g id="s10-bo">{bottle}</g>{squab(760, 960, 0.8, "s10s")}</svg>
<div class="ttl" id="s10-l" style="top:420px;font-size:150px;color:{PAPER};-webkit-text-stroke:6px {INK};paint-order:stroke fill;{plate(CORAL,9,9)};opacity:0">DU LAIT</div></div>"""
tl_ = L(W("LAIT"), i)
js = f"""
tl.fromTo("#s10-bo",{{y:400}},{{y:0,duration:0.4,ease:"back.out(1.8)"}},{max(0.3, tl_-1.2):.2f});
tl.fromTo("#s10-bu",{{scale:0,svgOrigin:"540 820"}},{{scale:1,rotation:20,svgOrigin:"540 820",duration:0.4,ease:"back.out(2)"}},{tl_-0.2:.2f});
tl.fromTo("#s10-l",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tl_:.2f});
tl.to("#s10-cam",{{x:-12,duration:0.05,yoyo:true,repeat:5}},{tl_+0.15:.2f});
"""
v.scene("s10", html, js, bg="powder")

# --- S11 lait de jabot, même le papa
i = 11
mous = f'<path d="M{745} {770} q28 22 56 0 q28 22 56 0" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
html = f"""<div class="cam" id="s11-cam">
<div class="kick" style="top:290px;font-size:64px">fabriqué dans la gorge</div>
<div class="ttl" style="top:370px;font-size:86px;{plate(PAPER)}">LAIT DE JABOT</div>
<svg class="abs"><g id="s11-p">{pigeon(560, 900, 1.1, "s11p")}</g>
<circle id="s11-j" cx="650" cy="840" r="60" fill="{PAPER}" stroke="{RED}" stroke-width="8" stroke-dasharray="20 12"/>
<g id="s11-mu" opacity="0">{mous}</g>
{burst(830, 560, 120, 92, 12, MUSTARD, 'id="s11-bp" style="transform-origin:830px 560px;opacity:0"')}
<text id="s11-pt" x="830" y="585" text-anchor="middle" font-family="Alfa" font-size="56" fill="{INK}" opacity="0">PAPA</text></svg>
<div class="tag" id="s11-tag" style="left:130px;top:980px;opacity:0">★ le mâle <b>aussi</b> en produit</div>
<div class="src" style="top:1075px">Sources : Smithsonian, Audubon</div></div>"""
tp = L(W("PAPA"), i)
js = f"""
tl.fromTo("#s11-j",{{scale:0,svgOrigin:"650 840"}},{{scale:1,svgOrigin:"650 840",duration:0.3,ease:"back.out(3)"}},{L(W("gorge"),i):.2f});
tl.to("#s11-j",{{rotation:180,svgOrigin:"650 840",duration:3,ease:"none"}},{L(W("gorge"),i)+0.3:.2f});
tl.to("#s11-mu",{{opacity:1,duration:0.1}},{tp:.2f});
tl.fromTo("#s11-bp,#s11-pt",{{scale:0,opacity:1,svgOrigin:"830 560"}},{{scale:1,opacity:1,svgOrigin:"830 560",duration:0.25,ease:"back.out(3)"}},{tp:.2f});
tl.fromTo("#s11-tag",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{tp+0.4:.2f});
tl.to("#s11-cam",{{x:-12,duration:0.05,yoyo:true,repeat:5}},{tp+0.05:.2f});
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.05,duration:4,ease:"none"}},0);
"""
v.scene("s11", html, js, enter="wipe", bg="turq")

# --- S12 insulte abruti (pâtes)
i = 12
pot = (toon("M640 820 L880 820 L860 1020 L660 1020 Z", "#8A8F96", 6) + toon("M620 800 L900 800 L900 830 L620 830 Z", INK, 3)
       + "".join(f'<path d="M{x} 800 q10 -60 -5 -110" stroke="{PAPER}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (700, 760, 820)))
html = f"""<div class="kick" style="top:290px;font-size:66px">un pigeon qui allaite…</div>
<div class="ttl" id="s12-t" style="top:370px;font-size:92px;{plate(PAPER)}">ET TOI LES PÂTES</div>
<div class="insult" id="s12-i" style="top:500px;opacity:0">ABRUTI</div>
{mascot("moqueur", "s12-m", "left:400px")}<svg class="abs"><g id="s12-pot">{pot}</g></svg>"""
ti = L(W("d'abruti"), i)
js = f"""
tl.fromTo("#s12-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.fromTo("#s12-pot",{{scale:0,svgOrigin:"760 920"}},{{scale:1,svgOrigin:"760 920",duration:0.35,ease:"back.out(2.5)"}},{L(W("pâtes"),i)-0.4:.2f});
tl.fromTo("#s12-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("toi",37),i):.2f});
tl.fromTo("#s12-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s12-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s12", html, js, enter="wipe", bg=("plum", 1180, 1000))

# --- S13 CTA
i = 13
html = f"""<div class="ttl" id="s13-t" style="top:290px;font-size:70px;{plate(PAPER)}">T'AS DÉJÀ VU<br>UN BÉBÉ PIGEON ?</div>
<div class="tag" id="s13-oui" style="left:150px;top:560px;font:400 96px 'Alfa';padding:18px 46px;background:{CORAL}">OUI</div>
<div class="tag" id="s13-non" style="left:560px;top:560px;font:400 96px 'Alfa';padding:18px 46px;background:{POWDER}">NON</div>
<div class="kick" id="s13-c" style="top:750px;font-size:60px">en commentaire ↓</div>
<img class="masc" id="s13-m" src="assets/mascot/pouce.png" style="top:860px;height:600px"/>"""
js = f"""
tl.fromTo("#s13-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s13-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s13-oui",{{scale:0,rotation:-10}},{{scale:1,rotation:-4,duration:0.3,ease:"back.out(3)"}},{L(W("oui",40),i):.2f});
tl.fromTo("#s13-non",{{scale:0,rotation:10}},{{scale:1,rotation:4,duration:0.3,ease:"back.out(3)"}},{L(W("non",40),i):.2f});
tl.fromTo("#s13-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire",40),i):.2f});
tl.to("#s13-oui,#s13-non",{{y:-10,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{L(W("non",40),i)+0.3:.2f});
"""
v.scene("s13", html, js, bg=("turq", 1180, 1000))

v.write(insults=["gros", "teubé", "d'abruti"])
json.dump({"f1": W("Fait"), "f2": W("Fait", 13), "f3": W("Fait", 28), "pop": [W("CINQ"), W("LAIT")],
           "reveal": W("PAPA"), "cta": W("Alors")}, open("marks.json", "w"))
