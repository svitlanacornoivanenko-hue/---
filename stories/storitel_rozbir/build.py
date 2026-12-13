# Сторітел «Розбір сторінки → відгук» в оформленні сторіс №1 (Montserrat, рожеві ключові слова, м'яке затемнення)
import sys, os, glob
from PIL import Image, ImageOps, ImageDraw, ImageFilter
R = '/home/user/---'; sys.path.insert(0, f'{R}/stories/nalashtuvannia'); import ovtext
U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'; D = f'{R}/stories/storitel_rozbir'
W, H = 1080, 1920
src = lambda k: glob.glob(f'{U}/{k}-*')[0]
def fit(k, fx=0.5, blur=0):
    im = ImageOps.exif_transpose(Image.open(src(k))).convert('RGB')
    r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = (im.height - H) // 2; im = im.crop((x, y, x + W, y + H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def text(im, lines, y, shade=120):
    ov = f'{D}/_ov.png'; ovtext.render(lines, y, ov, shade=shade, bsz=50, rsz=44)
    im = im.convert('RGBA'); im.alpha_composite(Image.open(ov)); os.remove(ov); return im.convert('RGB')
def card(bg, im, x, y, w, rad=30):
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x, y + 14, x + w, y + im.height + 14), radius=rad, fill=110)
    bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, sh.filter(ImageFilter.GaussianBlur(26)))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=rad, fill=255)
    bg.paste(im, (x, y), m); return bg, y + im.height
sv = lambda im, n: im.save(f'{D}/{n}.jpg', quality=94)

# 1 — у кріслі: текст угорі на стіні
im = fit('ea764bb9', 0.0)
sv(text(im, [(1, 'Пам\'ятаєте, я пропонувала', None), (1, '*розбір сторінки* безкоштовно?', None),
             (0, 'Так от, хочу з вами дечим *поділитись*', '🤍')], 250), 1)
# 2 — телефон на штативі: текст унизу на підвіконні
im = fit('029f41b4', 0.5)
sv(text(im, [(1, 'До мене звернулась *дівчинка*', None), (0, 'Ми домовились, що розбір зроблю', None),
             (0, 'в *особистих повідомленнях*', '💬')], 1470), 2)
# 3 — схема на однотонному світлому фоні: що добре / що покращити / що прибрати
from PIL import ImageFont
SC = 2; DK = (40, 32, 34); PK = (236, 120, 170); BG = (247, 241, 241)
EM = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def MF(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz * SC); f.set_variation_by_axes([wt]); return f
L = Image.new('RGB', (W * SC, H * SC), BG); d = ImageDraw.Draw(L)
def cline(parts, y, f):
    tw = sum(d.textlength(t, font=f) for t, _ in parts); x = (W * SC - tw) / 2
    for t, c in parts: d.text((x, y * SC), t, font=f, fill=c); x += d.textlength(t, font=f)
cline([('Моя задача була — ', DK), ('підсвітити', PK)], 330, MF(54, 700))
cline([('і показати сторінку збоку', DK)], 404, MF(54, 700))
d.line(((W / 2 - 60) * SC, 500 * SC, (W / 2 + 60) * SC, 500 * SC), fill=PK, width=3 * SC)
ITEMS = [('ok', 'Що вже ', 'добре', 'сильні сторони, які варто залишити'),
         ('up', 'Що можна ', 'покращити', 'оформлення, шапка профілю, контент'),
         ('x', 'Що краще ', 'прибрати', 'те, що заважає клієнтці записатись')]
y = 600
for ic, a1, a2, sub in ITEMS:
    x0, x1, h = 90, 990, 270
    sh = Image.new('L', L.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x0 * SC, (y + 12) * SC, x1 * SC, (y + h + 12) * SC), radius=44 * SC, fill=60)
    L = Image.composite(Image.new('RGB', L.size, (120, 90, 95)), L, sh.filter(ImageFilter.GaussianBlur(28 * SC))); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0 * SC, y * SC, x1 * SC, (y + h) * SC), radius=44 * SC, fill=(255, 255, 255))
    cx, cy, r = 205, y + h / 2, 62
    d.ellipse(((cx - r) * SC, (cy - r) * SC, (cx + r) * SC, (cy + r) * SC), fill=(253, 228, 238))
    w = 9 * SC
    if ic == 'ok': d.line(((cx - 26) * SC, cy * SC, (cx - 6) * SC, (cy + 22) * SC, (cx + 28) * SC, (cy - 22) * SC), fill=PK, width=w, joint='curve')
    if ic == 'up':
        d.line((cx * SC, (cy + 28) * SC, cx * SC, (cy - 20) * SC), fill=PK, width=w)
        d.polygon(((cx * SC, (cy - 34) * SC), ((cx - 24) * SC, (cy - 8) * SC), ((cx + 24) * SC, (cy - 8) * SC)), fill=PK)
    if ic == 'x':
        for s1 in (-1, 1): d.line(((cx - 22) * SC, (cy - 22 * s1) * SC, (cx + 22) * SC, (cy + 22 * s1) * SC), fill=PK, width=w)
    f = MF(46, 700); tx = 300
    d.text((tx * SC, (y + 78) * SC), a1, font=f, fill=DK); d.text((tx * SC + d.textlength(a1, font=f), (y + 78) * SC), a2, font=f, fill=PK)
    d.text((tx * SC, (y + 148) * SC), sub, font=MF(31, 400), fill=(110, 96, 99))
    y += h + 50
cline([('Чесно, з турботою і без «води»', (110, 96, 99))], y + 40, MF(34, 500))
e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), '💗', font=EM, embedded_color=True); e = e.crop(e.getbbox()); e = e.resize((40 * SC, int(e.height * 40 * SC / e.width)), Image.LANCZOS)
tw = d.textlength('Чесно, з турботою і без «води»', font=MF(34, 500)); L.paste(e, (int((W * SC + tw) / 2 + 14 * SC), int((y + 44) * SC)), e)
sv(L.resize((W, H), Image.LANCZOS), 3)
# 4 — відгук: скріни карточками на розмитому фото
bg = fit('029f41b4', 0.5, blur=18)
bg = text(bg, [(1, 'Після повного аналізу', None), (1, 'і рекомендацій я отримала', None), (1, '*такий відгук*', '💌')], 250, shade=130)
s1 = Image.open(src('967bb60e')).convert('RGB'); s2 = Image.open(src('f30dcaaf')).convert('RGB')
bg, y = card(bg, s1, 90, 640, 900, rad=20)
bg, y = card(bg, s2, 90, y + 28, 900)
sv(bg, 4)
# 5 — заклик: селфі в дзеркалі, текст унизу
im = fit('2d4835c0', 0.5)
sv(text(im, [(1, 'Хочеш теж *розбір*?', None), (1, 'Відповідай на цю сторіс', '💌'),
             (0, 'Це крута можливість побачити', None), (0, 'свою сторінку *«збоку»*', None)], 1420, shade=130), 5)
print('ok')
