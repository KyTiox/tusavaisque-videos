#!/usr/bin/env python3
"""Raccourcit les pauses de la voix et l'accélère, en gardant les temps des mots exacts.

Usage : python3 tighten.py raw.mp3 words.json assets/vo.mp3 [speed=1.13] [max_gap=0.18]
- raw.mp3   : voix ElevenLabs brute (non accélérée)
- words.json: transcription Scribe du MP3 brut ({"words":[{text,type,start,end},...]})
Écrit assets/vo.mp3 et words_tight.json (mêmes mots, temps recalculés sur le fichier final,
déjà divisés par la vitesse : dans le générateur, mettre SPEED = 1 et lire words_tight.json).
"""
import json, subprocess, sys

raw, wpath, out = sys.argv[1:4]
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.13
gap = float(sys.argv[5]) if len(sys.argv) > 5 else 0.18
pad = 0.04  # marge autour des mots pour ne pas couper les attaques

W = [w for w in json.load(open(wpath))["words"] if w["type"] == "word" and not w["text"].startswith("[")]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw]))

# segments à garder : chaque blanc entre deux mots est ramené à `gap` max
segs, cur_s = [], max(0.0, W[0]["start"] - pad)
for a, b in zip(W, W[1:]):
    hole = b["start"] - a["end"]
    if hole > gap + 2 * pad:
        segs.append((cur_s, a["end"] + pad + gap / 2))
        cur_s = b["start"] - pad - gap / 2
segs.append((cur_s, min(dur, W[-1]["end"] + 0.4)))

# carte temps brut -> temps final
def remap(t):
    acc = 0.0
    for s, e in segs:
        if t <= e:
            return (acc + max(0.0, t - s)) / speed
        acc += e - s
    return acc / speed

flt = "".join(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[s{i}];" for i, (s, e) in enumerate(segs))
flt += "".join(f"[s{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1,atempo={speed}[a]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-filter_complex", flt, "-map", "[a]", "-b:a", "192k", out], check=True)

for w in W:
    w["start"], w["end"] = round(remap(w["start"]), 3), round(remap(w["end"]), 3)
json.dump({"words": W}, open("words_tight.json", "w"), ensure_ascii=False)
new = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
print(f"{dur:.2f}s -> {new:.2f}s, {len(segs)} segments, x{speed}, pauses max {gap}s")
