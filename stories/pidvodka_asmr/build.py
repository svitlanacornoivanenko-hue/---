# Сторітел-підводка до рілса-креативу «ЗВУК» (3 сторіс, світлий фон як у каналі зі звуками)
#  1 — питання підписниці з Директу «де ти береш ці звуки?»
#  2 — колаж моїх рілсів зі звуками і переглядами
#  3 — обкладинка рілса + заклик дивитись рілс
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
H0 = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/---'; W, H = 1080, 1920
BG, GLOW, DARK, PINK = (252, 240, 245), (244, 214, 228), (48, 34, 40), (226, 112, 165)
EM = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
def emoji(ch, h):
    e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), ch, font=EM, embedded_color=True); e = e.crop(e.getbbox())
    return e.resize((int(e.width * h / e.height), h), Image.LANCZOS)
def bg():  # білий фон
    return Image.new('RGB', (W, H), (255, 255, 255))
def plate(c, y0, y1, x0=150, x1=930, a=215):  # світла плашка під текстом
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((x0, y0, x1, y1), radius=46, fill=a)
    c.paste((253, 244, 248), (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
def text(c, lines, y, col=None, pink=None, glow=False):
    """lines: (bold?, 'текст з *рожевим*', емодзі|None) — по центру"""
    col = col or DARK; pink = pink or PINK
    if glow:  # біла версія (стиль сторіс №1) — з м'якою тінню під текстом
        L = Image.new('RGBA', c.size, (0, 0, 0, 0)); y2 = text(L, lines, y, (255, 255, 255, 255), (246, 168, 202, 255))
        sh = Image.new('RGBA', c.size, (20, 14, 16, 255)); sh.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.6)))
        c.paste(sh, (0, 0), sh); c.paste(L, (0, 0), L); return y2
    d = ImageDraw.Draw(c)
    for bold, t, emo in lines:
        sz = 58 if bold else 44; f = M(sz, 800 if bold else 500)
        words = t.split(); tw = d.textlength(t.replace('*', ''), font=f); e = emoji(emo, int(sz * 1.05)) if emo else None
        if e: tw += e.width + 14
        x = (W - tw) / 2; pk = False
        for w in words:
            if w.startswith('*'): pk = True
            ww = w.replace('*', ''); d.text((x, y), ww, font=f, fill=pink if pk else col); x += d.textlength(ww + ' ', font=f)
            if w.rstrip(',.?!…»:—').endswith('*'): pk = False
        if e: (c.alpha_composite(e, (int(x + 2), int(y + sz * 0.08))) if c.mode == 'RGBA' else c.paste(e, (int(x + 2), int(y + sz * 0.08)), e))
        y += int(sz * (1.32 if bold else 1.38))
    return y
def card(c, im, x, y, w, rad=0, sh=26):
    im = im.convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    s = Image.new('L', (W, H), 0); ImageDraw.Draw(s).rounded_rectangle((x, y + 10, x + w, y + h + 10), radius=rad + 10, fill=90)
    c.paste(Image.new('RGB', (W, H), (190, 150, 168)), (0, 0), s.filter(ImageFilter.GaussianBlur(sh)))
    if rad:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=rad, fill=255); c.paste(im, (x, y), m)
    else: c.paste(im, (x, y))
    return y + h
def bubble(lines, w=1010):  # повідомлення в стилі скріна з Директу (сірий фон, світла бульбашка)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf', 44); lh = 56
    h = 30 + 2 * 26 + lh * len(lines) + 20; im = Image.new('RGB', (w, h), (238, 238, 240)); d = ImageDraw.Draw(im)
    tw = max(d.textlength(t, font=f) for t in lines); bx1 = 30 + 34 * 2 + tw
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((30, 34, bx1, h - 18), radius=50, fill=60)
    im.paste((205, 205, 210), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle((30, 30, bx1, h - 22), radius=50, fill=(244, 244, 247))
    for i, t in enumerate(lines): d.text((30 + 34, 30 + 24 + i * lh), t, font=f, fill=(13, 16, 21))
    return im
def trim(p, k=7):  # прибрати світлі краї скріна
    im = Image.open(p); return im.crop((k, k, im.width - k, im.height - k))
# 1 — питання з Директу: на фото Світлани (опущене вниз, зверху продовжено стіну), обличчя не закрите
def foto_bg(p, off, band=320):
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    wall = im.crop((0, 0, W, band)).resize((W, off + band), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))  # чиста стіна над головою
    c = Image.new('RGB', (W, H)); c.paste(wall, (0, 0)); ph = Image.new('RGB', (W, H)); ph.paste(wall, (0, 0)); ph.paste(im, (0, off))
    m = Image.new('L', (1, H), 0); [m.putpixel((0, y), int(255 * min(1, max(0, (y - off) / band)))) for y in range(H)]
    return Image.composite(ph, c, m.resize((W, H)))
# фото в дзеркалі; скріни повідомлень — у верхній частині праворуч, нерівно (з нахилом), не на обличчі; «Розповідаю 👉» — гортати далі
def tilt(c, im, cx, cy, w, ang):
    im = im.convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS); p = 40
    L = Image.new('RGBA', (w + 2 * p, h + 2 * p), (0, 0, 0, 0)); sh = Image.new('L', L.size, 0)
    ImageDraw.Draw(sh).rectangle((p, p + 12, p + w, p + h + 12), fill=120); L.paste((60, 40, 50, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    L.paste(im, (p, p)); L = L.rotate(ang, Image.BICUBIC, expand=True); c.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
src = ImageOps.exif_transpose(Image.open(f'{H0}/src_foto_studio.jpg')).convert('RGB')  # фото в рожевому светрі в студії (раніше — кафе, куб, дзеркало)
c = ImageOps.fit(src, (W, H), Image.LANCZOS, centering=(0.5, 0.5)).convert('RGBA')
dm = Image.open(f'{H0}/src_dm.jpg').crop((20, 0, 1030, 205))  # справжнє повідомлення — лише бульбашка
b2 = bubble(['Світлано, а як називається', 'звук пилки у вашому відео?'], w=720)
b3 = bubble(['Де ти знаходиш такі звуки?', 'Дуже атмосферно виходить'], w=700)
for im, cx, cy, w, ang in [(dm, 838, 235, 450, -4), (b2, 872, 405, 400, 3), (b3, 888, 568, 365, -2)]: tilt(c, im, cx, cy, w, ang)  # усі вгорі праворуч, нерівно
def block(c, lines, x, y, maxw):  # текстовий блок у вільній колонці (ліворуч від голови)
    L = Image.new('RGBA', c.size, (0, 0, 0, 0)); text(L, lines, 200, pink=(212, 62, 138)); L = L.crop(L.getbbox())
    if L.width > maxw: L = L.resize((maxw, round(L.height * maxw / L.width)), Image.LANCZOS)
    c.alpha_composite(L, (x, y))
block(c, [(1, 'Мені *постійно*', None), (1, 'пишуть', None), (1, 'у Директ', '💌')], 722, 668, 350)  # праворуч під повідомленнями, на світлій стіні
L = Image.new('RGBA', c.size, (0, 0, 0, 0)); text(L, [(1, 'Розповідаю', '👉')], 900); L = L.crop(L.getbbox())
L = L.resize((int(L.width * 0.72), int(L.height * 0.72)), Image.LANCZOS); x = 722 + (350 - L.width) // 2; y = 905
c.alpha_composite(L, (x, y))
L = L.crop((0, 890, W, 990)); L = L.transform(L.size, Image.AFFINE, (1, 0, -(842 - W / 2), 0, 1, 0)); c.alpha_composite(L, (0, 890))
c = c.convert('RGB')
c.save(f'{H0}/1.jpg', quality=95)
# 2 — колаж рілсів на розмитому фото зйомки (телефон у тримачі + лампи)
c = ImageOps.fit(ImageOps.exif_transpose(Image.open(f'{H0}/src_foto_zyomka.jpg')).convert('RGB'), (W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(38))
c = Image.blend(c, Image.new('RGB', (W, H), (40, 30, 34)), 0.22).convert('RGBA')
text(c, [(1, 'Звук — це *половина*', None), (1, '*успіху* відео', '🎧')], 230, glow=True)
c = c.convert('RGB')
R5 = [trim(f'{H0}/src_r{i}.jpg') for i in range(1, 6)]
cw, gap = 312, 22; ch = round(cw * 4 / 3)
def fit(im):  # обрізати до 3:4, без зміни пропорцій
    r = max(cw / im.width, ch / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - cw) // 2; y = (im.height - ch) // 2; return im.crop((x, y, x + cw, y + ch))
y0 = 520; xs3 = [(W - 3 * cw - 2 * gap) // 2 + i * (cw + gap) for i in range(3)]; xs2 = [(W - 2 * cw - gap) // 2 + i * (cw + gap) for i in range(2)]
for i, im in enumerate(R5):
    x, y = (xs3[i], y0) if i < 3 else (xs2[i - 3], y0 + ch + gap); card(c, fit(im), x, y, cw, sh=18)
c = c.convert('RGBA'); text(c, [(0, 'З правильним звуком', None), (0, 'рілси набирають', None), (0, '*великі охоплення*', '🔥')], y0 + 2 * ch + gap + 90, glow=True); c = c.convert('RGB')
c.save(f'{H0}/2.jpg', quality=95)
# 3 — заклик на рілс: розмитий фон з обкладинки, увесь текст над фото (стрілка 👇 показує на рілс)
cov = Image.open(f'{R}/cover/oblozhka_asmr_zvuky.jpg').convert('RGB')
c = ImageOps.fit(cov, (W, H)).filter(ImageFilter.GaussianBlur(45))
c = Image.blend(c, Image.new('RGB', (W, H), (40, 30, 34)), 0.25).convert('RGBA')
y = text(c, [(1, 'Я зібрала *найпопулярніші*', None), (1, '*звуки* в одному місці', '🎁')], 200, glow=True)
y = text(c, [(0, 'Як забрати їх *безкоштовно* —', None), (1, 'дивись рілс', '👇')], y + 40, glow=True)
c = c.convert('RGB'); card(c, cov, (W - 600) // 2, y + 50, 600, sh=30)
c.save(f'{H0}/3.jpg', quality=95); print('ok')
