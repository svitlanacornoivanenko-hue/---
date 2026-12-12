# Стрілки на відео з лампами: опускання ↓, поворот 90°, безтіньова лампа під 45°
import sys, os, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]
NOTEXT = bool(os.environ.get('NOTEXT'))  # тільки стрілки, без написів (для креативу)
W, H, FPS = 1080, 1920, 30
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'styl', 'fonts', 'Montserrat%5Bwght%5D.ttf')
def font(sz, wt=800):
    f = ImageFont.truetype(FD, sz); f.set_variation_by_axes([wt]); return f
WH = (255, 255, 255, 255); PK = (246, 168, 202, 255); LW = 15

def glow(layer, r=10, k=0.55):
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * k))
    o = Image.new('RGBA', layer.size, (0, 0, 0, 0)); sh = Image.new('RGBA', layer.size, (20, 15, 15, 255)); sh.putalpha(a)
    o.alpha_composite(sh); o.alpha_composite(layer); return o

def head(d, tip, ang, s=34):
    # наконечник стрілки: tip — вістря, ang — напрям руху (рад)
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    d.polygon([tip, (tip[0] + s * math.cos(a1), tip[1] + s * math.sin(a1)), (tip[0] + s * math.cos(a2), tip[1] + s * math.sin(a2))], fill=PK)

def outline(l, w=4):
    # білий контур навколо рожевої стрілки
    a = l.split()[3]; e = a.filter(ImageFilter.MaxFilter(2 * w + 1))
    o = Image.new('RGBA', l.size, WH); o.putalpha(e); o.alpha_composite(l); return o

def down_arrow(x, y0, L, p):
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    y1 = y0 + L * p
    d.line([(x, y0), (x, y1 - 30)], fill=PK, width=LW); head(d, (x, y1), math.pi / 2, 62)
    return outline(l)

def rot_arc(cx, cy, r, a0, a1, p, label, lpos, cw=True):
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    end = a0 + (a1 - a0) * p
    lo, hi = (a0, end) if end >= a0 else (end, a0)
    d.arc([cx - r, cy - r, cx + r, cy + r], lo, hi, fill=PK, width=LW)
    t = math.radians(end); tip = (cx + r * math.cos(t), cy + r * math.sin(t))
    tang = t + (math.pi / 2 if a1 > a0 else -math.pi / 2)
    head(d, tip, tang, 62)
    return outline(l)

def angle45(ox, oy, p):
    # схема збоку: стіл, лампа під 45°, дуга і підпис
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    d.line([(ox - 20, oy), (ox + 250, oy)], fill=WH, width=LW)
    ang = math.radians(-45 * p); L = 250
    ex, ey = ox + L * math.cos(ang), oy + L * math.sin(ang)
    d.line([(ox, oy), (ex, ey)], fill=WH, width=20)
    r = 120
    d.arc([ox - r, oy - r, ox + r, oy + r], -45 * p, 0, fill=WH, width=6)
    if p > 0.6:
        d.text((ox + 175, oy - 62), '45°', font=font(74), fill=WH, anchor='lm')
    return l

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def fade(t, a, b, f=0.25):
    if t < a or t > b: return 0
    return min(1, (t - a) / f, (b - t) / f)

# (початок, кінець, функція(t) -> шар)
TITLE = os.path.join(os.path.dirname(OUT), '_title.png')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'stories', 'nalashtuvannia')); import ovtext
ovtext.render([(1, 'Не знала, що після *таких дій*', None), (1, 'виходять *такі відео*', None)], 95, TITLE, shade=55, bsz=60)
_t = Image.open(TITLE).convert('RGBA'); TIT0 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); TIT0.alpha_composite(_t, (0, 0))
# правий край другого рядка заголовка -> там стрілка вбік
_a = np.array(TIT0.split()[3])[175:245]; _xs = np.where((_a > 200).any(0))[0]; AX = int(_xs.max()) + 28; AY = 210
CTA = os.path.join(os.path.dirname(OUT), '_cta.png')
CY = ovtext.render([(1, 'Хочеш вміти *так само*?', None), (0, 'Читай опис під відео', None)], 95, CTA, shade=55, bsz=60, rsz=48)
CT = Image.open(CTA).convert('RGBA'); T_NAILS, T_CTA = 12.47, 14.40

def side_arrow(x, y, L, p):
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    x1 = x + L * p
    d.line([(x, y), (x1 - 24, y)], fill=PK, width=12); head(d, (x1, y), 0, 46)
    return outline(l)

def with_alpha(l, k):
    if k >= 1: return l
    l = l.copy(); l.putalpha(l.split()[3].point(lambda v: int(v * k))); return l
EL = [
 (1.30, 2.40, lambda t: down_arrow(175, 690, 260, ease((t - 1.30) / 0.45))),
 (2.40, 8.20, lambda t: rot_arc(185, 1330, 225, 215, 300, ease((t - 2.40) / 0.6), '', None)),
 (4.30, 5.30, lambda t: down_arrow(1000, 690, 260, ease((t - 4.30) / 0.45))),
 (6.45, 8.20, lambda t: rot_arc(895, 1330, 225, 325, 240, ease((t - 6.45) / 0.45), '', None)),
 (8.40, 10.60, lambda t: down_arrow(540, 570, 260, ease((t - 8.40) / 0.6))),
]

def frame_overlay(t):
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    k = 0 if NOTEXT else fade(t, -1, T_NAILS)
    if k > 0:
        b = 8 * math.sin(t * 2 * math.pi * 1.2) if t > 0.6 else 0
        out.alpha_composite(with_alpha(TIT0, k)); out.alpha_composite(with_alpha(glow(side_arrow(AX + b, AY, 95, ease(t / 0.6))), k))
    k = 0 if NOTEXT else fade(t, T_CTA, 99)
    if k > 0:
        b = 10 * abs(math.sin((t - T_CTA) * math.pi * 1.3))
        out.alpha_composite(with_alpha(CT, k)); out.alpha_composite(with_alpha(glow(down_arrow(540, CY + 8 + b, 105, ease((t - T_CTA - 0.2) / 0.4))), k))
    for a, b, fn in EL:
        k = fade(t, a, b)
        if k <= 0: continue
        g = glow(fn(t))
        if k < 1: g.putalpha(g.split()[3].point(lambda v: int(v * k)))
        out.alpha_composite(g)
    return out

dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', SRC, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
n = 0; fs = W * H * 3
while True:
    buf = dec.stdout.read(fs)
    if len(buf) < fs: break
    t = n / FPS; ov = frame_overlay(t)
    if ov is not None:
        im = Image.frombuffer('RGB', (W, H), buf).convert('RGBA'); im.alpha_composite(ov); buf = im.convert('RGB').tobytes()
    enc.stdin.write(buf); n += 1
enc.stdin.close(); enc.wait(); os.remove(TITLE); os.remove(CTA); print('frames', n)
