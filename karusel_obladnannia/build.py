# Карусель «Що я використовую, щоб отримати якісний кадр» (стиль як karusel_dodatky: білий фон, Playfair курсив + Montserrat)
import os, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops
R = '/home/user/---'; U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'; OUT = f'{R}/karusel_obladnannia'
W, H = 1080, 1350
BG = (255, 255, 255); PINK = (226, 112, 165); LPINK = (246, 168, 202); DARK = (30, 24, 26); GREY = (100, 94, 96); SOFT = (252, 239, 245)
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
EMF = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(ch, h):
    e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), ch, font=EMF, embedded_color=True); e = e.crop(e.getbbox())
    return e.resize((int(e.width * h / e.height), h), Image.LANCZOS)
src = lambda k: glob.glob(f'{U}/{k}-*')[0]
def spaced(d, x, y, t, f, fill, sp):
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
def spaced_w(d, t, f, sp): return sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1)
def rich(d, x, y, text, f, w, lh=1.38, fill=DARK):
    # *слова* — рожеві; перенос по ширині
    words = []; pk = False
    for t in text.split():
        if t.startswith('*'): pk = True
        words.append((t.replace('*', ''), pk))
        if t.rstrip('.,:;!?—»').endswith('*'): pk = False
    sp = d.textlength(' ', font=f); cx = x
    for wd, p in words:
        ww = d.textlength(wd, font=f)
        if cx > x and cx + ww > x + w: cx = x; y += int(f.size * lh)
        d.text((cx, y), wd, font=f, fill=PINK if p else fill); cx += ww + sp
    return y + int(f.size * lh)
def cutout(im, thr=238):
    # білий фон → прозорий (м'який край)
    im = im.convert('RGB'); g = ImageOps.grayscale(im)
    a = g.point(lambda v: 0 if v >= thr else (255 if v < thr - 30 else int((thr - v) / 30 * 255)))
    a = a.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    o = im.convert('RGBA'); o.putalpha(a); return o.crop(a.getbbox())
def place(c, im, cx, cy, bw, bh, rot=0, shadow=0.3):
    k = min(bw / im.width, bh / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    sh = Image.new('L', (W, H), 0); sh.paste(im.split()[3], (x + 8, y + 22)); sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * shadow))
    c = Image.composite(Image.new('RGB', (W, H), (130, 95, 110)), c, sh); c.paste(im, (x, y), im); return c
def card(c, im, x, y, w, h, r=0, fy=0.5):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    ox, oy = (im.width - w) // 2, int((im.height - h) * fy); im = im.crop((ox, oy, ox + w, oy + h))
    m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=r * 2, fill=255); m = m.resize((w, h), Image.LANCZOS)
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x, y + 12, x + w, y + h + 12), radius=r, fill=110)
    c = Image.composite(Image.new('RGB', (W, H), (130, 95, 110)), c, sh.filter(ImageFilter.GaussianBlur(20))); c.paste(im, (x, y), m); return c
def foot(d, n):
    f = M(22, 600); spaced(d, 80, H - 62, 'ЩО Я ВИКОРИСТОВУЮ', f, GREY, 4)
    s = f'{n:02d}'; d.text((W - 80 - d.textlength(s, font=f), H - 62), s, font=f, fill=GREY)
def tipbox(d, x, y, w, tip):
    f = M(27, 400); d2 = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    h = rich(d2, 0, 0, tip, f, w - 60) + 70
    d.rectangle((x, y, x + w, y + h), fill=SOFT); d.text((x + 30, y + 22), 'ПОРАДА', font=M(22, 700), fill=PINK)
    rich(d, x + 30, y + 56, tip, f, w - 60)
def item(n, num, visual, title, caps, text, tip):
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    spaced(d, 80, 80, 'ДЛЯ ЯКІСНОГО КАДРУ', M(22, 600), GREY, 5)
    d.text((W - 80 - d.textlength(num, font=P(110)), 40), num, font=P(110), fill=LPINK)
    c = visual(c); d = ImageDraw.Draw(c)
    y = 735; d.text((80, y), title, font=P(84), fill=PINK); y += 106
    d.text((80, y), caps, font=M(34, 800), fill=DARK); y += 70
    y = rich(d, 80, y, text, M(31, 400), 920); tipbox(d, 80, y + 26, 920, tip)
    foot(d, n); c.save(f'{OUT}/{n:02d}.jpg', quality=95)

# 01 — обкладинка «курсив» на фото телефона на тримачі між лампами (текст угорі над телефоном)
ph = ImageOps.exif_transpose(Image.open(f'{OUT}/src_oblozhka.jpg')).convert('RGB')
k = W / ph.width; ph = ph.resize((W, round(ph.height * k)), Image.LANCZOS); oy = int((ph.height - H) * 0.35); c = ph.crop((0, oy, W, oy + H))
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(185 * max(0, 1 - y / 520) ** 0.9)) for y in range(H)]
c = Image.composite(Image.new('RGB', (W, H), (22, 17, 15)), c, g.resize((W, H)))
L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def center(t, f, y, fill, sp=0): spaced(d, (W - spaced_w(d, t, f, sp)) / 2, y, t, f, fill, sp)
center('Що я використовую', P(96), 60, LPINK); center('ДЛЯ ЯКІСНОГО КАДРУ', M(50, 800), 195, (255, 255, 255), 9)
d.line(((W - 440) / 2, 278, (W + 440) / 2, 278), fill=(255, 255, 255, 200), width=2); center('гортай і зберігай', M(30, 500), 294, (255, 255, 255), 3)
sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7))
c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L)
e = emoji('👉', 38); c.paste(e, (int((W + spaced_w(d, 'гортай і зберігай', M(30, 500), 3)) / 2 + 14), 291), e)
c.save(f'{OUT}/01.jpg', quality=95)

def circle(c, cx, cy, r):
    d = ImageDraw.Draw(c); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SOFT); return c
# 02 — олія JOIA
joia = Image.open(src('7146f62a')).convert('RGBA'); joia = joia.crop(joia.split()[3].getbbox())
item(2, '01', lambda c: place(circle(c, 540, 440, 270), joia, 540, 440, 520, 520, rot=-6),
     'Олія для кутикули', 'JOIA VEGAN',
     'Її потрібно *зовсім трішки* — і шкіра на кадрі виглядає ще більш *доглянутою*.',
     'нанесіть краплю за 1–2 хвилини до зйомки і промокніть надлишок серветкою — так не буде зайвих відблисків.')
# 03 — макролінза
lens1 = cutout(Image.open(src('3ab5051e'))); lens2 = Image.open(src('b8626cfb')).convert('RGB')
def v3(c):
    c = card(c, lens2, 90, 175, 430, 520)
    return place(circle(c, 790, 440, 210), lens1, 790, 440, 360, 420, rot=8)
item(3, '02', v3, 'Макролінза', 'MARTSVEN/DARK',
     'Для мене це *універсальна лінза*: знімаю нею відео МК, текстури і роблю фото.',
     'макролінза фокусується лише зблизька — тримайте телефон на відстані кількох сантиметрів від нігтів.')
# 04 — лампи
def prodcard(c, im, x, y, w, h, label):
    # біла картка з фото товару і підписом (як у відеоуроці)
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 14, x + w, y + h + 14), fill=90)
    c = Image.composite(Image.new('RGB', (W, H), (150, 110, 125)), c, sh.filter(ImageFilter.GaussianBlur(24))); d = ImageDraw.Draw(c)
    d.rectangle((x, y, x + w, y + h), fill=(255, 255, 255))
    k = min((w - 70) / im.width, (h - 140) / im.height); t = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    c.paste(t, (x + (w - t.width) // 2, y + 30 + (h - 140 - t.height) // 2)); d = ImageDraw.Draw(c)
    f = M(32, 700); d.text((x + (w - d.textlength(label, font=f)) / 2, y + h - 82), label, font=f, fill=DARK); return c
def v4(c):
    d = ImageDraw.Draw(c); d.rectangle((60, 190, 1020, 715), fill=SOFT)
    c = prodcard(c, Image.open(src('26d4217d')).convert('RGB'), 100, 222, 420, 460, 'Безтіньова лампа')
    return prodcard(c, Image.open(src('a649b3f6')).convert('RGB'), 560, 222, 420, 460, '2 лампи Tertial')
item(4, '03', v4, 'Світло', 'БЕЗТІНЬОВА ЛАМПА + 2 TERTIAL',
     'Для *яскравої картинки* потрібно *2–3 джерела світла*.',
     'одна лампа дає тіні, а кілька джерел з різних боків роблять картинку рівною і яскравою.')
# 05 — заклик
c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
spaced(d, 80, 80, 'ДЛЯ ЯКІСНОГО КАДРУ', M(22, 600), GREY, 5)
# фото нігтів цілим (вертикально) зліва, текст справа
c = card(c, ImageOps.exif_transpose(Image.open(f'{OUT}/src_nigti.jpg')).convert('RGB'), 80, 150, 470, 836); d = ImageDraw.Draw(c)
X = 595; CW = W - 80 - X
y = 300; d.text((X, y), 'А як саме', font=P(70), fill=PINK); y += 92
d.text((X, y), 'РОЗМІСТИТИ', font=M(38, 800), fill=DARK); y += 52; d.text((X, y), 'ЛАМПИ?', font=M(38, 800), fill=DARK); y += 80
y = rich(d, X, y, 'Розповідаю в своєму *безкоштовному уроці* — покажу схему, з якою кадр виходить яскравим і дорогим.', M(29, 400), CW)
y = 1010
f = M(36, 700); t1 = 'Пиши «СВІТЛО» в Директ'; tw = d.textlength(t1, font=f); bw = tw + 150; bx = (W - bw) // 2; by = y + 40
d.rounded_rectangle((bx, by, bx + bw, by + 96), radius=48, fill=PINK); d.text((bx + 50, by + 27), t1, font=f, fill=(255, 255, 255))
e = emoji('💌', 44); c.paste(e, (int(bx + 62 + tw), by + 26), e)
foot(d, 5); c.save(f'{OUT}/05.jpg', quality=95)
print('ok')
