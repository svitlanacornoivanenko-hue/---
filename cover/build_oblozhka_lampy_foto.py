# Обкладинка «курсив» для відео з лампами і стрілками (фото Світлани з лампами; текст унизу над столом)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/---'; W, H = 1080, 1920
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
PINK = (244, 140, 190, 255); WHITE = (255, 255, 255, 255)
c = Image.open(f'{R}/cover/src_lampy_foto.jpg').convert('RGB').resize((W, H), Image.LANCZOS)
g = Image.new('L', (1, H)); [g.putpixel((0, y), int(185 * min(1, max(0, (y - 1330) / 360)) ** 1.3)) for y in range(H)]
c = Image.composite(Image.new('RGB', (W, H), (14, 15, 18)), c, g.resize((W, H)))
L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def center(t, f, y, fill, sp=0):
    tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); x = (W - tw) / 2
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
center('Секрет', P(120), 1420, PINK)
center('ДОРОГИХ ВІДЕО', M(66, 800), 1584, WHITE, 12)
d.line(((W - 440) / 2, 1684, (W + 440) / 2, 1684), fill=(255, 255, 255, 200), width=2)
center('3 лампи і правильний кут', M(36, 500), 1700, WHITE, 3)
sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7))
c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L)
c.save(f'{R}/cover/oblozhka_lampy_foto.jpg', quality=95)
