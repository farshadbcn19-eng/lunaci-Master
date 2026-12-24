# Ep7 cut v5: 1080x1920, crops, brand-font overlays, speech-timed subs, continuous room tone
import subprocess, sys
O="cut5"; subprocess.run(["mkdir","-p",O])
FIT="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
LUNA="crop=560:996:0:16,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,setsar=1"     # removes the stray navy shoulder
MARIA="crop=450:800:255:60,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1"
MARIAW="crop=465:827:255:30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,setsar=1"  # widest crop that still hides the scale  # removes the scale / table mismatch
C08=sys.argv[1] if len(sys.argv)>1 else "c08.mp4"; C08SS=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
C08SUB=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (0.16,2.89)
# name, src, ss, dur, speed, geometry, [(overlay png, t0, t1)]
S=[("01","c01.mp4",0.6,3.0,1,FIT,[("ov/hook.png",0,3.0),("ov/s01.png",0.57,2.9)]),
   ("02","c02.mp4",0.45,3.1,1,FIT,[("ov/s02.png",0.1,3.09)]),
   ("03","STILL",0,1.8,1,None,[]),
   ("04","c04.mp4",2.3,1.65,1,FIT,[("ov/s04.png",0.5,1.65)]),
   ("05","c05.mp4",0.3,3.1,1.2,FIT,[]),
   ("06","SHOT6",0,2.2,1,None,[]),
   ("07","c07.mp4",0.75,1.95,1,MARIA,[("ov/s07.png",0.19,1.87)]),
   ("08","SHOT8",0,2.1,1,None,[]),
   ("09","c09.mp4",0,4.0,1.3,FIT,[]),
   ("10","c10.mp4",1.5,2.95,1,MARIAW,[("ov/s10.png",0.15,2.94)]),
   ("11","c11fx.mp4",2.8,1.8,1,LUNA,[("ov/s11.png",0.9,1.75)]),
   ("12","c12.mp4",1.2,3.6,1,MARIA,[("ov/s12.png",0.55,3.6)]),
   ("13","c13v2.mp4",1.0,2.6,1,FIT,[]),
   ("14","CARD",0,3.0,1,None,[])]
ENC=["-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-r","24","-c:a","pcm_s16le","-ar","48000","-ac","2"]
parts=[]
for n,src,ss,d,k,geo,ovs in S:
    out=f"{O}/{n}.mov"; od=round(d/k,3)
    if src=="STILL":
        cmd=["ffmpeg","-v","error","-y","-loop","1","-i","s03_still_v2.png","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(od),
             "-vf","scale=1080:1920,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24"]
    elif src=="SHOT6":
        cmd=["ffmpeg","-v","error","-y","-i","../ep7s6/shot06_v3.mp4","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(od),
             "-vf",f"setpts=PTS/{k},fps=24","-map","0:v","-map","1:a"]
    elif src=="SHOT8":
        fc=("[0:v]trim=3.4:4.7,setpts=PTS-STARTPTS,crop=400:711:160:330,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,fps=24[i];"
            "[1:v]trim=3.15:3.95,setpts=PTS-STARTPTS,"+LUNA+",fps=24[f];[i][f]concat=n=2:v=1:a=0[vc];[vc][2:v]overlay=0:0:enable='between(t,0.1,2.1)'[v];"
            "[3:a]atrim=1.10:2.05,asetpts=PTS-STARTPTS[a1];[3:a]atrim=2.80:3.95,asetpts=PTS-STARTPTS[a2];[a1][a2]concat=n=2:v=0:a=1,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st=2.06:d=0.04[a]")
        cmd=["ffmpeg","-v","error","-y","-i","c08v2fx.mp4","-i","c08fx.mp4","-i","ov/s08.png","-i","c08.mp4","-filter_complex",fc,"-map","[v]","-map","[a]","-t",str(od)]
    elif src=="CARD":
        cmd=["ffmpeg","-v","error","-y","-loop","1","-i","ov/card.png","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(od),
             "-vf","fps=24,fade=t=in:d=0.5"]
    else:
        ins=["-ss",str(ss),"-t",str(d),"-i",src]; fc=f"[0:v]setpts=PTS/{k},{geo},fps=24[v0]"
        for i,(png,t0,t1) in enumerate(ovs):
            ins+=["-i",png]; fc+=f";[v{i}][{i+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i+1}]"
        fc+=f";[0:a]atempo={k},aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0,od-0.04)}:d=0.04[a]"
        cmd=["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map",f"[v{len(ovs)}]","-map","[a]","-t",str(od)]
    subprocess.run(cmd+ENC+[out],check=True); parts.append(out)
open(f"{O}/list.txt","w").write("".join(f"file '{p.split('/')[1]}'\n" for p in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{O}/list.txt","-c","copy",f"{O}/all.mov"],check=True)
DUR=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{O}/all.mov"],capture_output=True,text=True).stdout)
# dialogue normalised first, then a fixed-level room-tone bed so silence never drops to digital zero
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{O}/all.mov","-f","lavfi","-i","anoisesrc=c=brown:r=48000:a=0.5","-i","music.wav",
 "-filter_complex","[0:a]loudnorm=I=-16:TP=-2,asplit=2[d][sc];[1:a]highpass=f=70,lowpass=f=700,volume=-21dB,aformat=channel_layouts=stereo[b];"
 "[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-9dB[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=450[m];"
 f"[d][b][m]amix=inputs=3:duration=first:normalize=0,afade=t=out:st={DUR-1.2:.2f}:d=1.2,loudnorm=I=-12.5:TP=-1:LRA=11,alimiter=limit=0.75:attack=3:release=60:level=disabled[a]",
 "-map","0:v","-map","[a]","-c:v","libx264","-crf","19","-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","LUNACI_Ep7_El_Oficio_v5.mp4"],check=True)
