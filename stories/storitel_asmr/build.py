# Сторітел «Звуки ASMR» — 4 сторіс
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
def text(c, lines, y, white=True, shade=0, bsz=56, rsz=42):
    """lines: (bold?, текст з *рожевим*, емодзі) — по центру; біле з м'якою тінню (стиль сторіс №1) або темне"""
    L = Image.new('RGBA', c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); y0 = y
    for bold, t, emo in lines:
        sz = bsz if bold else rsz; line(d, L, t, y, sz, 800 if bold else 500, WH if white else DARK, LPINK if white else PINK, emo=emo)
        y += int(sz * (1.3 if bold else 1.36))
    if shade:
        g = Image.new('L', c.size, 0); ImageDraw.Draw(g).rounded_rectangle((60, y0 - 34, W - 60, y + 14), radius=60, fill=shade)
        s = Image.new('RGBA', c.size, (22, 17, 15, 255)); s.putalpha(g.filter(ImageFilter.GaussianBlur(40))); c.alpha_composite(s)
    if white:
        s = Image.new('RGBA', c.size, (20, 14, 16, 255)); s.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.6))); c.alpha_composite(s)
    c.alpha_composite(L); return y
def card(c, im, x, y, w, rad=28):
    im = im.convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    s = Image.new('L', c.size, 0); ImageDraw.Draw(s).rounded_rectangle((x, y + 12, x + w, y + h + 12), radius=rad, fill=110)
    sh = Image.new('RGBA', c.size, (10, 6, 8, 255)); sh.putalpha(s.filter(ImageFilter.GaussianBlur(22))); c.alpha_composite(sh)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=rad, fill=255)
    L = im.convert('RGBA'); L.putalpha(m); c.alpha_composite(L, (x, y)); return y + h

# 1 — питання
c = photo('src_zyomka_nigot.jpg')  # телефон на штативі знімає ніготь
text(c, [(1, 'А ви теж *залипаєте* на відео,', None), (1, 'де звучить *ASMR*, а не музика?', '🎧')], 250, bsz=44, shade=120)
c.convert('RGB').save(f'{H0}/1.jpg', quality=95)

# 2 — схема способів
c = photo('src_zyomka_nigot.jpg', blur=40, dim=0.3); d = ImageDraw.Draw(c)
y = text(c, [(1, 'Коли я почала шукати, *де інші*', None), (1, '*майстри беруть ці звуки*', '🤔')], 360, bsz=44)
y += 60; pill = (240, y, 840, y + 96); d.rectangle(pill, fill=(255, 255, 255, 245))
f = M(40, 800); t = 'Способів багато:'; d.text(((W - d.textlength(t, font=f)) / 2, y + 24), t, font=f, fill=DARK)
WAYS = [('🔍', 'Пошук в інтернеті', 'довго шукати й скачувати'), ('📥', 'Скачати з Telegram', 'треба знайти канал і файл'), ('📱', 'Запис екрана', 'гірша якість і зайві звуки')]
ny = y + 160; lx = 150; d.line((lx, y + 96, lx, ny + 2 * 200 + 80), fill=(255, 255, 255, 230), width=5)
for i, (em, ti, no) in enumerate(WAYS):
    yy = ny + i * 200; d.line((lx, yy + 80, 210, yy + 80), fill=(255, 255, 255, 230), width=5)
    d.rectangle((210, yy, 1000, yy + 160), fill=(255, 255, 255, 240))
    e = emoji(em, 62); c.alpha_composite(e, (245, yy + 48))
    d.text((340, yy + 30), ti, font=M(42, 800), fill=DARK); d.text((340, yy + 90), no, font=M(32, 500), fill=(120, 100, 108, 255))
    x = emoji('❌', 40); c.alpha_composite(x, (940, yy + 20))
text(c, [(0, '…але все це *довго*', None), (0, 'і не завжди якісно', '🙈')], ny + 3 * 200 + 50, rsz=40)
c.convert('RGB').save(f'{H0}/2.jpg', quality=95)

# 3 — CapCut
c = photo('src_zyomka_nigot.jpg', blur=0, dim=0.0)
c = c.filter(ImageFilter.GaussianBlur(40)); c = Image.blend(c, Image.new('RGBA', (W, H), (36, 26, 30, 255)), 0.3); d = ImageDraw.Draw(c)
y = text(c, [(1, 'Найлегший спосіб — *готові*', None), (1, '*ASMR-звуки* прямо в CapCut', '✨')], 320, bsz=46)
def capcut2():  # скрін «Аудіо» без спливаючої підказки над «Видобути»
    im = Image.open(f'{H0}/src_capcut_2.jpg').convert('RGB'); bg = im.getpixel((20, 20)); ImageDraw.Draw(im).rectangle((88, 8, 252, 50), fill=bg); return im
def step(n, im, y, hl):  # картка-скрін з рожевою рамкою навколо потрібної вкладки
    x0, w = 90, 900; y2 = card(c, im, x0, y, w); k = w / im.width
    a, b = hl; d.rounded_rectangle((x0 + a * k, y + 10, x0 + b * k, y2 - 10), radius=30, outline=LPINK, width=7)
    d.ellipse((x0 - 40, y - 40, x0 + 40, y + 40), fill=LPINK); f = M(46, 800); d.text((x0 - d.textlength(str(n), font=f) / 2, y - 30), str(n), font=f, fill=WH)
    return y2
y = step(1, Image.open(f'{H0}/src_capcut_1.jpg'), y + 90, (245, 350))
d.polygon([(W / 2 - 34, y + 40), (W / 2 + 34, y + 40), (W / 2, y + 90)], fill=LPINK); d.rectangle((W / 2 - 8, y + 10, W / 2 + 8, y + 44), fill=LPINK)
y = step(2, capcut2(), y + 130, (418, 575))
text(c, [(0, 'Без скачування і без запису —', None), (0, 'просто знайди і додай у відео', '💅')], y + 90, rsz=38)
c.convert('RGB').save(f'{H0}/3.jpg', quality=95)

# 4 — заклик на канал
c = photo('src_telefon.jpg', blur=40, dim=0.3)
y = text(c, [(1, 'Щоб вам не довелося шукати, я створила', None), (1, '*канал* з *понад 40 звуками* для манікюру', '🎁')], 520, bsz=38)
y = card(c, Image.open(f'{H0}/src_kanal.jpg'), 60, y + 80, 960)
y = text(c, [(1, 'Пиши', None)], y + 90, bsz=46)
y = text(c, [(1, '*«ЗВУК»*', None)], y - 6, bsz=130)  # велике слово, щоб кидалось в очі
text(c, [(1, 'у Директ', None), (0, 'і забирай канал *безкоштовно*', '💌')], y + 4, bsz=46, rsz=38)
c.convert('RGB').save(f'{H0}/4.jpg', quality=95); print('ok')
