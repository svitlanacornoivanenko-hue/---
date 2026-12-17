# Обкладинки для Telegram-каналу зі звуками (стиль «курсив»): пост-обкладинка 16:9 і аватар
import glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R = '/home/user/---'; D = f'{R}/telegram/oblozhka_zvuky'; U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
PINK = (244, 140, 190, 255); WHITE = (255, 255, 255, 255)
src = ImageOps.exif_transpose(Image.open(glob.glob(f'{U}/e403f7ec-*')[0])).convert('RGB')
def crop(W, H, fy):
    r = max(W / src.width, H / src.height); im = src.resize((round(src.width * r), round(src.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2; y = int((im.height - H) * fy); return im.crop((x, y, x + W, y + H))
def compose(W, H, fy, items, dark):
    c = crop(W, H, fy); c = Image.composite(Image.new('RGB', (W, H), (18, 12, 16)), c, Image.new('L', (W, H), dark))
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for kind, t, f, y, fill, sp in items:
        if kind == 'line': d.line(((W - t) / 2, y, (W + t) / 2, y), fill=(255, 255, 255, 210), width=2); continue
        tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); x = (W - tw) / 2
        for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.7))
    c = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), c, sh); c.paste(L, (0, 0), L); return c
BG = (252, 240, 245); DARK = (48, 34, 40, 255); PINKD = (226, 112, 165, 255)
def texts(c, items, cx):
    L = Image.new('RGBA', c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for kind, t, f, y, fill, sp in items:
        if kind == 'line': d.line((cx - t / 2, y, cx + t / 2, y), fill=(48, 34, 40, 150), width=2); continue
        tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); x = cx - tw / 2
        for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
    c.paste(L, (0, 0), L); return c
# пост-обкладинка 1600×900: фото праворуч (гострі кути), текст ліворуч на бордо — ніготь не закритий
c = Image.new('RGB', (1600, 900), BG); g = Image.new('L', (1, 900)); [g.putpixel((0, y), int(60 * y / 900)) for y in range(900)]
c = Image.composite(Image.new('RGB', (1600, 900), (246, 222, 233)), c, ImageOps.invert(g.resize((1600, 900))).point(lambda v: v // 3))
ph = crop(640, 900, 0.40); c.paste(ph, (960, 0))
texts(c, [('t', 'Звуки', P(150), 215, PINKD, 0), ('t', 'ДЛЯ МАНІКЮРНИХ', M(56, 800), 420, DARK, 10), ('t', 'ВІДЕО', M(56, 800), 495, DARK, 10),
          ('line', 420, None, 600, None, 0), ('t', 'ASMR-добірка · пилка · фреза · гель', M(30, 500), 622, DARK, 2)], 480).save(f'{D}/oblozhka_post.jpg', quality=95)
# аватар 1080×1080: однотонне бордо з м'яким світлом, текст у центрі кола
c = Image.new('RGB', (1080, 1080), BG); m = Image.new('L', (1080, 1080), 0); ImageDraw.Draw(m).ellipse((140, 140, 940, 940), fill=150)
c = Image.composite(Image.new('RGB', (1080, 1080), (244, 214, 228)), c, m.filter(ImageFilter.GaussianBlur(170)))
texts(c, [('t', 'ASMR', P(200), 290, PINKD, 0), ('t', 'ЗВУКИ', M(100, 800), 560, DARK, 18),
          ('line', 300, None, 695, None, 0), ('t', 'для манікюрних відео', M(38, 500), 718, DARK, 3)], 540).save(f'{D}/avatar.jpg', quality=95)
print('ok')
