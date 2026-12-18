# Обкладинка «курсив» для рілса з розпаковкою боксу JOIA (фото Світлани з коробкою; напис JOIA на наліпці розвернуто)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R = '/home/user/---'; W, H = 1080, 1920
sys.path.insert(0, f'{R}/stories/pidvodka_joia'); sys.argv = ['x']
import importlib.util
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
def fix_logo(im, cx, cy, hw, hh, a):  # дзеркальний напис на наліпці → читабельний, під кутом коробки
    r = int(max(hw, hh) * 1.6); box = (cx - r, cy - r, cx + r, cy + r)
    c = im.crop(box); f = c.rotate(-a, Image.BICUBIC).transpose(Image.FLIP_LEFT_RIGHT).rotate(a, Image.BICUBIC)
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rectangle((r - hw, r - hh, r + hw, r + hh), fill=255)
    m = m.rotate(a, Image.BICUBIC).filter(ImageFilter.GaussianBlur(6)); im.paste(Image.composite(f, c, m), box[:2]); return im
PINK = (244, 140, 190, 255); WHITE = (255, 255, 255, 255)
im = ImageOps.exif_transpose(Image.open(f'{R}/stories/pidvodka_joia/src_3.jpg')).convert('RGB')
im = fix_logo(im, 655, 1588, 140, 62, 25)
r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
x = (im.width - W) // 2; c = im.crop((x, 0, x + W, H))
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(150 * max(0, 1 - y / 520) ** 1.4)) for y in range(H)]
c = Image.composite(Image.new('RGB', (W, H), (14, 12, 14)), c, g.resize((W, H)))
L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def center(t, f, y, fill, sp=0):
    tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); xx = (W - tw) / 2
    for ch in t: d.text((xx, y), ch, font=f, fill=fill); xx += d.textlength(ch, font=f) + sp
center('Розпаковка', P(112), 118, PINK)
center('ПОДАРУНКУ ВІД JOIA', M(52, 800), 262, WHITE, 10)
d.line(((W - 380) / 2, 338, (W + 380) / 2, 338), fill=(255, 255, 255, 200), width=2)
center('бокс для амбасадорів', M(30, 500), 350, WHITE, 3)
sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7))
c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L)
c.save(f'{R}/cover/oblozhka_rozpakovka_joia.jpg', quality=95); print('ok')
