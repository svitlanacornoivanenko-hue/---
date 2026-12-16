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
# 1 — телефон на тримачі між лампами, текст угорі над телефоном
sv(text(fit(f'{K}/src_oblozhka.jpg', fy=0.3), [(1, 'Мене часто питають:', None), (1, '*«На що ти знімаєш?»*', '📸'),
    (0, 'Думаєте, у мене якась супер-камера?', None)], 220), 1)
# 2 — нігті, текст угорі на шкірі
sv(text(fit(f'{K}/src_nigti.jpg', fy=0.0), [(1, 'А насправді все *простіше*', '🙈'), (0, 'Звичайний телефон', None),
    (0, 'і *3 речі*, без яких я не знімаю', None)], 165), 2)
# 3 — макролінза, текст унизу на коробці
sv(text(fit(glob.glob(f'{U}/b8626cfb-*')[0], fy=0.0), [(1, 'Одна з них — *макролінза*', None), (0, 'А що ще — показала', None),
    (0, 'в *новому дописі*', '👇')], 1590), 3)
# 4 — обкладинка каруселі карткою на розмитих нігтях + заклик
bg = fit(f'{K}/src_nigti.jpg', blur=22)
bg = Image.composite(Image.new('RGB', (W, H), (255, 255, 255)), bg, Image.new('L', (W, H), 60))
cv = Image.open(f'{K}/01.jpg').convert('RGB').resize((640, 800), Image.LANCZOS); x, y = (W - 640) // 2, 640
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 18, x + 640, y + 818), fill=120)
bg = Image.composite(Image.new('RGB', (W, H), (60, 40, 48)), bg, sh.filter(ImageFilter.GaussianBlur(30))); bg.paste(cv, (x, y))
sv(text(bg, [(1, 'Гортай карусель', None), (1, 'і *зберігай*, щоб не загубити', '📌'), (0, 'Допис уже в профілі', None)], 280, shade=120), 4)
print('ok')
