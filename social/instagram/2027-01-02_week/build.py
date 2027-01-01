"""Builds the 2-8 Jan 2027 set: reels «Una sola pregunta» and «Esta caja», the carousel and the stories.
Usage: build.py WORK [name...]   WORK holds raw/ (OpenArt clips), src/ep7.mp4 (published Ep7: the only copy with correct box lettering),
src/box_real.png (photo of the real box), src/ep7.wav, ep8/clips/ (Ep8 clips, music.wav, cut/07.mov = the board shot). Output in WORK/out."""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'2026-12-25_week'))
import build as B
from build import W, OUT, TMP, br, run

E8 = 'ep8/clips/'
SRC = dict(ep7='src/ep7.mp4', ask='raw/x_1BPxwZCQQPaRIV0XXx4N.mp4', listen='raw/x_1gTLz*.mp4', start='raw/x_gtJscN2rM95JxI717VpL.mp4',
           cover='raw/ep7_87WE9N1X9bODIpjYvsDl.mp4', blank='raw/ep3_nC1Hf2QywlWhSMLnP248.mp4', board=E8+'cut/07.mov', door=E8+'c01.mp4',
           luna=E8+'c11.mp4', stand=E8+'c13.mp4', table=E8+'hookclip.mp4', dad=E8+'c05.mp4', held=E8+'hand.mp4', board_luna=E8+'c02.mp4', turn=E8+'c08.mp4', marker=E8+'c04.mp4')
def src(c):
    p = sorted(W.glob(SRC[c])); assert len(p) == 1, (c, p); return p[0]

AI = 'Película generada con IA · AI-generated film'
# clip, in, duration, (zoom, cx, cy), subtitle EN, use the clip's own sound
REEL = [('ask', 1.8, 1.3, (1, .5, .3), 'I used to ask myself:', 1), ('ask', 4.95, 1.45, (1.18, .5, .25), 'if my daughter used it,', 1),
        ('ask', 7.45, 1.6, (1.18, .5, .25), 'would it be good for her?', 1), ('listen', .1, 1.5, (1.7, .4, .3), '', 0),
        ('start', 1.15, 2.05, (1.15, .5, .25), 'I want to start from scratch.', 1), ('board', 0, 2.9, (1, .5, .5), '', 0),
        ('luna', 0, 2.9, (1.1, .6, .2), '', 0)]

# story frame: clip, time, (zoom, cx, cy), text, text top px. Empty space is left under the text where a sticker goes.
STORIES = {
    'sat02_1300_1': ('ep7', 3.05, (1.3, 0, .8), 'Solo se queda|una.', 300), 'sat02_1300_2': ('ep7', 24.6, (1, .5, .5), 'Quien la gira,|la recuerda.', 1240),
    'sat02_1300_3_link': ('ep7', 19.9, (1, .5, .5), '¿No lo viste|anoche?', 290),
    'sun03_1200_1': ('ask', 3.6, (1, .5, .3), 'Él se hacía una|sola pregunta.', 1200), 'sun03_1200_2': ('luna', .3, (1, .5, .5), 'Ahora le toca|a ella.', 1240),
    'sun03_1200_3_question': ('board_luna', .3, (1, .5, .5), '¿Qué te preguntas tú|antes de elegir?', 1120),
    'mon04_1300_1': ('cover', 4.0, (1.35, .35, .45), 'Tápala.', 300), 'mon04_1300_2': ('ep7', 11.6, (1, .5, .5), '¿Qué recuerdas?', 290),
    'mon04_1300_3_poll': ('ep7', 12.4, (1, .5, .5), '¿Un color|o un nombre?', 290),
    'tue05_1200_1': ('stand', .3, (1.3, .2, .2), '', 0), 'tue05_1200_2': ('stand', 1.6, (1.6, .1, .15), 'Esta noche,|Barcelona espera.', 1240),
    'wed06_1200_1': ('table', 2.0, (1, .5, .5), '', 0), 'wed06_1200_2': ('blank', 4.0, (1, .5, .5), 'Mañana, algo que|no es ficción.', 1240),
    'thu07_1300_1': ('door', .3, (1, .5, .5), '', 0), 'thu07_1300_2': ('door', 3.0, (1, .5, .5), '¿Vas a empezar con|un solo producto?', 1200),
    'thu07_1300_3_poll': ('board_luna', .3, (1, .5, .5), '¿Tú empezarías?', 1130),
    'thu07_2100_countdown': ('luna', .3, (1.1, .6, .2), 'Mañana · 20:00', 1100),
    'fri08_1200_1': ('marker', .3, (1, .5, .5), '', 0), 'fri08_1200_2': ('board', 2.8, (1, .5, .5), '', 0), 'fri08_1200_3': ('dad', .3, (1, .5, .5), 'Hoy · 20:00', 1240),
    'fri08_2010_link': ('turn', 2.0, (1, .5, .5), 'Le encanta. Y lo aparta.|Ya está en el perfil.', 1290),
}

# slide: clip, time, crop y 0-1, zoom, title, line
SLIDES = [('ep7', 6.25, 1, 1, '¿SE VE O|SE RECUERDA?', 'Una prueba para cualquier envase.'),
          ('ep7', 24.6, .6, 1, 'Para nosotros, recordar|vale más que ver.', 'Haz la prueba con algo que tengas cerca.'),
          ('ep7', 11.6, .9, 1, '1 · Míralo|un segundo.', '¿Qué te queda: un color, una forma, un nombre?'),
          ('ep7', 12.4, .4, 1, '2 · Gíralo.', '¿Descubres algo que no se veía de frente?'),
          ('cover', 4.0, .75, 1.1, '3 · Tápalo.', '¿Cómo se lo describirías a una amiga?'),
          ('ep7', 13.8, .6, 1, 'Míralo. Gíralo. Tápalo.', 'Si aún lo recuerdas, el envase|ha hecho su trabajo.'),
          (None, 0, 0, 1, '¿Cuál recuerdas|sin mirarlo?', 'Dinos uno en comentarios.')]

def crop(zoom, cx, cy, h=1920):
    return f'scale={round(540*zoom)*2}:{round(960*zoom)*2}:force_original_aspect_ratio=increase:force_divisible_by=2:flags=lanczos,crop=1080:{h}:(iw-1080)*{cx}:(ih-{h})*{cy},setsar=1'

def still(c, t, vf, name):
    run('ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', src(c), '-frames:v', 1, '-vf', vf, TMP/f'{name}_bg.png')
    return f"<img src='file://{TMP}/{name}_bg.png' style='position:absolute;left:0;top:0'>"

def shade(top, h, a=.62):
    return f"<div style='position:absolute;left:0;top:{top}px;width:1080px;height:{h}px;background:linear-gradient(transparent,rgba(11,11,11,{a}) 30%,rgba(11,11,11,{a}) 70%,transparent)'></div>"

def story(n):
    c, t, z, text, top = STORIES[n]
    assert not text or 250 <= top <= 1410, n
    h = still(c, t, crop(*z), n)
    h += ("<div style='position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(rgba(11,11,11,.72) 45%,transparent)'></div>" if text and top < 500 else
          f"<div style='position:absolute;left:0;top:{(top or 1560)-260}px;width:1080px;bottom:0;background:linear-gradient(transparent,rgba(11,11,11,.72) 300px)'></div>")
    return [n, 1920, B.page(1920, h + f"""<div class='t' style='left:60px;width:960px;text-align:center;top:{top or 1560}px'><div class=hook>{br(text)}</div>
<div class=b style='font-size:27px;margin-top:{20 if text else 0}px'>{AI}</div></div>""")]

def slide(i):
    c, t, cy, z, title, line = SLIDES[i]; n = f'carousel_{i+1}'
    bg = still(c, t, crop(z, .5, cy, 1350), n) if c else ''
    top = 900 if c else 480
    return [n, 1350, B.page(1350, f"""<div style='position:absolute;inset:0;background:#0B0B0B'></div>{bg}
{"<div style='position:absolute;left:0;bottom:0;width:1080px;height:700px;background:linear-gradient(transparent,rgba(11,11,11,.88) 45%,#0B0B0B)'></div>" if c else ''}
<div class='t b' style='left:70px;top:60px;font-size:32px'>{i+1} / {len(SLIDES)}</div>
<div class='t' style='left:70px;width:940px;top:{top}px'><div class=hook style='font-size:{60 if i else 72}px'>{br(title)}</div>
<div class=b style='font-size:42px;line-height:1.3;margin-top:28px'>{br(line)}</div></div>
<div class='t b' style='left:70px;bottom:54px;font-size:28px'>@lunaci.barcelona</div>
<div class='t b' style='right:70px;bottom:54px;font-size:26px'>{'Imagen generada con IA' if c else AI}</div>""")]

def reel_pages():
    line = lambda s, top, cls='b', size='': f"<div class='t {cls}' style='left:80px;width:920px;text-align:center;top:{top}px;{size}'>{s}</div>"
    P = [[f'r{i}', 1920, B.page(1920, line(s[4], 1290, size='font-size:50px;font-weight:700') if s[4] else '')] for i, s in enumerate(REEL)]
    P[-1][2] = B.page(1920, "<div style='position:absolute;left:0;top:860px;width:1080px;bottom:0;background:linear-gradient(transparent,rgba(11,11,11,.7) 320px)'></div>" + line('VIERNES · 20:00', 1100, 'hook') + line(AI, 1360, size='font-size:28px'))
    return P + [['rhook', 1920, B.page(1920, shade(930, 400) + line('UNA SOLA<br>PREGUNTA', 1045, 'hook', 'font-size:84px'))]]

def cut(shots, pre, music, vol, out, hook=None):
    inp, f = [], []
    for i, (c, ss, d, z, _, own) in enumerate(shots):
        photo = c == 'photo'
        inp += (['-i', TMP/'photo.png'] if photo else ['-ss', ss, '-t', d, '-i', src(c)]) + ['-i', TMP/f'{pre}{i}.png']
        vf = f"scale=2160:-1,zoompan=z='1+.05*on/{round(d*30)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={round(d*30)}:s=1080x1920:fps=30,setsar=1" if photo else crop(*z)
        f.append(f'[{2*i}:v]{vf},fps=30,tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS[x{i}];[x{i}][{2*i+1}:v]overlay,format=yuv420p[v{i}]')
        f.append((f'[{2*i}:a]{B.RATE},apad,' if own else 'anullsrc=r=48000:cl=stereo,') + f'atrim=duration={d},{B.afade(d)}[a{i}]')
    m = len(shots); total = sum(s[2] for s in shots)
    assert 10 <= total <= 18, total
    inp += ['-i', TMP/f'{hook or pre+"0"}.png', '-t', total, '-i', W/music]
    f += [''.join(f'[v{i}][a{i}]' for i in range(m)) + f'concat=n={m}:v=1:a=1[cv][voice]', f"[cv][{2*m}:v]overlay=enable='{'lt(t,2)' if hook else 0}',format=yuv420p[v]",
          f'[{2*m+1}:a]{B.RATE},apad,atrim=duration={total},volume={vol}dB,afade=t=in:d=0.2,afade=t=out:st={total-1.9:.2f}:d=1.1[mus]']
    run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(f+[B.MIX]), '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', *B.ENC, OUT/out)

# the plan's version without the LB design; the photo is framed on the front face, so no product name is readable
CAJA = [('ep7', 10.25, 1.7, (1, .5, .5), 'LUNA ES FICCIÓN.|Luna is fiction.', 0), ('photo', 0, 3.1, 0, 'ESTA CAJA, NO.|This box is not.', 0),
        ('ep7', 12.25, 2.05, (1, .5, .5), 'EL NOMBRE ENTERO.|The whole name.', 0), ('photo', 0, 3.6, 0, '¿LA GIRARÍAS?|Would you turn it?', 0)]

def caja_pages():
    P = [['photo', 1920, B.page(1920, f"<div style='position:absolute;inset:0;background:#E4DED3'></div><img src='file://{W}/src/box_real.png' style='position:absolute;left:-522px;top:-50px;width:2343px'>")]]
    for i, s in enumerate(CAJA):
        ph = s[0] == 'photo'; es, _, en = s[4].partition('|'); ink = 'color:#0B0B0B;text-shadow:none;-webkit-text-stroke-color:#0B0B0B;' if ph else ''
        h = '' if ph or not es else "<div style='position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(rgba(11,11,11,.72) 45%,transparent)'></div>"
        note = ('Fotografía real de la caja · Real photo of the box' + ('<br>' + AI if i == len(CAJA)-1 else '')) if ph else ''
        P.append([f'c{i}', 1920, B.page(1920, h + f"""<div class='t' style='left:40px;width:1000px;text-align:center;top:290px;{ink}'><div class=hook style='font-size:76px;{ink}'>{es}</div><div class=b style='font-size:40px;margin-top:10px'>{en}</div></div>
<div class='t b' style='left:40px;width:1000px;text-align:center;top:1150px;font-size:30px;line-height:1.5'>{note}</div>""")])
    return P

if __name__ == '__main__':
    todo = sys.argv[2:] or ['reel', 'caja', 'carousel', *STORIES]
    OUT.mkdir(exist_ok=True); TMP.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        P = [*ex.map(story, [n for n in todo if n in STORIES]), *ex.map(slide, range(len(SLIDES)) if 'carousel' in todo else [])]
        stills = [p[0] for p in P]
        B.render(P + (reel_pages() if 'reel' in todo else []) + (caja_pages() if 'caja' in todo else []))
        list(ex.map(lambda n: run('ffmpeg', '-v', 'error', '-y', '-i', TMP/f'{n}.png', '-q:v', 2, '-pix_fmt', 'yuvj444p', OUT/f'LUNACI_{n}.jpg'), stills))
    if 'reel' in todo: cut(REEL, 'r', E8+'music.wav', -4, 'LUNACI_2027-01-03_Una_sola_pregunta.mp4', 'rhook')
    if 'caja' in todo: cut(CAJA, 'c', 'src/ep7.wav', -4, 'LUNACI_2027-01-07_Esta_caja.mp4')
