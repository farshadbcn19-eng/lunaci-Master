"""Draws the three set-aside objects for Ep8 shot 10 as a 1080x1920 overlay, cut from our own stills.
Usage: ep8_objects.py SHOT8_STILL SHOT9_STILL OUT.png   (both stills 1152x2048)"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
a, b = (Image.open(p).convert('RGB') for p in sys.argv[1:3])
def cut(im, x0, poly, blur):  # polygon in the 693x520 view of the table area; mirrored, since the father sits opposite
    v = im.crop((x0, 1560, x0+650, 2048)).resize((693, 520), Image.LANCZOS)
    m = Image.new('L', v.size); ImageDraw.Draw(m).polygon(poly, fill=255)
    v.putalpha(m.filter(ImageFilter.GaussianBlur(blur)))
    l, t, r, c = min(p[0] for p in poly)-4, min(p[1] for p in poly)-4, max(p[0] for p in poly)+4, max(p[1] for p in poly)+4
    return v.crop((max(l, 0), t, r, c)).transpose(Image.FLIP_LEFT_RIGHT)
cube = cut(a, 350, [(65, 209), (72, 204), (170, 197), (222, 197), (253, 222), (255, 384), (120, 400), (112, 400), (66, 372)], 1.6)
tube = cut(b, 0, [(0, 264), (160, 238), (172, 241), (179, 256), (179, 280), (172, 291), (0, 328)], 1.2)
card = cut(b, 0, [(0, 343), (165, 312), (306, 370), (36, 415), (0, 394)], 1.2)
out = Image.new('RGBA', (1080, 1920))
def shadow(box, k, blur):
    s = Image.new('RGBA', out.size); ImageDraw.Draw(s).ellipse(box, fill=(8, 4, 3, k)); out.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))
def put(im, x, y, scale, light=1.0):
    im = im.resize((round(im.width*scale), round(im.height*scale)), Image.LANCZOS)
    al = im.getchannel('A'); im = ImageEnhance.Brightness(im.convert('RGB')).enhance(light); im.putalpha(al)
    c = Image.new('RGBA', out.size); c.paste(im, (x, y)); out.alpha_composite(c)
shadow((824, 1775, 1040, 1806), 150, 8);  put(tube, 830, 1710, .95, .9)
shadow((850, 1850, 1120, 1890), 70, 8);   put(card, 838, 1800, .9, .85)
shadow((880, 1850, 1060, 1895), 190, 9);  put(cube, 886, 1695, .95, .85)
out.save(sys.argv[3])
