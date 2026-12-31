# Обкладинка «Моменти життя в 2026» (стиль «курсив») на фото з рожевим бантом
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', 'styl', 'fonts'); W, HH = 1080, 1920
WH, ROSE = (255, 255, 255, 255), (214, 64, 120, 255)  # рожевий як у банта
c = ImageOps.fit(ImageOps.exif_transpose(Image.open(f'{H}/src_pidsumky_2026.jpg')).convert('RGB'), (W, HH), Image.LANCZOS, centering=(0.5, 0.7)).convert('RGBA')
def M(sz, wt):
    f = ImageFont.truetype(f'{F}/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
P = lambda sz: ImageFont.truetype(f'{F}/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz)
L = Image.new('RGBA', c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def ctext(y, t, f, col, sp=0):
    w = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); x = (W - w) / 2
    for ch in t: d.text((x, y), ch, font=f, fill=col); x += d.textlength(ch, font=f) + sp
ctext(110, 'Моменти', P(150), ROSE)
ctext(300, 'ЖИТТЯ В 2026', M(62, 700), WH, sp=14)
d.line((W / 2 - 150, 405, W / 2 + 150, 405), fill=WH, width=3)
ctext(428, 'вдячна за цей рік', M(36, 500), WH, sp=3)
s = Image.new('RGBA', c.size, (120, 40, 60, 255)); s.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.35)))
c.alpha_composite(s); c.alpha_composite(L); c.convert('RGB').save(f'{H}/oblozhka_pidsumky_2026.jpg', quality=95); print('ok')
