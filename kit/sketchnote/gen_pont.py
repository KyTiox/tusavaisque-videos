#!/usr/bin/env python3
"""Pourquoi on ne pourra jamais faire un pont Afrique - Amérique du Sud, style Sketchnote."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter
from style_sk import *

v = Video(STYLE, words="words_tight.json", tail=1.6)
W, L = v.W, v.L
v.bounds([("Trois", 3), ("Raison", 5.4), ("Même", 7), ("Le", 11.8), ("Il", 15.4), ("et", 17), ("Raison", 19.3), ("L'océan", 21),
          ("Et", 23.7), ("Tu", 26.6), ("Mais", 28.9), ("Raison", 30.1), ("Environ", 32.6), ("Ton", 34.6), ("Alors", 38.8)])
B = v.B
BLUE = "rgba(70,130,200,.35)"; DBLUE = "#2E6FB8"; DRED = "#D7322E"; GRN = "rgba(90,160,80,.40)"; SAND = "rgba(220,170,90,.40)"


def show_all(sid):
    return f'tl.set("#{sid}-root .ln,#{sid}-root [class$=-ln],#{sid}-root [class$=-mk]",{{strokeDashoffset:0}},0);tl.set("#{sid}-root .hw span",{{opacity:1}},0);'


def arrow(cls, x0, y0, x1, y1, w=5, col=INK, both=False):
    a = math.atan2(y1 - y0, x1 - x0); h = 26
    d = (f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{x1 - h*math.cos(a-0.45):.0f} {y1 - h*math.sin(a-0.45):.0f} L{x1:.0f} {y1:.0f} "
         f"L{x1 - h*math.cos(a+0.45):.0f} {y1 - h*math.sin(a+0.45):.0f}")
    if both:
        d += (f" M{x0 + h*math.cos(a-0.45):.0f} {y0 + h*math.sin(a-0.45):.0f} L{x0:.0f} {y0:.0f} L{x0 + h*math.cos(a+0.45):.0f} {y0 + h*math.sin(a+0.45):.0f}")
    return ln(d, w, col, f"{cls}-ln")


# contours simplifiés : pointe du Brésil (gauche) et Afrique de l'Ouest (droite)
SA = "M60 520 L200 500 L300 560 L330 660 L300 780 L230 900 L170 1020 L120 1060 L60 1060 Z"
AF = "M1020 470 L880 480 L760 540 L720 640 L780 720 L880 760 L940 860 L960 980 L1020 1040 Z"


def land(cls, d, box, col=GRN):
    return f'{hatch(cls, d, *box, col, -30, 14, 22)}{ln(d, 6, INK, f"{cls}-ln")}'


def bridge(cls, x0, x1, y, n=6, w=5):
    deck = f"M{x0} {y} L{x1} {y}"
    pil = "".join(f" M{x0 + (x1-x0)*k/n:.0f} {y} L{x0 + (x1-x0)*k/n:.0f} {y+60}" for k in range(n + 1))
    arcs = "".join(f" M{x0 + (x1-x0)*k/n:.0f} {y+60} Q{x0 + (x1-x0)*(k+0.5)/n:.0f} {y+10} {x0 + (x1-x0)*(k+1)/n:.0f} {y+60}" for k in range(n))
    return ln(deck + pil + arcs, w, INK, f"{cls}-ln")


# --- S0 couverture
html = f"""<div class="cam" id="s0-cam">
{write("s0-k", "Tu savais que ?", 120, 280, 62, NOTE, font="PH")}
{banner("s0b", 110, 370, 860, 120, "UN PONT AFRIQUE-AMÉRIQUE", 54)}
{write("s0-t", "IMPOSSIBLE ?", 110, 510, 110, DYEL, center=True)}
<svg class="abs"><g transform="translate(0 330) scale(1 0.68)">{land("s0a", SA, (60, 500, 330, 1060))}{land("s0f", AF, (720, 470, 1020, 1040))}
{hatch("s0w", "M330 640 L720 640 L720 1060 L330 1060 Z", 330, 640, 720, 1060, BLUE, -20, 16, 22)}
{bridge("s0p", 300, 760, 640, 4, 6)}</g>
</svg>
{write("s0-n", "2 850 km d'océan", 120, 1075, 50, NOTE, center=True, font="PH")}</div>"""
js = f"""{show_all("s0")}
tl.to("#s0-root svg",{{y:-8,duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut"}},0.3);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 mascotte : 3 raisons, la dernière...
i = 1
html = f"""{write("s1-k", "la dernière…", 120, 290, 60, NOTE, font="PH")}
{write("s1-t", "3 RAISONS", 110, 370, 110, INK, center=True)}
<svg class="abs">{ln("M300 520 Q540 490 780 520", 8, DYEL, "s1u-ln")}</svg>
{mascot("reflechit", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.05);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
{write_js("s1-t", 0.05, 30)}{draw(".s1u-ln", 0.4, 0.3)}{write_js("s1-k", L(W("dernière"),i)-0.1, 40)}
"""
v.scene("s1", html, js)

# --- S2 raison 1 : la distance
i = 2
html = f"""<div class="cam" id="s2-cam"><div class="cnt">RAISON 1/3</div>
{banner("s2b", 110, 420, 860, 140, "LA DISTANCE", 80)}
<svg class="abs">{arrow("s2a", 200, 760, 880, 760, 7, INK, both=True)}</svg></div>"""
js = f"""
{banner_js("s2b", 0.1)}
{draw(".s2a-ln", L(W("distance"),i)-0.1, 0.5)}
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:1.8,ease:"none"}},0);
"""
v.scene("s2", html, js)

# --- S3 Brésil - Liberia : 2850 km
i = 3
html = f"""<div class="cam" id="s3-cam"><div class="cnt">RAISON 1/3</div>
<svg class="abs">{land("s3a", SA, (60, 500, 330, 1060))}{land("s3f", AF, (720, 470, 1020, 1040))}
{hatch("s3w", "M330 600 L720 600 L720 1060 L330 1060 Z", 330, 600, 720, 1060, BLUE, -20, 16, 22)}
{arrow("s3r", 330, 660, 720, 660, 6, DRED, both=True)}</svg>
{write("s3-b", "BRÉSIL", 70, 1070, 52, INK)}{write("s3-l", "LIBERIA", 760, 1070, 52, INK)}
<div class="hw" style="left:110px;width:860px;text-align:center;top:290px;font-size:150px;color:{DRED}"><span id="s3-n">0</span> KM</div>
<div class="src" style="top:460px">Source : Britannica</div></div>"""
tk = L(W("deux", 9.9), i)
js = f"""
{draw(".s3a-ln", 0.05, 0.4)}{mark("s3a", 0.3, 0.3)}{write_js("s3-b", L(W("Brésil"),i), 40)}
{draw(".s3f-ln", L(W("Liberia"),i)-0.3, 0.4)}{mark("s3f", L(W("Liberia"),i), 0.3)}{write_js("s3-l", L(W("Liberia"),i), 40)}
{mark("s3w", L(W("environ"),i)-0.3, 0.4)}
{draw(".s3r-ln", tk-0.2, 0.4)}
{counter("s3", "s3-n", 2850, 1.1, tk-0.3, fmt="Math.round(o.v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,' ')")}
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.05,duration:4.6,ease:"none"}},0);
"""
v.scene("s3", html, js, enter="whip")

# --- S4 le plus long pont du monde : 164 km
i = 4
html = f"""<div class="cam" id="s4-cam"><div class="cnt">RAISON 1/3</div>
{write("s4-t", "RECORD DU MONDE", 110, 290, 80, INK, center=True)}
<svg class="abs">{bridge("s4p", 140, 940, 760, 8, 6)}
{hatch("s4w", "M120 830 L960 830 L960 900 L120 900 Z", 120, 830, 960, 900, BLUE, -20, 14, 20)}</svg>
{write("s4-c", "(Chine)", 110, 640, 52, NOTE, center=True, font="PH")}
<div class="hw" style="left:110px;width:860px;text-align:center;top:420px;font-size:150px;color:{DYEL}"><span id="s4-n">0</span> KM</div>
<div class="src" style="top:960px">Source : Guinness World Records</div></div>"""
js = f"""
{write_js("s4-t", 0.05, 34)}
{draw(".s4p-ln", L(W("pont"),i)-0.2, 0.8)}{mark("s4w", L(W("monde"),i), 0.4)}
{write_js("s4-c", L(W("Chine"),i)-0.1, 40)}
{counter("s4", "s4-n", 164, 0.7, L(W("cent"),i)-0.2)}
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.06,duration:3.6,ease:"none"}},0);
"""
v.scene("s4", html, js)

# --- S5 il en faudrait 17 bout à bout
i = 5
mini = "".join(bridge(f"s5p{k}", 110 + (k % 6) * 145, 110 + (k % 6) * 145 + 130, 560 + (k // 6) * 170, 2, 4) for k in range(17))
html = f"""<div class="cam" id="s5-cam"><div class="cnt">RAISON 1/3</div>
<svg class="abs">{mini}</svg>
<div class="hw" style="left:110px;width:860px;text-align:center;top:280px;font-size:170px;color:{DRED}">× <span id="s5-n">0</span></div>
{write("s5-k", "bout à bout", 110, 1060, 60, NOTE, center=True, font="PH")}</div>"""
t17 = L(W("DIX-SEPT"), i)
js = "".join(draw(f".s5p{k}-ln", max(0.05, t17 - 0.4) + k * 0.04, 0.2) for k in range(17)) + f"""
{counter("s5", "s5-n", 17, 0.6, t17-0.3)}
{write_js("s5-k", L(W("bout"),i), 40)}
tl.to("#s5-cam",{{x:10,duration:0.04,yoyo:true,repeat:5}},{t17+0.2:.2f});
"""
v.scene("s5", html, js, enter="dive")

# --- S6 étagère + idiot
i = 6
shelf = ln("M640 600 L960 600 M640 600 L640 760 M960 600 L960 760 M640 760 L960 720", 7, INK, "s6s-ln") + ln("M700 640 L720 700 M880 620 L900 700", 5, NOTE, "s6v-ln")
html = f"""{write("s6-t", "TON ÉTAGÈRE…", 110, 290, 86, INK, center=True)}
<svg class="abs"><g id="s6-sh">{shelf}</g></svg>
<div class="insult" id="s6-i" style="top:440px;opacity:0">IDIOT</div>
{mascot("moqueur", "s6-m", "left:340px")}"""
ti = L(W("idiot"), i)
js = f"""
tl.fromTo("#s6-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s6-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
{write_js("s6-t", L(W("galères"),i)-0.2, 36)}
{draw(".s6s-ln", L(W("monter"),i)-0.2, 0.5)}{draw(".s6v-ln", L(W("étagère"),i), 0.2)}
tl.to("#s6-sh",{{rotation:12,transformOrigin:"0% 100%",duration:0.3,ease:"bounce.out"}},{ti-0.3:.2f});
tl.fromTo("#s6-i",{{scale:2.4,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s6-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s6", html, js, enter="dive")

# --- S7 raison 2 : la profondeur
i = 7
html = f"""<div class="cam" id="s7-cam"><div class="cnt">RAISON 2/3</div>
{banner("s7b", 110, 420, 860, 140, "LA PROFONDEUR", 76)}
<svg class="abs">{arrow("s7a", 540, 640, 540, 1000, 8, DBLUE)}</svg></div>"""
js = f"""
{banner_js("s7b", 0.1)}
{draw(".s7a-ln", L(W("profondeur"),i)-0.1, 0.5)}
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.06,duration:1.8,ease:"none"}},0);
"""
v.scene("s7", html, js)

# --- S8 océan 3,6 km en moyenne
i = 8
sea = "M100 520 L980 520 L980 960 L100 960 Z"
html = f"""<div class="cam" id="s8-cam"><div class="cnt">RAISON 2/3</div>
{write("s8-t", "EN MOYENNE", 110, 290, 80, INK, center=True)}
<svg class="abs">{hatch("s8w", sea, 100, 520, 980, 960, BLUE, -20, 16, 24)}
{ln("M100 520 Q200 500 300 520 T500 520 T700 520 T900 520 L980 520", 6, DBLUE, "s8s-ln")}
{ln("M100 960 L980 960", 6, INK, "s8f-ln")}
{arrow("s8a", 820, 530, 820, 950, 6, DRED, both=True)}</svg>
<div class="hw" style="left:360px;top:680px;font-size:110px;color:{DRED}">3,6 KM</div>
<div class="src" style="top:1000px">Source : Britannica</div></div>"""
js = f"""
{write_js("s8-t", L(W("moyenne"),i)-0.3, 34)}
{draw(".s8s-ln", 0.05, 0.4)}{mark("s8w", 0.2, 0.6)}{draw(".s8f-ln", 0.5, 0.3)}
{draw(".s8a-ln", L(W("trois",21.5),i)-0.2, 0.4)}
tl.fromTo("#s8-cam .hw:last-of-type",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("trois",21.5),i):.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.05,duration:2.6,ease:"none"}},0);
"""
v.scene("s8", html, js, enter="whip")

# --- S9 une fosse de 7,7 km pile sur le trajet
i = 9
floor = "M100 760 L400 760 L470 1060 L560 1060 L620 760 L980 760"
html = f"""<div class="cam" id="s9-cam"><div class="cnt">RAISON 2/3</div>
{write("s9-t", "PILE SUR LE TRAJET", 110, 290, 76, INK, center=True)}
<svg class="abs">{hatch("s9w", floor + " L980 520 L100 520 Z", 100, 520, 980, 1060, BLUE, -20, 16, 24)}
{ln("M100 520 L980 520", 6, DBLUE, "s9s-ln")}{ln(floor, 7, INK, "s9f-ln")}
{arrow("s9a", 690, 530, 690, 1050, 6, DRED, both=True)}</svg>
<div class="hw" id="s9-d" style="left:720px;top:820px;font-size:100px;color:{DRED};opacity:0">7,7 KM</div>
{write("s9-k", "fosse de la Romanche", 110, 420, 50, NOTE, center=True, font="PH")}
<div class="src" style="top:1076px">Source : Britannica</div></div>"""
t7 = L(W("SEPT"), i)
js = f"""
{write_js("s9-t", 0.05, 36)}
{draw(".s9s-ln", 0.05, 0.3)}{draw(".s9f-ln", L(W("fosse"),i)-0.4, 0.6)}{mark("s9w", L(W("fosse"),i)-0.2, 0.5)}
{write_js("s9-k", L(W("fosse"),i), 40)}
{draw(".s9a-ln", t7-0.3, 0.4)}
tl.fromTo("#s9-d",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{t7:.2f});
tl.to("#s9-cam",{{x:10,duration:0.04,yoyo:true,repeat:5}},{t7+0.1:.2f});
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.06,duration:2.9,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="whip")

# --- S10 le mont Blanc dedans ne dépasse pas
i = 10
floor2 = "M100 860 L380 860 L450 1060 L630 1060 L700 860 L980 860"
mtn = "M475 1060 L540 720 L605 1060 Z"
html = f"""<div class="cam" id="s10-cam">
{write("s10-t", "LE MONT BLANC ?", 110, 290, 86, INK, center=True)}
<svg class="abs">{hatch("s10w", floor2 + " L980 560 L100 560 Z", 100, 560, 980, 1060, BLUE, -20, 16, 24)}
{ln("M100 560 L980 560", 6, DBLUE, "s10s-ln")}{ln(floor2, 7, INK, "s10f-ln")}
<g id="s10-m">{hatch("s10mk", mtn, 470, 700, 610, 1060, G2, -30, 12, 18)}{ln(mtn + " M515 820 L540 800 L565 820", 6, INK, "s10mt-ln")}</g></svg>
{write("s10-k", "4,8 km : il dépasse même pas", 110, 440, 50, DRED, center=True, font="PH")}</div>"""
js = f"""{show_all("s10")}
{write_js("s10-t", 0.05, 36)}
tl.fromTo("#s10-m",{{y:-700}},{{y:0,duration:0.8,ease:"bounce.out"}},{L(W("couler"),i)-0.2:.2f});
tl.set("#s10-k span",{{opacity:0}},0);{write_js("s10-k", L(W("dépasserait"),i)-0.2, 40)}
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.05,duration:2.4,ease:"none"}},0);
"""
v.scene("s10", html, js, enter="dive")

# --- S11 c'est pire
i = 11
html = f"""{write("s11-t", "C'EST PIRE", 110, 300, 130, DRED, center=True)}
{mascot("choque", "s11-m")}"""
js = f"""
tl.fromTo("#s11-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.03);
{write_js("s11-t", L(W("c'est",29),i)-0.1, 30)}
tl.to("#s11-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("pire",29),i):.2f});
"""
v.scene("s11", html, js, enter="dive")

# --- S12 raison 3 : les continents s'écartent
i = 12
html = f"""<div class="cam" id="s12-cam"><div class="cnt">RAISON 3/3</div>
{write("s12-t", "ILS S'ÉCARTENT", 110, 290, 96, DRED, center=True)}
<svg class="abs"><g id="s12-a">{land("s12a", SA, (60, 500, 330, 1060))}</g><g id="s12-f">{land("s12f", AF, (720, 470, 1020, 1040))}</g>
{ln("M540 520 L520 600 L560 680 L520 760 L560 840 L530 920 L550 1040", 6, DRED, "s12r-ln", 'stroke-dasharray="18 12"')}
{arrow("s12l", 470, 780, 360, 780, 7)}{arrow("s12d", 610, 780, 720, 780, 7)}</svg></div>"""
te = L(W("S'ÉCARTENT"), i)
js = f"""{show_all("s12")}
tl.set("#s12-t span",{{opacity:0}},0);
{write_js("s12-t", te-0.2, 40)}
tl.to("#s12-a",{{x:-60,duration:2.4,ease:"power1.inOut"}},{te-0.6:.2f});
tl.to("#s12-f",{{x:60,duration:2.4,ease:"power1.inOut"}},{te-0.6:.2f});
tl.fromTo("#s12-cam",{{scale:1.06}},{{scale:1,duration:2.6,ease:"none"}},0);
"""
v.scene("s12", html, js, enter="whip")

# --- S13 3,5 cm par an
i = 13
ruler = ln("M260 800 L820 800 L820 880 L260 880 Z", 6, INK, "s13r-ln") + "".join(ln(f"M{260+k*16} 800 L{260+k*16} {830 if k%10 else 850}", 3, INK, "s13t-ln") for k in range(36))
html = f"""<div class="cam" id="s13-cam"><div class="cnt">RAISON 3/3</div>
<div class="hw" style="left:110px;width:860px;text-align:center;top:330px;font-size:190px;color:{DRED}"><span id="s13-n">0</span> CM</div>
{write("s13-k", "par an", 110, 560, 80, INK, center=True)}
<svg class="abs">{ruler}{hatch("s13m", "M260 800 L820 800 L820 880 L260 880 Z", 260, 800, 820, 880, YEL, -20, 12, 18)}</svg>
<div class="src" style="top:960px">Source : GFZ Potsdam</div></div>"""
js = f"""
{counter("s13", "s13-n", 3.5, 0.6, L(W("trois",32.9),i)-0.1, fmt="o.v.toFixed(1).replace('.',',')")}
{write_js("s13-k", L(W("par",33.8),i)-0.1, 40)}
{draw(".s13r-ln", 0.05, 0.4)}{draw(".s13t-ln", 0.2, 0.3, 0.01)}{mark("s13m", L(W("centimètres"),i), 0.5)}
tl.fromTo("#s13-cam",{{scale:1}},{{scale:1.07,duration:2,ease:"none"}},0);
"""
v.scene("s13", html, js, enter="dive")

# --- S14 pont arraché, vitesse des ongles + abruti
i = 14
left_b = bridge("s14l", 80, 520, 640, 3, 6); right_b = bridge("s14r", 560, 1000, 640, 3, 6)
nail = ln("M300 900 Q300 820 360 820 Q420 820 420 900 L420 1000 L300 1000 Z", 5, INK, "s14n-ln") + ln("M310 860 Q360 830 410 860", 4, NOTE, "s14n2-ln")
html = f"""<div class="cam" id="s14-cam">
{write("s14-t", "ARRACHÉ", 110, 290, 110, DRED, center=True)}
<svg class="abs"><g id="s14-l">{left_b}</g><g id="s14-r">{right_b}</g><g id="s14-n" opacity="0">{nail}</g></svg>
{write("s14-k", "= tes ongles", 450, 880, 60, NOTE, font="PH")}
<div class="insult" id="s14-i" style="top:470px;opacity:0">ABRUTI</div>
{mascot("rigole", "s14-m", "left:860px;top:860px;height:470px")}</div>"""
ta = L(W("arraché"), i); ti = L(W("abruti"), i)
js = f"""
{draw(".s14l-ln,.s14r-ln", 0.05, 0.5)}
{write_js("s14-t", ta-0.1, 40)}
tl.to("#s14-l",{{x:-90,rotation:-6,transformOrigin:"0% 100%",duration:1.2,ease:"power2.in"}},{ta:.2f});
tl.to("#s14-r",{{x:90,rotation:6,transformOrigin:"100% 100%",duration:1.2,ease:"power2.in"}},{ta:.2f});
tl.to("#s14-n",{{opacity:1,duration:0.1}},{L(W("ongles"),i)-0.5:.2f});
{draw(".s14n-ln,.s14n2-ln", L(W("ongles"),i)-0.5, 0.3)}
{write_js("s14-k", L(W("ongles"),i)-0.2, 40)}
tl.to("#s14-t",{{opacity:0,duration:0.1}},{ti-0.15:.2f});
tl.fromTo("#s14-m",{{y:500,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(1.8)"}},{ti-0.4:.2f});
tl.fromTo("#s14-i",{{scale:2.4,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s14-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s14", html, js, enter="whip")

# --- S15 CTA
i = 15
car = ln("M380 680 L420 620 L620 620 L680 680 L740 690 L740 740 L340 740 L340 690 Z", 6, INK, "s15c-ln") + ln(ellipse(420, 745, 30, 30) + ellipse(660, 745, 30, 30), 6, INK, "s15w-ln")
html = f"""{write("s15-t", "TU LE PRENDS ?", 110, 280, 86, INK, center=True)}
<svg class="abs">{car}{ln("M120 790 L960 790", 6, NOTE, "s15r-ln")}</svg>
<div class="hw" id="s15-a" style="left:170px;top:420px;font-size:90px;color:{DBLUE};opacity:0">OUI</div>
<div class="hw" id="s15-b" style="left:720px;top:420px;font-size:90px;color:{DRED};opacity:0">NON</div>
{write("s15-c", "en commentaire ↓", 110, 520, 60, DYEL, center=True)}
<img class="masc" id="s15-m" src="assets/mascot/hausse.png" style="top:800px;height:580px"/>"""
js = f"""
tl.fromTo("#s15-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{write_js("s15-t", 0.1, 34)}{draw(".s15c-ln,.s15w-ln,.s15r-ln", L(W("voiture"),i)-0.4, 0.4)}
tl.fromTo("#s15-a",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(3)"}},{L(W("oui"),i):.2f});
tl.fromTo("#s15-b",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(3)"}},{L(W("non"),i):.2f});
{write_js("s15-c", L(W("commentaire"),i)-0.2, 40)}
"""
v.scene("s15", html, js)

v.write(insults=["idiot", "abruti"])
json.dump({"f1": W("Raison", 5.4), "f2": W("Raison", 19.3), "f3": W("Raison", 30.1), "pop": [W("DIX-SEPT"), W("SEPT", 25)],
           "reveal": W("S'ÉCARTENT"), "cta": W("Alors")}, open("marks.json", "w"))
