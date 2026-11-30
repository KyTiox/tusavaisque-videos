#!/usr/bin/env python3
"""Pourquoi le lion ne t'attaque pas dans la jeep, style Mid-century Cartoon."""
import sys, math, json
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_mc import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds(["Mais", ("Fait", 6), ("Un", 10.5), ("Il", 14), ("Fait", 17), "Certains", ("Mais", 26.5), ("Fait", 28),
          ("tu", 31.8), "Donc", "Alors"])
B = v.B
MANE = "#C9792E"; FUR = "#E8B865"; JEEP = "#7E8A4A"; SKIN = "#E9B48C"


def lion(cx, cy, s=1.0, idp="li", mood="calm"):
    mane = toon(burst_pts(cx, cy, 150 * s, 118 * s, 16), MANE, 6 * s, dash="999 1")
    face = toon(ellipse(cx, cy + 10 * s, 98 * s, 92 * s), FUR, 5 * s)
    ears = toon(ellipse(cx - 80 * s, cy - 70 * s, 26 * s, 24 * s), FUR, 4 * s) + toon(ellipse(cx + 80 * s, cy - 70 * s, 26 * s, 24 * s), FUR, 4 * s)
    if mood == "sleep":
        eyes = (f'<path d="M{cx-50*s} {cy-5*s} q18 14 36 0 M{cx+14*s} {cy-5*s} q18 14 36 0" stroke="{INK}" stroke-width="{6*s:.0f}" fill="none" stroke-linecap="round"/>')
    else:
        r = 15 if mood == "wide" else 11
        eyes = (f'<g class="{idp}-eyes"><circle cx="{cx-34*s}" cy="{cy-8*s}" r="{r*s:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
                f'<circle cx="{cx+34*s}" cy="{cy-8*s}" r="{r*s:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="{4*s:.0f}"/>'
                f'<circle cx="{cx-32*s}" cy="{cy-6*s}" r="{6*s:.0f}" fill="{INK}"/><circle cx="{cx+36*s}" cy="{cy-6*s}" r="{6*s:.0f}" fill="{INK}"/></g>')
    muzzle = toon(ellipse(cx, cy + 45 * s, 52 * s, 36 * s), PAPER, 4 * s)
    nose = f'<path d="M{cx-18*s} {cy+22*s} L{cx+18*s} {cy+22*s} L{cx} {cy+40*s} Z" fill="{INK}"/>'
    mouth = f'<path d="M{cx} {cy+40*s} L{cx} {cy+55*s} M{cx-20*s} {cy+62*s} Q{cx} {cy+52*s} {cx+20*s} {cy+62*s}" stroke="{INK}" stroke-width="{4*s:.0f}" fill="none" stroke-linecap="round"/>'
    return f'<g id="{idp}">{mane}{ears}{face}{muzzle}{nose}{mouth}{eyes}</g>'


def jeep(x, y, s=1.0, idp="jp", heads=3, stand=False, blob=False):
    """jeep de safari de profil, ouverte, avec des têtes de passagers"""
    X = lambda d: x + d * s
    Y = lambda d: y + d * s
    hs = ""
    for k in range(heads):
        hx = X(-120 + k * 110)
        if stand and k == 1:
            hs += (f'<g id="{idp}-st">' + toon(f"M{hx-30*s} {Y(-60)} L{hx+30*s} {Y(-60)} L{hx+30*s} {Y(-230)} L{hx-30*s} {Y(-230)} Z", CORAL, 4 * s)
                   + toon(ellipse(hx, Y(-275), 38 * s, 40 * s), SKIN, 4 * s)
                   + f'<path d="M{hx+30*s} {Y(-200)} L{hx+90*s} {Y(-260)}" stroke="{INK}" stroke-width="{12*s:.0f}" stroke-linecap="round"/>'
                   + toon(f"M{hx+80*s} {Y(-300)} L{hx+115*s} {Y(-300)} L{hx+115*s} {Y(-250)} L{hx+80*s} {Y(-250)} Z", INK, 3 * s) + '</g>')
        else:
            hs += toon(ellipse(hx, Y(-95), 34 * s, 36 * s), SKIN, 4 * s)
    body = toon(f"M{X(-260)} {Y(-60)} L{X(200)} {Y(-60)} L{X(260)} {Y(-10)} L{X(260)} {Y(70)} L{X(-260)} {Y(70)} Z", JEEP, 6 * s)
    frame = f'<path d="M{X(-240)} {Y(-60)} L{X(-240)} {Y(-180)} L{X(160)} {Y(-180)} L{X(190)} {Y(-60)}" stroke="{INK}" stroke-width="{8*s:.0f}" fill="none" stroke-linejoin="round"/>'
    wheels = "".join(toon(ellipse(X(wx), Y(75), 52 * s, 52 * s), INK, 4 * s) + f'<circle cx="{X(wx)}" cy="{Y(75)}" r="{20*s:.0f}" fill="{SAND}"/>' for wx in (-160, 160))
    bl = ""
    if blob:
        bl = f'<path id="{idp}-blob" d="M{X(-290)} {Y(140)} L{X(-290)} {Y(-150)} Q{X(-200)} {Y(-220)} {X(-10)} {Y(-210)} Q{X(170)} {Y(-210)} {X(230)} {Y(-90)} L{X(300)} {Y(-20)} L{X(300)} {Y(140)} Z" fill="{RED}" opacity=".0" stroke="{RED}" stroke-width="{10*s:.0f}" stroke-dasharray="30 18"/>'
    return f'<g id="{idp}">{hs}{body}{frame}{wheels}{bl}</g>'


def grass(y=1180, n=14):
    return "".join(f'<path d="M{40+k*75} {y} l12 -50 l10 50 l14 -40 l8 40" stroke="{INK}" stroke-width="5" fill="{OLIVE}" stroke-linejoin="round"/>' for k in range(n))


# --- S0 couverture
i = 0
html = f"""<div class="cam" id="s0-cam">
<div class="kick" style="top:290px;{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" style="top:380px;font-size:72px;{plate(PAPER)}">POURQUOI LE LION<br>T'ATTAQUE PAS<br>DANS LA JEEP ?</div>
<svg class="abs">{burst(540, 920, 250, 210, 18, SAND, 'id="s0-b"')}
<g id="s0-j">{jeep(400, 1050, 0.95, "s0j")}</g><g id="s0-l">{lion(820, 900, 0.85, "s0l")}</g>{star4(160,720,24)}{star4(900,680,20)}</svg></div>"""
js = f"""
tl.to("#s0-b",{{rotation:15,svgOrigin:"540 920",duration:3,ease:"none"}},0);
tl.to("#s0-j",{{y:-6,duration:0.2,yoyo:true,repeat:9,ease:"sine.inOut"}},0.35);
tl.to("#s0-l",{{rotation:-6,svgOrigin:"820 980",duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut"}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none", bg="mustard")

# --- S1 mascotte : le plus chelou
i = 1
html = f"""<div class="kick" style="top:300px;font-size:70px">d'abord, le plus chelou</div>
<div class="ttl" id="s1-t" style="top:390px;font-size:96px;{plate(PAPER)}">POURQUOI<br>IL T'ATTAQUE PAS</div>
{mascot("reflechit", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("pourquoi"),i)-0.1:.2f});
"""
v.scene("s1", html, js, bg=("turq", 1180, 1000))

# --- S2 fait 1 : un seul gros animal
i = 2
html = f"""<div class="cam" id="s2-cam"><div class="cnt">FAIT 1/3</div>
<div class="ttl" id="s2-t" style="top:290px;font-size:80px;{plate(PAPER)}">UN SEUL<br>GROS ANIMAL</div>
<svg class="abs">{grass()}<g>{jeep(540, 960, 1.2, "s2j", blob=True)}</g>
<g transform="translate(860 560) scale(0.5)">{toon(ellipse(0, 0, 100, 60), PAPER, 6)}{lion(0, 10, 0.5, "s2th")}</g>
<path d="M800 600 L740 660" stroke="{INK}" stroke-width="6"/></svg></div>"""
tu = L(W("UN", 9), i)
js = f"""
tl.fromTo("#s2-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.12);
tl.fromTo("#s2j-blob",{{opacity:0,strokeDashoffset:300}},{{opacity:0.55,strokeDashoffset:0,duration:0.5}},{tu-0.1:.2f});
tl.to("#s2j-blob",{{opacity:0.35,duration:0.3,yoyo:true,repeat:3}},{tu+0.5:.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s2", html, js, bg="sand")

# --- S3 ni proie ni danger
i = 3
gaz = (toon("M680 820 L860 820 L880 760 L920 720 L900 700 L860 740 L700 750 Z", FUR, 5)
       + "".join(f'<path d="M{x} 820 L{x} 930" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' for x in (700, 730, 830, 860))
       + f'<path d="M905 705 l20 -60 M895 700 l5 -60" stroke="{INK}" stroke-width="6"/>')
html = f"""<div class="cam" id="s3-cam">
<div class="ttl" id="s3-t" style="top:290px;font-size:68px;{plate(PAPER)}">UN TRUC ÉNORME</div>
<svg class="abs">{jeep(330, 930, 0.75, "s3j")}<g id="s3-g">{gaz}</g>
<g id="s3-x" opacity="0"><path d="M660 680 L940 960 M940 680 L660 960" stroke="{RED}" stroke-width="22" stroke-linecap="round"/></g></svg>
<div class="tag" id="s3-a" style="left:120px;top:420px;transform:rotate(-3deg)">★ qui ne <b>fuit</b> pas</div>
<div class="tag" id="s3-c" style="left:520px;top:1040px;transform:rotate(2deg)">★ <b>aucune</b> proie</div></div>"""
js = f"""
tl.fromTo("#s3-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s3-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("fuit"),i):.2f});
tl.fromTo("#s3-g",{{x:200,opacity:0}},{{x:0,opacity:1,duration:0.4}},{L(W("ressemble"),i)-0.2:.2f});
tl.fromTo("#s3-x",{{opacity:0,scale:2,svgOrigin:"800 820"}},{{opacity:1,scale:1,svgOrigin:"800 820",duration:0.2,ease:"power4.in"}},{L(W("aucune"),i):.2f});
tl.fromTo("#s3-c",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("aucune"),i)+0.1:.2f});
tl.fromTo("#s3-cam",{{scale:1.06}},{{scale:1,duration:3.5,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="wipe", bg="powder")

# --- S4 insulte boloss
i = 4
html = f"""<div class="kick" style="top:290px;font-size:66px">il te calcule même pas…</div>
<div class="ttl" id="s4-t" style="top:370px;font-size:72px;{plate(PAPER)}">TOI, À L'ARRIÈRE</div>
<div class="insult" id="s4-i" style="top:500px;opacity:0">BOLOSS</div>
{mascot("moqueur", "s4-m")}"""
ti = L(W("boloss"), i)
js = f"""
tl.fromTo("#s4-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s4-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s4-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("toi",15),i)-0.1:.2f});
tl.fromTo("#s4-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s4-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s4", html, js, enter="wipe", bg=("plum", 1180, 1000))

# --- S5 fait 2 : habitués depuis bébés
i = 5
html = f"""<div class="cam" id="s5-cam"><div class="cnt">FAIT 2/3</div>
<div class="ttl" id="s5-t" style="top:290px;font-size:78px;{plate(PAPER)}">HABITUÉS<br>DEPUIS BÉBÉS</div>
<svg class="abs">{grass()}<g id="s5-j">{jeep(380, 1000, 0.8, "s5j")}</g><g id="s5-c">{lion(760, 1060, 0.5, "s5c")}</g>
<g id="s5-tree">{toon("M960 1180 L960 980", "none", 16, dash="999 1")}{toon(ellipse(960, 930, 110, 60), OLIVE, 5)}</g></svg>
<div class="tag" id="s5-tag" style="left:560px;top:600px;transform:rotate(4deg);font:400 54px 'Alfa'">= DU DÉCOR</div></div>"""
js = f"""
tl.fromTo("#s5-t",{{x:700}},{{x:0,duration:0.3,ease:"steps(5)"}},0.1);
tl.fromTo("#s5-c",{{scale:0,svgOrigin:"760 1110"}},{{scale:1,svgOrigin:"760 1110",duration:0.4,ease:"back.out(2.5)"}},{L(W("bébés"),i)-0.3:.2f});
tl.fromTo("#s5-j",{{x:-500}},{{x:0,duration:0.6,ease:"power2.out"}},0.3);
tl.fromTo("#s5-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("décor"),i):.2f});
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
v.scene("s5", html, js, bg="mustard")

# --- S6 sieste à l'ombre de la jeep, 20 h
i = 6
shade = f'<ellipse cx="540" cy="1110" rx="330" ry="40" fill="{INK}" opacity=".25"/>'
html = f"""<div class="cam" id="s6-cam">
<div class="kick" style="top:290px;font-size:64px">sieste à l'ombre de la jeep</div>
<div class="ttl" id="s6-t" style="top:370px;font-size:170px;color:{CORAL};-webkit-text-stroke:6px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}"><span id="s6-n">0</span> H</div>
<svg class="abs">{shade}{jeep(540, 960, 1.0, "s6j", heads=3)}<g id="s6-l">{lion(820, 1080, 0.55, "s6l", mood="sleep")}</g>
<text id="s6-z" x="890" y="960" font-family="Alfa" font-size="70" fill="{INK}">Zzz</text></svg>
<div class="tag" style="left:330px;top:640px">★ <b>par jour</b></div>
<div class="src" style="top:240px">Source : Londolozi, Woburn Safari Park</div></div>"""
t20 = L(W("VINGT", 24), i)
js = f"""
{counter("s6", "s6-n", 20, 0.8, max(0.2, t20-0.6))}
tl.to("#s6-z",{{y:-40,opacity:0.2,duration:0.8,repeat:4,yoyo:true}},0);
tl.to("#s6-l",{{scaleY:1.04,svgOrigin:"820 1150",duration:0.6,repeat:6,yoyo:true,ease:"sine.inOut"}},0);
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.06,duration:5,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="wipe", bg="turq")

# --- S7 c'est pire
i = 7
html = f"""<div class="ttl" id="s7-t" style="top:330px;font-size:120px;color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque", "s7-m")}"""
js = f"""
tl.to(".rays",{{rotation:25,svgOrigin:"540 1000",duration:2,ease:"none"}},0);
tl.fromTo("#s7-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s7-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",27),i):.2f});
"""
v.scene("s7", html, js, enter="wipe", bg=("coral", 1180, 1000))

# --- S8 fait 3 : tu te lèves
i = 8
html = f"""<div class="cam" id="s8-cam"><div class="cnt">FAIT 3/3</div>
<div class="ttl" id="s8-t" style="top:290px;font-size:80px;{plate(PAPER)}">SI TU TE LÈVES…</div>
<svg class="abs">{grass()}{jeep(420, 1060, 0.95, "s8j", stand=True)}<g id="s8-l">{lion(850, 760, 0.6, "s8l", mood="wide")}</g></svg>
<div class="tag" id="s8-a" style="left:640px;top:960px;transform:rotate(3deg)">★ un <b>bras</b> dehors</div>
<div class="tag" id="s8-b" style="left:600px;top:1040px;transform:rotate(-2deg)">★ tu <b>descends</b></div></div>"""
js = f"""
tl.fromTo("#s8j-st",{{y:160}},{{y:0,duration:0.35,ease:"back.out(2)"}},{L(W("lèves",29),i):.2f});
tl.fromTo("#s8-a",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("bras"),i):.2f});
tl.fromTo("#s8-b",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("descends"),i):.2f});
tl.fromTo("#s8-l",{{x:200}},{{x:0,duration:0.8,ease:"power2.out"}},{L(W("lèves",29),i)+0.2:.2f});
tl.to(".s8l-eyes",{{scale:1.3,svgOrigin:"850 755",duration:0.2,yoyo:true,repeat:3}},{L(W("descends"),i):.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.07,duration:4,ease:"none"}},0);
"""
v.scene("s8", html, js, bg="sand")

# --- S9 silhouette cassée, proie possible
i = 9
person = (toon("M510 760 L570 760 L570 980 L510 980 Z", CORAL, 5) + toon(ellipse(540, 710, 42, 44), SKIN, 5)
          + f'<path d="M520 980 L510 1100 M560 980 L570 1100" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>')
target = "".join(f'<circle cx="540" cy="900" r="{r}" fill="none" stroke="{RED}" stroke-width="10"/>' for r in (230, 150))
html = f"""<div class="cam" id="s9-cam">
<div class="ttl" id="s9-t" style="top:290px;font-size:78px;{plate(PAPER)}">TU CASSES<br>LA SILHOUETTE</div>
<svg class="abs"><g id="s9-tg" opacity="0">{target}<path d="M540 640 V1160 M280 900 H800" stroke="{RED}" stroke-width="6"/></g>
<g id="s9-p">{person}</g><g id="s9-l">{lion(900, 1040, 0.5, "s9l", mood="wide")}</g></svg>
<div class="insult" id="s9-i" style="top:500px;font-size:110px;opacity:0">PROIE POSSIBLE</div></div>"""
tp = L(W("proie", 34), i)
js = f"""
tl.fromTo("#s9-t",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.1);
tl.fromTo("#s9-p",{{scale:1.6,svgOrigin:"540 1100"}},{{scale:1,svgOrigin:"540 1100",duration:0.5,ease:"power2.inOut"}},{L(W("petit"),i)-0.2:.2f});
tl.to("#s9-t",{{opacity:0,duration:0.1}},{tp-0.15:.2f});
tl.fromTo("#s9-tg",{{opacity:0,scale:2,svgOrigin:"540 900"}},{{opacity:1,scale:1,svgOrigin:"540 900",duration:0.25,ease:"power4.in"}},{tp:.2f});
tl.fromTo("#s9-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tp:.2f});
tl.to("#s9-cam",{{x:-12,duration:0.05,yoyo:true,repeat:5}},{tp+0.15:.2f});
"""
v.scene("s9", html, js, enter="wipe", bg=("plum", 1180, 900))

# --- S10 insulte gros con (téléphone)
i = 10
phone = toon("M700 760 L820 760 L820 980 L700 980 Z", INK, 5) + f'<rect x="715" y="780" width="90" height="170" fill="{POWDER}"/>'
html = f"""<div class="kick" style="top:290px;font-size:66px">reste assis et range ça…</div>
<div class="ttl" id="s10-t" style="top:370px;font-size:76px;{plate(PAPER)}">TON TÉLÉPHONE</div>
<div class="insult" id="s10-i" style="top:500px;opacity:0">GROS CON</div>
{mascot("blase", "s10-m", "left:420px")}<svg class="abs"><g id="s10-ph">{phone}</g></svg>"""
ti = L(W("gros", 37.5), i)
js = f"""
tl.fromTo("#s10-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.fromTo("#s10-ph",{{scale:0,rotation:-20,svgOrigin:"760 870"}},{{scale:1,rotation:10,svgOrigin:"760 870",duration:0.35,ease:"back.out(2.5)"}},{L(W("téléphone"),i)-0.3:.2f});
tl.fromTo("#s10-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("ranges"),i):.2f});
tl.fromTo("#s10-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s10-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s10", html, js, enter="wipe", bg=("olive", 1180, 1000))

# --- S11 CTA
i = 11
html = f"""<div class="ttl" id="s11-t" style="top:290px;font-size:66px;{plate(PAPER)}">TOI, DANS LA JEEP ?</div>
<div class="tag" id="s11-a" style="left:110px;top:430px;font:400 50px 'Alfa';padding:18px 30px;background:{POWDER}">1 · JE RESTE ASSIS</div>
<div class="tag" id="s11-b" style="left:110px;top:560px;font:400 50px 'Alfa';padding:18px 30px;background:{CORAL}">2 · JE SORS LA TÊTE</div>
<div class="kick" id="s11-c" style="top:700px;font-size:60px">en commentaire ↓</div>
<img class="masc" id="s11-m" src="assets/mascot/pouce.png" style="top:820px;height:600px"/>"""
js = f"""
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s11-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.12);
tl.fromTo("#s11-a",{{scale:0,rotation:-6}},{{scale:1,rotation:-2,duration:0.3,ease:"back.out(3)"}},{L(W("restes",39),i):.2f});
tl.fromTo("#s11-b",{{scale:0,rotation:6}},{{scale:1,rotation:2,duration:0.3,ease:"back.out(3)"}},{L(W("sors",40),i):.2f});
tl.fromTo("#s11-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire"),i):.2f});
"""
v.scene("s11", html, js, bg=("turq", 1180, 1000))

v.write(insults=["boloss", "con"])
json.dump({"f1": W("Fait"), "f2": W("Fait", 17), "f3": W("Fait", 28), "pop": [W("UN", 9), W("VINGT", 24)],
           "reveal": W("proie", 34), "cta": W("Alors")}, open("marks.json", "w"))
