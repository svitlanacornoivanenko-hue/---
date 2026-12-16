# Сторітел-підводка до каруселі «Що я використовую для якісного кадру» (оформлення сторіс №1)
import sys, os, glob
from PIL import Image, ImageOps, ImageDraw, ImageFilter
R = '/home/user/---'; sys.path.insert(0, f'{R}/stories/nalashtuvannia'); import ovtext
U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'; D = f'{R}/stories/pidvodka_obladnannia'; K = f'{R}/karusel_obladnannia'
W, H = 1080, 1920
def fit(path, fx=0.5, fy=0.5, blur=0):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy); im = im.crop((x, y, x + W, y + H))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def text(im, lines, y, shade=110):
    ov = f'{D}/_ov.png'; ovtext.render(lines, y, ov, shade=shade, bsz=50, rsz=44)
    im = im.convert('RGBA'); im.alpha_composite(Image.open(ov)); os.remove(ov); return im.convert('RGB')
sv = lambda im, n: im.save(f'{D}/{n}.jpg', quality=94)
# 1 — телефон на тримачі, текст угорі над телефоном
sv(text(fit(f'{K}/src_oblozhka.jpg', fy=0.3), [(1, 'От куплю собі *дорогий телефон*', None), (1, 'тоді буду знімати…', None)], 240), 1)
# 2 — фото з лампами, текст унизу над столом
sv(text(fit(glob.glob(f'{U}/aad2e2c2-*')[0]), [(1, 'От куплю *професійне обладнання*', None), (0, 'софтбокс, круті лампи —', None),
    (0, 'тоді й почну знімати', None), (1, 'Хто теж так думає?', '🙋‍♀️')], 1420, shade=120), 2)
# 3 — нігті, текст угорі на шкірі
sv(text(fit(f'{K}/src_nigti.jpg', fy=0.0), [(1, 'Насправді, щоб почати знімати,', None), (1, 'не потрібно витрачати *багато коштів*', None),
    (0, 'Адже все, що вам потрібно, *у вас уже є*', '🤍')], 165), 3)
# 4 — обкладинка каруселі карткою на розмитих нігтях + заклик
bg = fit(f'{K}/src_nigti.jpg', blur=22)
bg = Image.composite(Image.new('RGB', (W, H), (255, 255, 255)), bg, Image.new('L', (W, H), 60))
cv = Image.open(f'{K}/01.jpg').convert('RGB').resize((640, 800), Image.LANCZOS); x, y = (W - 640) // 2, 640
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 18, x + 640, y + 818), fill=120)
bg = Image.composite(Image.new('RGB', (W, H), (60, 40, 48)), bg, sh.filter(ImageFilter.GaussianBlur(30))); bg.paste(cv, (x, y))
sv(text(bg, [(1, 'Що саме я використовую', None), (1, 'для зйомки — показала', None), (1, 'в своєму *дописі*', '👇')], 280, shade=120), 4)
print('ok')
