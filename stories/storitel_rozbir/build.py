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
sv(text(im, [(1, 'До мене звернулась *дівчинка*', None), (0, 'Ми домовились, що все робитимемо', None),
             (0, 'в *особистих повідомленнях*', None), (0, 'і не виставлятимемо в сторіс', '🤫')], 1430), 2)
# 3 — рожевий жакет: текст унизу
im = fit('828d8116', 0.5)
sv(text(im, [(1, 'Моя задача була — *підсвітити*', None), (1, 'і показати сторінку збоку:', None),
             (0, 'що вже *добре*, що можна *покращити*,', None), (0, 'а що навпаки краще *прибрати*', '✨')], 1410), 3)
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
