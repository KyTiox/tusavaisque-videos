#!/usr/bin/env python3
"""Vidéo gleeking, style Mid-century Cartoon (Lemo-Opuscar), HyperFrames."""
import json, math, os, re

SPEED = 1.06
D = 47.6
words = [w for w in json.load(open("words.json"))["words"]
         if w["type"] == "word" and not w["text"].startswith("[")]
for w in words:
    w["s"] = w["start"] / SPEED
    w["e"] = w["end"] / SPEED

def W(txt, after=0.0):
    """temps (vidéo) du 1er mot qui commence par txt, après le temps brut 'after'"""
    for w in words:
        if w["start"] >= after - 1e-6 and w["text"].lower().strip(",.…!?:").startswith(txt.lower()):
            return w["s"]
    raise SystemExit(f"mot introuvable {txt} après {after}")

RAW = [0, 2.83, 5.2, 10.97, 14.99, 17.05, 21.06, 22.65, 27.94, 31.87, 33.14, 36.73, 41.6, 46.82, 50.6]
B = [r / SPEED for r in RAW]
B[-1] = D
OV = 0.35  # recouvrement pour les transitions

# palette : papier crème, encre chaude, complémentaires atomic-age
INK = "#2B2420"; PAPER = "#F4E9D2"; CORAL = "#E8735A"; MUSTARD = "#E2B33C"
TURQ = "#3FA7A0"; POWDER = "#9CC3D5"; OLIVE = "#9AA457"; PLUM = "#8C5A7A"; SAND = "#E9D3A8"; RED = "#C8412D"
WATER = "#5FC6E0"
GROUNDS = {  # (mur, sol)
    "mustard": ("#EBC768", "#C99A2E"), "turq": ("#7CC3BC", "#3E9189"), "powder": ("#B9D6E2", "#83AFC4"),
    "coral": ("#F0A08A", "#D5664D"), "olive": ("#C2C98A", "#8E9748"), "plum": ("#B98FA9", "#835372"),
    "sand": ("#F0DFBC", "#D7B985"),
}

FONTS = """@font-face{font-family:'Alfa';src:url('assets/fonts/AlfaSlabOne-Regular.ttf')}
@font-face{font-family:'Oleo';src:url('assets/fonts/OleoScript-Bold.ttf')}
@font-face{font-family:'Jost';src:url('assets/fonts/Jost.ttf');font-weight:100 900}"""

BASECSS = FONTS + f"""
#root{{position:absolute;inset:0;overflow:hidden}}
.cam{{position:absolute;inset:0;transform-origin:540px 760px}}
svg.abs{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.ttl{{position:absolute;left:90px;width:900px;text-align:center;font:400 104px/1.02 'Alfa';color:{INK};text-transform:uppercase}}
.kick{{position:absolute;left:90px;width:900px;text-align:center;font:400 78px/1 'Oleo';color:{INK}}}
.tag{{position:absolute;padding:14px 26px 14px 22px;background:{PAPER};border:4px solid {INK};border-radius:18px;font:600 40px/1.1 'Jost';color:{INK};white-space:nowrap;box-shadow:7px 7px 0 rgba(43,36,32,.35)}}
.tag b{{color:{RED}}}
.src{{position:absolute;left:0;width:1080px;top:1060px;text-align:center;font:500 26px 'Jost';color:{INK};opacity:.75}}
.insult{{position:absolute;left:40px;width:1000px;text-align:center;font:400 140px/1 'Alfa';color:{RED};text-transform:uppercase}}
.masc{{position:absolute;left:540px;top:650px;height:780px;transform:translateX(-50%);filter:drop-shadow(14px 14px 0 rgba(43,36,32,.28))}}
"""

def plate(c, dx=7, dy=7):
    return f"text-shadow:{dx}px {dy}px 0 {c}"

# ---------- dessin "toon" : aplat décalé + trait d'encre cassé ----------
def toon(d, fill, sw=5, extra="", dash="140 16 70 12"):
    f = f'<path class="cel" d="{d}" fill="{fill}" transform="translate(7 6)"/>' if fill != "none" else ""
    return (f'<g {extra}>{f}<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/></g>')

def ellipse(cx, cy, rx, ry):
    return f"M{cx-rx} {cy} A{rx} {ry} 0 1 0 {cx+rx} {cy} A{rx} {ry} 0 1 0 {cx-rx} {cy} Z"

def star4(cx, cy, r, c=PAPER, cls="spk"):
    k = r * 0.28
    d = f"M{cx} {cy-r} L{cx+k} {cy-k} L{cx+r} {cy} L{cx+k} {cy+k} L{cx} {cy+r} L{cx-k} {cy+k} L{cx-r} {cy} L{cx-k} {cy-k} Z"
    return f'<path class="{cls}" d="{d}" fill="{c}" stroke="{INK}" stroke-width="3"/>'

def burst(cx, cy, r1, r2, n, c, extra=""):
    pts = []
    for i in range(2 * n):
        a = math.pi * i / n - math.pi / 2
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}")
    return toon("M" + " L".join(pts) + " Z", c, 4, extra, dash="400 10")

def rays(cx, cy, n=30, c="#FFFFFF", op=0.22):
    s = []
    for i in range(n):
        a1 = 2 * math.pi * i / n; a2 = a1 + math.pi / n
        R = 1800
        s.append(f'<path d="M{cx} {cy} L{cx+R*math.cos(a1):.0f} {cy+R*math.sin(a1):.0f} L{cx+R*math.cos(a2):.0f} {cy+R*math.sin(a2):.0f} Z" fill="{c}" opacity="{op}"/>')
    return "".join(s)

def ground(name, horizon=1180, raysat=None):
    wall, floor = GROUNDS[name]
    r = rays(540, raysat, 30) if raysat else ""
    return (f'<svg class="abs"><rect width="1080" height="1920" fill="{wall}"/>'
            f'<g class="rays">{r}</g>'
            f'<rect y="{horizon}" width="1080" height="{1920-horizon}" fill="{floor}"/>'
            f'<path d="M-10 {horizon} H300 M340 {horizon} H760 M796 {horizon} H1090" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'</svg>')

def medallion(cx, cy, r, txt, fill=INK, col=PAPER, fs=None):
    fs = fs or int(r * 0.9)
    return (f'<g class="med" style="transform-origin:{cx}px {cy}px">'
            f'<circle cx="{cx+7}" cy="{cy+6}" r="{r}" fill="{CORAL}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy+fs*0.36}" text-anchor="middle" font-family="Alfa" font-size="{fs}" fill="{col}">{txt}</text></g>')

def mascot(pose, idx):
    return f'<img class="masc" id="{idx}" src="assets/mascot/{pose}.png"/>'

# ---------- personnages géométriques ----------
def head(cx, cy, skin="#F2C9A0", hair=INK, mouth="smile", s=1.0, idp="h"):
    """tête en oeuf, nez dans le contour, yeux points"""
    rx, ry = 120 * s, 150 * s
    # contour qui intègre le nez à droite
    d = (f"M{cx} {cy-ry} C{cx+rx*1.05} {cy-ry} {cx+rx*1.0} {cy-ry*0.25} {cx+rx*0.98} {cy-ry*0.05} "
         f"L{cx+rx*1.22} {cy+ry*0.18} L{cx+rx*0.96} {cy+ry*0.28} "
         f"C{cx+rx*0.9} {cy+ry*0.95} {cx+rx*0.4} {cy+ry} {cx} {cy+ry} "
         f"C{cx-rx*1.1} {cy+ry} {cx-rx*1.05} {cy-ry} {cx} {cy-ry} Z")
    hairp = (f"M{cx-rx*0.98} {cy-ry*0.1} C{cx-rx*1.05} {cy-ry*1.15} {cx+rx*0.9} {cy-ry*1.3} {cx+rx*0.98} {cy-ry*0.35} "
             f"C{cx+rx*0.3} {cy-ry*0.7} {cx-rx*0.3} {cy-ry*0.55} {cx-rx*0.98} {cy-ry*0.1} Z")
    eyes = (f'<g class="eyes"><ellipse cx="{cx-rx*0.18}" cy="{cy-ry*0.12}" rx="{11*s}" ry="{15*s}" fill="{INK}"/>'
            f'<ellipse cx="{cx+rx*0.42}" cy="{cy-ry*0.12}" rx="{11*s}" ry="{15*s}" fill="{INK}"/></g>')
    if mouth == "smile":
        m = f'<path d="M{cx-rx*0.05} {cy+ry*0.45} Q{cx+rx*0.25} {cy+ry*0.65} {cx+rx*0.55} {cy+ry*0.42}" stroke="{INK}" stroke-width="{6*s}" fill="none" stroke-linecap="round"/>'
    else:  # bouche ronde qui s'ouvre (bâillement)
        m = (f'<g id="{idp}-m" style="transform-origin:{cx+rx*0.22}px {cy+ry*0.5}px">'
             f'<ellipse cx="{cx+rx*0.22}" cy="{cy+ry*0.5}" rx="{40*s}" ry="{46*s}" fill="#5A2230" stroke="{INK}" stroke-width="{5*s}"/>'
             f'<ellipse cx="{cx+rx*0.22}" cy="{cy+ry*0.68}" rx="{26*s}" ry="{14*s}" fill="#E07C8C"/></g>')
    return f'<g id="{idp}">{toon(d, skin, 5*s)}{toon(hairp, hair, 4*s, dash="600 1")}{eyes}{m}</g>'

def body(cx, top, c, s=1.0):
    d = f"M{cx-110*s} {top+40*s} Q{cx} {top-10*s} {cx+110*s} {top+40*s} L{cx+150*s} {top+380*s} L{cx-150*s} {top+380*s} Z"
    return toon(d, c, 5 * s)

# ---------- scènes ----------
scenes = []

def scene(sid, gname, html, js, raysat=None, enter="iris", horizon=1180):
    i = len(scenes)
    scenes.append(dict(id=sid, html=ground(gname, horizon, raysat) + html, js=js, enter=enter, i=i))

def L(t, i):
    """temps local dans la scène i"""
    return max(0.0, t - B[i])

# --- S0 : couverture / accroche
i = 0
mouth_cx, mouth_cy = 540, 900
mouth = (
    toon(ellipse(mouth_cx, mouth_cy, 300, 200), CORAL, 6) +                       # lèvres
    toon(ellipse(mouth_cx, mouth_cy + 10, 235, 140), "#5A2230", 5, dash="900 1") +  # bouche
    f'<g id="s0-tg" style="transform-origin:540px 960px">' +
    toon(f"M330 990 C340 800 740 800 750 990 C700 1030 380 1030 330 990 Z", "#E07C8C", 5) +     # langue levée
    toon("M540 840 L540 975", "none", 4, dash="999 1") + '</g>' +
    f'<g id="s0-holes"><ellipse cx="505" cy="1015" rx="13" ry="9" fill="{INK}"/><ellipse cx="575" cy="1015" rx="13" ry="9" fill="{INK}"/></g>'
)
jets = (f'<path id="s0-j1" d="M505 1015 C380 1050 200 940 120 740" stroke="{WATER}" stroke-width="18" fill="none" stroke-linecap="round"/>'
        f'<path id="s0-j2" d="M575 1015 C700 1050 880 940 960 740" stroke="{WATER}" stroke-width="18" fill="none" stroke-linecap="round"/>')
drops = "".join(f'<ellipse class="s0-d" cx="{x}" cy="{y}" rx="11" ry="15" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
                for x, y in [(110, 690), (150, 650), (970, 690), (930, 640), (90, 760), (990, 760)])
html0 = f"""
<div class="cam" id="s0-cam">
<div class="kick" style="top:300px;color:{INK};{plate(CORAL,5,5)}">Tu savais que ?</div>
<div class="ttl" style="top:390px;font-size:80px;{plate(PAPER)}">2 PISTOLETS À EAU<br>SOUS TA LANGUE ?</div>
<svg class="abs">{burst(540, 910, 320, 270, 16, SAND, 'id="s0-burst" style="transform-origin:540px 910px"')}
{mouth}{jets}{drops}{star4(200,560,26)}{star4(890,1020,22)}{star4(860,560,18)}</svg>
</div>"""
t_eau = L(W("EAU"), i)
js0 = f"""
tl.fromTo("#s0-j1,#s0-j2",{{strokeDasharray:1200,strokeDashoffset:1200}},{{strokeDashoffset:0,duration:0.45,ease:"power2.out"}},0.35);
tl.fromTo(".s0-d",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(3)",stagger:0.04}},0.7);
tl.to("#s0-burst",{{rotation:20,duration:3,ease:"none"}},0);
tl.to("#s0-tg",{{transformOrigin:"50% 50%",y:-14,duration:0.25,yoyo:true,repeat:5,ease:"sine.inOut"}},0.3);
tl.fromTo("#s0-cam",{{scale:1}},{{scale:1.05,duration:{B[1]-B[0]+OV:.2f},ease:"none"}},0.3);
"""
scene("s0", "mustard", html0, js0, enter="none")

# --- S1 : mascotte moqueuse "le dernier"
i = 1
html1 = f"""<div class="kick" id="s1-k" style="top:300px;font-size:70px">et le dernier…</div>
<div class="ttl" id="s1-t" style="top:390px;{plate(PAPER)}">PERSONNE<br>Y CROIT</div>
{mascot("moqueur","s1-m")}"""
js1 = f"""
tl.fromTo("#s1-m",{{y:500,scale:0.7}},{{y:0,scale:1,duration:0.4,ease:"back.out(1.8)"}},0.15);
tl.to("#s1-m",{{rotation:-3,duration:0.5,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 100%"}},0.6);
tl.fromTo("#s1-k",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0.1);
tl.fromTo("#s1-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("personne",2.8),i):.2f});
"""
scene("s1", "turq", html1, js1, raysat=1000)

# --- S2 : miroir, langue levée, call-out sur les 2 trous
i = 2
mirror = (toon(ellipse(400, 740, 230, 280), "#D9B35A", 6) + toon(ellipse(400, 740, 195, 245), "#DDEEF3", 5, dash="999 1"))
face = head(390, 700, s=1.0, mouth="open", idp="s2h")
callout = (f'<g id="s2-co" style="transform-origin:800px 470px">'
           f'<path d="M500 820 L700 560" stroke="{INK}" stroke-width="5" stroke-dasharray="14 10"/>'
           f'<circle cx="807" cy="476" r="200" fill="{CORAL}"/>'
           f'<circle cx="800" cy="470" r="200" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
           f'<clipPath id="s2-cl"><circle cx="800" cy="470" r="195"/></clipPath><g clip-path="url(#s2-cl)">'
           f'<rect x="590" y="260" width="420" height="420" fill="#E9A0A8"/>'
           f'<path d="M600 300 C720 420 880 420 1000 300 L1000 260 L600 260 Z" fill="#E07C8C" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M800 380 L800 560" stroke="#C8606E" stroke-width="12" stroke-linecap="round"/>'
           f'<g id="s2-holes"><ellipse cx="740" cy="560" rx="34" ry="26" fill="#F0B6BC" stroke="{INK}" stroke-width="4"/>'
           f'<ellipse cx="860" cy="560" rx="34" ry="26" fill="#F0B6BC" stroke="{INK}" stroke-width="4"/>'
           f'<ellipse cx="740" cy="562" rx="9" ry="7" fill="{INK}"/><ellipse cx="860" cy="562" rx="9" ry="7" fill="{INK}"/></g>'
           f'</g></g>')
html2 = f"""<div class="cam" id="s2-cam">
<div class="ttl" id="s2-t" style="top:300px;font-size:84px;width:560px;left:60px;text-align:left;{plate(PAPER)}">SOULÈVE<br>TA LANGUE</div>
<svg class="abs">{mirror}<g id="s2-face">{face}</g>{callout}</svg>
<div class="tag" id="s2-tag1" style="left:610px;top:700px">★ 2 petits trous</div>
<div class="tag" id="s2-tag2" style="left:150px;top:960px">★ glandes <b>sous-mandibulaires</b></div>
<div class="src">Source : NCBI StatPearls</div></div>"""
js2 = f"""
tl.fromTo("#s2-t",{{x:-600}},{{x:0,duration:0.35,ease:"steps(5)"}},0.2);
tl.fromTo("#s2-face",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.3}},0.3);
tl.fromTo("#s2h-m",{{transformOrigin:"50% 50%",scaleY:0.3}},{{scaleY:1.25,duration:0.35,ease:"back.out(2)"}},{L(W("langue",5.5),i):.2f});
tl.fromTo("#s2-co",{{scale:0}},{{scale:1,duration:0.35,ease:"back.out(2)"}},{L(W("les",6.8),i):.2f});
tl.fromTo("#s2-tag1",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("trous",7),i):.2f});
tl.to("#s2-holes",{{scale:1.12,transformOrigin:"50% 50%",duration:0.2,yoyo:true,repeat:5}},{L(W("trous",7),i):.2f});
tl.fromTo("#s2-tag2",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{L(W("glandes",9),i):.2f});
tl.fromTo("#s2-cam",{{scale:1}},{{scale:1.04,duration:6,ease:"none"}},0);
"""
scene("s2", "powder", html2, js2)

# --- S3 : 70 %
i = 3
R = 230
circ = 2 * math.pi * R
html3 = f"""<div class="cam" id="s3-cam">
<div class="ttl" style="top:300px;font-size:80px;{plate(PAPER)}">TA SALIVE AU REPOS</div>
<svg class="abs">
<circle cx="547" cy="726" r="{R+40}" fill="{CORAL}" opacity=".6"/>
<circle cx="540" cy="720" r="{R+40}" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>
<circle id="s3-pie" cx="540" cy="720" r="{R/2}" fill="none" stroke="{TURQ}" stroke-width="{R}" transform="rotate(-90 540 720)"
 stroke-dasharray="{math.pi*R:.1f}" stroke-dashoffset="{math.pi*R:.1f}"/>
<circle cx="540" cy="720" r="{R}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="200 14"/>
{star4(250,470,24)}{star4(840,1000,20)}
</svg>
<div id="s3-num" class="ttl" style="top:640px;font-size:150px;color:{PAPER};-webkit-text-stroke:6px {INK};paint-order:stroke fill"><span id="s3-n">0</span> %</div>
<div class="tag" id="s3-tag" style="left:270px;top:1000px">★ 2 glandes = <b>~70 %</b></div>
<div class="src">Source : NCBI StatPearls (salive non stimulée)</div></div>"""
t70 = L(W("SOIXANTE"), i)
js3 = f"""
tl.to("#s3-pie",{{strokeDashoffset:{math.pi*R*0.3:.1f},duration:0.7,ease:"power2.out"}},{t70:.2f});
var o3={{v:0}};tl.to(o3,{{v:70,duration:0.7,ease:"power2.out",onUpdate:function(){{var e=document.getElementById("s3-n");if(e)e.textContent=Math.round(o3.v);}}}},{t70:.2f});
tl.fromTo("#s3-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{t70+0.8:.2f});
tl.fromTo("#s3-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
scene("s3", "coral", html3, js3)

# --- S4 : insulte gros teubé
i = 4
html4 = f"""<div class="kick" style="top:300px;font-size:66px">toute la journée…</div>
<div class="insult" id="s4-i" style="top:400px;-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">GROS TEUBÉ</div>
{mascot("blase","s4-m")}"""
ti = L(W("gros", 16), i)
js4 = f"""
tl.fromTo("#s4-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s4-m",{{rotation:2,duration:0.4,yoyo:true,repeat:3,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s4-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{ti:.2f});
tl.to("#s4-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{ti+0.18:.2f});
"""
scene("s4", "olive", html4, js4, raysat=1000, enter="wipe")

# --- S5 : 1,5 L par jour
i = 5
bottle = (toon("M450 520 L630 520 L630 590 C700 630 720 680 720 740 L720 1040 C720 1070 700 1080 680 1080 L400 1080 C380 1080 360 1070 360 1040 L360 740 C360 680 380 630 450 590 Z", "#EAF4F6", 6) +
          f'<clipPath id="s5-cl"><path d="M450 520 L630 520 L630 590 C700 630 720 680 720 740 L720 1040 C720 1070 700 1080 680 1080 L400 1080 C380 1080 360 1070 360 1040 L360 740 C360 680 380 630 450 590 Z"/></clipPath>'
          f'<g clip-path="url(#s5-cl)"><rect id="s5-liq" x="340" y="1090" width="400" height="600" fill="{WATER}"/>'
          f'<path id="s5-wave" d="M340 1090 Q390 1070 440 1090 T540 1090 T640 1090 T740 1090 L740 1110 L340 1110 Z" fill="{WATER}"/></g>'
          + toon("M440 470 L640 470 L640 520 L440 520 Z", CORAL, 5) +
          f'<g id="s5-eyes"><ellipse cx="500" cy="800" rx="14" ry="20" fill="{INK}"/><ellipse cx="580" cy="800" rx="14" ry="20" fill="{INK}"/>'
          f'<path d="M505 860 Q540 885 575 860" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
html5 = f"""<div class="cam" id="s5-cam">
<div class="ttl" style="top:300px;font-size:90px;{plate(PAPER)}"><span id="s5-n">0</span> LITRE</div>
<div class="kick" style="top:410px;font-size:64px;color:{PAPER};{plate(INK,4,4)}">de bave par jour</div>
<svg class="abs">{bottle}{star4(250,700,22)}{star4(830,640,26)}{star4(820,980,18)}</svg>
<div class="src">Source : NCBI (0,5 à 1,5 L de salive par jour)</div></div>"""
tL = L(W("LITRE"), i)
js5 = f"""
tl.to("#s5-liq",{{y:-520,duration:{tL+0.8:.2f},ease:"power1.inOut"}},0.2);
tl.to("#s5-wave",{{y:-520,duration:{tL+0.8:.2f},ease:"power1.inOut"}},0.2);
tl.to("#s5-wave",{{x:-100,duration:0.6,repeat:6,ease:"none"}},0.2);
var o5={{v:0}};tl.to(o5,{{v:1.5,duration:{tL+0.6:.2f},ease:"power1.out",onUpdate:function(){{var e=document.getElementById("s5-n");if(e)e.textContent=o5.v.toFixed(1).replace(".",",");}}}},0.2);
tl.fromTo("#s5-eyes",{{y:0}},{{y:-8,duration:0.2,yoyo:true,repeat:7}},0.4);
tl.fromTo("#s5-cam",{{scale:1}},{{scale:1.05,duration:4.5,ease:"none"}},0);
"""
scene("s5", "turq", html5, js5)

# --- S6 : mais attends c'est pire
i = 6
html6 = f"""<div class="ttl" id="s6-t" style="top:330px;font-size:120px;color:{RED};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">C'EST PIRE</div>
{mascot("choque","s6-m")}"""
js6 = f"""
tl.to(".rays",{{rotation:25,transformOrigin:"540px 1000px",duration:2,ease:"none"}},0);
tl.fromTo("#s6-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.05);
tl.fromTo("#s6-t",{{scale:2.5,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"power4.in"}},{L(W("c'est",21.5),i):.2f});
"""
scene("s6", "mustard", html6, js6, raysat=1000, enter="wipe")

# --- S7 : bâillement, glandes écrasées, jet, cobra
i = 7
face7 = head(470, 640, s=1.3, mouth="open", idp="s7h")
glands = (f'<g id="s7-gl">' + toon(ellipse(470, 930, 70, 40), MUSTARD, 5) + toon(ellipse(640, 930, 70, 40), MUSTARD, 5) + '</g>'
          f'<path id="s7-mus1" d="M330 990 Q470 870 560 960" stroke="{RED}" stroke-width="10" fill="none" stroke-dasharray="18 12"/>')
jet7 = f'<path id="s7-jet" d="M545 760 C700 700 900 640 1060 380" stroke="{WATER}" stroke-width="22" fill="none" stroke-linecap="round"/>'
cobra = (f'<g id="s7-cobra" style="transform-origin:850px 1080px">' +
         toon("M760 1100 C760 1000 900 1010 880 930 C860 850 760 860 780 760 C800 680 900 690 900 690 C960 700 960 790 900 800 C860 805 850 860 900 890 C960 930 940 1100 760 1100 Z", OLIVE, 5) +
         f'<circle cx="880" cy="735" r="8" fill="{INK}"/>'
         f'<path d="M905 735 C960 720 1000 700 1040 650" stroke="{WATER}" stroke-width="10" fill="none" stroke-linecap="round" id="s7-cj"/></g>')
html7 = f"""<div class="cam" id="s7-cam">
<div class="ttl" id="s7-t" style="top:290px;font-size:76px;{plate(PAPER)}">BÂILLEMENT = PRESSION</div>
<svg class="abs">{glands}<g id="s7-face">{face7}</g>{jet7}{cobra}</svg>
<div class="tag" id="s7-tag" style="left:110px;top:1000px">★ les muscles <b>écrasent</b> les glandes</div>
<div class="tag" id="s7-tag2" style="left:610px;top:1110px;opacity:0">★ cobra cracheur</div></div>"""
tb = L(W("bâilles", 22.8), i); te = L(W("écrasent"), i); tj = L(W("JET"), i); tc = L(W("cobra"), i)
js7 = f"""
tl.fromTo("#s7-t",{{x:700}},{{x:0,duration:0.35,ease:"steps(5)"}},0.15);
tl.fromTo("#s7h-m",{{transformOrigin:"50% 50%",scaleY:0.3,scaleX:0.8}},{{scaleY:2.0,scaleX:1.3,duration:0.5,ease:"back.out(1.6)"}},{tb:.2f});
tl.fromTo("#s7-gl",{{transformOrigin:"50% 50%",scaleY:1}},{{scaleY:0.55,scaleX:1.15,duration:0.25,ease:"power3.in"}},{te:.2f});
tl.fromTo("#s7-mus1",{{opacity:0}},{{opacity:1,duration:0.1}},{te:.2f});
tl.fromTo("#s7-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{te+0.1:.2f});
tl.fromTo("#s7-jet",{{strokeDasharray:900,strokeDashoffset:900}},{{strokeDashoffset:0,duration:0.35,ease:"power3.out"}},{tj-0.1:.2f});
tl.to("#s7-cam",{{x:-10,duration:0.05,yoyo:true,repeat:5}},{tj:.2f});
tl.fromTo("#s7-cobra",{{scale:0}},{{scale:1,duration:0.35,ease:"back.out(2.5)"}},{tc-0.1:.2f});
tl.fromTo("#s7-cj",{{strokeDasharray:200,strokeDashoffset:200}},{{strokeDashoffset:0,duration:0.25}},{tc+0.3:.2f});
tl.to("#s7-tag",{{opacity:0,duration:0.15}},{tc-0.15:.2f});
tl.fromTo("#s7-tag2",{{scale:0,opacity:1}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(3)"}},{tc+0.1:.2f});
tl.fromTo("#s7-cam",{{scale:1}},{{scale:1.06,duration:5.5,ease:"none"}},0);
"""
scene("s7", "powder", html7, js7)

# --- S8 : LE GLEEKING, un perso arrose l'autre
i = 8
p1 = body(300, 830, TURQ, 0.9) + head(300, 700, s=0.85, mouth="open", idp="s8a")
p2 = (f'<g id="s8-b">' + body(800, 830, MUSTARD, 0.9) +
      f'<g transform="translate(1600 0) scale(-1 1)">{head(800, 700, skin="#C98E62", s=0.85, idp="s8b")}</g></g>')
jet8 = f'<path id="s8-jet" d="M360 760 C480 640 620 640 720 690" stroke="{WATER}" stroke-width="14" fill="none" stroke-linecap="round"/>'
splash = "".join(f'<ellipse class="s8-sp" cx="{x}" cy="{y}" rx="10" ry="14" fill="{WATER}" stroke="{INK}" stroke-width="3"/>' for x, y in [(730, 660), (760, 640), (700, 640), (780, 690)])
html8 = f"""<div class="cam" id="s8-cam">
<div class="kick" style="top:290px;font-size:64px">ça s'appelle le</div>
<div class="ttl" id="s8-t" style="top:370px;font-size:140px;font-family:'Oleo';text-transform:none;color:{CORAL};-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,7,7)}">gleeking</div>
<svg class="abs">{p1}{p2}{jet8}{splash}{burst(930,600,60,34,10,PAPER,'id="s8-ex" style="transform-origin:930px 600px"')}
<text id="s8-ext" x="930" y="628" text-anchor="middle" font-family="Alfa" font-size="80" fill="{RED}">!</text></svg></div>"""
tg = L(W("gleeking"), i); ta = L(W("arrosé"), i)
js8 = f"""
tl.fromTo("#s8-t",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.5,ease:"none"}},{tg:.2f});
tl.fromTo("#s8a-m",{{transformOrigin:"50% 50%",scale:0.4}},{{scale:1.1,duration:0.3}},{ta-0.4:.2f});
tl.fromTo("#s8-jet",{{strokeDasharray:500,strokeDashoffset:500}},{{strokeDashoffset:0,duration:0.3,ease:"power3.out"}},{ta-0.15:.2f});
tl.fromTo(".s8-sp",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.25,ease:"back.out(3)",stagger:0.04}},{ta+0.15:.2f});
tl.fromTo("#s8-ex,#s8-ext",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.25,ease:"back.out(3)"}},{ta+0.2:.2f});
tl.to("#s8-b",{{x:30,rotation:4,transformOrigin:"800px 1200px",duration:0.25}},{ta+0.2:.2f});
tl.fromTo("#s8-cam",{{scale:1}},{{scale:1.05,duration:4,ease:"none"}},0);
"""
scene("s8", "coral", html8, js8)

# --- S9 : insulte espèce d'abruti
i = 9
html9 = f"""<div class="insult" id="s9-i" style="top:330px;font-size:118px;-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">ESPÈCE<br>D'ABRUTI</div>
{mascot("moqueur","s9-m")}"""
ti9 = L(W("espèce"), i)
js9 = f"""
tl.fromTo("#s9-m",{{y:500}},{{y:0,duration:0.3,ease:"back.out(2)"}},0.0);
tl.fromTo("#s9-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{max(0.1,ti9):.2f});
tl.to("#s9-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{max(0.1,ti9)+0.18:.2f});
"""
scene("s9", "plum", html9, js9, raysat=1000, enter="wipe")

# --- S10 : sur commande (coupe de profil, langue appuie)
i = 10
prof = (toon("M200 1050 C160 820 220 560 420 520 C560 500 640 560 700 640 L820 700 L740 760 C760 800 750 860 700 880 L700 1050 Z", "#F2C9A0", 6) +
        toon("M450 760 C520 700 640 700 700 760 C690 800 620 830 560 830 C500 830 460 800 450 760 Z", "#5A2230", 5) +
        f'<g id="s10-tg" style="transform-origin:470px 800px">' + toon("M460 800 C520 760 620 760 690 790 C650 815 560 825 460 815 Z", "#E07C8C", 4) + '</g>' +
        toon(ellipse(540, 880, 55, 30), MUSTARD, 4))
jet10 = f'<path id="s10-jet" d="M700 800 C800 760 900 700 1000 560" stroke="{WATER}" stroke-width="16" fill="none" stroke-linecap="round"/>'
html10 = f"""<div class="cam" id="s10-cam">
<svg class="abs">{medallion(540, 380, 80, "?", fs=90)}</svg>
<div class="ttl" id="s10-t" style="top:470px;font-size:84px;{plate(PAPER)}">SUR COMMANDE</div>
<svg class="abs"><g transform="translate(150 240) scale(0.72)">{prof}<circle cx="560" cy="620" r="16" fill="{INK}"/>{toon("M220 700 C200 540 330 470 470 480 C560 486 620 520 640 560 C520 540 380 560 300 720 Z", INK, 4, dash="999 1")}{jet10}</g></svg>
<div class="tag" id="s10-tag" style="left:150px;top:1010px">★ la langue <b>appuie</b> sur la glande</div></div>"""
tsc = L(W("sur", 34.3), i); tap = L(W("appuyant"), i)
js10 = f"""
tl.fromTo(".med",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},0.15);
tl.fromTo("#s10-t",{{x:-700}},{{x:0,duration:0.3,ease:"steps(5)"}},{tsc:.2f});
tl.to("#s10-tg",{{transformOrigin:"0% 50%",rotation:-18,duration:0.3,ease:"power2.in"}},{tap:.2f});
tl.fromTo("#s10-jet",{{strokeDasharray:600,strokeDashoffset:600}},{{strokeDashoffset:0,duration:0.3,ease:"power3.out"}},{tap+0.3:.2f});
tl.fromTo("#s10-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tap:.2f});
tl.fromTo("#s10-cam",{{scale:1}},{{scale:1.05,duration:4,ease:"none"}},0);
"""
scene("s10", "sand", html10, js10)

# --- S11 : bâillement contagieux
i = 11
heads = "".join(head(190 + k * 330, 720 + (k % 2) * 50, skin=["#F2C9A0", "#C98E62", "#E8B48A"][k], s=0.95, mouth="open", idp=f"s11h{k}") for k in range(3))
html11 = f"""<div class="cam" id="s11-cam">
<div class="ttl" style="top:300px;font-size:84px;{plate(PAPER)}">LE BÂILLEMENT<br>EST CONTAGIEUX</div>
<svg class="abs">{heads}

</svg>
<div class="tag" id="s11-tag" style="left:200px;top:1000px;transform:rotate(-6deg);font-size:54px;font-family:'Alfa';color:{RED}">même en l'entendant !</div>
<div class="src" style="top:1100px">Source : études sur le bâillement contagieux</div></div>"""
tb11 = L(W("bâillement"), i); tc11 = L(W("cerveau", 39), i); tbb = L(W("bâiller", 40.5), i)
js11 = f"""
tl.fromTo("#s11h0-m",{{transformOrigin:"50% 50%",scaleY:0.3}},{{scaleY:1.6,duration:0.4,yoyo:true,repeat:1,repeatDelay:0.5}},{tb11-0.6:.2f});
tl.fromTo("#s11h1-m",{{transformOrigin:"50% 50%",scaleY:0.3}},{{scaleY:1.6,duration:0.4,yoyo:true,repeat:1,repeatDelay:0.5}},{tc11-0.2:.2f});
tl.fromTo("#s11h2-m",{{transformOrigin:"50% 50%",scaleY:0.3}},{{scaleY:1.8,duration:0.4}},{tbb-0.2:.2f});
tl.fromTo("#s11-tag",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{tb11:.2f});
tl.fromTo("#s11-cam",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},0);
"""
scene("s11", "powder", html11, js11)

# --- S12 : tu bâilles ? débile, écran arrosé
i = 12
splat = "".join(f'<ellipse class="s12-d" cx="{x}" cy="{y}" rx="{r}" ry="{r*1.3:.0f}" fill="{WATER}" opacity=".85" stroke="{INK}" stroke-width="3"/>'
                for x, y, r in [(180, 420, 40), (320, 300, 22), (820, 360, 50), (930, 520, 26), (150, 760, 30), (900, 860, 44), (560, 330, 18), (700, 980, 24), (260, 1000, 34)])
html12 = f"""<div class="ttl" id="s12-t" style="top:300px;font-size:100px;{plate(PAPER)}">TU BÂILLES ?</div>
<div class="insult" id="s12-i" style="top:420px;font-size:130px;opacity:0;-webkit-text-stroke:5px {INK};paint-order:stroke fill;{plate(PAPER,8,8)}">DÉBILE</div>
{mascot("rigole","s12-m")}
<svg class="abs">{splat}</svg>"""
td = L(W("débile"), i); tar = L(W("arroser"), i)
js12 = f"""
tl.fromTo("#s12-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.to("#s12-m",{{rotation:-3,duration:0.3,yoyo:true,repeat:7,transformOrigin:"50% 100%"}},0.5);
tl.fromTo("#s12-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},{L(W("t'es",42.5),i):.2f});
tl.to("#s12-t",{{opacity:0,duration:0.1}},{td-0.1:.2f});
tl.fromTo("#s12-i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in"}},{td:.2f});
tl.to("#s12-i",{{x:"+=12",duration:0.04,yoyo:true,repeat:9}},{td+0.18:.2f});
tl.fromTo(".s12-d",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.2,ease:"back.out(4)",stagger:0.05}},{tar:.2f});
"""
scene("s12", "mustard", html12, js12, raysat=1000, enter="wipe")

# --- S13 : CTA oui / non
i = 13
html13 = f"""<div class="ttl" id="s13-t" style="top:290px;font-size:86px;{plate(PAPER)}">T'AS DÉJÀ GLEEKÉ<br>SUR QUELQU'UN ?</div>
<div class="tag" id="s13-oui" style="left:170px;top:520px;font:400 96px 'Alfa';padding:18px 46px;background:{CORAL}">OUI</div>
<div class="tag" id="s13-non" style="left:620px;top:520px;font:400 96px 'Alfa';padding:18px 46px;background:{POWDER}">NON</div>
<div class="kick" id="s13-c" style="top:680px;font-size:60px">en commentaire ↓</div>
<img class="masc" id="s13-m" src="assets/mascot/pouce.png" style="top:760px;height:700px"/>"""
js13 = f"""
tl.fromTo("#s13-m",{{y:500}},{{y:0,duration:0.35,ease:"back.out(1.8)"}},0.1);
tl.fromTo("#s13-t",{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},0.15);
tl.fromTo("#s13-oui",{{scale:0,rotation:-10}},{{scale:1,rotation:-4,duration:0.3,ease:"back.out(3)"}},{L(W("Oui",48.5),i):.2f});
tl.fromTo("#s13-non",{{scale:0,rotation:10}},{{scale:1,rotation:4,duration:0.3,ease:"back.out(3)"}},{L(W("non",49),i):.2f});
tl.fromTo("#s13-c",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{L(W("commentaire",49.5),i):.2f});
tl.to("#s13-oui,#s13-non",{{y:-10,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{L(W("commentaire",49.5),i):.2f});
"""
scene("s13", "turq", html13, js13, raysat=1000)

# ---------- écriture ----------
os.makedirs("compositions", exist_ok=True)
JIT = 0  # graine pour le décalage des aplats

def comp(sid, html, js, dur, enter):
    # aplats décalés re-tirés sur deux (12 i/s), déterministe
    n = int(dur * 12) + 1
    jit = (f'var cels="#{sid}-root .cel";'
           f'for(var k=0;k<{n};k++){{var a=Math.sin(k*12.9898+{len(sid)})*43758.5453,b=Math.sin(k*78.233+{len(sid)})*12345.678;'
           f'tl.set(cels,{{x:((a-Math.floor(a))*4-2).toFixed(1),y:((b-Math.floor(b))*4-2).toFixed(1)}},k/12);}}')
    if "cel" not in html: jit = ""
    ent = ""
    if enter == "iris":
        ent = 'tl.fromTo("#%s-root",{clipPath:"circle(0%% at 540px 760px)"},{clipPath:"circle(150%% at 540px 760px)",duration:0.4,ease:"power2.in"},0);' % sid
    elif enter == "wipe":
        ent = 'tl.fromTo("#%s-root",{clipPath:"inset(100%% 0 0 0)"},{clipPath:"inset(0%% 0 0 0)",duration:0.3,ease:"power2.out"},0);' % sid
    spk = 'tl.to("#%s-root .spk",{rotation:90,transformOrigin:"50%% 50%%",duration:1,repeat:%d,ease:"none"},0);' % (sid, max(0,int(dur)-1))
    return f"""<template><style>{BASECSS}</style>
<div id="{sid}-root" data-composition-id="{sid}" data-width="1080" data-height="1920" data-layout-allow-overlap style="position:absolute;inset:0;overflow:hidden">
{html}
</div>
<script>var tl=gsap.timeline({{paused:true}});
{ent}{jit}{spk}{js}
window.__timelines["{sid}"]=tl;</script></template>"""

parts = []
for s in scenes:
    i = s["i"]
    start = B[i]
    end = B[i + 1] + (OV if i < len(scenes) - 1 else 0)
    dur = round(end - start, 3)
    open(f"compositions/{s['id']}.html", "w").write(comp(s["id"], s["html"], s["js"], dur, s["enter"]))
    parts.append(f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
                 f'data-start="{start:.3f}" data-duration="{dur}" data-track-index="{1 + i % 2}" data-width="1080" data-height="1920" style="z-index:{10+i}"></div>')

# ---------- sous-titres : carte papier, mot courant en corail ----------
INSULTS = {"gros", "teubé.", "espèce", "d'abruti.", "débile,"}
groups, cur = [], []
for w in words:
    if w["text"] in "?!:…" : continue
    cur.append(w)
    end_punct = w["text"][-1] in ",.?!…:"
    if len(cur) >= 4 or sum(len(x["text"])+1 for x in cur) > 20 or (end_punct and len(cur) >= 2) or w["text"][-1] in ".?!":
        groups.append(cur); cur = []
if cur: groups.append(cur)
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    g0 = g[0]["s"] - 0.05
    g1 = groups[gi + 1][0]["s"] - 0.05 if gi + 1 < len(groups) else D
    g1 = min(g1, g[-1]["e"] + 0.6)
    spans = []
    for wi, w in enumerate(g):
        t = w["text"].strip(",.…!?:")
        ins = w["text"].lower() in INSULTS
        spans.append(f'<span id="w{gi}_{wi}" class="{"ins" if ins else ""}">{t}</span>')
        cap_js.append(f'tl.set("#w{gi}_{wi}",{{color:"{RED if ins else CORAL}",scale:1.08}},{w["s"]:.3f});'
                      f'tl.set("#w{gi}_{wi}",{{color:"{RED if ins else INK}",scale:1}},{w["e"]+0.02:.3f});')
    cap_html.append(f'<div class="cg" id="g{gi}"><span class="st">✦</span> {" ".join(spans)} <span class="st">✦</span></div>')
    cap_js.append(f'tl.fromTo("#g{gi}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.12}},{g0:.3f});tl.set("#g{gi}",{{opacity:0}},{g1:.3f});')
caps = f"""<template><style>{FONTS}
#cap-root{{position:absolute;inset:0}}
.cg{{position:absolute;left:540px;top:1150px;transform:translateX(-50%);max-width:960px;white-space:nowrap;opacity:0;
padding:16px 34px;background:{PAPER};border:4px solid {INK};border-radius:28px;box-shadow:8px 7px 0 {CORAL};
font:600 50px/1.15 'Jost';color:{INK};text-transform:uppercase}}
.cg span{{display:inline-block;margin:0 7px}} .st{{font-size:30px;color:{MUSTARD};vertical-align:middle}}
.ins{{color:{RED}}}
</style><div id="cap-root" data-composition-id="captions" data-width="1080" data-height="1920">{"".join(cap_html)}</div>
<script>var tl=gsap.timeline({{paused:true}});{"".join(cap_js)}window.__timelines["captions"]=tl;</script></template>"""
open("compositions/captions.html", "w").write(caps)

# grain + vignette chaude par-dessus tout
grain = f"""<template><style>#gr-root{{position:absolute;inset:0;pointer-events:none}}</style>
<div id="gr-root" data-composition-id="grain" data-width="1080" data-height="1920">
<svg width="1080" height="1920" style="position:absolute;inset:0"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0.17 0 0 0 0 0.14 0 0 0 0 0.12 0 0 0 0.55 0"/></filter>
<rect width="1080" height="1920" filter="url(#gn)" opacity="0.35"/>
<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#3a2410" stop-opacity="0"/><stop offset="100%" stop-color="#3a2410" stop-opacity="0.35"/></radialGradient>
<rect width="1080" height="1920" fill="url(#vg)"/></svg></div>
<script>window.__timelines["grain"]=gsap.timeline({{paused:true}});</script></template>"""
open("compositions/grain.html", "w").write(grain)

index = f"""<!doctype html><html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/vendor/gsap.min.js"></script>
<style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:{PAPER}}}#root{{position:relative;width:1080px;height:1920px}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{chr(10).join(parts)}
<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{D}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:50"></div>
<div id="grain" data-composition-id="grain" data-composition-src="compositions/grain.html" data-start="0" data-duration="{D}" data-track-index="4" data-width="1080" data-height="1920" style="z-index:60"></div>
<audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-duration="{D}" data-track-index="5" data-volume="1"></audio></div>
<script>window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>"""
open("index.html", "w").write(index)
json.dump({"B": B, "words": [{"t": w["text"], "s": round(w["s"], 3), "e": round(w["e"], 3)} for w in words]},
          open("timing.json", "w"), ensure_ascii=False)
print("ok", len(scenes), "scènes,", len(groups), "groupes de sous-titres")
