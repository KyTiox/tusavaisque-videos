#!/usr/bin/env python3
"""Le sang le plus rare du monde (Rhésus nul), style Sketchnote."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
import tsqlib
tsqlib.SPEED = 1
from tsqlib import Video, ellipse, mascot, counter
from style_sk import *

v = Video(STYLE, tail=1.6)
W, L = v.W, v.L
v.bounds([("Et", 3.5), "D'abord", ("Fait", 10.5), "Ouais", ("Fait", 16), ("En", 19.3), ("Et", 22.3), ("Mais", 25.4),
          ("Fait", 27), ("Il", 29.5), ("Le", 34), ("Et", 36.6), "Alors"])
B = v.B
RED = "rgba(215,50,46,.55)"; DRED = "#D7322E"


def drop_d(cx, cy, s=1.0):
    return (f"M{cx} {cy-110*s} C{cx+20*s} {cy-70*s} {cx+80*s} {cy-10*s} {cx+80*s} {cy+40*s} "
            f"C{cx+80*s} {cy+90*s} {cx+40*s} {cy+120*s} {cx} {cy+120*s} C{cx-40*s} {cy+120*s} {cx-80*s} {cy+90*s} {cx-80*s} {cy+40*s} "
            f"C{cx-80*s} {cy-10*s} {cx-20*s} {cy-70*s} {cx} {cy-110*s} Z")


def drop(cls, cx, cy, s=1.0, col=RED, w=6):
    d = drop_d(cx, cy, s)
    return f'{hatch(cls, d, cx-85*s, cy-115*s, cx+85*s, cy+125*s, col, -30, 12, 18)}{ln(d, w, INK, f"{cls}-ln")}'


def arrow(cls, x0, y0, x1, y1, w=5, col=INK):
    a = math.atan2(y1 - y0, x1 - x0); h = 26
    d = (f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{x1 - h*math.cos(a-0.45):.0f} {y1 - h*math.sin(a-0.45):.0f} L{x1:.0f} {y1:.0f} "
         f"L{x1 - h*math.cos(a+0.45):.0f} {y1 - h*math.sin(a+0.45):.0f}")
    return ln(d, w, col, f"{cls}-ln")


def show_all(sid):
    return f'tl.set("#{sid}-root .ln,#{sid}-root [class$=-ln],#{sid}-root [class$=-mk]",{{strokeDashoffset:0}},0);tl.set("#{sid}-root .hw span",{{opacity:1}},0);'


GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


def chips(sid, top, size=58, cols=4, x0=140, dx=210, dy=120):
    out = ""
    for k, g in enumerate(GROUPS):
        x = x0 + (k % cols) * dx; y = top + (k // cols) * dy
        out += f'<div class="hw {sid}-ch" style="left:{x}px;top:{y}px;font-size:{size}px;width:170px;text-align:center;opacity:0">{g}</div>'
    return out


# --- S0 couverture (déjà dessinée à la frame 0)
html = f"""<div class="cam" id="s0-cam">
{write("s0-k", "Tu savais que ?", 120, 280, 62, NOTE, font="PH")}
{banner("s0b", 110, 370, 860, 120, "LE SANG LE PLUS RARE", 62)}
{write("s0-t", "DU MONDE", 120, 510, 120, DYEL, center=True)}
<svg class="abs">{drop("s0d", 540, 870, 1.35, YEL, 8)}
{ln("M380 1000 Q540 1060 700 1000", 3, NOTE, "s0u-ln")}</svg>
{write("s0-n", "moins de 50 personnes", 120, 1030, 48, NOTE, center=True, font="PH")}</div>"""
js = f"""{show_all("s0")}
tl.to("#s0-root svg",{{y:-10,duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut"}},0.3);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.06,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="none")

# --- S1 mascotte : tu vas courir vérifier ton groupe
i = 1
html = f"""{write("s1-k", "à la fin…", 120, 290, 60, NOTE, font="PH")}
{write("s1-t", "TU VAS VÉRIFIER|TON GROUPE", 110, 370, 86, INK, center=True)}
<svg class="abs">{ln("M300 590 Q540 560 780 590", 8, DYEL, "s1u-ln")}</svg>
{mascot("reflechit", "s1-m")}"""
js = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.1);
tl.to("#s1-m",{{rotation:-3,duration:0.4,yoyo:true,repeat:2,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.5);
{write_js("s1-k", 0.1, 40)}{write_js("s1-t", L(W("courir"),i)-0.3, 34)}{draw(".s1u-ln", L(W("groupe"),i), 0.3)}
"""
v.scene("s1", html, js)

# --- S2 la base : A B AB O et +/- = 8 groupes
i = 2
html = f"""<div class="cam" id="s2-cam">
{write("s2-t", "LA BASE", 110, 290, 86, INK, center=True)}
<svg class="abs">{"".join(drop(f"s2d{k}", 210 + k * 220, 560, 0.62, RED, 5) for k in range(4))}
{ln("M150 860 H930", 4, NOTE, "s2l-ln")}</svg>
{"".join(f'<div class="hw s2-lb" style="left:{130 + k*220}px;top:520px;width:160px;text-align:center;font-size:58px;opacity:0">{g}</div>' for k, g in enumerate(["A", "B", "AB", "O"]))}
{write("s2-pm", "+ ou −", 110, 720, 80, DYEL, center=True)}
{chips("s2", 890, 50, 8, 85, 112, 0)}
{write("s2-e", "= 8 GROUPES", 110, 990, 70, INK, center=True)}</div>"""
lbl = [L(W("A", 6.5), i), L(W("B", 6.5), i), L(W("AB", 7.5), i), L(W("O", 8.4), i)]
js = f"""
{write_js("s2-t", 0.1, 30)}
""" + "".join(f'{draw(f".s2d{k}-ln", lbl[k]-0.15, 0.3)}{mark(f"s2d{k}", lbl[k], 0.15)}' for k in range(4)) + f"""
tl.to(".s2-lb",{{opacity:1,duration:0.05,stagger:{{each:0.45}}}},{lbl[0]:.2f});
{write_js("s2-pm", L(W("plus",8.5),i)-0.1, 30)}
{draw(".s2l-ln", L(W("huit",9.5),i)-0.3, 0.3)}
tl.to(".s2-ch",{{opacity:1,duration:0.05,stagger:0.05}},{L(W("huit",9.5),i)-0.2:.2f});
{write_js("s2-e", L(W("huit",9.5),i), 40)}
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},0);
"""
v.scene("s2", html, js)

# --- S3 fait 1 : A et O = plus de 8 Français sur 10
i = 3
cx, cy, r = 540, 760, 230
ang = 0.86 * 2 * math.pi
ex, ey = cx + r * math.sin(ang), cy - r * math.cos(ang)
sector = f"M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 1 1 {ex:.0f} {ey:.0f} Z"
circ = ellipse(cx, cy, r, r)
html = f"""<div class="cam" id="s3-cam"><div class="cnt">FAIT 1/3</div>
{write("s3-t", "EN FRANCE", 110, 290, 86, INK, center=True)}
<svg class="abs">{hatch("s3p", sector, cx-r, cy-r, cx+r, cy+r, RED, -30, 14, 22)}{ln(circ, 6, INK, "s3c-ln")}{ln(f"M{cx} {cy} L{cx} {cy-r} M{cx} {cy} L{ex:.0f} {ey:.0f}", 5, INK, "s3r-ln")}</svg>
{write("s3-ao", "A + O", 380, 700, 90, INK, center=True, width=320)}
<div class="hw" style="left:110px;width:860px;text-align:center;top:1000px;font-size:80px;color:{DRED}">+ DE <span id="s3-n">0</span> SUR 10</div>
<div class="src" style="top:420px">Source : EFS</div></div>"""
t8 = L(W("HUIT", 12.5), i)
js = f"""
{write_js("s3-t", 0.1, 30)}
{draw(".s3c-ln", 0.2, 0.5)}
{write_js("s3-ao", L(W("A", 11.9),i), 30)}
{draw(".s3r-ln", L(W("O", 12.2),i), 0.2)}{mark("s3p", L(W("O", 12.2),i), 0.8)}
{counter("s3", "s3-n", 8, 0.5, max(0.2, t8-0.4))}
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s3", html, js)

# --- S4 insulte tocard
i = 4
html = f"""{write("s4-t", "T'ES PAS|SI UNIQUE", 110, 290, 90, INK, center=True)}
<div class="insult" id="s4-i" style="top:500px;opacity:0">TOCARD</div>
{mascot("blase", "s4-m")}"""
ti = L(W("tocard"), i)
js = f"""
tl.fromTo("#s4-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s4-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:3,transformOrigin:"50% 100%"}},0.5);
{write_js("s4-t", L(W("pas",14.5),i)-0.2, 36)}
tl.fromTo("#s4-i",{{scale:2.4,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s4-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s4", html, js, enter="dive")

# --- S5 fait 2 : O- donneur universel
i = 5
targets = [(150, 1000), (290, 1000), (430, 1000), (570, 1000), (710, 1000), (850, 1000), (220, 1090), (780, 1090)]
arrows = "".join(arrow("s5a", 540, 660, 230 + k * 88, 930, 4) for k in range(8))
html = f"""<div class="cam" id="s5-cam"><div class="cnt">FAIT 2/3</div>
{banner("s5b", 160, 290, 760, 110, "DONNEUR UNIVERSEL", 60)}
<svg class="abs">{drop("s5d", 540, 560, 0.8, RED, 6)}{arrows}</svg>
<div class="hw" style="left:440px;top:540px;width:200px;text-align:center;font-size:76px">O−</div>
{chips("s5", 950, 44, 8, 150, 88, 0)}</div>"""
tu = L(W("donneur"), i)
js = f"""
{draw(".s5d-ln", 0.1, 0.4)}{mark("s5d", 0.3, 0.3)}
{banner_js("s5b", tu-0.3)}
{draw(".s5a-ln", tu, 0.4, 0.06)}
tl.to(".s5-ch",{{opacity:1,duration:0.05,stagger:0.06}},{tu+0.2:.2f});
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:3.5,ease:"none"}},0);
"""
v.scene("s5", html, js)

# --- S6 en urgence
i = 6
bag = "M400 520 L680 520 Q700 520 700 540 L700 860 Q700 900 660 900 L420 900 Q380 900 380 860 L380 540 Q380 520 400 520 Z"
tube = "M540 900 L540 960 Q540 1020 620 1020 L820 1020"
cross = "M820 560 h40 v-40 h40 v40 h40 v40 h-40 v40 h-40 v-40 h-40 Z"
html = f"""<div class="cam" id="s6-cam">
{write("s6-t", "EN URGENCE", 110, 290, 96, DRED, center=True)}
{write("s6-q", "groupe inconnu ?", 110, 410, 56, NOTE, center=True, font="PH")}
<svg class="abs">{hatch("s6b", bag, 380, 520, 700, 900, RED, -30, 14, 22)}{ln(bag, 6, INK, "s6b-ln")}{ln(tube, 6, INK, "s6t-ln")}
{hatch("s6x", cross, 820, 520, 940, 640, RED, -30, 10, 16)}{ln(cross, 5, INK, "s6x-ln")}</svg>
<div class="hw" id="s6-o" style="left:380px;top:640px;width:320px;text-align:center;font-size:120px;opacity:0">O−</div></div>"""
js = f"""
{write_js("s6-t", 0.1, 30)}
{draw(".s6x-ln", 0.2, 0.3)}{mark("s6x", 0.4, 0.2)}
{write_js("s6-q", L(W("connaît"),i)-0.2, 40)}
{draw(".s6b-ln", L(W("lui"),i)-0.4, 0.5)}{mark("s6b", L(W("lui"),i), 0.5)}
tl.fromTo("#s6-o",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.2,ease:"power4.in"}},{L(W("lui"),i):.2f});
{draw(".s6t-ln", L(W("transfuse"),i)-0.2, 0.5)}
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.06,duration:3,ease:"none"}},0);
"""
v.scene("s6", html, js, enter="dive")

# --- S7 AB+ reçoit de tout le monde
i = 7
arrows = "".join(arrow("s7a", 230 + k * 88, 560, 540, 790, 4) for k in range(8))
html = f"""<div class="cam" id="s7-cam">
{chips("s7", 470, 44, 8, 150, 88, 0)}
<svg class="abs">{arrows}{drop("s7d", 540, 920, 0.8, RED, 6)}</svg>
<div class="hw" style="left:420px;top:900px;width:240px;text-align:center;font-size:72px">AB+</div>
{write("s7-t", "REÇOIT DE|TOUT LE MONDE", 110, 280, 70, INK, center=True)}</div>"""
js = f"""
tl.to(".s7-ch",{{opacity:1,duration:0.05,stagger:0.05}},0.1);
{draw(".s7d-ln", L(W("AB",22),i)-0.1, 0.4)}{mark("s7d", L(W("AB",22),i)+0.1, 0.3)}
{draw(".s7a-ln", L(W("recevoir"),i)-0.1, 0.4, 0.06)}
{write_js("s7-t", L(W("recevoir"),i), 32)}
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.05,duration:3.3,ease:"none"}},0);
"""
v.scene("s7", html, js)

# --- S8 ça devient chelou
i = 8
html = f"""{write("s8-t", "ÇA DEVIENT|CHELOU", 110, 300, 110, DRED, center=True)}
{mascot("choque", "s8-m")}"""
js = f"""
tl.fromTo("#s8-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
{write_js("s8-t", L(W("devient"),i)-0.2, 40)}
tl.to("#s8-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("chelou"),i):.2f});
"""
v.scene("s8", html, js, enter="dive")

# --- S9 fait 3 : sang Rhésus nul (sang doré)
i = 9
html = f"""<div class="cam" id="s9-cam"><div class="cnt">FAIT 3/3</div>
{banner("s9b", 140, 290, 800, 120, "RHÉSUS NUL", 76)}
{write("s9-k", "le « sang doré »", 110, 440, 60, NOTE, center=True, font="PH")}
<svg class="abs">{drop("s9d", 540, 800, 1.3, YEL, 8)}
{"".join(star for star in [ln(f"M{x} {y-24} L{x+7} {y-7} L{x+24} {y} L{x+7} {y+7} L{x} {y+24} L{x-7} {y+7} L{x-24} {y} L{x-7} {y-7} Z", 4, INK, "s9s-ln") for x, y in [(330, 640), (760, 700), (720, 1000), (340, 940)]])}</svg></div>"""
tr = L(W("Rhésus", 27), i)
js = f"""
{banner_js("s9b", tr-0.3)}
{draw(".s9d-ln", 0.1, 0.5)}{mark("s9d", 0.4, 0.6)}
{draw(".s9s-ln", L(W("nul"),i), 0.3, 0.08)}
{write_js("s9-k", L(W("nul"),i)+0.2, 40)}
tl.to("#s9-root svg",{{y:-10,duration:0.4,yoyo:true,repeat:3,ease:"sine.inOut"}},0.5);
tl.fromTo("#s9-cam",{{scale:1}},{{scale:1.07,duration:3,ease:"none"}},0);
"""
v.scene("s9", html, js, enter="dive")

# --- S10 tous les antigènes manquent, moins de 50 personnes
i = 10
cross = "".join(ln(f"M{x-28} {y-28} L{x+28} {y+28} M{x+28} {y-28} L{x-28} {y+28}", 7, DRED, "s10x-ln") for x, y in [(250, 470), (400, 450), (540, 440), (680, 450), (830, 470)])
dots = "".join(ln(ellipse(x, y, 34, 34), 4, INK, "s10o-ln") for x, y in [(250, 470), (400, 450), (540, 440), (680, 450), (830, 470)])
people = ""
for k in range(10):
    x = 180 + k * 80
    people += ln(f"{ellipse(x, 900, 18, 18)} M{x} 920 L{x} 980 M{x-22} 945 L{x+22} 945 M{x} 980 L{x-16} 1020 M{x} 980 L{x+16} 1020", 4, INK, "s10p-ln")
html = f"""<div class="cam" id="s10-cam">
{write("s10-t", "TOUS LES ANTIGÈNES", 110, 280, 70, INK, center=True)}
<svg class="abs">{dots}{cross}{people}</svg>
<div class="hw" style="left:110px;width:860px;text-align:center;top:590px;font-size:180px;color:{DRED}">&lt; <span id="s10-n">0</span></div>
{write("s10-k", "personnes connues au monde", 110, 800, 54, NOTE, center=True, font="PH")}
<div class="src" style="top:1040px">Source : Cleveland Clinic, BBC</div></div>"""
t50 = L(W("CINQUANTE"), i)
js = f"""
{write_js("s10-t", 0.05, 34)}
{draw(".s10o-ln", 0.1, 0.4, 0.05)}
{draw(".s10x-ln", L(W("TOUS"),i), 0.2, 0.08)}
{counter("s10", "s10-n", 50, 0.6, max(0.2, t50-0.3))}
{draw(".s10p-ln", t50+0.2, 0.3, 0.05)}
{write_js("s10-k", L(W("connues"),i)-0.1, 40)}
tl.to("#s10-cam",{{x:10,duration:0.04,yoyo:true,repeat:5}},{t50+0.3:.2f});
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
v.scene("s10", html, js)

# --- S11 le pire : recevoir QUE du Rhésus nul
i = 11
html = f"""<div class="cam" id="s11-cam">
{write("s11-t", "LE PIRE ?", 110, 280, 100, DRED, center=True)}
<svg class="abs">{drop("s11a", 300, 760, 0.85, YEL, 6)}{drop("s11b", 780, 760, 0.85, YEL, 6)}
{arrow("s11r", 400, 760, 670, 760, 7)}
{drop("s11c", 540, 1010, 0.45, RED, 4)}{ln("M480 950 L600 1070 M600 950 L480 1070", 8, DRED, "s11x-ln")}</svg>
{write("s11-k", "QUE du Rhésus nul", 110, 430, 74, INK, center=True)}</div>"""
js = f"""
{write_js("s11-t", 0.05, 30)}
{draw(".s11a-ln", L(W("Elles"),i)-0.1, 0.3)}{mark("s11a", L(W("Elles"),i), 0.3)}
{write_js("s11-k", L(W("QUE"),i)-0.1, 40)}
{draw(".s11r-ln", L(W("QUE"),i), 0.3)}
{draw(".s11b-ln", L(W("Rhésus",35),i), 0.3)}{mark("s11b", L(W("Rhésus",35),i)+0.1, 0.3)}
{draw(".s11c-ln", L(W("nul",35.5),i), 0.2)}{mark("s11c", L(W("nul",35.5),i), 0.2)}{draw(".s11x-ln", L(W("nul",35.5),i)+0.2, 0.2)}
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.05,duration:3,ease:"none"}},0);
"""
v.scene("s11", html, js, enter="whip")

# --- S12 insulte gros crétin
i = 12
html = f"""{write("s12-t", "MÊME PAS|TON GROUPE", 110, 290, 86, INK, center=True)}
<div class="insult" id="s12-i" style="top:500px;opacity:0">GROS CRÉTIN</div>
{mascot("moqueur", "s12-m")}"""
ti = L(W("gros", 37), i)
js = f"""
tl.fromTo("#s12-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.to("#s12-m",{{rotation:-2,duration:0.3,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
{write_js("s12-t", L(W("connais"),i)-0.1, 36)}
tl.fromTo("#s12-i",{{scale:2.4,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s12-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s12", html, js, enter="dive")

# --- S13 CTA
i = 13
html = f"""{write("s13-t", "T'ES QUEL GROUPE ?", 110, 280, 80, INK, center=True)}
{chips("s13", 400, 56, 4, 140, 210, 90)}
{write("s13-c", "en commentaire ↓", 110, 600, 60, DYEL, center=True)}
<img class="masc" id="s13-m" src="assets/mascot/pouce.png" style="top:720px;height:620px"/>"""
js = f"""
tl.fromTo("#s13-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{write_js("s13-t", 0.1, 34)}
tl.fromTo(".s13-ch",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,stagger:0.07,ease:"back.out(3)"}},{L(W("groupe",39.5),i)-0.3:.2f});
{write_js("s13-c", L(W("commentaire"),i)-0.2, 40)}
"""
v.scene("s13", html, js)

v.write(insults=["tocard", "gros", "crétin"])
json.dump({"f1": W("Fait", 10.5), "f2": W("Fait", 16), "f3": W("Fait", 27), "pop": [W("HUIT", 12.5), W("donneur")],
           "reveal": W("CINQUANTE"), "cta": W("Alors")}, open("marks.json", "w"))
