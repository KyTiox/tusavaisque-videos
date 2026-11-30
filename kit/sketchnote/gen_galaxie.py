#!/usr/bin/env python3
"""La Terre n'a fait que 20 tours de la Voie lactée, style Sketchnote."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter
from style_sk import *

v = Video(STYLE, tail=2.0)
W, L = v.W, v.L
v.bounds([("Et", 3.5), ("Fait", 6.5), ("Un", 11.5), ("Fait", 14.5), ("Les", 19.7), "Mais", ("Pour", 23.4), "Pendant",
          ("Fait", 31.6), ("Et", 37.7), "Donne-moi"])
B = v.B


def spiral(cx, cy, r0, r1, turns, phase, s=1.0):
    pts = []
    n = 60
    for k in range(n + 1):
        t = k / n
        th = phase + t * turns * 2 * math.pi
        r = r0 * (r1 / r0) ** t
        pts.append(f"{cx + r*math.cos(th)*s:.0f} {cy + r*math.sin(th)*0.62*s:.0f}")
    return "M" + " L".join(pts)


def galaxy(cx, cy, s=1.0, cls="gx"):
    arms = "".join(ln(spiral(cx, cy, 40, 330, 0.85, ph, s), 6, INK, f"{cls}-ln") for ph in (0, math.pi))
    arms2 = "".join(ln(spiral(cx, cy, 60, 280, 0.75, ph + 0.5, s), 3, NOTE, f"{cls}-ln") for ph in (0, math.pi))
    core = ellipse(cx, cy, 70 * s, 45 * s)
    return (f'{hatch(cls+"c", core, cx-80*s, cy-50*s, cx+80*s, cy+50*s, G2, -30, 12, 18)}{ln(core, 6, INK, f"{cls}-ln")}{arms}{arms2}')


def sun_dot(cx, cy, r=26, cls="sd"):
    rays = "".join(f'M{cx+(r+8)*math.cos(a):.0f} {cy+(r+8)*math.sin(a):.0f} L{cx+(r+22)*math.cos(a):.0f} {cy+(r+22)*math.sin(a):.0f} '
                   for a in [k * math.pi / 4 for k in range(8)])
    c = ellipse(cx, cy, r, r)
    return f'{hatch(cls, c, cx-r, cy-r, cx+r, cy+r, YEL, -30, 10, 16)}{ln(c, 5, INK, f"{cls}-ln")}{ln(rays, 4, INK, f"{cls}-ln")}'


def show_all(sid):
    return f'tl.set("#{sid}-root .ln,#{sid}-root [class$=-ln],#{sid}-root [class$=-mk]",{{strokeDashoffset:0}},0);tl.set("#{sid}-root .hw span",{{opacity:1}},0);'


# --- S0 couverture (tout déjà dessiné à la frame 0)
i = 0
html = f"""<div class="cam" id="s0-cam">
{write("s0-k", "Tu savais que ?", 120, 280, 62, NOTE, font="PH")}
{banner("s0b", 110, 370, 860, 120, "LA TERRE A FAIT", 66)}
{write("s0-t", "à peine", 120, 505, 64, INK, center=True)}{write("s0-v", "20 TOURS", 120, 570, 150, DYEL, center=True)}{write("s0-w", "de la galaxie", 120, 720, 64, INK, center=True)}
<svg class="abs">{galaxy(540, 960, 0.9, "s0g")}{sun_dot(790, 1030, 26, "s0s")}
{ln(ellipse(540, 960, 250, 140), 3, NOTE, "s0o-ln", 'stroke-dasharray="0.02 0.02"')}</svg>
<div class="hw" style="left:740px;top:520px;font-size:150px;color:{DYEL};display:none">20</div></div>"""
js = f"""{show_all("s0")}
tl.set("#s0-root .s0o-ln",{{strokeDasharray:"0.02 0.02",strokeDashoffset:0}},0);
tl.to("#s0-root .s0o-ln",{{strokeDashoffset:-0.2,duration:4,ease:"none"}},0);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 mascotte : tu vas te sentir tout petit
i = 1
html = f"""{write("s1-k", "le dernier chiffre…", 120, 290, 60, NOTE, font="PH")}
{write("s1-t", "TU VAS TE SENTIR|TOUT PETIT", 110, 370, 86, INK, center=True)}
<svg class="abs">{ln("M300 590 Q540 560 780 590", 8, DYEL, "s1u-ln")}</svg>
{mascot("reflechit", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
{write_js("s1-k", 0.1, 40)}{write_js("s1-t", L(W("sentir"),i)-0.4, 30)}{draw(".s1u-ln", L(W("petit"),i), 0.3)}
"""
v.scene("s1", html, js)

# --- S2 fait 1 : le Soleil nous embarque autour du centre
i = 2
orbit = ellipse(540, 820, 330, 200)
html = f"""<div class="cam" id="s2-cam"><div class="cnt">FAIT 1/3</div>
{write("s2-t", "LE SOLEIL|NOUS EMBARQUE", 110, 290, 80, INK, center=True)}
<svg class="abs">{galaxy(540, 820, 0.85, "s2g")}{ln(orbit, 4, NOTE, "s2o-ln")}
<g id="s2-sun">{sun_dot(870, 820, 24, "s2s")}</g>
{fat_arrow("s2a", 760, 1050, 420, 1060, 34)}</svg>
{write("s2-c", "centre", 480, 690, 40, NOTE, font="PH")}
{write("s2-n", "nous ↑", 790, 880, 40, NOTE, font="PH")}</div>"""
js = f"""
{write_js("s2-t", 0.1, 32)}
{draw(".s2g-ln", 0.3, 0.6, 0.05)}{mark("s2gc", 0.8, 0.3)}{write_js("s2-c", 1.0)}
{draw(".s2o-ln", L(W("tourne"),i), 0.7)}
{draw(".s2s-ln", L(W("Soleil"),i), 0.3)}{mark("s2s", L(W("Soleil"),i)+0.2, 0.2)}
{write_js("s2-n", L(W("embarque"),i))}
{draw(".s2a-ln", L(W("embarque"),i)-0.2, 0.4)}{mark("s2a", L(W("embarque"),i)+0.1, 0.3)}
tl.to("#s2-sun",{{x:-120,y:120,duration:3,ease:"none"}},{L(W("embarque"),i):.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:5,ease:"none"}},0);
"""
v.scene("s2", html, js)

# --- S3 un tour = 230 millions d'années
i = 3
html = f"""<div class="cam" id="s3-cam">
{write("s3-k", "un seul tour =", 120, 330, 70, NOTE, font="PH")}
<div class="hw" id="s3-n" style="left:110px;width:860px;text-align:center;top:470px;font-size:230px">0</div>
{write("s3-u", "MILLIONS D'ANNÉES", 110, 740, 80, INK, center=True)}
<svg class="abs">{ln("M300 720 Q540 690 790 720", 10, DYEL, "s3u-ln")}{ln(ellipse(540, 600, 320, 170), 6, INK, "s3c-ln")}</svg>
<div class="src">Source : NRAO, Live Science (225 à 250 millions d'années)</div></div>"""
t230 = L(W("deux", 12.5), i)
js = f"""
{write_js("s3-k", 0.1, 40)}
{counter("s3", "s3-n", 230, 1.0, t230-0.1)}
{draw(".s3c-ln", t230-0.2, 0.6)}{draw(".s3u-ln", L(W("millions"),i), 0.3)}
{write_js("s3-u", L(W("millions"),i)-0.1, 40)}
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.07,duration:3,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="whip")

# --- S4 fait 2 : la dernière fois ici, les premiers dinosaures
i = 4
dino = ("M300 960 C300 880 360 840 440 840 C500 840 520 800 540 740 C550 700 600 690 630 710 C660 730 650 760 620 770 "
        "C590 780 580 820 590 860 C640 880 700 900 760 960 L700 960 L690 1000 L660 1000 L650 960 L460 960 L450 1000 L420 1000 L410 960 Z")
html = f"""<div class="cam" id="s4-cam"><div class="cnt">FAIT 2/3</div>
{write("s4-t", "LA DERNIÈRE FOIS|QU'ON ÉTAIT ICI…", 110, 290, 74, INK, center=True)}
<svg class="abs">{hatch("s4d", dino, 280, 680, 780, 1010, G1, -35, 14, 22)}{ln(dino, 6, INK, "s4d-ln")}
{ln("M612 728 L620 728", 10, INK, "s4e-ln")}{ln("M140 1030 L940 1030", 5, INK, "s4l-ln")}</svg>
{write("s4-a", "aujourd'hui", 760, 1040, 38, NOTE, font="PH")}{write("s4-b", "il y a 230 millions d'années", 120, 1040, 38, NOTE, font="PH")}
{banner("s4b", 560, 560, 400, 100, "1ers DINOS", 52)}</div>"""
td = L(W("dinosaures"), i)
js = f"""
{write_js("s4-t", 0.1, 34)}
{draw(".s4l-ln", 0.6, 0.5)}{write_js("s4-a", 0.8)}{write_js("s4-b", 1.0, 50)}
{draw(".s4d-ln", td-0.6, 0.7)}{mark("s4d", td, 0.4)}{draw(".s4e-ln", td+0.2, 0.1)}
{banner_js("s4b", td)}
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},0);
"""
v.scene("s4", html, js)

# --- S5 insulte crétin
i = 5
html = f"""{write("s5-k", "les dinosaures…", 120, 290, 64, NOTE, font="PH")}
{write("s5-t", "PAS TES POTES", 110, 370, 90, INK, center=True)}
<div class="insult" id="s5-i" style="top:500px;opacity:0">CRÉTIN</div>
{mascot("moqueur", "s5-m")}"""
ti = L(W("crétin"), i)
js = f"""
tl.fromTo("#s5-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s5-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:3,transformOrigin:"50% 100%"}},0.4);
{write_js("s5-k", 0.05, 40)}{write_js("s5-t", L(W("pas",20.5),i)-0.1, 40)}
tl.fromTo("#s5-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s5-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s5", html, js, enter="dive")

# --- S6 mais attends c'est pire
i = 6
html = f"""{write("s6-t", "C'EST PIRE", 110, 340, 140, "#D7322E", center=True)}
<svg class="abs">{ln("M260 520 Q540 490 820 520", 12, DYEL, "s6u-ln")}</svg>
{mascot("choque", "s6-m")}"""
js = f"""
tl.fromTo("#s6-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
{write_js("s6-t", L(W("c'est",22.5),i)-0.1, 30)}{draw(".s6u-ln", L(W("pire",22.5),i), 0.3)}
"""
v.scene("s6", html, js)

# --- S7 230 km par seconde
i = 7
speed = "".join(f'M{140+k*10} {700+k*60} L{360+k*30} {700+k*60} ' for k in range(5))
html = f"""<div class="cam" id="s7-cam">
{write("s7-k", "pour faire ce tour, on fonce à", 110, 300, 52, NOTE, center=True, font="PH")}
{write("s7-n", "230 KM", 110, 400, 190, INK, center=True)}
{banner("s7b", 230, 650, 620, 120, "PAR SECONDE", 70)}
<svg class="abs">{ln(speed, 6, NOTE, "s7s-ln")}{sun_dot(820, 930, 40, "s7d")}{fat_arrow("s7a", 420, 930, 740, 930, 46)}</svg>
<div class="src">Source : NRAO (environ 230 km/s)</div></div>"""
ts = L(W("SECONDE"), i)
js = f"""
{write_js("s7-k", 0.05, 50)}{write_js("s7-n", L(W("deux",24.9),i), 22)}
{banner_js("s7b", ts-0.2)}
{draw(".s7s-ln", ts, 0.4, 0.05)}{draw(".s7d-ln", ts, 0.3)}{mark("s7d", ts+0.2, 0.2)}{draw(".s7a-ln", ts+0.1, 0.3)}{mark("s7a", ts+0.3, 0.3)}
tl.to("#s7-cam",{{x:10,duration:0.05,yoyo:true,repeat:7}},{ts+0.1:.2f});
"""
v.scene("s7", html, js, enter="whip")

# --- S8 +10 000 km sans bouger du canapé
i = 8
sofa = ("M220 900 L860 900 L860 1040 L220 1040 Z M180 860 L260 860 L260 1060 L180 1060 Z M820 860 L900 860 L900 1060 L820 1060 Z "
        "M260 800 L820 800 L820 900 L260 900 Z")
html = f"""<div class="cam" id="s8-cam">
{write("s8-k", "pendant cette vidéo, t'as fait", 110, 300, 52, NOTE, center=True, font="PH")}
<div class="hw" id="s8-n" style="left:110px;width:860px;text-align:center;top:390px;font-size:170px">+0</div>
{write("s8-u", "KILOMÈTRES", 110, 600, 80, INK, center=True)}
<svg class="abs">{hatch("s8f", sofa, 170, 790, 910, 1070, G1, -30, 14, 22)}{ln(sofa, 6, INK, "s8f-ln")}
{ln("M300 700 Q540 680 780 700", 10, DYEL, "s8u-ln")}</svg>
{write("s8-c", "sans bouger d'ici", 360, 960, 44, INK, font="PH")}</div>"""
t10 = L(W("dix"), i)
js = f"""
{write_js("s8-k", 0.05, 50)}
{draw(".s8f-ln", 0.2, 0.6)}{mark("s8f", 0.6, 0.4)}
tl.to("#s8-n",{{opacity:1,duration:0.01}},0);
var o8={{v:0}};tl.to(o8,{{v:10000,duration:0.9,ease:"power2.out",onUpdate:function(){{var e=document.getElementById("s8-n");if(e)e.textContent="+"+Math.round(o8.v).toLocaleString("fr-FR").replace(/\\u202f/g," ");}}}},{t10-0.4:.2f});
{write_js("s8-u", L(W("kilomètres",29),i), 40)}{draw(".s8u-ln", L(W("kilomètres",29),i)+0.2, 0.3)}
{write_js("s8-c", L(W("canapé"),i)-0.5, 40)}
tl.to("#s8-cam",{{x:10,duration:0.05,yoyo:true,repeat:7}},{t10+0.5:.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s8", html, js, enter="whip")

# --- S9 fait 3 : l'humanité = même pas 2 millièmes de tour
i = 9
R = 230; CX, CY = 540, 810
tour = ellipse(CX, CY, R, R)
wedge = f"M{CX} {CY} L{CX+R} {CY} A{R} {R} 0 0 0 {CX+R*math.cos(math.radians(2)):.1f} {CY-R*math.sin(math.radians(2)):.1f} Z"
html = f"""<div class="cam" id="s9-cam"><div class="cnt">FAIT 3/3</div>
{write("s9-t", "L'HUMANITÉ :|300 000 ANS", 110, 290, 84, INK, center=True)}
<svg class="abs">{hatch("s9c", tour, CX-R, CY-R, CX+R, CY+R, G1, -30, 16, 22)}{ln(tour, 6, INK, "s9c-ln")}
<path id="s9-w" d="{wedge}" fill="#D7322E" stroke="#D7322E" stroke-width="6" opacity="0"/>
{ln(f"M{CX+R+10} {CY-10} Q{CX+R+80} {CY-120} {CX+R-40} {CY-230}", 5, INK, "s9p-ln")}</svg>
{write("s9-l", "= 1 tour", 790, 960, 44, NOTE, font="PH")}
<div class="hw" id="s9-m" style="left:560px;top:520px;font-size:62px;color:#D7322E;opacity:0">&lt; 2 ‰</div>
<div class="src" style="top:1076px">calcul : 300 000 / 230 000 000 ≈ 0,13 %</div></div>"""
tm = L(W("millièmes"), i)
js = f"""
{write_js("s9-t", 0.1, 30)}
{draw(".s9c-ln", 0.5, 0.6)}{mark("s9c", 0.9, 0.4)}
tl.to("#s9-w",{{opacity:1,duration:0.05}},{tm-0.3:.2f});
tl.to("#s9-w",{{scale:1.15,svgOrigin:"{CX} {CY}",duration:0.15,yoyo:true,repeat:5}},{tm-0.2:.2f});
{draw(".s9p-ln", tm-0.2, 0.3)}
tl.fromTo("#s9-m",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{tm:.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.1,duration:6,ease:"none"}},0);
"""
v.scene("s9", html, js)

# --- S10 insulte neuneu (le lundi)
i = 10
cal = "M650 760 L900 760 L900 1000 L650 1000 Z M650 820 L900 820"
html = f"""{write("s10-k", "et toi, tu trouves que…", 120, 290, 60, NOTE, font="PH")}
{write("s10-t", "LE LUNDI EST LONG", 110, 370, 80, INK, center=True)}
<div class="insult" id="s10-i" style="top:500px;opacity:0">NEUNEU</div>
<svg class="abs">{hatch("s10c", "M650 760 L900 760 L900 820 L650 820 Z", 650, 760, 900, 820, YEL, -20, 12, 20)}{ln(cal, 6, INK, "s10c-ln")}</svg>
{write("s10-d", "LUNDI", 690, 870, 56, INK)}
{mascot("blase", "s10-m", "left:400px")}"""
ti = L(W("neuneu"), i)
js = f"""
tl.fromTo("#s10-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
{write_js("s10-k", 0.05, 50)}{write_js("s10-t", L(W("lundi"),i)-0.3, 40)}
{draw(".s10c-ln", L(W("lundi"),i)-0.2, 0.4)}{mark("s10c", L(W("lundi"),i), 0.2)}{write_js("s10-d", L(W("lundi"),i)+0.2)}
tl.fromTo("#s10-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s10-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s10", html, js, enter="dive")

# --- S11 CTA
i = 11
html = f"""{banner("s11b", 120, 290, 840, 120, "TON PROCHAIN SUJET ?", 60)}
{write("s11-t", "espace, planètes, trous noirs…", 110, 450, 52, NOTE, center=True, font="PH")}
{write("s11-c", "en commentaire ↓", 110, 540, 70, INK, center=True)}
<img class="masc" id="s11-m" src="assets/mascot/pouce.png" style="top:700px;height:640px"/>"""
js = f"""
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{banner_js("s11b", 0.1)}{write_js("s11-t", 0.6, 50)}{write_js("s11-c", L(W("commentaire",41),i)-0.2, 40)}
"""
v.scene("s11", html, js)

v.write(insults=["crétin", "neuneu"])
json.dump({"f1": W("Fait"), "f2": W("Fait", 14.5), "f3": W("Fait", 31.6), "pop": [W("deux", 12.5), W("SECONDE"), W("dix")],
           "reveal": W("millièmes"), "cta": W("Donne-moi")}, open("marks.json", "w"))
