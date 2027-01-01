"""Builds LUNACI Ep8 «La pizarra» (1080x1920, 24 fps). Usage: ep8_build.py CLIPS_DIR OUT.mp4 [part numbers to re-render, e.g. 16]
CLIPS_DIR holds c01..c13.mp4, board.png, hook.png (the shot 13 start frame), logo.png, music.wav and font/ (@fontsource/caveat). Two parts in one shot = a pause cut out behind a punch-in."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
W, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
T = W/'cut'; T.mkdir(exist_ok=True)
def run(*a): subprocess.run([str(x) for x in a], check=True)

FULL, IN = (1, .5, .5), (1.16, .45, .35)       # zoom, crop x, crop y
# clip, in, dur, crop, subtitle, sub start, sub end (inside the part)
S = [('hook', 0, 1.7, FULL, '', 0, 0),
     ('c01', 2.15, 2.85, FULL, 'You’re going to start|with only 1 product?', .05, 2.6),
     ('c02', 2.55, 2.2, FULL, 'Dad, you didn’t tell me.', .4, 2.0),
     ('c03', .45, 1.2, FULL, 'If it fails,', .2, 1.2), ('c03', 3.2, 1.5, IN, 'you have no other.', .05, 1.3),
     ('c04', 1.75, 2.4, FULL, 'You told me what you used|to ask yourself.', .1, 2.2),
     ('c05', 1.5, 2.2, FULL, 'If my daughter used it,', .3, 2.2),
     ('board', 0, 2.5, FULL, 'would it be good for her?', .1, 2.2),
     ('c07', 1.1, 3.0, FULL, '', 0, 0),
     ('c08', .3, 1.4, (1.16, .45, .5), 'I love the colour.', .1, 1.4), ('c08', 3.65, 2.35, FULL, 'But it isn’t an answer.', .1, 1.7),
     ('c09', .35, 2.0, (1.12, .5, .35), 'And this one, the packaging.', .1, 2.0), ('c09', 3.3, 1.7, FULL, 'Not that either.', .5, 1.5),
     ('c10', 3.1, 1.7, FULL, 'And that one?', .55, 1.5),
     ('c11', 1.9, 2.7, FULL, 'I don’t have a reason yet.', .85, 2.5),
     ('c12', 1.75, 2.3, FULL, 'Then you have none.', .5, 2.25),
     ('c11', .1, 1.5, FULL, '', 0, 0),  # Luna listening, in full silence
     ('c13', .6, 2.9, FULL, '', 0, 0), ('card', 0, 2.5, FULL, '', 0, 0)]
CSS = f"""@font-face{{font-family:TG;src:url('file://{REPO}/TradeGothicLTStd-Extended.otf')}}
@font-face{{font-family:HW;src:url('file://{W}/font/package/files/caveat-latin-500-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent}}.b{{font-family:'Liberation Sans',Helvetica,Arial,sans-serif}}
.t{{position:absolute;color:#F4F1EC;text-shadow:0 0 28px rgba(0,0,0,.95),0 0 12px rgba(0,0,0,.9),0 3px 6px #000,0 0 2px #000}}
.sub{{left:110px;width:860px;top:1290px;text-align:center;font-size:52px;line-height:1.22;font-weight:700}}
.hw{{position:absolute;font-family:HW;color:#23262b;line-height:1.02}}"""
Q = '¿Sería<br>bueno<br>para ella?'
STYLE = {'board': 'color:#0B0B0B;text-shadow:none', 'And this one, the packaging.': 'top:1050px'}  # dark on the white board; above her hand
pages = {f's{i:02d}': f"<div class='t b sub' style='{STYLE.get(s[0], STYLE.get(s[4], ''))}'>{s[4].replace('|','<br>')}</div>" for i, s in enumerate(S) if s[4]}
pages['hook'] = """<div style="position:absolute;inset:0;background:rgba(11,11,11,.5)"></div>
<div class='t' style="left:70px;top:400px;white-space:nowrap;font-family:TG;line-height:1.25;-webkit-text-stroke:2.5px #F4F1EC;paint-order:stroke fill"><div style="font-size:124px">SOLO UNO.</div><div style="font-size:88px;margin-top:36px">SI FALLA,<br>NO HAY OTRO.</div></div>
<div class='t b' style="left:74px;top:850px;font-size:40px">Only 1. If it fails, there is no other.</div>"""
pages['q6'] = f"<div class='hw' style='left:250px;top:480px;font-size:210px;transform:rotate(-2deg);opacity:.92'>{Q}</div>"
pages['q13'] = f"<div class='hw' style='left:862px;top:530px;font-size:50px;white-space:nowrap;transform:rotate(-3deg);opacity:.75;filter:blur(1.6px)'>{Q}</div>"
pages['card'] = f"""<div style="position:absolute;inset:0;background:#0B0B0B"></div><img src="file://{W}/logo.png" style="position:absolute;left:240px;width:600px;top:500px;mix-blend-mode:lighten">
<div class='b' style="position:absolute;top:1480px;width:1080px;text-align:center;font-size:36px;color:#E4DED3;line-height:1.4">Película generada con IA<br>AI-generated film</div>"""
(T/'p.json').write_text(json.dumps([[n, f"<meta charset=utf-8><style>{CSS}</style>{h}"] for n, h in pages.items()]))
(T/'p.js').write_text("""const {chromium}=require('playwright'),fs=require('fs'),d=process.argv[2];(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,h] of JSON.parse(fs.readFileSync(d+'/p.json'))){fs.writeFileSync(d+'/_.html',h);await p.goto('file://'+d+'/_.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+n+'.png',omitBackground:true})}await b.close()})()""")
run('node', T/'p.js', T)
ENC = '-c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -r 24 -c:a pcm_s16le -ar 48000 -ac 2'.split()

def part(i):
    c, ss, d, (z, cx, cy), sub, t0, t1 = S[i]; out = T/f'{i:02d}.mov'
    ins, ov, a = [], [], '[0:a]'
    if c == 'card': ins = ['-loop', 1, '-i', T/'card.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']; v = 'fps=24,fade=t=in:d=0.4'; a = '[1:a]'
    elif c == 'hook':  # one object on the table, slow push-in, one low hit
        ins = ['-loop', 1, '-framerate', 24, '-i', W/'hook.png', '-f', 'lavfi', '-i', "aevalsrc='.7*exp(-4*t)*(sin(2*PI*98*t)+.5*sin(2*PI*196*t)+.2*sin(2*PI*294*t))':s=48000"]; a = '[1:a]'
        v = "crop=576:1024:160:1024,scale=2160:3840:flags=lanczos,zoompan=z='1+.0015*on':x='iw/2-iw/zoom/2':y='ih*.72-ih*.72/zoom':d=1:s=1080x1920:fps=24,setsar=1"
    elif c == 'board':  # still board, slow drift; the father's voice carries on over it
        ins = ['-loop', 1, '-framerate', 24, '-i', W/'board.png', '-ss', 3.7, '-i', W/'c05.mp4']; a = '[1:a]apad,'
        v = "crop=940:1671:90:150,scale=1080:1920,fps=24"
    else:
        ins = ['-ss', ss, '-i', W/f'{c}.mp4']
        v = f"scale={round(1080*z)}:{round(1920*z)}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},unsharp=5:5:0.4,setsar=1,fps=24"
    f, n, last = f'[0:v]{v}[v0]', len([x for x in ins if x == '-i']), 'v0'
    def over(png, en):
        nonlocal f, n, last
        ins.extend(['-loop', 1, '-framerate', 24, '-i', png]); f += f";[{last}][{n}:v]overlay=0:0:enable='{en}'[v{n}x]"; last = f'v{n}x'; n += 1
    if c == 'hook': over(T/'hook.png', '1')
    if c == 'board': over(T/'q6.png', '1')
    if c == 'c13': over(T/'q13.png', '1')
    if sub: over(T/f's{i:02d}.png', f'between(t,{t0},{t1})')
    f += f";{a}aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},afade=t=in:d=0.03,afade=t=out:st={d-.05:.3f}:d=0.05[a]"
    run('ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f, '-map', f'[{last}]', '-map', '[a]', '-t', d, *ENC, out)
with ThreadPoolExecutor(4) as ex: list(ex.map(part, map(int, sys.argv[3:]) if sys.argv[3:] else range(len(S))))
(T/'l.txt').write_text(''.join(f"file '{i:02d}.mov'\n" for i in range(len(S))))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', T/'l.txt', '-c', 'copy', T/'all.mov')
D = sum(s[2] for s in S)
A = sum(s[2] for s in S[:-3]) - .12; B = A + .12 + S[-3][2]  # full silence: from the end of the father's last word to the cut to shot 13
run('ffmpeg', '-v', 'error', '-y', '-i', T/'all.mov', '-f', 'lavfi', '-i', 'anoisesrc=c=brown:r=48000:a=0.5', '-ss', 2, '-i', W/'music.wav', '-ss', 37.9, '-i', W/'music.wav', '-filter_complex',
    "[0:a]highpass=f=75,dynaudnorm=f=250:g=9:m=6:s=8,loudnorm=I=-16:TP=-2,aresample=48000,asplit=2[d][sc];[1:a]highpass=f=70,lowpass=f=700,volume=-21dB,aformat=channel_layouts=stereo[b];"
    f"[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-10dB,afade=t=out:st={A-.6:.2f}:d=.6[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=450[m];".replace('d=.6', 'd=0.6') +
    f"[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=-5dB,afade=t=in:d=0.1,adelay={round(B*1000)}:all=1[e];"
    f"[d][b][m][e]amix=inputs=4:duration=first:normalize=0,afade=t=out:st={D-1:.2f}:d=1,loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000,alimiter=limit=0.7:level=false,"
    f"volume='clip((abs(t-{(A+B)/2:.3f})-{(B-A)/2:.3f})/0.08,0,1)':eval=frame[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', 19, '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', D, OUT)
print(f'duration {D:.2f} silence {A:.2f}-{B:.2f}')
