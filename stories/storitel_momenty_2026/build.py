# Сторітел «Моменти життя в 2026» — 3 сторіс (хелпери як у storitel_asmr)
#  1 — питання (фото: телефон на штативі), місце під стікер-опитування внизу
#  2 — схема «де шукати звуки» (колишні 2 і 3) на розмитому фото зйомки
#  3 — найпростіше: CapCut, скріни вкладок «Аудіо» → «Звукові ефекти»
#  4 — заклик: скрін каналу + «ЗВУК» у Директ
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
H0 = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/---'; W, H = 1080, 1920
DARK, PINK, LPINK, WH = (48, 34, 40, 255), (226, 112, 165, 255), (246, 168, 202, 255), (255, 255, 255, 255)
EM = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
def emoji(ch, h):
    e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), ch, font=EM, embedded_color=True); e = e.crop(e.getbbox())
    return e.resize((int(e.width * h / e.height), h), Image.LANCZOS)
def photo(name, blur=0, dim=0.0):
    c = ImageOps.fit(ImageOps.exif_transpose(Image.open(f'{H0}/{name}')).convert('RGB'), (W, H), Image.LANCZOS)
    if blur: c = c.filter(ImageFilter.GaussianBlur(blur))
    if dim: c = Image.blend(c, Image.new('RGB', (W, H), (36, 26, 30)), dim)
    return c.convert('RGBA')
def line(d, L, t, y, sz, wt, col, pink, x=None, emo=None):
    f = M(sz, wt); tw = d.textlength(t.replace('*', ''), font=f); e = emoji(emo, int(sz * 1.05)) if emo else None
    if e: tw += e.width + 12
    xx = (W - tw) / 2 if x is None else x; pk = False
    for w in t.split():
        if w.startswith('*'): pk = True
        ww = w.replace('*', ''); d.text((xx, y), ww, font=f, fill=pink if pk else col); xx += d.textlength(ww + ' ', font=f)
        if w.rstrip(',.?!…»:—').endswith('*'): pk = False
    if e: L.alpha_composite(e, (int(xx + 2), int(y + sz * 0.1)))
def text(c, lines, y, white=True, shade=0, bsz=56, rsz=42, pk=None, sh=0.6):
    """lines: (bold?, текст з *рожевим*, емодзі) — по центру; біле з м'якою тінню (стиль сторіс №1) або темне"""
    L = Image.new('RGBA', c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); y0 = y
    for bold, t, emo in lines:
        sz = bsz if bold else rsz; line(d, L, t, y, sz, 800 if bold else 500, WH if white else DARK, pk or (LPINK if white else PINK), emo=emo)
        y += int(sz * (1.3 if bold else 1.36))
    if shade:
        g = Image.new('L', c.size, 0); ImageDraw.Draw(g).rounded_rectangle((60, y0 - 34, W - 60, y + 14), radius=60, fill=shade)
        s = Image.new('RGBA', c.size, (22, 17, 15, 255)); s.putalpha(g.filter(ImageFilter.GaussianBlur(40))); c.alpha_composite(s)
    if white:
        s = Image.new('RGBA', c.size, (20, 14, 16, 255)); s.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * sh))); c.alpha_composite(s)
    c.alpha_composite(L); return y
def card(c, im, x, y, w, rad=28):
    im = im.convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    s = Image.new('L', c.size, 0); ImageDraw.Draw(s).rounded_rectangle((x, y + 12, x + w, y + h + 12), radius=rad, fill=110)
    sh = Image.new('RGBA', c.size, (10, 6, 8, 255)); sh.putalpha(s.filter(ImageFilter.GaussianBlur(22))); c.alpha_composite(sh)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=rad, fill=255)
    L = im.convert('RGBA'); L.putalpha(m); c.alpha_composite(L, (x, y)); return y + h


def photo(name, blur=0, dim=0.0, cy=0.5):
    c = ImageOps.fit(ImageOps.exif_transpose(Image.open(f'{H0}/{name}')).convert('RGB'), (W, H), Image.LANCZOS, centering=(0.5, cy))
    if blur: c = c.filter(ImageFilter.GaussianBlur(blur))
    if dim: c = Image.blend(c, Image.new('RGB', (W, H), (36, 26, 30)), dim)
    return c.convert('RGBA')

SOFT = (255, 226, 238, 255)  # ніжно-рожевий з сильнішою тінню — читається на рожевому розмитому фоні

# 1 — гачок на фото ялинки, під текстом місце для опитування
c = photo('src_yalynka.jpg')  # ялинка: текст на темній хвої, верх із білим тюлем лишаю вільним
text(c, [(1, 'Ви теж зараз *залипаєте*', None), (1, 'на відео з *моментами року*?', '🙈')], 720, bsz=50, sh=0.85)
c.convert('RGB').save(f'{H0}/1.jpg', quality=95)

# 2 — емоція
c = photo('src_telefon.jpg')
y = text(c, [(1, 'Я вирішила зібрати і *свої*', '🤍')], 170, bsz=48)
text(c, [(0, 'Поки монтувала — зрозуміла,', None), (0, '*скільки всього* було за цей рік', '✨')], y + 20, rsz=40)
c.convert('RGB').save(f'{H0}/2.jpg', quality=95)

# 3 — заклик з обкладинкою
c = photo('src_bant.jpg', blur=38, dim=0.15, cy=0.7)
y = text(c, [(1, 'Вдячна 2026-му за те,', None), (1, 'що він був *саме таким*', '🎄')], 200, bsz=48, pk=SOFT, sh=0.85)
y = text(c, [(0, 'Мої моменти року — вже в рілс', '👇')], y + 20, rsz=40)
card(c, Image.open(f'{H0}/../../cover/oblozhka_pidsumky_2026.jpg'), 240, y + 70, 600)
c.convert('RGB').save(f'{H0}/3.jpg', quality=95); print('ok')
