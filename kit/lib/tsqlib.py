"""Bibliothèque commune « Tu savais que ? » (HyperFrames), tirée de gen_midcentury.py.
Chaque vidéo : v = Video(style) ; v.bounds([...ancres...]) ; v.scene(...) ; v.write()"""
import json, math, os

SPEED = 1.06


class Video:
    def __init__(self, style, words="words.json", tail=1.6):
        self.S = style
        ws = [w for w in json.load(open(words))["words"]
              if w["type"] == "word" and not w["text"].startswith("[") and any(c.isalnum() for c in w["text"])]
        for w in ws:
            w["s"] = w["start"] / SPEED
            w["e"] = w["end"] / SPEED
        self.words = ws
        self.D = round(ws[-1]["e"] + tail, 2)
        self.scenes = []
        self.B = None
        self.OV = 0.35

    def W(self, txt, after=0.0):
        """temps vidéo du 1er mot commençant par txt, à partir du temps vidéo 'after'"""
        for w in self.words:
            if w["s"] >= after - 1e-6 and w["text"].lower().strip(",.…!?:%").startswith(txt.lower()):
                return w["s"]
        raise SystemExit(f"mot introuvable {txt} après {after}")

    def WE(self, txt, after=0.0):
        for w in self.words:
            if w["s"] >= after - 1e-6 and w["text"].lower().strip(",.…!?:%").startswith(txt.lower()):
                return w["e"]
        raise SystemExit(f"mot introuvable {txt} après {after}")

    def bounds(self, anchors):
        """anchors : liste de mots (ou (mot, après)) ; scène k commence 0.08 s avant son ancre"""
        B = [0.0]
        t = 0
        for a in anchors:
            txt, after = (a, t) if isinstance(a, str) else a
            t = self.W(txt, after)
            B.append(round(t - 0.08, 3))
            t += 0.01
        B.append(self.D)
        self.B = B

    def L(self, t, i):
        return round(max(0.0, t - self.B[i]), 3)

    def scene(self, sid, html, js, enter="default", bg=None):
        i = len(self.scenes)
        self.scenes.append(dict(id=sid, html=self.S["ground"](bg) + html, js=js, enter=enter, i=i))
        return i

    # ------------------------------------------------------------------
    def comp(self, sid, html, js, dur, enter):
        S = self.S
        n = int(dur * 12) + 1
        jit = ""
        if S.get("jitter") and "cel" in html:
            jit = (f'var cels="#{sid}-root .cel";'
                   f'for(var k=0;k<{n};k++){{var a=Math.sin(k*12.9898+{len(sid)})*43758.5453,b=Math.sin(k*78.233+{len(sid)})*12345.678;'
                   f'tl.set(cels,{{x:((a-Math.floor(a))*4-2).toFixed(1),y:((b-Math.floor(b))*4-2).toFixed(1)}},k/12);}}')
        if enter == "default":
            enter = S.get("enter", "iris")
        ent, extra = S["entries"](sid, enter)
        spk = 'tl.to("#%s-root .spk",{rotation:90,transformOrigin:"50%% 50%%",duration:1,repeat:%d,ease:"none"},0);' % (sid, max(0, int(dur) - 1))
        return f"""<template><style>{S['css']}</style>
<div id="{sid}-root" data-composition-id="{sid}" data-width="1080" data-height="1920" data-layout-allow-overlap style="position:absolute;inset:0;overflow:hidden">
{html}{extra}
</div>
<script>var tl=gsap.timeline({{paused:true}});
{ent}{jit}{spk}{js}
window.__timelines["{sid}"]=tl;</script></template>"""

    def write(self, insults=()):
        S, B, D = self.S, self.B, self.D
        assert len(B) == len(self.scenes) + 1, (len(B), len(self.scenes))
        os.makedirs("compositions", exist_ok=True)
        parts = []
        for s in self.scenes:
            i = s["i"]
            start = B[i]
            end = B[i + 1] + (self.OV if i < len(self.scenes) - 1 else 0)
            dur = round(end - start, 3)
            open(f"compositions/{s['id']}.html", "w").write(self.comp(s["id"], s["html"], s["js"], dur, s["enter"]))
            parts.append(f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
                         f'data-start="{start:.3f}" data-duration="{dur}" data-track-index="{1 + i % 2}" data-track-kind="graphics" '
                         f'data-width="1080" data-height="1920" style="z-index:{10+i}"></div>')
        # sous-titres
        ins = {x.lower() for x in insults}
        groups, cur = [], []
        cm = self.S.get("capmax", 20)
        for w in self.words:
            if cur and sum(len(x["text"]) + 1 for x in cur) + len(w["text"]) > cm:
                groups.append(cur); cur = []
            cur.append(w)
            end_p = w["text"][-1] in ",.?!…:"
            if len(cur) >= 4 or sum(len(x["text"]) + 1 for x in cur) > self.S.get("capmax", 20) or (end_p and len(cur) >= 2) or w["text"][-1] in ".?!":
                groups.append(cur); cur = []
        if cur: groups.append(cur)
        C = S["cap"]
        cap_html, cap_js = [], []
        for gi, g in enumerate(groups):
            g0 = max(g[0]["s"] - 0.05, 0.35)
            g1 = groups[gi + 1][0]["s"] - 0.05 if gi + 1 < len(groups) else D
            g1 = min(g1, g[-1]["e"] + 0.6)
            spans = []
            for wi, w in enumerate(g):
                t = w["text"].strip(",.…!?:")
                isi = w["text"].lower().strip(",.…!?:") in ins
                spans.append(f'<span id="w{gi}_{wi}" class="{"ins" if isi else ""}">{t}</span>')
                cap_js.append(f'tl.set("#w{gi}_{wi}",{{color:"{C["ins"] if isi else C["on"]}",scale:1.08}},{w["s"]:.3f});'
                              f'tl.set("#w{gi}_{wi}",{{color:"{C["ins"] if isi else C["off"]}",scale:1}},{w["e"]+0.02:.3f});')
            cap_html.append(f'<div class="cg" id="g{gi}">{C.get("pre","")}{" ".join(spans)}{C.get("post","")}</div>')
            cap_js.append(f'tl.fromTo("#g{gi}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.12}},{g0:.3f});tl.set("#g{gi}",{{opacity:0}},{g1:.3f});')
        caps = f"""<template><style>{S['fonts']}
#cap-root{{position:absolute;inset:0}}
{C['css']}
</style><div id="cap-root" data-composition-id="captions" data-width="1080" data-height="1920">{"".join(cap_html)}</div>
<script>var tl=gsap.timeline({{paused:true}});{"".join(cap_js)}window.__timelines["captions"]=tl;</script></template>"""
        open("compositions/captions.html", "w").write(caps)
        open("compositions/grain.html", "w").write(f"""<template><style>#gr-root{{position:absolute;inset:0;pointer-events:none}}</style>
<div id="gr-root" data-composition-id="grain" data-width="1080" data-height="1920">{S['overlay']}</div>
<script>{S.get('overlay_js','window.__timelines["grain"]=gsap.timeline({paused:true});')}</script></template>""")
        index = f"""<!doctype html><html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/vendor/gsap.min.js"></script>
<style>{S['fonts']}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:{S['bg']}}}#root{{position:relative;width:1080px;height:1920px}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{chr(10).join(parts)}
<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{D}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:50"></div>
<div id="grain" data-composition-id="grain" data-composition-src="compositions/grain.html" data-start="0" data-duration="{D}" data-track-index="4" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:60"></div>
<audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-duration="{D}" data-track-index="5" data-volume="1"></audio></div>
<script>window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>"""
        open("index.html", "w").write(index)
        json.dump({"B": B, "D": D, "words": [{"t": w["text"], "s": round(w["s"], 3), "e": round(w["e"], 3)} for w in self.words]},
                  open("timing.json", "w"), ensure_ascii=False)
        print("ok", len(self.scenes), "scènes,", len(groups), "groupes, durée", D)


# ---------- helpers SVG communs ----------
def ellipse(cx, cy, rx, ry):
    return f"M{cx-rx} {cy} A{rx} {ry} 0 1 0 {cx+rx} {cy} A{rx} {ry} 0 1 0 {cx-rx} {cy} Z"


def burst_pts(cx, cy, r1, r2, n):
    pts = []
    for i in range(2 * n):
        a = math.pi * i / n - math.pi / 2
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def rays(cx, cy, n=30, c="#FFFFFF", op=0.22):
    s = []
    for i in range(n):
        a1 = 2 * math.pi * i / n; a2 = a1 + math.pi / n
        R = 1800
        s.append(f'<path d="M{cx} {cy} L{cx+R*math.cos(a1):.0f} {cy+R*math.sin(a1):.0f} L{cx+R*math.cos(a2):.0f} {cy+R*math.sin(a2):.0f} Z" fill="{c}" opacity="{op}"/>')
    return "".join(s)


def mascot(pose, idx, extra=""):
    return f'<img class="masc" id="{idx}" src="assets/mascot/{pose}.png" style="{extra}"/>'


def counter(sid, el, to, dur, at, fmt="Math.round(o.v)"):
    return (f'var o{sid}={{v:0}};tl.to(o{sid},{{v:{to},duration:{dur},ease:"power2.out",onUpdate:function(){{'
            f'var o=o{sid};var e=document.getElementById("{el}");if(e)e.textContent={fmt};}}}},{at:.2f});')
