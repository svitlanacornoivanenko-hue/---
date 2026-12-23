# Обкладинка «курсив» для рілса з процесом чорного манікюру (зі звуками ASMR); кадр — фінал, 11,0 с.
# Текст унизу на м'якому затемненні — не закриває ніготь і пензлик, у межах сітки 3:4 (y 240–1680).
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R = '/home/user/---'; W, H = 1080, 1920
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
PINK = (244, 140, 190, 255); WHITE = (255, 255, 255, 255)
c = ImageOps.fit(ImageOps.exif_transpose(Image.open(f'{R}/cover/src_chornyi_asmr.png')).convert('RGB'), (W, H), Image.LANCZOS)
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(175 * min(1, max(0, (y - 1180) / 420)) ** 1.2)) for y in range(H)]
c = Image.composite(Image.new('RGB', (W, H), (26, 18, 22)), c, g.resize((W, H)))
L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def center(t, f, y, fill, sp=0):
    tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); xx = (W - tw) / 2
    for ch in t: d.text((xx, y), ch, font=f, fill=fill); xx += d.textlength(ch, font=f) + sp
center('Чорний', P(130), 1360, PINK)
center('МАНІКЮР ЗІ ЗВУКАМИ', M(50, 800), 1525, WHITE, 9)
d.line(((W - 380) / 2, 1606, (W + 380) / 2, 1606), fill=(255, 255, 255, 200), width=2)
center('ASMR · вмикай звук', M(32, 500), 1622, WHITE, 3)
sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7))
c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L)
c.save(f'{R}/cover/oblozhka_chornyi_asmr.jpg', quality=95); print('ok')
