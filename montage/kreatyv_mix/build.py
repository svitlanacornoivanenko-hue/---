# Креатив для таргету з усіх відео: заклик «СВІТЛО» на початку (її голос) → B-roll під голос → результати → заклик ще раз
# python3 build.py <папка з відео> <arrows.mp4 — лампи зі стрілками без написів> <out.mp4>
import sys, os, subprocess
U, ARR, OUT = sys.argv[1:4]
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_tmp_mix'); os.makedirs(T, exist_ok=True)
def V(k):
    if k == 'ARR': return ARR
    return os.path.join(U, next(f for f in os.listdir(U) if f.startswith(k + '-')))
# (відео, старт, тривалість у джерелі, швидкість)
CL = [('eba869b7', 0.0, 2.455, 1),            # «Пиши слово світло в дірект…» — заклик одразу
      ('dbdc28bd', 0.3, 1.85, 1),             # лампи + телефон на штативі
      ('ARR', 2.4, 2.0, 1.6),                 # поворот лампи зі стрілкою
      ('2031cbfd', 3.0, 1.3, 1),              # налаштування камери (фокус)
      ('212453cb', 0.5, 0.65, 1), ('dab5cb41', 1.0, 0.6, 1), ('e1b0c409', 1.0, 0.6, 1), ('f413f977', 0.5, 0.65, 1),
      ('ARR', 14.4, 2.466, 1)]                # рожеві + бордо нігті
D = [c[2] / c[3] for c in CL]; TOT = sum(D); st = [sum(D[:i]) for i in range(len(D))]
V1 = st[1]; V2 = V1 + 6.9                     # голос гачка (bae2a7b7 0–6.9) іде під B-roll
FD = os.path.join(R, '..', '..', 'styl', 'fonts', 'Montserrat%5Bwght%5D.ttf')
EM = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
PINK = (246, 168, 202, 255); WH = (255, 255, 255, 255)
def title(fn, rows, shade=60):
    W, H, SC = 1080, 1920, 2; L = Image.new('RGBA', (W * SC, H * SC), (0, 0, 0, 0)); d = ImageDraw.Draw(L); ys = []
    for t, sz, wt, col, y, emo in rows:
        f = ImageFont.truetype(FD, sz * SC); f.set_variation_by_axes([wt]); tw = d.textlength(t, font=f); ew = (sz + 14) * SC if emo else 0
        x = (W * SC - tw - ew) / 2; d.text((x, y * SC), t, font=f, fill=col); ys += [y, y + sz * 1.25]
        if emo:
            e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), emo, font=EM, embedded_color=True); e = e.crop(e.getbbox())
            h = int(sz * SC); e = e.resize((int(e.width * h / e.height), h), Image.LANCZOS); L.alpha_composite(e, (int(x + tw + 14 * SC), int(y * SC + sz * 0.12 * SC)))
    a = L.split()[3]; sh = a.filter(ImageFilter.GaussianBlur(10 * SC)).point(lambda v: int(v * 0.6))
    o = Image.new('RGBA', L.size, (0, 0, 0, 0)); k = Image.new('RGBA', L.size, (0, 0, 0, 255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L); o = o.resize((W, H), Image.LANCZOS)
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).rounded_rectangle((50, min(ys) - 50, 1030, max(ys) + 40), radius=120, fill=shade); g = g.filter(ImageFilter.GaussianBlur(55))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dk = Image.new('RGBA', (W, H), (22, 17, 15, 255)); dk.putalpha(g); ov.alpha_composite(dk); ov.alpha_composite(o); ov.save(fn)
TX = [(0, st[1], 'T', [('«СВІТЛО»', 128, 800, PINK, 120, None), ('пиши в Директ і забирай урок', 48, 600, WH, 285, '💌')]),
      (V1, V1 + 1.85, 'L', [(1, 'Безкоштовний урок по *світлу*', None)]),
      (V1 + 1.85, V1 + 4.4, 'L', [(1, 'для зйомки манікюру', None), (1, '*на клієнтах*', None)]),
      (V1 + 4.4, st[8], 'L', [(1, 'якщо хочеш, щоб твої роботи', None), (1, 'виглядали *дорого*', None)]),
      (st[8], TOT, 'L', [(1, 'Пиши *«СВІТЛО»* в Директ', None), (0, 'урок безкоштовний', '🤍')])]
ins = []; fl = []
for i, (k, ss, du, sp) in enumerate(CL):
    ins += ['-ss', str(ss), '-t', str(du), '-i', V(k)]
    fl.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,setpts=(PTS-STARTPTS)/{sp}[c{i}]")
n = len(CL); fl.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v0]')
for j, (a, b, kind, rows) in enumerate(TX):
    fn = f'{T}/t{j}.png'
    if kind == 'T': title(fn, rows)
    else: ovtext.render(rows, 140, fn, shade=95 if j == 2 else 70, bsz=58, rsz=50)
    ins += ['-loop', '1', '-t', str(TOT), '-i', fn]
    fl.append(f"[{n + j}:v]format=rgba,fade=in:st={a}:d=0.15:alpha=1,fade=out:st={b - 0.15}:d=0.15:alpha=1[o{j}]")
    fl.append(f"[v{j}][o{j}]overlay=0:0:shortest=1[v{j + 1}]")
m = n + len(TX)
ins += ['-i', V('eba869b7'), '-ss', '0', '-t', '6.9', '-i', V('bae2a7b7')]
fl.append(f"[{m}:a]atrim=0:{st[1]},asetpts=PTS-STARTPTS,aresample=44100[a1]")
fl.append(f"[{m + 1}:a]atrim=0:6.9,asetpts=PTS-STARTPTS,aresample=44100,afade=out:st=6.6:d=0.3[a2]")
fl.append(f"[a1][a2]concat=n=2:v=0:a=1,apad,atrim=0:{TOT},loudnorm=I=-15:TP=-1.5,aresample=44100[au]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[v{len(TX)}]', '-map', '[au]', '-t', str(TOT),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(T): os.remove(os.path.join(T, f))
os.rmdir(T); print('dur', round(TOT, 2), [round(x, 2) for x in st])
