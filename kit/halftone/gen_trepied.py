#!/usr/bin/env python3
"""Poisson trépied, style Halftone Dossier."""
import sys, json, math
sys.path.insert(0, "/home/claude/work")
from tsqlib import Video, ellipse, mascot, counter
from style_ht import *

v = Video(STYLE, tail=1.4)
W, L = v.W, v.L
v.bounds(["Et", ("C'est", 5), ("Il", 7), "Fait", "Lui", ("Il", 21), ("Fait", 25), "Ses", "Bref", "Mais", ("Fait", 41), ("Les", 45),
          ("Toi", 49), "Alors"])
B = v.B
BODY = "#4E66A8"; BELLY = "#A9BCE3"


def fish(cx, gy, s=1.0, idp="f", boilf=None, antenna_id=None):
    """poisson trépied de profil (tête à droite) posé sur 3 rayons"""
    by = gy - 300 * s
    body = (f"M{cx+170*s} {by} C{cx+150*s} {by-60*s} {cx+40*s} {by-70*s} {cx-60*s} {by-45*s} "
            f"C{cx-130*s} {by-30*s} {cx-170*s} {by-15*s} {cx-210*s} {by-5*s} "
            f"L{cx-250*s} {by-40*s} L{cx-245*s} {by+35*s} L{cx-205*s} {by+12*s} "
            f"C{cx-150*s} {by+30*s} {cx-40*s} {by+55*s} {cx+60*s} {by+50*s} C{cx+130*s} {by+45*s} {cx+175*s} {by+25*s} {cx+170*s} {by} Z")
    belly = (f"M{cx-150*s} {by+25*s} C{cx-40*s} {by+50*s} {cx+60*s} {by+48*s} {cx+150*s} {by+25*s} "
             f"C{cx+60*s} {by+30*s} {cx-40*s} {by+30*s} {cx-150*s} {by+25*s} Z")
    sw = 7 * s
    stilts = (f'<path d="M{cx+20*s} {by+45*s} L{cx+70*s} {gy}" stroke="{INK}" stroke-width="{10*s:.1f}" stroke-linecap="round"/>'
              f'<path d="M{cx-10*s} {by+45*s} L{cx-30*s} {gy}" stroke="{INK}" stroke-width="{10*s:.1f}" stroke-linecap="round"/>'
              f'<path d="M{cx-235*s} {by+25*s} C{cx-260*s} {by+120*s} {cx-280*s} {gy-80*s} {cx-300*s} {gy}" stroke="{INK}" stroke-width="{10*s:.1f}" fill="none" stroke-linecap="round"/>'
              f'<g class="{idp}-feet"><ellipse cx="{cx+70*s}" cy="{gy}" rx="{16*s}" ry="{7*s}" fill="{YEL}" stroke="{INK}" stroke-width="{4*s}"/>'
              f'<ellipse cx="{cx-30*s}" cy="{gy}" rx="{16*s}" ry="{7*s}" fill="{YEL}" stroke="{INK}" stroke-width="{4*s}"/>'
              f'<ellipse cx="{cx-300*s}" cy="{gy}" rx="{16*s}" ry="{7*s}" fill="{YEL}" stroke="{INK}" stroke-width="{4*s}"/></g>')
    aid = f'id="{antenna_id}"' if antenna_id else ""
    ant = (f'<g {aid} class="{idp}-ant"><path d="M{cx+40*s} {by-40*s} C{cx+90*s} {by-180*s} {cx+200*s} {by-240*s} {cx+300*s} {by-230*s}" stroke="{INK}" stroke-width="{6*s:.1f}" fill="none" stroke-linecap="round"/>'
           f'<path d="M{cx+20*s} {by-45*s} C{cx+60*s} {by-200*s} {cx+160*s} {by-280*s} {cx+250*s} {by-290*s}" stroke="{INK}" stroke-width="{6*s:.1f}" fill="none" stroke-linecap="round"/></g>')
    dorsal = ink(f"M{cx-40*s} {by-50*s} L{cx-10*s} {by-110*s} L{cx+40*s} {by-62*s} Z", COBALT, sw * 0.8)
    face = (eye(cx + 120 * s, by - 18 * s, 11 * s, f"{idp}-eye") +
            f'<path d="M{cx+150*s} {by+18*s} Q{cx+160*s} {by+26*s} {cx+170*s} {by+16*s}" stroke="{INK}" stroke-width="{5*s:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{cx+70*s} {by-35*s} Q{cx+80*s} {by} {cx+70*s} {by+35*s}" stroke="{INK}" stroke-width="{4*s:.1f}" fill="none"/>')
    flt = f'filter="url(#{boilf})"' if boilf else ""
    return f'<g id="{idp}" {flt}>{stilts}{ant}{dorsal}{ink(body, BODY, sw)}{ink(belly, BELLY, 0)}{face}</g>'


def seafloor(y=1080):
    return ink(f"M-20 {y} C200 {y-20} 400 {y+15} 560 {y-5} C720 {y-25} 900 {y+10} 1100 {y-10} L1100 1300 L-20 1300 Z", "#C9A96E", 6)


def bubble(sid, x, y, r):
    return f'<circle class="{sid}-bub" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{SKY}" stroke-width="4"/>'


# --- S0 couverture
i = 0
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s0-boil")}</svg>
<div class="cam" id="s0-cam">{hud("s0", "PIÈCE 0")}
<div class="plate" style="left:120px;top:290px;background:{RED}">TU SAVAIS QUE ?</div>
{headline("s0-h", "UN POISSON QUI|TIENT DEBOUT\u00a0?", 370, 74)}
<svg class="abs">{seafloor(1090)}{fish(560, 1080, 1.05, "s0f", "s0-boil")}
<g id="s0-legs" opacity="0">{''.join(f'<circle cx="{x}" cy="1080" r="34" fill="none" stroke="{RED}" stroke-width="7"/>' for x in (634, 528, 245))}</g></svg>
{stamp("s0-st", "3 PATTES", 600, 590, -10, size=64)}</div>"""
t3 = L(W("trois"), i)
js = f"""{hud_js("s0", 4)}{boil_js("s0-boil", 4)}
tl.to(".s0f-ant",{{rotation:-4,svgOrigin:"600 740",duration:0.6,yoyo:true,repeat:5,ease:"sine.inOut"}},0.3);
tl.fromTo("#s0-legs",{{opacity:0}},{{opacity:1,duration:0.05,repeat:3,yoyo:true}},{t3-0.2:.2f});
{slam("s0-st", t3+0.05, cam="s0-cam")}
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.05,duration:{B[1]+0.4:.2f},ease:"none"}},0.3);
"""
v.scene("s0", html, js, enter="cut", bg="halo")

# --- S1 mascotte : personne y croit
i = 1
html = f"""{hud("s1", "AVERTISSEMENT")}
{headline("s1-h", "LE DERNIER|PERSONNE Y CROIT", 300, 78, align="center", left=110, width=800)}
{mascot("moqueur", "s1-m")}{stamp("s1-st", "TOP SECRET", 540, 540, 9, size=56)}"""
js = f"""{hud_js("s1", 3)}
tl.fromTo("#s1-m",{{y:500,scaleY:0.8}},{{y:0,scaleY:1,duration:0.4,ease:"back.out(1.8)"}},0.2);
tl.to("#s1-m",{{rotation:-3,duration:0.45,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.7);
{pop("s1-h", 0.25, 0.02)}
{slam("s1-st", L(W("personne"),i))}
"""
v.scene("s1", html, js, bg="pink")

# --- S2 mugshot : le poisson trépied
i = 2
chart = "".join(f'<line x1="120" y1="{y}" x2="960" y2="{y}" stroke="{INK}" stroke-width="{4 if k%2==0 else 2}" opacity=".7"/>'
                f'<text x="128" y="{y-8}" font-family="Mono" font-weight="800" font-size="24" fill="{INK}">{(1080-y)//4} CM</text>' if k % 2 == 0 else
                f'<line x1="120" y1="{y}" x2="960" y2="{y}" stroke="{INK}" stroke-width="2" opacity=".5"/>'
                for k, y in enumerate(range(1080, 480, -60)))
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s2-boil")}</svg>
<div class="cam" id="s2-cam">{hud("s2", "SUSPECT")}
<svg class="abs">{chart}{fish(580, 1080, 1.0, "s2f", "s2-boil")}</svg>
<div class="plate" id="s2-np" style="left:150px;top:990px;font-size:40px">POISSON TRÉPIED</div>
<div class="note" id="s2-lat" style="left:560px;top:420px;transform:rotate(4deg);font-size:30px">Bathypterois grallator</div></div>{flash("s2-fl")}"""
tp = L(W("trépied"), i)
js = f"""{hud_js("s2", 2)}{boil_js("s2-boil", 2)}
tl.fromTo("#s2-fl",{{opacity:0.5}},{{opacity:0,duration:0.3,immediateRender:false}},0.08);
tl.fromTo("#s2-np",{{y:200}},{{y:0,duration:0.35,ease:"back.out(2)"}},{tp-0.2:.2f});
tl.fromTo("#s2-lat",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tp+0.3:.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.06,duration:2,ease:"none"}},0);
"""
v.scene("s2", html, js, enter="cut", bg="paper")

# --- S3 profondeur 900 - 4700 m, noir total
i = 3
gauge = (f'<rect x="150" y="470" width="70" height="600" rx="35" fill="{PAPER}" stroke="{PAPER}" stroke-width="6" opacity=".15"/>'
         f'<rect id="s3-lvl" x="150" y="470" width="70" height="600" rx="35" fill="{YEL}"/>'
         + "".join(f'<line x1="230" y1="{470+k*60}" x2="262" y2="{470+k*60}" stroke="{PAPER}" stroke-width="4"/>' for k in range(11)))
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s3-boil")}</svg>
<div class="cam" id="s3-cam">{hud("s3", "LIEU", dark=True)}
{headline("s3-h", "PROFONDEUR", 290, 90, color=PAPER, shadow=PINK)}
<svg class="abs">{gauge}<g transform="translate(230 300) scale(0.6)">{fish(560, 1080, 1.0, "s3f", "s3-boil")}</g>
{bubble("s3",720,720,14)}{bubble("s3",760,670,9)}{bubble("s3",690,630,7)}</svg>
<div class="dsp" id="s3-d" style="top:440px;left:290px;width:620px;font-size:120px"><span id="s3-n">0</span> M</div>
<div class="note" id="s3-nt" style="left:330px;top:960px;background:{PAPER}">★ dans le <b>noir total</b></div>
<div class="src" style="color:{PAPER}">Source : FishBase (878 à 4 720 m)</div></div>"""
t9 = L(W("900"), i); tn = L(W("noir"), i)
js = f"""{hud_js("s3", 5)}{boil_js("s3-boil", 5)}
{pop("s3-h", 0.15, 0.03)}
tl.fromTo("#s3-lvl",{{attr:{{height:0}}}},{{attr:{{height:600}},duration:1.6,ease:"power2.inOut"}},{t9:.2f});
{counter("s3", "s3-n", 4700, 1.6, t9, fmt="Math.round(o.v/100)*100")}
tl.fromTo(".s3-bub",{{y:0,opacity:1}},{{y:-160,opacity:0,duration:1.6,stagger:0.3,repeat:2}},0.2);
tl.fromTo("#s3-nt",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tn-0.1:.2f});
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
v.scene("s3", html, js, bg="deep")

# --- S4 pièce 1 : nageoires > 1 m, corps 30 cm
i = 4
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s4-boil")}</svg>
<div class="cam" id="s4-cam">{hud("s4", "PIÈCE 1/3")}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{SKY};text-shadow:none;-webkit-text-stroke:0;opacity:.55">1</div>
{headline("s4-h", "SES NAGEOIRES", 300, 88)}
<svg class="abs">
<g id="s4-bar1"><rect x="150" y="520" width="760" height="70" fill="{YEL}" stroke="{INK}" stroke-width="7"/>
<text x="530" y="572" text-anchor="middle" font-family="Bagel" font-size="54" fill="{INK}">+ DE 1 MÈTRE</text></g>
<g id="s4-bar2"><rect x="150" y="640" width="230" height="70" fill="{PINK}" stroke="{INK}" stroke-width="7"/>
<text x="400" y="692" font-family="Bagel" font-size="54" fill="{INK}">CORPS : 30 CM</text></g>
<g transform="translate(110 260) scale(0.62)">{fish(560, 1080, 1.0, "s4f", "s4-boil")}</g></svg>
<div class="src">Source : Fishes of Australia, Animalia</div></div>"""
tm = L(W("MÈTRE"), i); tc = L(W("corps", 14), i)
js = f"""{hud_js("s4", 6)}{boil_js("s4-boil", 6)}
{pop("s4-h", 0.15, 0.03)}
tl.fromTo("#s4-bar1",{{scaleX:0,transformOrigin:"150px 555px"}},{{scaleX:1,duration:0.5,ease:"power3.out"}},{tm-0.35:.2f});
tl.fromTo("#s4-bar2",{{scaleX:0,transformOrigin:"150px 675px"}},{{scaleX:1,duration:0.4,ease:"back.out(2)"}},{tc:.2f});
tl.fromTo("#s4-cam",{{scale:1}},{{scale:1.05,duration:6,ease:"none"}},0);
"""
v.scene("s4", html, js, bg="paper")

# --- S5 insulte gros bouffon
i = 5
html = f"""{hud("s5", "TÉMOIN")}
{headline("s5-h", "LUI : DES ÉCHASSES", 300, 70, align="center", left=110, width=800)}
<div class="note" id="s5-n" style="left:250px;top:400px;transform:rotate(-3deg)">toi : tu tombes du <b>trottoir</b></div>
<div class="insult" id="s5-i" style="top:500px;opacity:0">GROS BOUFFON</div>
{mascot("blase", "s5-m")}"""
ti = L(W("gros", 20), i)
js = f"""{hud_js("s5", 5)}
tl.fromTo("#s5-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s5-m",{{rotation:2,duration:0.4,yoyo:true,repeat:5,transformOrigin:"50% 100%"}},0.5);
{pop("s5-h", 0.1, 0.02)}
tl.fromTo("#s5-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("Toi",18),i):.2f});
tl.to("#s5-n",{{opacity:0,duration:0.1}},{ti-0.1:.2f});
tl.fromTo("#s5-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s5-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s5", html, js, bg="yel")

# --- S6 trépied d'appareil photo
i = 6
tripod = (ink("M800 520 L940 520 L940 610 L800 610 Z", INK, 5) + f'<circle cx="870" cy="565" r="28" fill="{SKY}" stroke="{PAPER}" stroke-width="5"/>'
          + f'<path d="M870 610 L800 900 M870 610 L870 900 M870 610 L940 900" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s6-boil")}</svg>
<div class="cam" id="s6-cam">{hud("s6", "PIÈCE 1/3")}
{headline("s6-h", "3 APPUIS|DANS LA VASE", 290, 84)}
<svg class="abs">{seafloor(1060)}<g transform="translate(-60 0) scale(0.9)">{fish(560, 1170, 1.0, "s6f", "s6-boil")}</g>
<g id="s6-tp" transform="translate(0 150)">{tripod}</g>
{''.join(f'<g class="s6-k"><circle cx="{x}" cy="{y}" r="30" fill="{RED}" stroke="{INK}" stroke-width="5"/><text x="{x}" y="{y+13}" text-anchor="middle" font-family="Bagel" font-size="38" fill="{PAPER}">{n}</text></g>' for n,(x,y) in enumerate([(507,1000),(410,1000),(173,1000)],1))}</svg>
<div class="note" id="s6-n" style="left:620px;top:1000px;font-size:32px">= trépied photo</div></div>"""
tn = L(W("nageoires", 22), i); tq = L(W("queue"), i); tt = L(W("trépied", 23), i)
js = f"""{hud_js("s6", 5)}{boil_js("s6-boil", 5)}
{pop("s6-h", 0.1, 0.03)}
tl.fromTo(".s6-k",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(3)",stagger:0.25}},{tn-0.2:.2f});
tl.fromTo("#s6-tp",{{x:400}},{{x:0,duration:0.4,ease:"back.out(1.6)"}},{tt-0.3:.2f});
tl.fromTo("#s6-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tt+0.2:.2f});
tl.fromTo("#s6-cam",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},0);
"""
v.scene("s6", html, js, bg="paper")

# --- S7 pièce 2 : immobile face au courant
i = 7
arrows = "".join(f'<path class="s7-ar" d="M1100 {y} L860 {y}" stroke="{SKY}" stroke-width="10" stroke-dasharray="40 30" stroke-linecap="round"/>' for y in (560, 660, 760, 860))
plank = "".join(f'<circle class="s7-pk" cx="{x}" cy="{y}" r="9" fill="{YEL}" stroke="{PAPER}" stroke-width="3"/>' for x, y in [(980, 600), (1040, 700), (930, 780), (1060, 860), (900, 650)])
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s7-boil")}</svg>
<div class="cam" id="s7-cam">{hud("s7", "PIÈCE 2/3", dark=True)}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{COBALT};text-shadow:none;-webkit-text-stroke:0;opacity:.6">2</div>
{headline("s7-h", "IMMOBILE", 290, 110, color=PAPER)}
<svg class="abs">{arrows}{plank}<g transform="translate(-40 40) scale(0.85)">{fish(560, 1140, 1.0, "s7f", "s7-boil")}</g></svg>
{stamp("s7-st", "IL ATTEND", 430, 900, -7, color=YEL, size=70)}</div>"""
tb = L(W("bouffe"), i)
js = f"""{hud_js("s7", 5)}{boil_js("s7-boil", 5)}
{pop("s7-h", 0.1, 0.04)}
tl.fromTo(".s7-ar",{{strokeDashoffset:0}},{{strokeDashoffset:-280,duration:4.5,ease:"none"}},0);
tl.fromTo(".s7-pk",{{x:0}},{{x:-420,duration:4.5,ease:"none",stagger:0.3}},0.2);
{slam("s7-st", tb, cam="s7-cam")}
"""
v.scene("s7", html, js, bg="dark")

# --- S8 antennes : il sent la proie et la pousse dans sa bouche
i = 8
cope = (f'<g id="s8-cp">{ink(ellipse(900, 560, 36, 20), PINK, 5)}<path d="M870 560 L820 530 M870 562 L820 585" stroke="{INK}" stroke-width="4"/>{eye(920,554,6)}</g>')
html = f"""<svg width="0" height="0" style="position:absolute">{boil("s8-boil")}</svg>
<div class="cam" id="s8-cam">{hud("s8", "PIÈCE 2/3")}
{headline("s8-h", "DES ANTENNES", 290, 80)}
<svg class="abs"><g transform="translate(-250 -60) scale(1.4)">{fish(560, 1000, 1.0, "s8f", "s8-boil", antenna_id="s8-ant")}</g>{cope}</svg>
<div class="note" id="s8-n1" style="left:130px;top:520px;transform:rotate(-3deg)">1. il <b>sent</b></div>
<div class="note" id="s8-n2" style="left:130px;top:610px;transform:rotate(2deg)">2. il <b>pousse</b></div>
<div class="note" id="s8-n3" style="left:130px;top:700px;transform:rotate(-2deg)">3. <b>miam</b></div></div>"""
ts = L(W("sent"), i); tpu = L(W("pousse"), i); tbo = L(W("bouche"), i)
js = f"""{hud_js("s8", 5)}{boil_js("s8-boil", 5)}
{pop("s8-h", 0.1, 0.03)}
tl.fromTo("#s8-cp",{{x:250,y:-80}},{{x:0,y:0,duration:1.2,ease:"sine.out"}},0.2);
tl.to("#s8-cp",{{rotation:15,svgOrigin:"900 560",duration:0.2,yoyo:true,repeat:5}},0.4);
tl.fromTo("#s8-n1",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{ts:.2f});
tl.fromTo("#s8-n2",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tpu:.2f});
tl.to("#s8-ant",{{rotation:18,svgOrigin:"600 660",duration:0.25,ease:"power3.in"}},{tpu:.2f});
tl.to("#s8-cp",{{x:-128,y:375,scale:0.4,duration:0.35,ease:"power2.in"}},{tpu+0.1:.2f});
tl.fromTo("#s8-n3",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tbo:.2f});
tl.to("#s8-cp",{{opacity:0,duration:0.05}},{tbo:.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.06,duration:5,ease:"none"}},0);
"""
v.scene("s8", html, js, bg="halo")

# --- S9 insulte espèce d'abruti (livraison)
i = 9
html = f"""{hud("s9", "TÉMOIN")}
{headline("s9-h", "LIVRÉ SANS BOUGER", 290, 70, align="center", left=110, width=800)}
<div class="note" id="s9-n" style="left:270px;top:390px;transform:rotate(3deg)">comme toi le <b>dimanche</b></div>
<div class="insult" id="s9-i" style="top:470px;font-size:104px;opacity:0">ESPÈCE<br>D'ABRUTI</div>
{mascot("moqueur", "s9-m")}"""
ti = L(W("espèce"), i)
js = f"""{hud_js("s9", 5)}
tl.fromTo("#s9-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
{pop("s9-h", 0.15, 0.02)}
tl.fromTo("#s9-n",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("comme",36),i):.2f});
tl.to("#s9-n",{{opacity:0,duration:0.1}},{ti-0.1:.2f});
tl.fromTo("#s9-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s9-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s9", html, js, bg="pink")

# --- S10 mais attends c'est pire
i = 10
html = f"""{hud("s10", "ALERTE", dark=True)}
{headline("s10-h", "C'EST PIRE", 320, 130, color=RED, shadow=YEL, align="center", left=110, width=800)}
{mascot("choque", "s10-m")}"""
js = f"""{hud_js("s10", 2)}
tl.fromTo("#s10-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
{pop("s10-h", L(W("c'est",40),i)-0.1, 0.05)}
tl.to("#s10-m",{{x:8,duration:0.05,yoyo:true,repeat:7}},{L(W("pire",40),i):.2f});
"""
v.scene("s10", html, js, enter="cut", bg="dark")

# --- S11 pièce 3 : mâle ET femelle
i = 11
html = f"""<div class="cam" id="s11-cam">{hud("s11", "PIÈCE 3/3")}
<div class="dsp" style="top:250px;left:420px;width:600px;font-size:520px;color:{SKY};text-shadow:none;-webkit-text-stroke:0;opacity:.55">3</div>
{headline("s11-h", "IL EST…", 290, 100)}
<div class="dsp" id="s11-m" style="top:470px;left:120px;width:380px;font-size:220px;color:{COBALT}">♂</div>
<div class="dsp" id="s11-f" style="top:470px;left:520px;width:380px;font-size:220px;color:{PINK}">♀</div>
<div class="plate" id="s11-p1" style="left:170px;top:760px;font-size:44px">MÂLE</div>
<div class="plate" id="s11-p2" style="left:560px;top:760px;font-size:44px">FEMELLE</div>
{stamp("s11-st", "LES DEUX !", 270, 880, -8, size=86)}
<div class="src">Source : Deep Sea News (hermaphrodite simultané)</div></div>{flash("s11-fl")}"""
tm = L(W("MÂLE"), i); tf = L(W("FEMELLE"), i); tmt = L(W("temps", 44), i)
js = f"""{hud_js("s11", 4)}
{pop("s11-h", 0.1, 0.05)}
tl.fromTo("#s11-m,#s11-p1",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tm:.2f});
tl.fromTo("#s11-f,#s11-p2",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tf:.2f});
{slam("s11-st", tmt, cam="s11-cam", flash="s11-fl")}
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.06,duration:4,ease:"none"}},0);
"""
v.scene("s11", html, js, bg="halo")

# --- S12 pourquoi : partenaire super rare (radar vide)
i = 12
radar = (f'<circle cx="540" cy="760" r="270" fill="#0F1730" stroke="{SKY}" stroke-width="6"/>'
         + "".join(f'<circle cx="540" cy="760" r="{r}" fill="none" stroke="{SKY}" stroke-width="3" opacity=".6"/>' for r in (90, 180))
         + f'<path d="M270 760 H810 M540 490 V1030" stroke="{SKY}" stroke-width="3" opacity=".6"/>'
         + f'<g id="s12-sw"><path d="M540 760 L540 490 A270 270 0 0 1 730 570 Z" fill="{SKY}" opacity=".35"/></g>')
html = f"""<div class="cam" id="s12-cam">{hud("s12", "ENQUÊTE", dark=True)}
{headline("s12-h", "UN PARTENAIRE\u00a0?", 290, 84, color=PAPER)}
<svg class="abs">{radar}<circle cx="540" cy="760" r="12" fill="{YEL}"/></svg>
<div class="plate" id="s12-p" style="left:300px;top:1000px;background:{RED};font-size:40px">0 SIGNAL</div>
<div class="src" style="color:{PAPER};top:1085px">Hypothèse des scientifiques</div></div>"""
tr = L(W("rare"), i)
js = f"""{hud_js("s12", 4)}
{pop("s12-h", 0.1, 0.03)}
tl.fromTo("#s12-sw",{{rotation:0,svgOrigin:"540 760"}},{{rotation:720,svgOrigin:"540 760",duration:4,ease:"none"}},0);
tl.fromTo("#s12-p",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tr-0.3:.2f});
tl.fromTo("#s12-cam",{{scale:1}},{{scale:1.05,duration:4,ease:"none"}},0);
"""
v.scene("s12", html, js, bg="dark")

# --- S13 insulte tocard (Tinder)
i = 13
phone = (ink("M640 330 L860 330 Q880 330 880 350 L880 700 Q880 720 860 720 L640 720 Q620 720 620 700 L620 350 Q620 330 640 330 Z", PAPER, 7)
         + f'<text x="750" y="500" text-anchor="middle" font-family="Bagel" font-size="110" fill="{RED}">0</text>'
         + f'<text x="750" y="570" text-anchor="middle" font-family="Mono" font-weight="800" font-size="40" fill="{INK}">MATCH</text>')
html = f"""{hud("s13", "TÉMOIN")}
<svg class="abs"><g id="s13-ph" style="transform-origin:750px 525px">{phone}</g></svg>
<div class="insult" id="s13-i" style="top:400px;left:60px;width:560px;font-size:110px;opacity:0">TOCARD</div>
{mascot("rigole", "s13-m", "left:420px")}"""
ti = L(W("tocard"), i)
js = f"""{hud_js("s13", 3)}
tl.fromTo("#s13-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.05);
tl.fromTo("#s13-ph",{{scale:0,rotation:-20}},{{scale:1,rotation:6,duration:0.35,ease:"back.out(2.5)"}},{L(W("match"),i)-0.2:.2f});
tl.fromTo("#s13-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s13-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
v.scene("s13", html, js, bg="yel")

# --- S14 CTA
i = 14
html = f"""{hud("s14", "TA RÉPONSE")}
{headline("s14-h", "T'AURAIS TENU|COMBIEN À 4000\u00a0M\u00a0?", 280, 66, align="center", left=110, width=800)}
<div class="note" id="s14-a" style="left:130px;top:490px;font:400 52px 'Bagel';background:{SKY}">1 = 1 SECONDE</div>
<div class="note" id="s14-b" style="left:470px;top:585px;font:400 52px 'Bagel';background:{PINK}">2 = 0 SECONDE</div>
<div class="plate" id="s14-c" style="left:230px;top:700px">DIS-LE EN COMMENTAIRE ↓</div>
<img class="masc" id="s14-m" src="assets/mascot/hausse.png" style="top:790px;height:620px"/>"""
js = f"""{hud_js("s14", 6)}
tl.fromTo("#s14-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
{pop("s14-h", 0.1, 0.02)}
tl.fromTo("#s14-a",{{scale:0,rotation:-8}},{{scale:1,rotation:-3,duration:0.3,ease:"back.out(3)"}},{L(W("Un",52),i):.2f});
tl.fromTo("#s14-b",{{scale:0,rotation:8}},{{scale:1,rotation:3,duration:0.3,ease:"back.out(3)"}},{L(W("Deux",52),i):.2f});
tl.fromTo("#s14-c",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3}},{L(W("Dis-le"),i):.2f});
tl.to("#s14-a,#s14-b",{{y:-10,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{L(W("Dis-le"),i)+0.3:.2f});
"""
v.scene("s14", html, js, bg="paper")

v.write(insults=["gros", "bouffon", "espèce", "d'abruti", "tocard"])
json.dump({"f1": W("Fait"), "f2": W("Fait", 25), "f3": W("Fait", 41), "pop": [W("4700"), W("MÈTRE"), W("pousse")],
           "reveal": W("FEMELLE"), "cta": W("Alors")}, open("marks.json", "w"))
