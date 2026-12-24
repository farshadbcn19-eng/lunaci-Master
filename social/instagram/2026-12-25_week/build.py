"""Builds 3 trial reels (1080x1920) and 3 two-slide video posts (1080x1350) from existing LUNACI clips.
Usage: build.py WORK [name...]   WORK/raw/*.mp4 = OpenArt clips, WORK/music/*.wav = cues. Output in WORK/out."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
W = Path(sys.argv[1]).resolve()
OUT, TMP = W/'out', W/'tmp'
RATE = 'aresample=48000,aformat=channel_layouts=stereo'

CLIP = dict(
    cry='ep6_6mC8HfTGY3siPbVZA7uJ', hug='ep6_JQLPLw1CbEmP3rqAn2GZ', school='ep6_qJTfoHLGP6hJ5EAD4zoZ',
    churros='ep6_l8fYrAHgcVnCkfEIkkga', quiero='x_gtJscN2rM95JxI717VpL', tuya='x_9hsFrjTljOnNBCTFjmRf',
    abajo='x_x2IxPdt0yxFZ6949RXSJ', ferrer='ep5_0BYu1MwzI4M10cWpUFeI', perm='ep5_qv5Ez4T2M8ThLtRzH7jt',
    papa='ep4_e9b2SqmaRAu67aigB6OW', box='ep4_flh90UxMeb8slyKvzfCc', key='x_rI3aiGKYVBJXguieTkc7',
    office='x_tL6EI04s6sdhE2PpUm3w', walk='ep3_wIQ3F0jQfl8NhXHg9pBq', works='ep3_oRuRjpb5UktxCEiuyTc3',
    floor='ep3_Uf5TDe5ZL6FYaUbM4Ej2', maria='ep7_L3Wi9RF7selMj6FjPeDm', recuerda='ep7_9YagqA532axiDQ9OQ8Gb')

# shot = (clip, in, duration, subtitle ES, subtitle EN, audio in seconds or (other clip, in) or None for the clip's own)
CRY = ('cry', 2.35, 2.35, '¡Luna!', '', None)
HUG = ('hug', .3, 1.9, '', '', None)
KEY = ('key', 2.3, 1.1, '', '', None)
OFFICE = ('office', 1, 1.15, '', '', None)
WALK = ('walk', 1, 1.15, '', '', None)
WORKS = ('works', 1, 1.1, '', '', None)
FLOOR = ('floor', 3.5, 1.15, '', '', None)
QUIERO = ('quiero', 1.2, 1.95, 'Quiero empezar desde cero.', 'I want to start from scratch.', None)
ABAJO = ('abajo', 4.4, 1.35, '…todo se vino abajo.', '…it all came down.', None)
PAPA = ('papa', .5, 1.85, 'Papá tenía razón.', 'Dad was right.', None)
BOX = ('box', 4.6, 1.3, 'Todo seguía aquí.', 'It was all still here.', ('papa', 3.35))
FERRER = ('ferrer', 2.35, 2.1, '¿Y por qué alguien|te elegiría a ti?', 'And why would anyone choose you?', None)
PERM = ('perm', 2.6, 2.1, 'Yo vine a crear algo|que permanezca.', 'I came to create something that lasts.', None)
SCHOOL = ('school', .55, 3.4, 'Como en el colegio.|Siempre con prisa.', 'Just like at school. Always in a hurry.', None)

REELS = {  # hook text, hook top px, hook seconds, shots
    'trial_A': ('Volviste a Barcelona|y no me avisaste.', 250, 3.4,
                [CRY, HUG, KEY, OFFICE, QUIERO, WALK, FLOOR, PAPA, BOX, FERRER, PERM]),
    'trial_B': ('¿Empezarías|desde cero?', 960, 3.0,
                [('quiero', .95, 2.25, *QUIERO[3:]), ABAJO, KEY, OFFICE, WALK, FLOOR, BOX, FERRER, PERM, CRY, HUG]),
    'trial_C': ('Todo se vino abajo.|¿Volverías a empezar?', 960, 3.2,
                [('abajo', 4.35, 2.05, *ABAJO[3:]), OFFICE, QUIERO, WORKS, FLOOR, PAPA, BOX, FERRER, PERM, CRY, SCHOOL]),
}
CARD, HIT = 2.8, 22.0  # end-card seconds; the trailer cue's final hit, aligned with the card

# slide = clip, in, dur, crop y (of 1080x1896), label, label css, sub ES, EN, sub css, disclosure, music, music in
C = 'left:70px;width:940px;text-align:center;'
SLIDES = {
    'churros_1': ('school', .5, 3.6, 250, 'Tu amiga del colegio:', C+'top:80px', 'Como en el colegio.|Siempre con prisa.', 'Just like at school. Always in a hurry.', C, 0, 'ep6', 8),
    'churros_2': ('churros', .9, 3.5, 250, 'Tú:', C+'top:80px', 'Y tú sigues|quemando los churros.', 'And you still burn the churros.', C, 1, 'ep6', 8),
    'desdecero_1': ('quiero', .72, 3.05, 0, 'Se lo dijo a su padre.', C+'top:80px', 'Quiero empezar|desde cero.', 'I want to start from scratch.', C, 0, 'ep4', 0),
    'desdecero_2': ('tuya', 7.52, 4.4, 60, 'Él contestó esto.', C+'top:80px', 'Si quieres empezar desde cero,|esa decisión es tuya.', 'If you want to start from scratch, the decision is yours.', C, 1, 'ep4', 0),
    'manana_1': ('maria', .45, 3.6, 300, 'Solo una|se queda.', 'left:70px;width:520px;top:90px', 'Con este símbolo,|basta un vistazo.', 'With this symbol, one glance is enough.', 'left:330px;width:700px;text-align:center;', 0, 'ep7', 0),
    'manana_2': ('recuerda', 1.3, 3.2, 120, 'Mañana|20:00|Episodio 7', 'left:560px;width:490px;top:90px;text-align:right', '¿Y se recuerda?', 'And is it remembered?', 'left:50px;width:620px;text-align:center;', 1, 'ep7', 0),
}

CSS = f"""@font-face{{font-family:TG;src:url('file://{REPO}/TradeGothicLTStd-Extended.otf')}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent}}
.f{{position:relative;overflow:hidden}}.b{{font-family:'Liberation Sans',Helvetica,Arial,sans-serif}}
.t{{position:absolute;color:#F4F1EC;text-shadow:0 0 28px rgba(0,0,0,.95),0 0 12px rgba(0,0,0,.9),0 3px 6px #000,0 0 2px #000}}
.hook{{font-family:TG;font-size:64px;line-height:1.28;-webkit-text-stroke:1.4px #F4F1EC;paint-order:stroke fill}}.es{{font-size:54px;line-height:1.2;font-weight:700}}
.en{{font-size:34px;line-height:1.3;margin-top:12px}}.ai{{font-size:27px;left:0;width:1080px;text-align:center;bottom:24px}}"""
SHADE = "<div style='position:absolute;left:0;top:0;width:1080px;height:620px;background:linear-gradient(rgba(11,11,11,.72) 55%,transparent)'></div>"
br = lambda s: s.replace('|', '<br>')

def run(*a):
    subprocess.run([str(x) for x in a], check=True)

def render(pages):
    (TMP/'pages.json').write_text(json.dumps(pages))
    (TMP/'shot.js').write_text("""const {chromium}=require('playwright');const fs=require('fs');const [,,d]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [n,h,html] of JSON.parse(fs.readFileSync(d+'/pages.json'))){await p.setViewportSize({width:1080,height:h});
fs.writeFileSync(d+'/_t.html',html);await p.goto('file://'+d+'/_t.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:d+'/'+n+'.png',omitBackground:true});}await b.close();})();""")
    run('node', TMP/'shot.js', TMP)

# story = clip, frame time, title, line ES, line EN; the still is cropped above the boxes
STORIES = {
    'story_2026-12-31_1900': ('recuerda', 1.0, 'MAÑANA · 20:00', 'Episodio 7 · El oficio', 'Episode 7 · The Craft · tomorrow 8 pm'),
    'story_2027-01-01_1830': ('maria', 3.3, 'HOY · 20:00', 'Episodio 7 · El oficio', 'Episode 7 · The Craft · tonight 8 pm'),
    'story_2027-01-01_2010': ('recuerda', 4.4, 'EPISODIO 7', 'El oficio · Ya está en el perfil.', 'The Craft · Now on our profile.'),
}

def story_page(n):
    c, t, title, es, en = STORIES[n]
    run('ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', W/'raw'/f'{CLIP[c]}.mp4', '-frames:v', 1, TMP/f'{n}_bg.png')
    return [n, 1920, page(1920, f'''<div style="position:absolute;inset:0;background:#0B0B0B"></div>
<div style="position:absolute;left:0;top:0;width:1080px;height:1060px;background:url(file://{TMP}/{n}_bg.png) 0 0/1080px auto"></div>
<div style="position:absolute;left:0;top:0;width:1080px;height:1064px;background:linear-gradient(rgba(11,11,11,.25),rgba(11,11,11,.1) 55%,#0B0B0B)"></div>
<div style="position:absolute;left:0;width:1080px;top:1120px;text-align:center;color:#F4F1EC">
<div style="font-family:TG;font-size:26px;letter-spacing:.2em">THE LUNACI UNIVERSE</div>
<div class=hook style="letter-spacing:.06em;margin-top:26px">{title}</div>
<div style="width:64px;height:2px;background:#D4AF37;margin:30px auto"></div>
<div class=b style="font-size:46px">{es}</div><div class=b style="font-size:32px;margin-top:18px;color:#E4DED3">{en}</div>
<div class=b style="font-size:26px;margin-top:70px;color:#E4DED3">Imagen generada con IA · AI-generated image</div></div>''')]

def page(h, body):
    return f"<html><meta charset=utf-8><style>{CSS}</style><body><div class=f style='width:1080px;height:{h}px'>{body}</div></body></html>"

def sub(es, en, css):
    return f"<div class='t b' style='{css}'><div class=es>{br(es)}</div><div class=en>{en}</div></div>" if es else ''

def pages(names):
    P = []
    for n in names:
        if n in REELS:
            hook, top, _, shots = REELS[n]
            P.append([n+'_hook', 1920, page(1920, (SHADE if top < 500 else '') + f"<div class='t hook' style='left:70px;width:940px;text-align:center;top:{top}px'>{br(hook)}</div>")])
            P += [[f'{n}_{i}', 1920, page(1920, sub(s[3], s[4], 'left:110px;width:860px;text-align:center;top:1265px'))] for i, s in enumerate(shots)]
        else:
            _, _, _, _, lab, lcss, es, en, scss, ai, _, _ = SLIDES[n]
            P.append([n, 1350, page(1350, (SHADE.replace('620px', '300px').replace('.72', '.5') if n.startswith(('churros', 'desdecero')) else '') + f"<div class='t hook' style='{lcss}'>{br(lab)}</div>" + sub(es, en, scss+f"bottom:{66 if ai else 60}px")
                + (f"<div class='t b ai' style='{"left:50px;width:620px" if n == "manana_2" else ""}'>Película generada con IA · AI-generated film</div>" if ai else ''))])
    P.append(['card', 1920, page(1920, f"""<div style='position:absolute;inset:0;background:#0B0B0B;color:#F4F1EC;text-align:center'>
<img src='file://{HERE}/logo_card.png' style='position:absolute;left:0;top:-190px;width:1080px;mix-blend-mode:lighten'>
<div style='position:absolute;left:508px;top:1010px;width:64px;height:2px;background:#D4AF37'></div>
<div class=hook style='position:absolute;left:0;width:1080px;top:1070px;font-size:46px'>La historia completa,<br>en este perfil.</div>
<div class=b style='position:absolute;left:0;width:1080px;top:1220px;font-size:36px;color:#E4DED3'>The full story is on this profile.</div>
<div class=b style='position:absolute;left:0;width:1080px;top:1380px;font-size:34px;line-height:1.4;color:#E4DED3'>Película generada con IA<br>AI-generated film</div></div>""")])
    return P

ENC = ['-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart']
MIX = ('[voice]asplit[v1][v2];[mus][v1]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=500[duck];'
       '[v2][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.8:level=disabled[a]')
afade = lambda d: f'afade=t=in:d=0.04,afade=t=out:st={d-.08:.3f}:d=0.08'

def reel(n):
    _, _, hs, shots = REELS[n]
    inp, f, k = [], [], 0
    for i, (c, ss, d, es, en, au) in enumerate(shots):
        ac, ass = au or (c, ss)
        inp += ['-ss', ss, '-t', d, '-i', W/'raw'/f'{CLIP[c]}.mp4', '-ss', ass, '-t', d, '-i', W/'raw'/f'{CLIP[ac]}.mp4', '-i', TMP/f'{n}_{i}.png']
        f.append(f'[{k}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,trim=duration={d},setpts=PTS-STARTPTS[x{i}];'
                 f'[x{i}][{k+2}:v]overlay,format=yuv420p[v{i}];[{k+1}:a]{RATE},apad,atrim=duration={d},{afade(d)}[a{i}]')
        k += 3
    m = len(shots); start = sum(s[2] for s in shots); total = start+CARD
    assert 20 <= total <= 25, (n, total)
    inp += ['-loop', 1, '-framerate', 30, '-t', CARD, '-i', TMP/'card.png', '-i', TMP/f'{n}_hook.png', '-ss', f'{HIT-start:.3f}', '-t', total, '-i', W/'music/trailer.wav']
    f.append(f'[{k}:v]setsar=1,format=yuv420p[v{m}];anullsrc=r=48000:cl=stereo,atrim=duration={CARD}[a{m}]')
    f.append(''.join(f'[v{i}][a{i}]' for i in range(m+1)) + f'concat=n={m+1}:v=1:a=1[cv][voice]')
    f.append(f"[cv][{k+1}:v]overlay=enable='lt(t,{hs})',format=yuv420p[v]")
    f.append(f'[{k+2}:a]{RATE},apad,atrim=duration={total},volume=-7dB,afade=t=in:d=0.3[mus]')
    run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(f+[MIX]), '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', *ENC, OUT/f'LUNACI_{n}.mp4')

def slide(n):
    c, ss, d, y, *_, mus, ms = SLIDES[n]
    assert 3 <= d <= 7, (n, d)
    f = (f'[0:v]scale=1080:-2:flags=lanczos,crop=1080:1350:0:{y},setsar=1,fps=30[x];[x][1:v]overlay,format=yuv420p[v];'
         f'[0:a]{RATE},apad,atrim=duration={d},{afade(d)}[voice];[2:a]{RATE},volume=-6dB,afade=t=in:d=0.3,afade=t=out:st={d-.4:.3f}:d=0.4[mus];')
    run('ffmpeg', '-v', 'error', '-y', '-ss', ss, '-t', d, '-i', W/'raw'/f'{CLIP[c]}.mp4', '-i', TMP/f'{n}.png', '-ss', ms, '-t', d, '-i', W/'music'/f'{mus}.wav',
        '-filter_complex', f+MIX, '-map', '[v]', '-map', '[a]', '-t', d, *ENC, OUT/f'LUNACI_{n}.mp4')

if __name__ == '__main__':
    names = sys.argv[2:] or [*REELS, *SLIDES, *STORIES]
    OUT.mkdir(exist_ok=True); TMP.mkdir(exist_ok=True)
    stories, videos = [n for n in names if n in STORIES], [n for n in names if n not in STORIES]
    render(pages(videos) + [story_page(n) for n in stories])
    for n in stories:
        run('ffmpeg', '-v', 'error', '-y', '-i', TMP/f'{n}.png', '-q:v', 2, '-pix_fmt', 'yuvj444p', OUT/f'LUNACI_{n}.jpg')
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda n: (reel if n in REELS else slide)(n), videos))
