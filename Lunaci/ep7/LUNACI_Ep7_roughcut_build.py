import subprocess
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
V="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=24,format=yuv420p"
def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","\u2019").replace(",","\\,")
def sub(t): return f",drawtext=fontfile={F}:text='{esc(t)}':fontsize=30:fontcolor=white:borderw=2:bordercolor=black@0.7:x=(w-tw)/2:y=h-230"
# (name, src, start, dur, subtitle)
S=[("01","c01.mp4",0,4.2,"The name doesn't fit on one side."),
   ("02","c02.mp4",0,3.4,"With this symbol, one glance is enough."),
   ("03","STILL",0,2.2,""),
   ("04","c04.mp4",0,3.8,"And is it remembered?"),
   ("05","c05.mp4",0,3.5,""),
   ("06","s06.mp4",0,4.5,""),
   ("07","c07.mp4",0,3.3,"You have to turn it to read it."),
   ("08","c08.mp4",0,3.8,"Whoever turns it, remembers it."),
   ("09","c09.mp4",0,4.0,""),
   ("10","c10.mp4",0,4.5,"In the shop, the other one will be seen first."),
   ("11","c11.mp4",0,2.2,"I know."),
   ("12","c12.mp4",0,4.9,"I can't start without knowing what goes inside."),
   ("13","c13.mp4",0.8,2.4,""),
   ("14","CARD",0,3.0,"")]
parts=[]
for n,src,ss,d,t in S:
    out=f"cut/{n}.mp4"
    extra=sub(t) if t else ""
    if n=="01":
        extra+=f",drawbox=x=0:y=150:w=iw:h=250:color=black@0.45:t=fill:enable='lt(t,3.2)'"
        extra+=f",drawtext=fontfile={FB}:text='SOLO SE QUEDA UNA':fontsize=58:fontcolor=white:x=(w-tw)/2:y=190:enable='lt(t,3.2)'"
        extra+=f",drawtext=fontfile={F}:text='¿Elegirías la que hay que girar?':fontsize=34:fontcolor=white:x=(w-tw)/2:y=280:enable='lt(t,3.2)'"
        extra+=f",drawtext=fontfile={F}:text='Only 1 box stays. Would you choose the one you have to turn?':fontsize=20:fontcolor=white@0.85:x=(w-tw)/2:y=340:enable='lt(t,3.2)'"
    if src=="STILL":
        cmd=["ffmpeg","-v","error","-y","-loop","1","-t",str(d),"-i","s03_still.jpg","-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo",
             "-vf",f"scale=720:1280,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(d*24)}:s=720x1280:fps=24,format=yuv420p","-shortest"]
    elif src=="CARD":
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-t",str(d),"-i","color=c=0x0B0B0B:s=720x1280:r=24","-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo",
             "-vf",f"drawtext=fontfile={F}:text='LUNACI':fontsize=64:fontcolor=0xEDE6D6:x=(w-tw)/2:y=560,drawtext=fontfile={F}:text='BARCELONA':fontsize=22:fontcolor=0xEDE6D6:x=(w-tw)/2:y=650,drawtext=fontfile={F}:text='Película generada con IA · AI-generated film':fontsize=20:fontcolor=0xEDE6D6@0.7:x=(w-tw)/2:y=1100,format=yuv420p"]
    elif src=="s06.mp4":
        cmd=["ffmpeg","-v","error","-y","-i",src,"-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo","-t",str(d),"-vf",V,"-map","0:v","-map","1:a"]
    else:
        cmd=["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(d),"-i",src,"-vf",V+extra,"-af","aresample=48000,aformat=channel_layouts=stereo"]
    cmd+=["-c:v","libx264","-crf","19","-preset","fast","-c:a","aac","-b:a","160k","-ar","48000",out]
    subprocess.run(cmd,check=True); parts.append(out)
open("cut/list.txt","w").write("".join(f"file '{p.split('/')[1]}'\n" for p in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","cut/list.txt","-af","loudnorm=I=-15:TP=-1.5","-c:v","libx264","-crf","20","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart","LUNACI_Ep7_El_Oficio_roughcut_v1.mp4"],check=True)
