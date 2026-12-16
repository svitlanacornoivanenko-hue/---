# Сторітел-підводка до каруселі «Що я використовую для якісного кадру» (оформлення сторіс №1)
import sys, os, glob
from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageFont
R = '/home/user/---'; sys.path.insert(0, f'{R}/stories/nalashtuvannia'); import ovtext
U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'; D = f'{R}/stories/pidvodka_obladnannia'; K = f'{R}/karusel_obladnannia'
W, H = 1080, 1920
def fit(path, fx=0.5, fy=0.5, blur=0):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy); im = im.crop((x, y, x + W, y + H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def text(im, lines, y, shade=110, bsz=50, rsz=44):
    ov = f'{D}/_ov.png'; ovtext.render(lines, y, ov, shade=shade, bsz=bsz, rsz=rsz)
    im = im.convert('RGBA'); im.alpha_composite(Image.open(ov)); os.remove(ov); return im.convert('RGB')
sv = lambda im, n: im.save(f'{D}/{n}.jpg', quality=94)
# 1 — думки майстрів: дві «хмаринки думок» на фото з лампами
F = lambda sz, wt: (lambda f: (f.set_variation_by_axes([wt]), f)[1])(ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz))
DARK, PINKD = (40, 30, 34), (226, 112, 165)
def cloud(im, lines, cx, y, tail, bsz=40, rsz=36, lh=54, step=(22, -30)):
    """біла хмаринка думки; lines = [(bold, текст з *рожевим*)], tail = (x, y, напрям_x) — кружечки-слід угору"""
    d0 = ImageDraw.Draw(im); rows = []
    for bld, t in lines:
        f = F(bsz if bld else rsz, 700 if bld else 450); toks = []; pk = False
        for w in t.split():
            if w.startswith('*'): pk = True
            toks.append((w.replace('*', ''), pk))
            if w.rstrip(',.?!—:…').endswith('*'): pk = False
        rows.append((f, toks, sum(d0.textlength(w, font=f) for w, _ in toks) + d0.textlength(' ', font=f) * (len(toks) - 1)))
    bw = max(r[2] for r in rows) + 90; bh = lh * len(rows) + 52; x0 = cx - bw / 2
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sh = Image.new('L', im.size, 0); sd = ImageDraw.Draw(sh); sd.rounded_rectangle((x0, y + 10, x0 + bw, y + bh + 10), radius=bh / 2, fill=90)
    tx, ty, dx = tail
    for i, r in enumerate((17, 11, 7)): sd.ellipse((tx + dx * i * step[0] - r, ty + i * step[1] - r + 8, tx + dx * i * step[0] + r, ty + i * step[1] + r + 8), fill=90)
    im.alpha_composite(Image.merge('RGBA', (*[Image.new('L', im.size, 0)] * 3, sh.filter(ImageFilter.GaussianBlur(16)))))
    d.rounded_rectangle((x0, y, x0 + bw, y + bh), radius=bh / 2, fill=(255, 255, 255, 240))
    for i, r in enumerate((17, 11, 7)): d.ellipse((tx + dx * i * step[0] - r, ty + i * step[1] - r, tx + dx * i * step[0] + r, ty + i * step[1] + r), fill=(255, 255, 255, 240))
    yy = y + 26
    for f, toks, tw in rows:
        x = cx - tw / 2
        for w, pk in toks: d.text((x, yy), w, font=f, fill=PINKD if pk else DARK); x += d.textlength(w + ' ', font=f)
        yy += lh
    im.alpha_composite(ov)
im = text(fit(f'{D}/src_dumky.jpg', fx=0.3), [(1, 'Думки *багатьох майстрів*', '💭')], 190, shade=90).convert('RGBA')
cloud(im, [(1, 'От куплю собі'), (1, '*дорогий телефон*,'), (0, 'тоді буду знімати…')], 285, 315, (545, 440, 1), 35, 31, 47, (24, 22))
cloud(im, [(1, 'От куплю'), (1, '*професійне обладнання*,'), (0, 'софтбокс, круті лампи —'), (0, 'тоді й почну знімати')], 285, 560, (548, 585, 1), 33, 30, 45, (22, -24))
ov = f'{D}/_ov.png'; ovtext.render([(1, 'Хто теж так думає?', '🙋‍♀️')], 1345, ov, shade=100, bsz=50, rsz=44)
im.alpha_composite(Image.open(ov), (110, 0)); os.remove(ov); sv(im.convert('RGB'), 1)  # зсув праворуч, щоб не торкатись пальців
# 2 — колишня 3-тя
#    нігті, текст угорі на шкірі
im = text(fit(f'{D}/src_kamera.jpg'), [(1, 'Насправді, щоб почати знімати,', None), (1, 'не потрібно витрачати *багато коштів*', None),
    (0, 'Адже все, що вам потрібно, *у вас уже є*', '🤍')], 1240, bsz=43, rsz=38)
sv(im, 2)
# 3 — обкладинка каруселі карткою на розмитих нігтях + заклик
bg = fit(f'{K}/src_nigti.jpg', blur=22)
bg = Image.composite(Image.new('RGB', (W, H), (255, 255, 255)), bg, Image.new('L', (W, H), 60))
cv = Image.open(f'{K}/01.jpg').convert('RGB').resize((640, 800), Image.LANCZOS); x, y = (W - 640) // 2, 640
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 18, x + 640, y + 818), fill=120)
bg = Image.composite(Image.new('RGB', (W, H), (60, 40, 48)), bg, sh.filter(ImageFilter.GaussianBlur(30))); bg.paste(cv, (x, y))
sv(text(bg, [(1, 'Що саме я використовую', None), (1, 'для зйомки — показала', None), (1, 'в своєму *дописі*', '👇')], 280, shade=120), 3)
print('ok')
