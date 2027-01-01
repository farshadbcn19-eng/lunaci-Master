"""Builds LUNACI Ep8 «La pizarra» (1080x1920, 24 fps). Usage: ep8_build.py CLIPS_DIR OUT.mp4 [part numbers to re-render, e.g. 16]
CLIPS_DIR holds c01..c13.mp4, hookclip.mp4, hand.mp4, eye.mp4, board.png, objects.png (ep8_objects.py), logo.png, music.wav and font/ (@fontsource/caveat). Two parts in one shot = a pause cut out behind a punch-in."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
W, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
T = W/'cut'; T.mkdir(exist_ok=True)
def run(*a): subprocess.run([str(x) for x in a], check=True)

FULL, IN = (1, .5, .5), (1.16, .45, .35)       # zoom, crop x, crop y[, slow push-in over the part]
# clip, in, dur, crop, subtitle, sub start, sub end (inside the part)
S = [('hookclip', 1.25, 2.0, FULL, '', 0, 0),  # one of two objects is taken away
     ('c01', 2.15, 2.85, (1, .5, .4, .06), 'You’re going to start|with only one product?', .05, 2.6),
     ('c02', 2.55, 2.2, FULL, 'Dad, you didn’t tell me.', .4, 2.0),
     ('c03', .45, 1.2, FULL, 'If it fails,', .2, 1.2), ('c03', 3.2, 1.5, IN, 'you have no other.', .05, 1.3),
     ('c04', 1.75, 2.4, (1, .6, .25, .1), 'You told me what you used|to ask yourself.', .1, 2.2),
     ('c05', 1.5, 2.2, FULL, 'If my daughter used it,', .3, 2.2),
     ('board', 0, 3.0, (1, .48, .42, .28), 'would it be good for her?', .1, 2.4),
     ('hand', 1.0, 1.4, FULL, '', 0, 0), ('eye', 2.0, 1.7, FULL, '', 0, 0),
     ('c08', .3, 1.4, (1.16, .45, .5), 'I love the colour.', .1, 1.4), ('c08', 3.65, 2.35, (1, .5, .3, .1), 'But it isn’t an answer.', .1, 1.7),
     ('c09', 0, 1.75, (1.1, .5, 0, .1818), 'And this one,', .8, 1.75),  # starts on shot 8's last frame and framing
     ('c09', 1.75, 1.55, (1.3, .5, .118), 'the packaging.', .3, 1.4), ('c09', 3.3, 1.4, (1.3, .5, .118), 'Not that either.', .35, 1.3),  # closer: the card on the table stays out of frame
     ('c10', 3.1, 1.7, FULL, 'And that one?', .55, 1.5),
     ('c11', 1.9, 2.7, (1, .6, .3, .16), 'I don’t have a reason yet.', .85, 2.5),
     ('c13', .9, 1.4, (1.5, 1, .28), '', 0, 0),
     ('c12', 1.75, 2.3, (1.3, .45, .3), 'Then you have none.', .5, 2.25),
     ('c11', .1, 1.7, (1.25, .62, .22), '', 0, 0),  # Luna alone, no movement, room tone only
     ('card', 0, 2.5, FULL, '', 0, 0)]
CSS = f"""@font-face{{font-family:TG;src:url('file://{REPO}/TradeGothicLTStd-Extended.otf')}}
@font-face{{font-family:HW;src:url('file://{W}/font/package/files/caveat-latin-500-normal.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent}}.b{{font-family:'Liberation Sans',Helvetica,Arial,sans-serif}}
.t{{position:absolute;color:#F4F1EC;text-shadow:0 0 28px rgba(0,0,0,.95),0 0 12px rgba(0,0,0,.9),0 3px 6px #000,0 0 2px #000}}
.sub{{left:110px;width:860px;top:1290px;text-align:center;font-size:52px;line-height:1.22;font-weight:700}}
.hw{{position:absolute;font-family:HW;color:#23262b;line-height:1.02}}"""
Q = '¿Sería<br>bueno<br>para ella?'
STYLE = {'board': 'color:#0B0B0B;text-shadow:none', 'the packaging.': 'top:1120px', 'Not that either.': 'top:1120px'}  # dark on the white board; above the cube
pages = {f's{i:02d}': f"<div class='t b sub' style='{STYLE.get(s[0], STYLE.get(s[4], ''))}'>{s[4].replace('|','<br>')}</div>" for i, s in enumerate(S) if s[4]}
pages['hook'] = """<div style="position:absolute;inset:0;background:linear-gradient(rgba(11,11,11,.5) 50%,transparent 62%)"></div>
<div class='t' style="left:70px;top:330px;white-space:nowrap;font-family:TG;line-height:1.25;-webkit-text-stroke:2.5px #F4F1EC;paint-order:stroke fill"><div style="font-size:118px;line-height:1.15">SOLO UN<br>PRODUCTO.</div><div style="font-size:88px;margin-top:36px">SI FALLA,<br>NO HAY OTRO.</div></div>
<div class='t b' style="left:74px;top:910px;font-size:40px">Only one product. If it fails, there is no other.</div>"""
pages['q6'] = f"<div class='hw' style='left:200px;top:470px;font-size:185px;transform:rotate(-2deg);opacity:.92'>{Q}</div>"
pages['q13'] = f"<div class='hw' style='left:753px;top:525px;font-size:75px;white-space:nowrap;transform:rotate(-3deg);opacity:.75;filter:blur(2.2px)'>{Q}</div>"
pages['card'] = f"""<div style="position:absolute;inset:0;background:#0B0B0B"></div><img src="file://{W}/logo.png" style="position:absolute;left:240px;width:600px;top:500px;mix-blend-mode:lighten">
<div class='b' style="position:absolute;top:1480px;width:1080px;text-align:center;font-size:36px;color:#E4DED3;line-height:1.4">Película generada con IA<br>AI-generated film</div>"""
(T/'p.json').write_text(json.dumps([[n, f"<meta charset=utf-8><style>{CSS}</style>{h}"] for n, h in pages.items()]))
(T/'p.js').write_text("""const {chromium}=require('playwright'),fs=require('fs'),d=process.argv[2];(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,h] of JSON.parse(fs.readFileSync(d+'/p.json'))){fs.writeFileSync(d+'/_.html',h);await p.goto('file://'+d+'/_.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+n+'.png',omitBackground:true})}await b.close()})()""")
run('node', T/'p.js', T)
ENC = '-c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -r 24 -c:a pcm_s16le -ar 48000 -ac 2'.split()

def part(i):
    c, ss, d, (z, cx, cy, *push), sub, t0, t1 = S[i]; out = T/f'{i:02d}.mov'
    ins, ov, a = [], [], '[0:a]'
    if c == 'card': ins = ['-loop', 1, '-i', T/'card.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']; v = 'fps=24,fade=t=in:d=0.4'; a = '[1:a]'
    elif c == 'board':  # the whole board, then closer; the father's voice carries on over it. delogo hides stray lettering in the corner
        ins = ['-loop', 1, '-framerate', 24, '-i', W/'board.png', '-ss', 3.7, '-i', W/'c05.mp4', '-loop', 1, '-framerate', 24, '-i', T/'q6.png']; a = '[1:a]apad,'
        v = 'delogo=x=970:y=1940:w=70:h=50,scale=1080:1920,setsar=1[bd];[bd][2:v]overlay=0:0,fps=24'
    else:
        ins = ['-ss', ss, '-i', W/f'{c}.mp4']
        if i == len(S)-2: a = '[0:a]volume=0,'  # the clip's own noise swells in the pause; the steady room tone stays
        if c == 'c09' and push: cy0, move = .3, 'pow(on/{n},2)*(3-2*on/{n})'  # eases from shot 8's framing into the closer one
        else: cy0, move = cy, 'on/{n}'
        v = f"scale={round(1080*z)}:{round(1920*z)}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy0},unsharp=5:5:0.4,setsar=1,fps=24"
    if push:
        if c == 'board': move = 'on/{n}'
        move = move.format(n=round(d*24))  # 2x upscale first, so the slow move does not jitter
        v += f",scale=2160:3840:flags=bicubic,zoompan=z='1+{push[0]}*{move}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d=1:s=1080x1920:fps=24,setsar=1"
    f, n, last = f'[0:v]{v}[v0]', len([x for x in ins if x == '-i']), 'v0'
    def over(png, en):
        nonlocal f, n, last
        ins.extend(['-loop', 1, '-framerate', 24, '-i', png]); f += f";[{last}][{n}:v]overlay=0:0:enable='{en}'[v{n}x]"; last = f'v{n}x'; n += 1
    if c == 'hookclip': over(T/'hook.png', '1')
    if c == 'c10':  # the three objects already set aside, see ep8_objects.py; 3% crop takes a bright sliver off the right edge
        over(W/'objects.png', '1'); f += f';[{last}]scale=1112:1978:flags=lanczos,crop=1080:1920:0:58[z]'; last = 'z'
    if c == 'c13': over(T/'q13.png', '1')
    if sub: over(T/f's{i:02d}.png', f'between(t,{t0},{t1})')
    f += f";{a}aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},afade=t=in:d=0.03,afade=t=out:st={d-.05:.3f}:d=0.05[a]"
    run('ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f, '-map', f'[{last}]', '-map', '[a]', '-t', d, *ENC, out)
with ThreadPoolExecutor(4) as ex: list(ex.map(part, map(int, sys.argv[3:]) if sys.argv[3:] else range(len(S))))
(T/'l.txt').write_text(''.join(f"file '{i:02d}.mov'\n" for i in range(len(S))))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', 0, '-i', T/'l.txt', '-c', 'copy', T/'all.mov')
D = sum(s[2] for s in S)
A = sum(s[2] for s in S[:-2]) - .12; B = A + .12 + S[-2][2]  # no music from the father's last word to the end card, only room tone
run('ffmpeg', '-v', 'error', '-y', '-i', T/'all.mov', '-f', 'lavfi', '-i', 'anoisesrc=c=brown:r=48000:a=0.5:s=8', '-ss', 2, '-i', W/'music.wav', '-ss', 37.9, '-i', W/'music.wav',
    '-f', 'lavfi', '-i', "aevalsrc='.16*gte(t,1.2)*exp(-4*(t-1.2))*(sin(2*PI*98*t)+.5*sin(2*PI*196*t)+.2*sin(2*PI*294*t))':s=48000:d=3",  # one soft low hit as the object leaves the table
    '-filter_complex',
    "[0:a]highpass=f=75,dynaudnorm=f=250:g=9:m=6:s=8,loudnorm=I=-16:TP=-2,aresample=48000,asplit=2[d][sc];[1:a]highpass=f=70,lowpass=f=1400,volume=-18dB,aformat=channel_layouts=stereo[b];"
    f"[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-10dB,afade=t=out:st={A-.6:.2f}:d=0.6[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=450[m];"
    f"[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=-10dB,afade=t=in:d=0.4,adelay={round(B*1000)}:all=1[e];"
    f"[4:a]aformat=channel_layouts=stereo[h];[d][b][m][e][h]amix=inputs=5:duration=first:normalize=0,afade=t=out:st={D-1:.2f}:d=1,loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000,alimiter=limit=0.6:level=false[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', 19, '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', D, OUT)
print(f'duration {D:.2f} no music {A:.2f}-{B:.2f}')
