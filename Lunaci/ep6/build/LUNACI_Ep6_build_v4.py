# Ep6 v4: speech-trimmed cuts, shorter hug, stabilised v11, new ivory-sweater v12, Ep7-style subs, ducked music, -2 dBTP
import subprocess,os
D="/tmp/claude-0/s/727925382787/scratchpad/ep6"; V=f"{D}/vid"; E=f"{D}/edit"; P=f"{E}/v4"; O=f"{E}/seg4"; os.makedirs(O,exist_ok=True)
VF="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
S=[("00","n1f",0.0,3.2,[]),("00b","n2v",1.6,4.65,[("s0",1.5,99)]),("03","hug2",0.3,3.4,[]),
("01","v01",0.45,4.9,[("s1",0,99)]),("02","v02",0.65,4.65,[("s2",0,99)]),
("04","v04",0.9,3.75,[("s4",0,99)]),("05","v05r",1.3,4.15,[("s5",0,99)]),("06","r06v",1.45,4.65,[("s6",0,99)]),
("07","v07",0.7,4.85,[("s7",0,99)]),("08","v08",1.3,4.05,[("s8",0,99)]),("09","r09v",0.5,4.1,[("s9",0,99)]),
("10","r10v",1.0,3.45,[("s10",0,99)]),("11","v11s",0.8,4.6,[("s11a",0,1.8),("s11b",1.8,99)]),("12","v12c",0.2,4.2,[])]
def run(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
lst=[];t=0;marks={}
for n,c,a,b,subs in S:
    d=round(b-a,3); marks[n]=(t,d); t+=d
    cmd=["ffmpeg","-y","-ss",str(a),"-t",str(d),"-i",f"{V}/{c}.mp4"]; fc=f"[0:v]{VF}[v0]"; last="v0"; i=1
    for png,f0,f1 in subs:
        cmd+=["-i",f"{P}/{png}.png"]; fc+=f";[{last}][{i}:v]overlay=0:0:enable='between(t,{f0},{f1})'[o{i}]"; last=f"o{i}"; i+=1
    if n=="00":
        cmd+=["-loop","1","-t",str(d),"-i",f"{E}/hook.png"]; fc+=f";[{i}:v]format=rgba,fade=t=out:st=2.8:d=0.4:alpha=1[h];[{last}][h]overlay=0:0[oh]"; last="oh"
    fc+=f";[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d-0.06}:d=0.06,apad,atrim=0:{d}[a]"
    out=f"{O}/{n}.mov"; run(cmd+["-filter_complex",fc,"-map",f"[{last}]","-map","[a]","-t",str(d),"-c:v","libx264","-crf","17","-preset","medium","-c:a","pcm_s16le",out]); lst.append(out)
cd=3.5; marks["card"]=(t,cd); t+=cd
run(["ffmpeg","-y","-loop","1","-t",str(cd),"-i",f"{P}/card.png","-f","lavfi","-t",str(cd),"-i","anullsrc=r=48000:cl=stereo","-vf","fps=30,format=yuv420p,fade=t=in:d=0.5","-c:v","libx264","-crf","17","-c:a","pcm_s16le","-shortest",f"{O}/card.mov"]); lst.append(f"{O}/card.mov")
open(f"{O}/list.txt","w").write("".join(f"file '{p}'\n" for p in lst))
run(["ffmpeg","-y","-f","concat","-safe","0","-i",f"{O}/list.txt","-c","copy",f"{E}/dialog4.mov"])
T=round(t,3); h0,h1=marks["03"][0],marks["03"][0]+marks["03"][1]  # hug: the emotional peak, music carries it
# music sits clearly under the hug and between lines, and dips only while someone speaks
fc=(f"[0:a]asplit=2[d][sc];[1:a]atrim=0:{T},aresample=48000,aformat=channel_layouts=stereo,volume='0.42*if(between(t,{h0}-0.4,{h1}+0.3),2.2,1)':eval=frame,afade=t=in:d=0.8,afade=t=out:st={T-2.2}:d=2.2[m0];"
    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=500[m];"
    f"[d][m]amix=inputs=2:normalize=0,loudnorm=I=-12.5:TP=-1:LRA=11,alimiter=limit=0.75:attack=3:release=60:level=disabled,aresample=48000[a]")
run(["ffmpeg","-y","-i",f"{E}/dialog4.mov","-i",f"{V}/music.wav","-filter_complex",fc,"-map","0:v","-map","[a]","-c:v","libx264","-crf","18","-preset","slow","-movflags","+faststart","-c:a","aac","-b:a","192k","-t",str(T),f"{E}/LUNACI_Ep6_La_Llamada_v4.mp4"])
print("total",T); [print(k,round(a,2),d) for k,(a,d) in marks.items()]
