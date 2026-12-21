# Креатив для таргету «ЗВУК»: відео без змін (на весь кадр), текст вирівняно по лівому краю,
# щоб не заходив на Світлану і на маленькі відео-вставки праворуч угорі (1,0–3,6 с, x≈650–980, y≈250–700).
#   • субтитри — смуга над головою, y 285–410, x 50–640;
#   • великий ASMR / «ЗВУК» — ліва колонка біля волосся, y 460–760, x 50–330.
# Усе в безпечній зоні реклами Reels (не вище 270 px, не нижче ~65 % кадру).
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..')
SRC = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae/04d3e3b0-copy_C7761741-1B60-4EB9-97D3-C34ACC1C28A6.mov'
OUT = os.path.join(H, 'kreatyv_zvuk.mp4'); END = 11.45; W, HH = 1080, 1920; X0 = 40
PINK, WH, PINKD = (246, 168, 202, 255), (255, 255, 255, 255), (226, 112, 165, 255)
EM = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def M(sz, wt):
    f = ImageFont.truetype(os.path.join(R, 'styl', 'fonts', 'Montserrat%5Bwght%5D.ttf'), sz); f.set_variation_by_axes([wt]); return f
def emoji(ch, h):
    e = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(e).text((10, 10), ch, font=EM, embedded_color=True); e = e.crop(e.getbbox())
    return e.resize((int(e.width * h / e.height), h), Image.LANCZOS)
def render(lines, y, fn, shade=70, center=False):
    """lines: (текст з *рожевим*, розмір, вага, емодзі|None, обведення) — усе від лівого краю X0"""
    L = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); d = ImageDraw.Draw(L); yy = y; right = X0
    for t, sz, wt, emo, stroke in lines:
        f = M(sz, wt); pk = False
        tw = d.textlength(t.replace('*', ''), font=f) + (int(sz) + 12 if emo else 0)
        x = (W - tw) / 2 if center else X0; left = x if 'left' not in locals() else min(left, x)
        for w in t.split():
            if w.startswith('*'): pk = True
            ww = w.replace('*', '')
            kw = dict(stroke_width=stroke, stroke_fill=PINKD) if stroke else {}
            d.text((x, yy), ww, font=f, fill=PINK if pk and not stroke else WH, **kw); x += d.textlength(ww + ' ', font=f)
            if w.rstrip(',.?!…»:').endswith('*'): pk = False
        if emo: e = emoji(emo, int(sz * 1.0)); L.alpha_composite(e, (int(x + 2), int(yy + sz * 0.12))); x += e.width + 10
        right = max(right, x); yy += int(sz * 1.25)
    a = L.split()[3]; o = Image.new('RGBA', L.size, (0, 0, 0, 0))
    if shade:
        g = Image.new('L', L.size, 0); ImageDraw.Draw(g).rounded_rectangle((left - 40, y - 30, right + 40, yy + 20), radius=60, fill=shade)
        s = Image.new('RGBA', L.size, (22, 17, 15, 255)); s.putalpha(g.filter(ImageFilter.GaussianBlur(40))); o.alpha_composite(s)
    s = Image.new('RGBA', L.size, (0, 0, 0, 255)); s.putalpha(a.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.55))); o.alpha_composite(s)
    o.alpha_composite(L); o.save(fn)
# Зверху — великий заголовок «ASMR звуки» (весь ролик), ліворуч від відео-вставок
BIG = [(0.0, END, [('ASMR *звуки*', 84, 900, None, 4), ('для *манікюрних* відео', 38, 700, '🎧', 0)])]
SUBS = [(0.0, 1.0, ['Звук *пилки*,']), (1.0, 1.95, ['звук *фрези*,']), (1.95, 3.1, ['*розтікання гелю*…']),
        (3.1, 5.9, ['Давно шукаєш ці звуки', 'для своїх *манікюрних відео*?']), (5.9, 8.65, ['Я зібрала *найпопулярніші*', '*звуки* в одному місці']),
        (8.65, 10.1, ['Пиши слово *«ЗВУК»* в Директ']), (10.1, END, ['і забирай *безкоштовно*'])]
tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True); ins, fl, prev, k = [], [], 'v0', 0
# Зменшення відео-вставок (вони «вшиті» у вихідне відео): закриваємо їх чистим фоном з кадру 4,2 с
# і кладемо поверх ту саму вставку, зменшену до SC, притиснуту до правого верхнього кута.
SC = 0.72
INS = [(23, 43, 644, 254, 979, 701), (48, 71, 645, 254, 967, 684), (80, 103, 651, 246, 981, 694)]
# фон під кожну вставку — з найближчого кадру без вставки (до і після), щоб волосся не «стрибало»
PLATES = [(22, 23, 33, 0), (44, 34, 43, 0), (47, 48, 59, 1), (72, 60, 71, 1), (79, 80, 91, 2), (104, 92, 103, 2)]
fl.append('[0:v]split=' + str(len(INS) + 1) + '[vb]' + ''.join(f'[vs{i}]' for i in range(len(INS)))); cur = 'vb'
for j, (fr, a, b, i) in enumerate(PLATES):
    _, _, x0, y0, x1, y1 = INS[i]; x0, y0 = x0 - 10, y0 - 10; x1, y1 = x1 + 10, y1 + 10
    pf = f'{tmp}/plate{j}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-vf', f'select=eq(n\\,{fr}),crop={x1-x0}:{y1-y0}:{x0}:{y0}', '-frames:v', '1', pf], check=True)
    im = Image.open(pf).convert('RGBA'); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rectangle((5, 5, im.width - 6, im.height - 6), fill=255); im.putalpha(m.filter(ImageFilter.GaussianBlur(2))); im.save(pf)
    ins.extend(['-i', pf]); k += 1
    fl.append(f"[{cur}][{k}:v]overlay={x0}:{y0}:enable='between(n,{a},{b})'[vp{j}]"); cur = f'vp{j}'
for i, (a, b, x0, y0, x1, y1) in enumerate(INS):
    w, h = x1 - x0 + 1, y1 - y0 + 1; sw, sh = int(w * SC) // 2 * 2, int(h * SC) // 2 * 2
    fl.append(f'[vs{i}]crop={w}:{h}:{x0}:{y0},scale={sw}:{sh}[sm{i}]')
    fl.append(f"[{cur}][sm{i}]overlay={x1 + 1 - sw}:{y0}:enable='between(n,{a},{b})'[vi{i}]"); cur = f'vi{i}'
fl.append(f'[{cur}]null[v0]')
def add(fn, a, b):
    global prev, k
    ins.extend(['-i', fn]); k += 1; fl.append(f"[{prev}][{k}:v]overlay=0:0:enable='between(t,{a},{b})'[o{k}]"); prev = f'o{k}'
for j, (a, b, lines) in enumerate(BIG):
    fn = f'{tmp}/b{j}.png'; render(lines, 215, fn, shade=60); add(fn, a, b)
for j, (a, b, lines) in enumerate(SUBS):
    fn = f'{tmp}/s{j}.png'; render([(t, 46, 700, None, 0) for t in lines], 1010 if len(lines) > 1 else 1040, fn, shade=110, center=True); add(fn, a, b)
fl.append(f'[{prev}]format=yuv420p[vo]'); fl.append('[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[ao]',
                '-c:v', 'libx264', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok')
