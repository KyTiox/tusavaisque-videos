#!/usr/bin/env python3
"""Top 3 raisons de ne pas tuer la scutigère, style Halftone Dossier."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter, burst_pts
from style_ht import *

v = Video(STYLE, tail=1.5)
W, L = v.W, v.L
v.bounds(["Voilà", ("Numéro", 7), ("Elle", 9.9), ("Si", 13), ("Elle", 17.8), ("Numéro", 20.5), ("Elle", 25.9), "Mais",
          ("Numéro", 31.5), ("Sept", 34.4), "Alors"])
B = v.B
BODY = "#C9A46A"; STRIPE = "#5A4A3A"; TILE = "#DCE6EE"


def scut(cx, cy, s=1.0, idp="sc", rot=0):
    """scutigère vue de dessus, tête à droite : corps rayé, 15 paires de pattes fines, longues antennes"""
    legs = []
    for k in range(15):
        x = cx - 150 * s + k * 21 * s
        ln = (110 + k * 9) * s  # pattes arrière plus longues
        bend = 40 * s
        for side in (-1, 1):
            legs.append(f'<path class="{idp}-leg" d="M{x:.0f} {cy+side*18*s:.0f} Q{x-bend*0.6:.0f} {cy+side*(ln*0.55):.0f} {x-bend*1.4:.0f} {cy+side*ln:.0f}" '
                        f'stroke="{INK}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>')
    ant = (f'<path d="M{cx+160*s} {cy-8*s} C{cx+260*s} {cy-60*s} {cx+330*s} {cy-150*s} {cx+380*s} {cy-230*s}" stroke="{INK}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>'
           f'<path d="M{cx+160*s} {cy+8*s} C{cx+260*s} {cy+60*s} {cx+330*s} {cy+150*s} {cx+380*s} {cy+230*s}" stroke="{INK}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>')
    body = ink(ellipse(cx, cy, 165 * s, 30 * s), BODY, 6 * s)
    stripes = "".join(f'<path d="M{cx-150*s+k*30*s:.0f} {cy-26*s:.0f} L{cx-150*s+k*30*s:.0f} {cy+26*s:.0f}" stroke="{STRIPE}" stroke-width="{5*s:.1f}"/>' for k in range(1, 10))
    head = ink(ellipse(cx + 158 * s, cy, 26 * s, 24 * s), BODY, 5 * s)
    eyes = eye(cx + 165 * s, cy - 12 * s, 7 * s) + eye(cx + 165 * s, cy + 12 * s, 7 * s)
    return f'<g id="{idp}" transform="rotate({rot} {cx} {cy})">{"".join(legs)}{ant}{body}{stripes}{head}{eyes}</g>'


def bug(cx, cy, s=1.0, col=COBALT):
    """petit cafard schématique"""
    return (ink(ellipse(cx, cy, 42 * s, 26 * s), col, 4 * s) + ink(ellipse(cx + 40 * s, cy, 14 * s, 13 * s), col, 3 * s)
            + "".join(f'<path d="M{cx-20*s+k*20*s} {cy} l{-8*s} {d*34*s}" stroke="{INK}" stroke-width="{4*s:.0f}"/>' for k in range(3) for d in (-1, 1)))


def tiles(y0=520, y1=1120):
    return "".join(f'<rect x="{x}" y="{y}" width="118" height="118" fill="{TILE}" stroke="{INK}" stroke-width="3" opacity=".9"/>'
                   for x in range(120, 960, 120) for y in range(y0, y1, 120))


# --- S0 couverture
i = 0
html = f"""{ROUGH}<div class="cam" id="s0-cam">{hud("s0", "PIÈCE 0")}
<div class="plate" style="left:120px;top:290px;background:{RED}">TU SAVAIS QUE ?</div>
{headline("s0-h", "LA BESTIOLE À 30|PATTES DE TA SDB", 370, 70)}
<svg class="abs">{scut(500, 840, 1.15, "s0s", rot=-12)}</svg>
{stamp("s0-st", "TON ALLIÉE ?", 470, 1000, -8, size=60)}</div>"""
js = f"""{hud_js("s0", 4)}
tl.set("#s0-st",{{opacity:0.93}},0);
tl.to(".s0s-leg",{{rotation:6,transformOrigin:"0% 0%",duration:0.12,yoyo:true,repeat:15,stagger:0.01}},0.35);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="cut", bg="halo")

# --- S1 trois raisons + mascotte
i = 1
html = f"""{hud("s1", "LE DOSSIER")}
{headline("s1-h", "3 RAISONS DE LA|LAISSER VIVRE", 290, 76)}
<div class="note" id="s1-n" style="left:560px;top:520px;transform:rotate(4deg);opacity:0">la dernière… <b>aïe</b></div>
{mascot("montre", "s1-m")}"""
js = f"""{hud_js("s1", 3)}
{pop("s1-h", 0.1, 0.02)}
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s1-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("dernière"),i):.2f});
"""
v.scene("s1", html, js, bg="pink")

# --- S2 raison 3 : quasi inoffensive (fiche suspect)
i = 2
chart = "".join(f'<line x1="120" y1="{y}" x2="960" y2="{y}" stroke="{INK}" stroke-width="2" opacity=".5"/>' for y in range(560, 1100, 60))
html = f"""{ROUGH}<div class="cam" id="s2-cam">{hud("s2", "RAISON N°3")}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{SKY};text-shadow:none;-webkit-text-stroke:0;opacity:.55">3</div>
{headline("s2-h", "QUASI|INOFFENSIVE", 300, 92)}
<svg class="abs">{chart}{scut(520, 860, 1.0, "s2s")}</svg>
<div class="plate" id="s2-np" style="left:150px;top:1000px;font-size:38px">SCUTIGÈRE VÉLOCE</div>
<div class="note" id="s2-lat" style="left:600px;top:560px;transform:rotate(4deg);font-size:30px">Scutigera coleoptrata</div></div>{flash("s2-fl")}"""
js = f"""{hud_js("s2", 3)}
tl.fromTo("#s2-fl",{{opacity:0.5}},{{opacity:0,duration:0.3,immediateRender:false}},0.05);
{pop("s2-h", L(W("quasi"),i)-0.1, 0.02)}
tl.fromTo("#s2-np",{{y:200}},{{y:0,duration:0.35,ease:"back.out(2)"}},{L(W("scutigère"),i):.2f});
tl.fromTo("#s2-lat",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("scutigère"),i)+0.4:.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:3,ease:"none"}},0);
"""
v.scene("s2", html, js, enter="dots", bg="paper")

# --- S3 morsure : presque jamais, ça pique un peu
i = 3
R = 210; GX, GY = 540, 900
ticks = "".join(f'<path d="M{GX+(R-10)*math.cos(math.radians(a)):.0f} {GY-(R-10)*math.sin(math.radians(a)):.0f} L{GX+(R-46)*math.cos(math.radians(a)):.0f} {GY-(R-46)*math.sin(math.radians(a)):.0f}" stroke="{INK}" stroke-width="7"/>' for a in range(0, 181, 30))
gauge = (ink(f"M{GX-R} {GY} A{R} {R} 0 0 1 {GX+R} {GY} Z", PAPER, 8) + ticks
         + f'<path d="M{GX-R+20} {GY} A{R-20} {R-20} 0 0 1 {GX-(R-20)*math.cos(math.radians(40)):.0f} {GY-(R-20)*math.sin(math.radians(40)):.0f}" stroke="{YEL}" stroke-width="26" fill="none"/>'
         + f'<g id="s3-nd"><path d="M{GX-10} {GY} L{GX} {GY-R+40} L{GX+10} {GY} Z" fill="{INK}"/></g><circle cx="{GX}" cy="{GY}" r="24" fill="{INK}"/>'
         + f'<text x="{GX-R+10}" y="{GY+50}" font-family="Mono" font-weight="800" font-size="26" fill="{INK}">BOF</text>'
         + f'<text x="{GX+R-10}" y="{GY+50}" text-anchor="end" font-family="Mono" font-weight="800" font-size="26" fill="{INK}">DANGER</text>')
html = f"""<div class="cam" id="s3-cam">{hud("s3", "RAISON N°3")}
{headline("s3-h", "ELLE MORD|PRESQUE JAMAIS", 290, 80)}
<svg class="abs">{gauge}</svg>
<div class="note" id="s3-n" style="left:330px;top:590px;transform:rotate(-2deg);opacity:0">au pire : ça <b>pique un peu</b></div>
<div class="src">Source : Santé Canada, Espace pour la vie</div></div>"""
js = f"""{hud_js("s3", 3.5)}
{pop("s3-h", 0.1, 0.02)}
tl.fromTo("#s3-nd",{{rotation:-90,svgOrigin:"{GX} {GY}"}},{{rotation:-62,svgOrigin:"{GX} {GY}",duration:0.8,ease:"back.out(2)"}},{L(W("mord"),i):.2f});
tl.fromTo("#s3-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("pique"),i)-0.2:.2f});
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="cut", bg="paper")

# --- S4 elle lâche sa patte, qui gigote
i = 4
hand = ink("M820 560 L960 520 L1000 620 L900 680 L860 640 Z", "#E9B48C", 6)
leg = f'<path id="s4-leg" d="M780 640 Q700 700 640 820" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
html = f"""{ROUGH}<div class="cam" id="s4-cam">{hud("s4", "RAISON N°3")}
{headline("s4-h", "ELLE LÂCHE|SA PATTE", 290, 90)}
<svg class="abs"><g id="s4-hd">{hand}</g><g id="s4-lg">{leg}</g><g id="s4-sc">{scut(560, 900, 0.8, "s4s")}</g></svg>
{stamp("s4-st", "DÉTACHÉE", 120, 1000, -6, size=64)}
<div class="note" id="s4-n" style="left:520px;top:1010px;transform:rotate(3deg);opacity:0">elle <b>gigote</b> toute seule</div></div>{flash("s4-fl")}"""
tla = L(W("LÂCHE"), i); tg = L(W("gigoter"), i); tb = L(W("barre"), i)
js = f"""{hud_js("s4", 4)}
{pop("s4-h", 0.1, 0.02)}
tl.fromTo("#s4-hd",{{x:200,y:-100}},{{x:0,y:0,duration:0.4,ease:"power2.out"}},0.3);
{slam("s4-st", tla, cam="s4-cam", flash="s4-fl")}
tl.to("#s4-lg",{{x:60,y:-30,duration:0.2}},{tla:.2f});
tl.to("#s4-leg",{{attr:{{d:"M780 640 Q760 760 640 820"}},duration:0.1,yoyo:true,repeat:15,ease:"none"}},{tla+0.1:.2f});
tl.to("#s4-st",{{opacity:0,duration:0.15}},{tg-0.2:.2f});
tl.fromTo("#s4-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{tg:.2f});
tl.to("#s4-sc",{{x:-900,duration:0.5,ease:"power2.in"}},{tb-0.2:.2f});
"""
v.scene("s4", html, js, enter="dots", bg="paper")

# --- S5 insulte idiot (tour de magie)
i = 5
html = f"""{hud("s5", "TÉMOIN")}
<div class="note" id="s5-n" style="left:200px;top:300px;transform:rotate(-3deg)">un <b>tour de magie</b>… et toi :</div>
<div class="insult" id="s5-i" style="top:430px;opacity:0">IDIOT</div>
{mascot("moqueur", "s5-m")}"""
ti = L(W("idiot"), i)
js = f"""{hud_js("s5", 2.5)}
tl.fromTo("#s5-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s5-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s5-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("magie"),i)-0.3:.2f});
tl.fromTo("#s5-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s5-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s5", html, js, enter="cut", bg="pink")

# --- S6 raison 2 : son menu
i = 6
items = [("cafards", "cafards", 520), ("araignées", "araignées", 600), ("poissons d'argent", "poissons", 680), ("PUNAISES DE LIT", "PUNAISES", 760)]
rows = "".join(f'<div class="note" id="s6-r{k}" style="left:150px;top:{y}px;background:{PAPER};font-size:42px;opacity:0;{"color:"+RED if k==3 else ""}">☑ {t}</div>'
               for k, (t, _, y) in enumerate(items))
html = f"""{ROUGH}<div class="cam" id="s6-cam">{hud("s6", "RAISON N°2")}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{COBALT};text-shadow:none;-webkit-text-stroke:0;opacity:.5">2</div>
{headline("s6-h", "SON MENU", 300, 110)}
{rows}<svg class="abs"><g id="s6-b">{bug(760, 960, 1.4)}</g><g id="s6-x" opacity="0"><path d="M680 890 L840 1030 M840 890 L680 1030" stroke="{RED}" stroke-width="18" stroke-linecap="round"/></g></svg>
{stamp("s6-st", "MANGÉS", 560, 860, 8, size=60)}</div>{flash("s6-fl")}"""
js = f"""{hud_js("s6", 5)}
{pop("s6-h", 0.05, 0.03)}
""" + "".join(f'tl.fromTo("#s6-r{k}",{{x:-500,opacity:1}},{{x:0,opacity:1,duration:0.25,ease:"back.out(1.6)"}},{L(W(w, 21.5),i)-0.1:.2f});' for k, (_, w, _) in enumerate(items)) + f"""
tl.fromTo("#s6-x",{{opacity:0}},{{opacity:1,duration:0.1}},{L(W("PUNAISES"),i):.2f});
{slam("s6-st", L(W("LIT"),i), cam="s6-cam", flash="s6-fl")}
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="dots", bg="halo")

# --- S7 murs et plafond, gratuit, zéro chimie
i = 7
html = f"""{ROUGH}<div class="cam" id="s7-cam">{hud("s7", "RAISON N°2")}
{headline("s7-h", "MURS + PLAFOND", 290, 84)}
<svg class="abs">{tiles()}<g id="s7-s">{scut(400, 640, 0.6, "s7s", rot=20)}</g><g id="s7-b">{bug(820, 960, 0.9)}</g></svg>
{stamp("s7-st", "GRATUIT", 520, 470, -8, size=76)}
<div class="note" id="s7-n" style="left:200px;top:1000px;opacity:0">★ <b>0</b> produit chimique</div></div>{flash("s7-fl")}"""
tgr = L(W("Gratuit"), i)
js = f"""{hud_js("s7", 4)}
{pop("s7-h", 0.05, 0.02)}
tl.fromTo("#s7-s",{{x:-500,y:-200}},{{x:300,y:250,duration:1.6,ease:"power1.inOut"}},0.2);
tl.to("#s7-b",{{x:40,duration:0.08,yoyo:true,repeat:11}},1.0);
{slam("s7-st", tgr, cam="s7-cam", flash="s7-fl")}
tl.fromTo("#s7-n",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{L(W("chimique"),i)-0.3:.2f});
"""
v.scene("s7", html, js, enter="cut", bg="paper")

# --- S8 mais attends c'est pire
i = 8
html = f"""{hud("s8", "ALERTE")}
{headline("s8-h", "C'EST PIRE", 320, 120, color=RED, shadow=YEL, align="center", left=110, width=800)}
{mascot("choque", "s8-m")}"""
js = f"""{hud_js("s8", 2)}
tl.fromTo("#s8-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
{pop("s8-h", L(W("c'est",30.5),i)-0.1, 0.03)}
tl.to("#s8-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("pire",30.5),i):.2f});
"""
v.scene("s8", html, js, enter="dots", bg="deep")

# --- S9 raison 1 : 7 ans
i = 9
html = f"""{ROUGH}<div class="cam" id="s9-cam">{hud("s9", "RAISON N°1")}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{PINK};text-shadow:none;-webkit-text-stroke:0;opacity:.45">1</div>
{headline("s9-h", "ELLE PEUT|VIVRE…", 290, 86)}
<div class="dsp" id="s9-d" style="top:560px;font-size:260px;opacity:0">7 ANS</div>
<svg class="abs"><g id="s9-s" opacity=".9">{scut(540, 1000, 0.7, "s9s")}</g></svg>
<div class="src">Source : Futura Sciences, Ohio State University</div></div>{flash("s9-fl")}"""
t7 = L(W("SEPT"), i)
js = f"""{hud_js("s9", 3)}
{pop("s9-h", 0.05, 0.02)}
tl.fromTo("#s9-d",{{scale:2.8,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{t7:.2f});
tl.fromTo("#s9-fl",{{opacity:0.6}},{{opacity:0,duration:0.3,immediateRender:false}},{t7:.2f});
tl.to("#s9-cam",{{x:14,duration:0.04,yoyo:true,repeat:7,ease:"none"}},{t7+0.1:.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.07,duration:3,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="dots", bg="halo")

# --- S10 pantoufle + bouffon
i = 10
slip = ink("M300 520 C300 420 560 400 700 450 C800 490 820 560 760 600 C640 650 400 650 300 520 Z", PINK, 7) + ink("M420 470 C470 420 620 430 660 480 C600 500 480 500 420 470 Z", YEL, 5)
splat = ink(burst_pts(540, 1000, 120, 70, 12), YEL, 5)
html = f"""{hud("s10", "TÉMOIN")}
<div class="note" id="s10-n" style="left:180px;top:290px;transform:rotate(-3deg)">7 ans de <b>ménage gratuit</b>… écrasés</div>
<svg class="abs"><g id="s10-sp" opacity="0">{splat}</g><g id="s10-sl">{slip}</g></svg>
<div class="insult" id="s10-i" style="top:640px;opacity:0">BOUFFON</div>
{mascot("rigole", "s10-m", "left:820px;top:860px;height:460px")}"""
tp = L(W("pantoufle"), i); ti = L(W("bouffon"), i)
js = f"""{hud_js("s10", 3)}
tl.fromTo("#s10-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},0.1);
tl.fromTo("#s10-sl",{{y:-300}},{{y:420,duration:0.25,ease:"power4.in"}},{tp-0.15:.2f});
tl.to("#s10-sp",{{opacity:1,duration:0.05}},{tp+0.1:.2f});
tl.fromTo("#s10-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{tp:.2f});
tl.fromTo("#s10-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s10-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s10", html, js, enter="cut", bg="pink")

# --- S11 CTA
i = 11
html = f"""{hud("s11", "TA RÉPONSE")}
{headline("s11-h", "TU L'ÉCRASES OU|TU LA LAISSES ?", 280, 66, align="center", left=110, width=800)}
<div class="note" id="s11-a" style="left:130px;top:490px;font:400 52px 'Bagel';background:{PINK}">1 = J'ÉCRASE</div>
<div class="note" id="s11-b" style="left:430px;top:585px;font:400 52px 'Bagel';background:{SKY}">2 = JE LA GARDE</div>
<div class="plate" id="s11-c" style="left:230px;top:700px">DIS-LE EN COMMENTAIRE ↓</div>
<img class="masc" id="s11-m" src="assets/mascot/hausse.png" style="top:790px;height:620px"/>"""
js = f"""{hud_js("s11", 4)}
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{pop("s11-h", 0.1, 0.02)}
tl.fromTo("#s11-a",{{scale:0,rotation:-8}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("Un",39.5),i):.2f});
tl.fromTo("#s11-b",{{scale:0,rotation:8}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("deux",39.5),i):.2f});
tl.fromTo("#s11-c",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3}},{L(W("commentaire"),i):.2f});
"""
v.scene("s11", html, js, bg="paper")

v.write(insults=["idiot", "bouffon"])
json.dump({"f1": W("Numéro"), "f2": W("Numéro", 20.5), "f3": W("Numéro", 31.5), "pop": [W("LÂCHE"), W("LIT"), W("Gratuit")],
           "reveal": W("SEPT"), "cta": W("Alors")}, open("marks.json", "w"))
