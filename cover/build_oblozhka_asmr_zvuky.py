# Обкладинка «курсив» для рілса-креативу «ЗВУК» (кадр із відео, 0,0 с — легка усмішка).
# Текст над головою, по лівому краю (праворуч неон «Nails»), у межах сітки профілю 3:4 (y 240–1680), щоб не обрізався.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/---'; W, H = 1080, 1920
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
PINK = (244, 140, 190, 255); WHITE = (255, 255, 255, 255)
c = Image.open(f'{R}/cover/src_kreatyv_zvuk.png').convert('RGB')
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(165 * max(0, 1 - y / 640) ** 1.3)) for y in range(H)]
c = Image.composite(Image.new('RGB', (W, H), (14, 12, 14)), c, g.resize((W, H)))
L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
X0 = 64
def center(t, f, y, fill, sp=0):  # вирівнювання по лівому краю X0
    xx = X0
    for ch in t: d.text((xx, y), ch, font=f, fill=fill); xx += d.textlength(ch, font=f) + sp
center('ASMR-звуки', P(118), 205, PINK)
center('ДЛЯ МАНІКЮРНИХ ВІДЕО', M(36, 800), 356, WHITE, 5)
d.line((X0 + 4, 418, X0 + 330, 418), fill=(255, 255, 255, 200), width=2)
center('пилка · фреза · гель', M(28, 500), 430, WHITE, 3)
sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.75))
c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L)
c.save(f'{R}/cover/oblozhka_asmr_zvuky.jpg', quality=95); print('ok')
