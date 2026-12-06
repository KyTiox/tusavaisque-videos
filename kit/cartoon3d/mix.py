import subprocess, json, sys, re
def peak(p):
    o = subprocess.run(["ffmpeg","-i",p,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.search(r"max_volume: ([-0-9.]+) dB",o).group(1))
def mix(vid, vo, cues, out, D, music="/home/claude/mc/assets/audio/music.mp3"):
    # cues: (file, t, target_peak_db, trim_start, trim_end)
    inp=["-i",vid,"-i",vo,"-i",music]; flt=[]; labs=[]
    for k,(p,t,tgt,a,b) in enumerate(cues):
        g = tgt - peak(p); inp += ["-i",p]; ms=int(t*1000)
        tr = f"atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={max(0,b-a-0.3)}:d=0.3," if b else ""
        flt.append(f"[{3+k}:a]{tr}volume={g:.1f}dB,adelay={ms}|{ms}[s{k}]"); labs.append(f"[s{k}]")
    flt.append("".join(labs)+f"amix=inputs={len(labs)}:normalize=0[sfx]")
    flt.append(f"[2:a]atrim=0:{D},volume=0.09,afade=t=out:st={D-1}:d=1[mus]")
    flt.append("[1:a]asplit=3[v][k1][k2]")
    flt.append("[sfx][k1]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[sfxd]")
    flt.append("[mus][k2]sidechaincompress=threshold=0.02:ratio=4:attack=10:release=400[musd]")
    flt.append("[v][sfxd][musd]amix=inputs=3:normalize=0:duration=first,volume=6dB,alimiter=limit=0.89:level=false[a]")
    subprocess.run(["ffmpeg","-loglevel","error","-y",*inp,"-filter_complex",";".join(flt),"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-t",str(D),out],check=True)
A="/home/claude/mc/assets/audio"; G="/home/claude/pig"; P="/home/claude/pont"
W,PO,RV=f"{A}/whoosh.mp3",f"{A}/pop.mp3",f"{A}/reveal.mp3"
f=lambda fr: fr/30
pig=[(f"{G}/coo.mp3",0,-22,0,4.5),(PO,f(117),-16,None,None),(W,f(139),-14,None,None),(f"{G}/laugh.mp3",f(214),-16,None,None),
     (f"{G}/laugh.mp3",f(292),-17,None,None),(W,f(311),-14,None,None),(W,f(383),-14,None,None),(W,f(468),-14,None,None),
     (W,f(561),-15,None,None),(PO,f(625),-17,None,None),(f"{G}/coo.mp3",f(640),-24,5,10),(PO,f(760),-17,None,None),
     (W,f(867),-14,None,None),(f"{G}/coo.mp3",f(880),-22,0,3),(f"{G}/snore.mp3",f(972),-20,0,2.2),(f"{G}/flock.mp3",f(990),-15,None,None)]
mix(f"{G}/vid.mp4",f"{G}/vo.mp3",pig,f"{G}/test_cartoon_bebe_pigeon_v2.mp4",34.73)
rev=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",RV]))
pont=[(W,f(95),-14,None,None),(f"{P}/cash.mp3",f(31),-17,None,None),(f"{G}/coo.mp3",f(104),-24,0,4),(W,f(243),-14,None,None),
      (W,f(365),-14,None,None),(f"{P}/cash.mp3",f(402),-15,None,None),(W,f(418),-14,None,None),(f"{P}/hammer.mp3",f(442),-18,None,None),
      (f"{P}/whistle.mp3",f(524),-17,0,1.9),(f"{P}/whistle.mp3",f(556),-15,2.5,5.1),(W,f(579),-14,None,None),(f"{P}/cash.mp3",f(652),-17,None,None),
      (W,f(717),-14,None,None),(f"{P}/slam.mp3",f(790),-14,None,None),(W,f(842),-14,None,None),(RV,f(893)-rev,-15,None,None),
      (f"{G}/flock.mp3",f(895),-17,None,None),(W,f(957),-14,None,None)]
mix(f"{P}/vid.mp4",f"{P}/vo.mp3",pont,f"{P}/pont_brooklyn_cartoon_v2.mp4",33.92)
print("ok")
