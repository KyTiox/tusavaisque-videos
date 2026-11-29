"""mix.py <name> : out/<name>.mp4 + marks -> out/<name>_final.mp4"""
import json, sys, subprocess
n = sys.argv[1]
A = "/home/claude/tusavaisque-videos/kit/fact1/assets/audio/"
M = json.load(open(f"/home/claude/work/{n}/marks.json"))
src = f"/home/claude/work/out/{n}.mp4"
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
fx = []  # (file, time, vol)
for k in ("f1", "f2", "f3"):
    if k in M: fx.append(("whoosh.mp3", max(0, M[k] - 0.25), 1.5))
for k in ("deuxmille", "cta", "zero", "faux", "aucune", "paf", "metre", "litre", "trois"):
    if k in M: fx.append(("pop.mp3", M[k], 0.6))
fx = fx[:9]
if "reveal" in M: fx.append(("reveal.mp3", max(0, M["reveal"] - 2.03), 1.2))
cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-i", A + "music.mp3"]
for f, _, _ in fx: cmd += ["-i", A + f]
flt = [f"[1:a]atrim=0:{dur},volume=0.11,afade=t=out:st={dur-1:.2f}:d=1[m]"]
labels = ["[0:a]", "[m]"]
for j, (f, t, v) in enumerate(fx):
    d = int(t * 1000)
    flt.append(f"[{j+2}:a]volume={v},adelay={d}|{d}[x{j}]"); labels.append(f"[x{j}]")
flt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95[a]")
cmd += ["-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"/home/claude/work/out/{n}_final.mp4"]
subprocess.run(cmd, check=True)
print(n, "fx", [(f, round(t, 2)) for f, t, _ in fx])
