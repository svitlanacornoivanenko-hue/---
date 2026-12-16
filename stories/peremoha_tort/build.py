# Сторіс «приємне завершення дня»: перемога в розіграші тортика від клієнтки (оформлення сторіс №1)
import sys, os
from PIL import Image, ImageDraw, ImageFilter
R = '/home/user/---'; sys.path.insert(0, f'{R}/stories/nalashtuvannia'); import ovtext
D = f'{R}/stories/peremoha_tort'; W, H = 1080, 1920
# фон — бордо з допису + м'яке світіння
bg = Image.new('RGB', (W, H), (70, 30, 50)); g = Image.new('L', (W, H), 0)
ImageDraw.Draw(g).ellipse((-200, 500, 1280, 1500), fill=110); bg = Image.composite(Image.new('RGB', (W, H), (122, 58, 86)), bg, g.filter(ImageFilter.GaussianBlur(160)))
# скрін допису: верхня частина з текстом, імена інших переможниць розмиті, свій рядок підсвічено
k = 1290 / 1171  # координати взяті з прев'ю 1171 px
K = lambda *v: tuple(round(a * k) for a in v)
s = Image.open(f'{D}/src_skrin.jpg').convert('RGB'); s = s.crop(K(0, 170, 1171, 800))
for box in [K(368, 448 - 170, 870, 494 - 170), K(372, 492 - 170, 672, 538 - 170)]:
    s.paste(s.crop(box).filter(ImageFilter.GaussianBlur(10)), box[:2])
hl = Image.new('RGBA', s.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).rectangle(K(24, 404 - 170, 945, 450 - 170), fill=(246, 168, 202, 95))
s = Image.alpha_composite(s.convert('RGBA'), hl).convert('RGB')
cw = 940; s = s.resize((cw, round(s.height * cw / s.width)), Image.LANCZOS); x, y = (W - cw) // 2, 640
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x - 30, y - 30 + 16, x + cw + 30, y + s.height + 30 + 16), fill=140)
bg = Image.composite(Image.new('RGB', (W, H), (25, 10, 18)), bg, sh.filter(ImageFilter.GaussianBlur(28)))
ImageDraw.Draw(bg).rectangle((x - 30, y - 30, x + cw + 30, y + s.height + 30), fill=(255, 255, 255)); bg.paste(s, (x, y))
im = bg.convert('RGBA')
for lines, yy in [([(1, 'Найприємніше завершення дня', '🥹'), (0, 'Я виграла *головний приз* —', None), (0, 'тортик у розіграші від моєї клієнтки', None)], 250),
                  ([(1, 'Тепер і я спробую', None), (1, 'її *смачні тортики*', '🎂'), (0, 'Дякую за таку приємність!', '💗')], 1260)]:
    ov = f'{D}/_ov.png'; ovtext.render(lines, yy, ov, shade=0, bsz=50, rsz=42); im.alpha_composite(Image.open(ov)); os.remove(ov)
im.convert('RGB').save(f'{D}/storis.jpg', quality=94); print('ok')
