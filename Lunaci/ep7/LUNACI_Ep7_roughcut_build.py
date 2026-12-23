# Ep7 rough cut v3: 1080x1920, crops, brand-font overlays, speech-timed subs, continuous room tone
import subprocess, sys
O="cut3"; subprocess.run(["mkdir","-p",O])
FIT="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
LUNA="crop=560:996:0:16,scale=1080:1920:flags=lanczos"     # removes the stray navy shoulder
MARIA="crop=450:800:255:60,scale=1080:1920:flags=lanczos"  # removes the scale / table mismatch
C08=sys.argv[1] if len(sys.argv)>1 else "c08.mp4"; C08SS=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
C08SUB=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (0.16,2.89)
# name, src, ss, dur, speed, geometry, [(overlay png, t0, t1)]
S=[("01","c01.mp4",0.6,3.0,1,FIT,[("ov/hook.png",0,3.0),("ov/s01.png",0.57,2.9)]),
   ("02","c02.mp4",0.45,3.1,1,FIT,[("ov/s02.png",0.1,3.09)]),
   ("03","STILL",0,1.8,1,None,[]),
   ("04","c04.mp4",2.3,1.65,1,FIT,[("ov/s04.png",0.5,1.65)]),
   ("05","c05.mp4",0.3,3.1,1.2,FIT,[]),
   ("06","SHOT6",0,4.5,1.4,None,[]),
   ("07","c07.mp4",0.75,1.95,1,MARIA,[("ov/s07.png",0.19,1.87)]),
   ("08",C08,C08SS,2.95,1,LUNA,[("ov/s08.png",*C08SUB)]),
   ("09","c09.mp4",0,4.0,1.3,FIT,[]),
   ("10","c10.mp4",1.5,2.95,1,MARIA,[("ov/s10.png",0.15,2.94)]),
   ("11","c11.mp4",2.8,1.8,1,LUNA,[("ov/s11.png",0.9,1.75)]),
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
        cmd=["ffmpeg","-v","error","-y","-i","../ep7s6/shot06_v2.mp4","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(od),
             "-vf",f"setpts=PTS/{k},fps=24","-map","0:v","-map","1:a"]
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
# dialogue normalised first, then a fixed-level room-tone bed so silence never drops to digital zero
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{O}/all.mov","-f","lavfi","-i","anoisesrc=c=brown:r=48000:a=0.5",
 "-filter_complex","[0:a]loudnorm=I=-15:TP=-1.5[d];[1:a]highpass=f=70,lowpass=f=700,volume=-25dB,aformat=channel_layouts=stereo[b];[d][b]amix=inputs=2:duration=first:normalize=0[a]",
 "-map","0:v","-map","[a]","-c:v","libx264","-crf","19","-preset","slow","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","LUNACI_Ep7_El_Oficio_roughcut_v3.mp4"],check=True)
