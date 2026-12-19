"""Python 3.9+, FFmpeg with libx264. Silent renders only."""
import argparse
import subprocess
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("mode", choices=["photo", "ad", "cinema", "reel", "key", "grade"])
p.add_argument("source", type=Path)
p.add_argument("output", type=Path)
p.add_argument("--seconds", type=float, default=6)
p.add_argument("--color", default="00FF00")
p.add_argument("--similarity", type=float, default=.18)
a = p.parse_args()
if not a.source.is_file() or not 0 < a.seconds <= 600:
    p.error("Use a local file and duration up to 600 seconds")
key = a.mode == "key"
if a.output.suffix.lower() != (".mov" if key else ".mp4"):
    p.error("Use MOV for key, MP4 otherwise")
if not 0.01 <= a.similarity <= 1 or len(a.color)!=6 or any(c not in "0123456789abcdefABCDEF" for c in a.color):
    p.error("Use six hex digits and similarity 0.01 to 1")
w,h = (1080,1920) if a.mode in ("reel","ad") else (1920,1080)
n = max(1,round(a.seconds*30))
fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
grade = "eq=contrast=1.04:saturation=0.96:brightness=0.005"
if a.mode in ("photo","ad"):
    # Oversample before zoom to reduce stepping. Leave space around pack.
    margin = 0.85 if a.mode=="ad" else 1
    sw,sh = int(w*2*margin),int(h*2*margin)
    bg = "white" if a.mode=="ad" else "black"
    z = f"1+0.04*(1-cos(PI*on/{max(1,n-1)}))"
    vf = (f"scale={sw}:{sh}:force_original_aspect_ratio=decrease,"
          f"pad={w*2}:{h*2}:(ow-iw)/2:(oh-ih)/2:{bg},"
          f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={w}x{h}:fps=30,setsar=1")
elif key:
    vf = f"format=rgba,colorkey=0x{a.color}:{a.similarity}:0.07,format=argb"
elif a.mode=="cinema":
    fade = min(.4,a.seconds/4)
    vf = fit+f",{grade},fade=in:d={fade},fade=out:st={a.seconds-fade}:d={fade}"
elif a.mode=="grade":
    vf = grade+",pad=ceil(iw/2)*2:ceil(ih/2)*2"
else:
    vf = fit
codec = ["-c:v","qtrle","-pix_fmt","argb"] if key else [
    "-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart"]
subprocess.run(["ffmpeg","-v","error","-n","-filter_threads","2","-i",str(a.source.resolve()),
                "-map","0:v:0","-an","-vf",vf,"-t",str(a.seconds),*codec,str(a.output.resolve())],check=True)
