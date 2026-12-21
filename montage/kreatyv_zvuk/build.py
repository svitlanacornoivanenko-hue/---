# Креатив для таргету «ЗВУК»: заголовок угорі + субтитри з рожевими ключовими словами.
# Усе в безпечній зоні реклами Reels: не вище 270 px і не нижче ~65 % кадру (1250 px).
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
SRC = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae/04d3e3b0-copy_C7761741-1B60-4EB9-97D3-C34ACC1C28A6.mov'
OUT = os.path.join(H, 'kreatyv_zvuk.mp4'); END = 11.45
# Маленькі відео-вставки праворуч угорі (1,0–3,6 с, x≈650–980, y≈250–700) — текст нижче обличчя, щоб їх не перекривати.
TOP = [(0.0, 8.65, 'ASMR', [(1, 'звуки для манікюрних відео', '🎧')]),
       (8.65, END, '«ЗВУК»', [(1, 'пиши в Директ', None)])]
SUBS = [(0.0, 1.0, 'Звук *пилки*,'), (1.0, 1.95, 'звук *фрези*,'), (1.95, 3.1, '*розтікання гелю*…'),
        (3.1, 5.9, 'Давно шукаєш ці звуки|для своїх *манікюрних відео*?'), (5.9, 8.65, 'Я зібрала *найпопулярніші звуки*|в одному місці'),
        (8.65, 10.1, 'Пиши слово *«ЗВУК»*|в Директ'), (10.1, END, 'і забирай *безкоштовно*~💌')]
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def big(word, sub, fn, y=820):
    F = ImageFont.truetype(os.path.join(H, '..', '..', 'styl', 'fonts', 'Montserrat%5Bwght%5D.ttf'), 150); F.set_variation_by_axes([900])
    L = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(L); sp = 14
    tw = sum(d.textlength(ch, font=F) for ch in word) + sp * (len(word) - 1); x = (1080 - tw) / 2
    for ch in word: d.text((x, y), ch, font=F, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(226, 112, 165, 255)); x += d.textlength(ch, font=F) + sp
    sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); g = Image.new('L', L.size, 0)
    ImageDraw.Draw(g).rounded_rectangle(((1080 - tw) / 2 - 90, y - 40, (1080 + tw) / 2 + 90, y + 290), radius=120, fill=120)
    sh.paste((22, 17, 15, 255), (0, 0), g.filter(ImageFilter.GaussianBlur(55)))
    glow = L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.6))
    sh.alpha_composite(Image.merge('RGBA', (*[Image.new('L', L.size, 0)] * 3, glow))); sh.alpha_composite(L)
    t = fn + '_s.png'; ovtext.render(sub, y + 195, t, shade=0, bsz=46); sh.alpha_composite(Image.open(t)); os.remove(t); sh.save(fn)
Y = 1150
tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True); ins, fl, prev, k = [], [], '0:v', 0
def add(fn, a, b):
    global prev, k
    ins.extend(['-i', fn]); k += 1; fl.append(f"[{prev}][{k}:v]overlay=0:0:enable='between(t,{a},{b})'[o{k}]"); prev = f'o{k}'
for j, (a, b, word, sub) in enumerate(TOP):
    fn = f'{tmp}/t{j}.png'; big(word, sub, fn); add(fn, a, b)
for j, (a, b, t) in enumerate(SUBS):
    t, emo = (t.split('~') + [None])[:2]; parts = t.split('|'); fn = f'{tmp}/s{j}.png'
    ovtext.render([(1, p, emo if q == len(parts) - 1 else None) for q, p in enumerate(parts)], Y - (34 if len(parts) > 1 else 0), fn, shade=115, bsz=50)
    add(fn, a, b)
fl.append(f'[{prev}]format=yuv420p[vo]'); fl.append('[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[ao]',
                '-c:v', 'libx264', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok')
