# Шаблон обкладинки для добірок звуків у Telegram (світлий стиль «курсив», як обкладинка каналу)
# Нова добірка: додай рядок у TEMY і запусти скрипт.
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/---'; D = f'{R}/telegram/dobirky_zvukiv'; W, H = 1600, 900
def P(sz):
    f = ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf', sz); f.set_variation_by_axes([500]); return f
def M(sz, wt):
    f = ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf', sz); f.set_variation_by_axes([wt]); return f
BG, GLOW, DARK, PINK, LPINK = (252, 240, 245), (244, 214, 228), (48, 34, 40), (226, 112, 165), (246, 178, 208)
TEMY = [  # (номер, рожеве слово курсивом, підпис капсом)
    (1, 'Пилка', 'ЗВУКИ ПИЛЯННЯ'),
    (2, 'Фреза', 'ЗВУКИ ФРЕЗИ'),
    (3, 'Гель', 'РОЗТІКАННЯ І ПЕНЗЛИК'),
    (4, 'Стук', 'ПОСТУКУВАННЯ НІГТЯМИ'),
]
def spaced(d, cx, y, t, f, fill, sp):
    tw = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1); x = cx - tw / 2
    for ch in t: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
def make(n, word, sub):
    c = Image.new('RGB', (W, H), BG); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((900, 80, 1520, 820), fill=170)
    c = Image.composite(Image.new('RGB', (W, H), GLOW), c, m.filter(ImageFilter.GaussianBlur(140))); d = ImageDraw.Draw(c)
    # звукова хвиля праворуч — гострі прямокутники
    cx, cy, bw, gap = 1210, 450, 22, 16; k = 13
    for i in range(k):
        t = i / (k - 1); h = 60 + 420 * math.sin(math.pi * t) ** 1.6 * (0.55 + 0.45 * abs(math.sin(i * 1.9 + n)))
        x = cx - (k * (bw + gap) - gap) / 2 + i * (bw + gap)
        d.rectangle((x, cy - h / 2, x + bw, cy + h / 2), fill=PINK if i % 3 else LPINK)
    # текст ліворуч
    lx = 470
    spaced(d, lx, 175, f'ДОБІРКА №{n}', M(34, 700), DARK, 10)
    spaced(d, lx, 240, word, P(190), PINK, 0)
    spaced(d, lx, 528, sub, M(48 if len(sub) < 16 else 40, 800), DARK, 9)
    d.line((lx - 210, 630, lx + 210, 630), fill=(48, 34, 40), width=2)
    spaced(d, lx, 655, 'назви звуків з CapCut', M(34, 500), DARK, 3)
    c.save(f'{D}/dobirka_{n:02d}.jpg', quality=95)
for t in TEMY: make(*t)
print('ok')
