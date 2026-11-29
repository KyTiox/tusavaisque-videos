"""Generic 'Tu savais que ?' generator: spec module + ElevenLabs word timings -> HyperFrames project.
usage: python3 gen.py <spec_module> <project_dir>"""
import json, sys, shutil, importlib, re, random, unicodedata
from pathlib import Path

SPEC = importlib.import_module(sys.argv[1])
P = Path(sys.argv[2])
KIT = Path("/home/claude/tusavaisque-videos/kit")
EMO = Path("/home/claude/emoji"); PHO = Path("/home/claude/photos")
if not P.exists():
    shutil.copytree(KIT / "fact1", P)
(P / "compositions").mkdir(exist_ok=True)
for sub in ("emoji", "photos", "mascot"):
    (P / "assets" / sub).mkdir(parents=True, exist_ok=True)

TEMPO = 1.06
LEAD = 0.3
YEL, CYA, RED, BLU, PNK, GRN = "#FFD23F", "#22D3EE", "#FF3B3B", "#3B82F6", "#FF6FAE", "#22C55E"
COL = dict(yel=YEL, cya=CYA, red=RED, blu=BLU, pnk=PNK, grn=GRN, wht="#FFFFFF")

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", s)

raw = json.load(open(SPEC.WORDS))["words"]
W = []
for w in raw:
    t = w["text"]
    if t.startswith("[") or not any(c.isalnum() for c in t):
        continue
    W.append({"w": t, "n": norm(t), "s": LEAD + w["start"] / TEMPO, "e": LEAD + w["end"] / TEMPO})

def find(anchor, start=0):
    toks = [norm(x) for x in anchor.split()]
    for i in range(start, len(W) - len(toks) + 1):
        if all(W[i + k]["n"].startswith(toks[k]) for k in range(len(toks))):
            return i
    raise KeyError(anchor)

# scene boundaries
idx, pos = [], 0
for sc in SPEC.SCENES:
    i = find(sc["anchor"], pos); idx.append(i); pos = i + 1
START = [0.0] + [round(W[i]["s"] - 0.1, 3) for i in idx[1:]]
TOTAL = round(W[-1]["e"] + SPEC.TAIL, 3)
END = START[1:] + [TOTAL]

def T(k, word):  # local time of word (searched from scene start) in scene k
    if word is None: return None
    if isinstance(word, (int, float)): return float(word)
    i = find(word, idx[k])
    return round(W[i]["s"] - START[k], 3)

CSS = """
#root{position:absolute;inset:0;overflow:hidden}
.cam{position:absolute;inset:0;transform-origin:504px 700px}
.w{position:absolute;display:flex;justify-content:center;align-items:center}
.ttl{font:900 84px/1.0 Inter;color:#fff;-webkit-text-stroke:12px #000;paint-order:stroke fill;text-transform:uppercase;text-align:center;width:820px}
.pill{padding:12px 28px;border-radius:18px;border:4px solid #000;font:900 42px/1.1 Inter;color:#111;white-space:nowrap;box-shadow:0 8px 0 #000}
.ins{font:900 96px/1 Inter;color:#FF2D55;-webkit-text-stroke:12px #000;paint-order:stroke fill;text-transform:uppercase;white-space:nowrap}
.emo{filter:drop-shadow(0 18px 22px rgba(0,0,0,.55))}
.card{border-radius:36px;border:8px solid #fff;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.6)}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.src{font:700 28px Inter;color:rgba(255,255,255,.8);white-space:nowrap}
.cnt{padding:8px 22px;border-radius:40px;background:#111;border:3px solid #fff;font:900 34px Inter;color:#fff;white-space:nowrap}
.gold{font:900 150px/1 Inter;background:linear-gradient(180deg,#FFF6B0 0%,#FFD23F 45%,#E09A00 100%);-webkit-background-clip:text;color:transparent;-webkit-text-stroke:3px #7a4a00;filter:drop-shadow(0 10px 0 #000) drop-shadow(0 22px 30px rgba(0,0,0,.6));white-space:nowrap;text-align:center}
"""

class Scene:
    def __init__(s, k):
        s.k, s.html, s.tl, s.n = k, [], [], 0
        s.d = round(END[k] - START[k], 3)
    def id(s):
        s.n += 1; return f"s{s.k}e{s.n}"
    def a(s, js): s.tl.append(js)
    def place(s, inner, x, y, z=1, w=None):
        i = s.id()
        style = f"left:{x}px;top:{y}px;z-index:{z};transform:translate(-50%,-50%)"
        s.html.append(f'<div class="w" style="{style}"><div id="{i}">{inner}</div></div>')
        return i
    def enter(s, i, t, kind="pop"):
        static = (s.k == 0 and (t is None or t <= 0.05))
        if static: return
        t = 0.05 if t is None else max(0.0, t)
        if kind == "pop":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2.2)"}},{t:.3f});')
        elif kind == "slam":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.32,ease:"power4.out"}},{t:.3f});')
        elif kind == "up":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,y:60,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.35,ease:"expo.out"}},{t:.3f});')
        elif kind == "left":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,x:-500}},{{opacity:1,x:0,duration:0.5,ease:"expo.out"}},{t:.3f});')
        elif kind == "right":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,x:500}},{{opacity:1,x:0,duration:0.5,ease:"expo.out"}},{t:.3f});')
        elif kind == "drop":
            s.a(f'tl.fromTo("#{i}",{{opacity:0,y:-400,rotation:-15}},{{opacity:1,y:0,rotation:0,duration:0.55,ease:"bounce.out"}},{t:.3f});')
    def leave(s, i, t):
        if t is None: return
        s.a(f'tl.to("#{i}",{{opacity:0,scale:0.6,duration:0.18,ease:"power3.in"}},{max(0,t-0.18):.3f});')

def build(k, sc):
    S = Scene(k)
    for el in sc["els"]:
        typ = el[0]; o = el[1] if len(el) > 1 else {}
        at, out = T(k, o.get("at")), T(k, o.get("out"))
        if typ == "title":
            c = COL.get(o.get("c", "wht"))
            inner = f'<div class="ttl" style="font-size:{o.get("size",84)}px;color:{c}">{o["t"]}</div>'
            i = S.place(inner, 504, o.get("y", 400), 3); S.enter(i, at, o.get("anim", "up")); S.leave(i, out)
        elif typ == "gold":
            inner = f'<div class="gold" style="font-size:{o.get("size",150)}px">{o["t"]}</div>'
            i = S.place(inner, 504, o.get("y", 600), 4); S.enter(i, at, "slam"); S.leave(i, out)
            S.a(f'tl.fromTo("#{i}",{{rotationY:-25,transformPerspective:800}},{{rotationY:25,duration:{max(0.5,S.d-(at or 0)):.2f},ease:"sine.inOut"}},{(at or 0):.3f});')
        elif typ == "pill":
            bg = COL.get(o.get("c", "yel")); fg = "#fff" if o.get("c") in ("red", "blu") else "#111"
            inner = f'<div class="pill" style="background:{bg};color:{fg};font-size:{o.get("size",42)}px">{o["t"]}</div>'
            i = S.place(inner, o.get("x", 504), o.get("y", 900), 4); S.enter(i, at, o.get("anim", "pop")); S.leave(i, out)
        elif typ == "ins":
            inner = f'<div class="ins" style="font-size:{o.get("size",96)}px">{o["t"]}</div>'
            i = S.place(inner, 504, o.get("y", 980), 6)
            t = max(0, at)
            S.a(f'tl.fromTo("#{i}",{{opacity:0,scale:3,rotation:-8}},{{opacity:1,scale:1,rotation:-4,duration:0.22,ease:"power4.out"}},{t:.3f});')
            S.a(f'tl.to("#{i}",{{x:"+=14",duration:0.04,yoyo:true,repeat:9,ease:"none"}},{t+0.22:.3f});')
            S.a(f'tl.to("#{S.k}cam",{{x:12,duration:0.04,yoyo:true,repeat:5,ease:"none"}},{t:.3f});'.replace(f"#{S.k}cam", f"#s{S.k}-cam"))
            S.leave(i, out)
        elif typ == "emo":
            src = f'assets/emoji/{o["n"]}.png'; shutil.copy(EMO / f'{o["n"]}.png', P / src)
            sz = o.get("s", 300)
            inner = f'<img class="emo" src="{src}" style="width:{sz}px;height:{sz}px">'
            i = S.place(inner, o.get("x", 504), o.get("y", 700), o.get("z", 2)); S.enter(i, at, o.get("anim", "pop")); S.leave(i, out)
            t0 = (at or 0) + 0.45
            if o.get("loop") == "bob":
                S.a(f'tl.to("#{i}",{{y:-22,duration:0.5,yoyo:true,repeat:{int(max(1,(S.d-t0)/0.5))},ease:"sine.inOut"}},{t0:.3f});')
            elif o.get("loop") == "shake":
                S.a(f'tl.to("#{i}",{{rotation:8,duration:0.08,yoyo:true,repeat:{int(max(1,(S.d-t0)/0.08))},ease:"none"}},{t0:.3f});')
            elif o.get("loop") == "spin":
                S.a(f'tl.to("#{i}",{{rotation:360,duration:{max(0.5,S.d-t0):.2f},ease:"none"}},{t0:.3f});')
            else:
                S.a(f'tl.fromTo("#{i}",{{rotation:-4}},{{rotation:4,duration:{max(0.5,S.d-t0):.2f},ease:"sine.inOut"}},{t0:.3f});')
        elif typ == "burst":
            src = f'assets/emoji/{o["n"]}.png'; shutil.copy(EMO / f'{o["n"]}.png', P / src)
            rnd = random.Random(k * 97 + len(S.html))
            ids = []
            for j in range(o.get("count", 14)):
                x = rnd.randint(170, 840); y = rnd.randint(o.get("y0", 420), o.get("y1", 1020)); sz = rnd.randint(70, 140)
                i = S.place(f'<img class="emo" src="{src}" style="width:{sz}px;height:{sz}px">', o.get("cx", 504), o.get("cy", 720), 1)
                ids.append(i)
                t = at + j * 0.05
                S.a(f'tl.fromTo("#{i}",{{opacity:0,x:0,y:0,scale:0.2}},{{opacity:1,x:{x-o.get("cx",504)},y:{y-o.get("cy",720)},scale:1,rotation:{rnd.randint(-40,40)},duration:0.6,ease:"expo.out"}},{t:.3f});')
            if out is not None:
                for i in ids: S.leave(i, out)
        elif typ == "photo":
            src = f'assets/photos/{o["f"]}'; shutil.copy(PHO / o["f"], P / src)
            w, h = o.get("w", 460), o.get("h", 560)
            inner = f'<div class="card" style="width:{w}px;height:{h}px;transform:rotate({o.get("rot",0)}deg)"><img src="{src}"></div>'
            i = S.place(inner, o.get("x", 504), o.get("y", 760), o.get("z", 1)); S.enter(i, at, o.get("anim", "pop")); S.leave(i, out)
            S.a(f'tl.fromTo("#{i} img",{{scale:1.0}},{{scale:1.18,duration:{S.d:.2f},ease:"none"}},0);')
        elif typ == "count":
            i = S.place(f'<div class="gold" style="font-size:{o.get("size",170)}px"><span id="n{S.k}">0</span></div>', 504, o.get("y", 640), 4)
            S.enter(i, at, "slam")
            S.a(f'tl.fromTo("#n{S.k}",{{textContent:0}},{{textContent:{o["to"]},snap:{{textContent:1}},duration:{o.get("dur",0.8)},ease:"power2.out"}},{at:.3f});')
            S.leave(i, out)
        elif typ == "mascot":
            src = f'assets/mascot/{o["p"]}.png'; shutil.copy(KIT / "mascot/poses" / f'{o["p"]}.png', P / src)
            right = o.get("side", "r") == "r"
            h = o.get("h", 500)
            x = 860 if right else 220
            i = S.place(f'<img src="{src}" style="height:{h}px;{"transform:scaleX(-1)" if (o.get("flip")) else ""}">', x, o.get("y", 830), 5)
            t = at if at is not None else 0.1
            if not (S.k == 0 and t <= 0.05):
                S.a(f'tl.fromTo("#{i}",{{opacity:0,y:300,scale:0.6}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"back.out(1.8)"}},{t:.3f});')
            S.a(f'tl.fromTo("#{i}",{{rotation:-3,transformOrigin:"50% 100%"}},{{rotation:3,duration:0.6,yoyo:true,repeat:{int(max(1,(S.d-t)/0.6))},ease:"sine.inOut"}},{t+0.45:.3f});')
            S.leave(i, out)
        elif typ == "src":
            i = S.place(f'<div class="src">{o["t"]}</div>', 504, 1090, 2); S.enter(i, at if at is not None else 0.2, "up")
        elif typ == "cnt":
            i = S.place(f'<div class="cnt">{o["t"]}</div>', 504, 300, 3); S.enter(i, 0.0 if at is None else at, "drop")
        elif typ == "raw":
            i = S.place(o["html"], o.get("x", 504), o.get("y", 700), o.get("z", 2)); S.enter(i, at, o.get("anim", "pop")); S.leave(i, out)
        elif typ == "flash":
            i = S.id()
            S.html.append(f'<div id="{i}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0;z-index:9"></div>')
            S.a(f'tl.set("#{i}",{{opacity:0.85}},{at:.3f});tl.to("#{i}",{{opacity:0,duration:0.35,ease:"power2.out"}},{at+0.02:.3f});')
    # scene entrance (camera)
    ent = sc.get("enter", ["whip", "punch", "drop", "zoomout"][k % 4]) if k > 0 else None
    cam = f"#s{k}-cam"
    if ent == "whip":
        pre = f'tl.fromTo("{cam}",{{x:260,filter:"blur(14px)"}},{{x:0,filter:"blur(0px)",duration:0.3,ease:"expo.out"}},0);'
    elif ent == "punch":
        pre = f'tl.fromTo("{cam}",{{scale:1.25,filter:"blur(10px)"}},{{scale:1,filter:"blur(0px)",duration:0.3,ease:"expo.out"}},0);'
    elif ent == "drop":
        pre = f'tl.fromTo("{cam}",{{y:-260,filter:"blur(12px)"}},{{y:0,filter:"blur(0px)",duration:0.32,ease:"expo.out"}},0);'
    elif ent == "zoomout":
        pre = f'tl.fromTo("{cam}",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"expo.out"}},0);'
    else:
        pre = ""
    drift = f'tl.to("#s{k}-in",{{scale:1.04,duration:{S.d:.2f},ease:"none"}},0);'
    body = "\n".join(S.html)
    return f"""<template><style>{CSS}</style>
<div id="root" data-composition-id="s{k}" data-width="1080" data-height="1920" data-layout-allow-overlap data-layout-allow-overflow>
<div class="cam" id="s{k}-cam"><div class="cam" id="s{k}-in">{body}</div></div></div>
<script>const tl = gsap.timeline({{ paused: true }});
{pre}
{drift}
{chr(10).join(S.tl)}
window.__timelines["s{k}"] = tl;</script></template>"""

for k, sc in enumerate(SPEC.SCENES):
    (P / "compositions" / f"s{k}.html").write_text(build(k, sc))

# background + badge
BADGE = getattr(SPEC, "BADGE", "TU SAVAIS QUE ?")
(P / "compositions" / "bg.html").write_text(f"""<template><style>
#root{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,{SPEC.BG} 0%,#0B0C11 70%)}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(circle,rgba(255,255,255,.08) 2px,transparent 2.6px);background-size:54px 54px}}
#badge{{position:absolute;left:50%;top:200px;transform:translateX(-50%);padding:8px 30px;border-radius:40px;background:{YEL};border:4px solid #000;font:900 40px Inter;color:#111;white-space:nowrap}}
</style><div id="root" data-composition-id="bg" data-width="1080" data-height="1920" data-layout-ignore><div class="dots" id="bgd"></div><div id="badge">{BADGE}</div></div>
<script>const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#bgd",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"0px 216px",duration:{TOTAL},ease:"none"}},0);
window.__timelines["bg"] = tl;</script></template>""")

# captions
GR, cur = [], []
def flush():
    if cur: GR.append(list(cur)); cur.clear()
for w in W:
    if cur and w["s"] - cur[-1]["e"] > 0.35: flush()
    cur.append(w)
    if len(cur) >= 3 or len(" ".join(x["w"] for x in cur)) >= 14 or w["w"][-1] in ".,!?…:": flush()
flush()
groups, ctl = [], []
for g, ws in enumerate(GR):
    g0 = ws[0]["s"]; g1 = ws[-1]["e"] + 0.3
    if g + 1 < len(GR): g1 = min(g1, GR[g + 1][0]["s"] - 0.02)
    txt = " ".join(w["w"] for w in ws).upper()
    size = int(max(56, min(88, 660 / (0.62 * max(8, len(txt))))))
    spans = "".join(f'<span id="c{g}w{j}">{w["w"].upper()}</span> ' for j, w in enumerate(ws))
    groups.append(f'<div class="grp clip" id="c{g}" data-start="{g0:.3f}" data-duration="{max(0.1,g1-g0):.3f}" data-track-index="0"><div class="in" id="c{g}i" style="font-size:{size}px">{spans}</div></div>')
    ctl.append(f'tl.fromTo("#c{g}i",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.1,ease:"back.out(2)"}},{g0:.3f});')
    for j, w in enumerate(ws):
        ctl.append(f'tl.set("#c{g}w{j}",{{color:"{YEL}"}},{w["s"]:.3f});')
        ctl.append(f'tl.set("#c{g}w{j}",{{color:"#FFFFFF"}},{w["e"]:.3f});')
(P / "compositions" / "captions.html").write_text(f"""<template><style>
#root{{position:absolute;inset:0}}
.grp{{position:absolute;left:120px;width:680px;top:1130px;height:120px;display:flex;align-items:center;justify-content:center}}
.grp .in{{font-family:Inter;font-weight:900;color:#fff;text-align:center;line-height:1.05;-webkit-text-stroke:10px #000;paint-order:stroke fill}}
</style><div id="root" data-composition-id="captions" data-width="1080" data-height="1920">{chr(10).join(groups)}</div>
<script>const tl = gsap.timeline({{ paused: true }});
{chr(10).join(ctl)}
window.__timelines["captions"] = tl;</script></template>""")

hosts = [f'<div id="bg" data-composition-id="bg" data-composition-src="compositions/bg.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>']
for k in range(len(SPEC.SCENES)):
    hosts.append(f'<div id="s{k}" data-composition-id="s{k}" data-composition-src="compositions/s{k}.html" data-start="{START[k]}" data-duration="{round(END[k]-START[k],3)}" data-track-index="{1 + k % 2}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>')
hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:3"></div>')
import subprocess
VOD = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(P/"assets/vo.mp3")],capture_output=True,text=True).stdout.strip() or TOTAL-LEAD)
hosts.append(f'<audio id="vo" class="clip" src="assets/vo.mp3" data-start="{LEAD}" data-duration="{round(min(VOD,TOTAL-LEAD),3)}" data-track-index="4" data-volume="1"></audio>')
(P / "index.html").write_text(f"""<!doctype html><html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/vendor/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#0B0C11}}#root{{position:relative;width:1080px;height:1920px}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}</div>
<script>window.__timelines["main"] = gsap.timeline({{ paused: true }});</script></body></html>""")

# export key times for sound design
marks = {"total": TOTAL, "starts": START}
for name, word in getattr(SPEC, "MARKS", {}).items():
    marks[name] = round(W[find(word)]["s"], 3)
json.dump(marks, open(P / "marks.json", "w"))
print("total", TOTAL, "scenes", [round(x, 2) for x in START])
