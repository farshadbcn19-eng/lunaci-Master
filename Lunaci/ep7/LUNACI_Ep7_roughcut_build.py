import subprocess
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
V="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=24,format=yuv420p"
def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","\u2019").replace(",","\\,")
def sub(t): return f",drawtext=fontfile={F}:text='{esc(t)}':fontsize=30:fontcolor=white:borderw=2:bordercolor=black@0.7:x=(w-tw)/2:y=h-230"
# (name, src, start, dur, subtitle)
# v2: dialogue trimmed to speech (silencedetect), silent shots sped up
SP={"05":1.2,"06":1.4,"09":1.3}
S=[("01","c01.mp4",0.6,3.0,"The name doesn't fit on one side."),
   ("02","c02.mp4",0.45,3.1,"With this symbol, one glance is enough."),
   ("03","STILL",0,1.8,""),
   ("04","c04.mp4",2.3,1.65,"And is it remembered?"),
   ("05","c05.mp4",0.3,3.1,""),
   ("06","s06.mp4",0,4.5,""),
   ("07","c07.mp4",0.75,1.95,"You have to turn it to read it."),
   ("08","c08.mp4",1.0,2.95,"Whoever turns it, remembers it."),
   ("09","c09.mp4",0,4.0,""),
   ("10","c10.mp4",1.5,2.95,"In the shop, the other one will be seen first."),
   ("11","c11.mp4",2.8,1.8,"I know."),
   ("12","c12.mp4",1.2,3.6,"I can't start without knowing what goes inside."),
   ("13","c13.mp4",1.0,2.2,""),
   ("14","CARD",0,3.0,"")]
parts=[]
for n,src,ss,d,t in S:
    out=f"cut/{n}.mp4"
    extra=sub(t) if t else ""
    if n=="01":
        extra+=f",drawbox=x=0:y=150:w=iw:h=250:color=black@0.45:t=fill:enable='lt(t,3.0)'"
        extra+=f",drawtext=fontfile={FB}:text='SOLO SE QUEDA UNA':fontsize=58:fontcolor=white:x=(w-tw)/2:y=190:enable='lt(t,3.0)'"
        extra+=f",drawtext=fontfile={F}:text='¿Elegirías la que hay que girar?':fontsize=34:fontcolor=white:x=(w-tw)/2:y=280:enable='lt(t,3.0)'"
        extra+=f",drawtext=fontfile={F}:text='Only 1 box stays. Would you choose the one you have to turn?':fontsize=20:fontcolor=white@0.85:x=(w-tw)/2:y=340:enable='lt(t,3.0)'"
    if src=="STILL":
        cmd=["ffmpeg","-v","error","-y","-loop","1","-t",str(d),"-i","s03_still.jpg","-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo",
             "-vf",f"scale=720:1280,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(d*24)}:s=720x1280:fps=24,format=yuv420p","-shortest"]
    elif src=="CARD":
        cmd=["ffmpeg","-v","error","-y","-loop","1","-t",str(d),"-i","card_logo.png","-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo","-vf",f"fps=24,drawtext=fontfile={F}:text='Película generada con IA · AI-generated film':fontsize=18:fontcolor=0x8C877E:x=(w-tw)/2:y=1120,fade=t=in:d=0.5,format=yuv420p","-shortest"]
    elif src=="s06.mp4":
        k=SP["06"]; d2=round(d/k,2)
        cmd=["ffmpeg","-v","error","-y","-i",src,"-f","lavfi","-t",str(d2),"-i","anullsrc=r=48000:cl=stereo","-t",str(d2),"-vf",f"setpts=PTS/{k},"+V,"-map","0:v","-map","1:a"]
    else:
        k=SP.get(n,1.0)
        cmd=["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(d),"-i",src,"-vf",f"setpts=PTS/{k},"+V+extra,"-af",f"atempo={k},aresample=48000,aformat=channel_layouts=stereo"]
    cmd+=["-c:v","libx264","-crf","19","-preset","fast","-c:a","aac","-b:a","160k","-ar","48000",out]
    subprocess.run(cmd,check=True); parts.append(out)
open("cut/list.txt","w").write("".join(f"file '{p.split('/')[1]}'\n" for p in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","cut/list.txt","-af","loudnorm=I=-15:TP=-1.5","-c:v","libx264","-crf","20","-preset","medium","-c:a","aac","-b:a","160k","-movflags","+faststart","LUNACI_Ep7_El_Oficio_roughcut_v2.mp4"],check=True)
