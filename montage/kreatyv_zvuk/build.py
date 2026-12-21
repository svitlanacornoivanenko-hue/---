# Креатив для таргету «ЗВУК»: заголовок угорі + субтитри з рожевими ключовими словами.
# Усе в безпечній зоні реклами Reels: не вище 270 px і не нижче ~65 % кадру (1250 px).
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
SRC = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae/04d3e3b0-copy_C7761741-1B60-4EB9-97D3-C34ACC1C28A6.mov'
OUT = os.path.join(H, 'kreatyv_zvuk.mp4'); END = 11.45
TOP = [(0.0, 8.65, [(1, '*ASMR-звуки* для манікюрних відео', '🎧'), (0, 'безкоштовна добірка', None)], 285),
       (8.65, END, [(1, 'Пиши *«ЗВУК»* в Директ', '💌')], 300)]
SUBS = [(0.0, 1.0, 'Звук *пилки*,'), (1.0, 1.95, 'звук *фрези*,'), (1.95, 3.1, '*розтікання гелю*…'),
        (3.1, 5.9, 'Давно шукаєш ці звуки|для своїх *манікюрних відео*?'), (5.9, 8.65, 'Я зібрала *найпопулярніші звуки*|в одному місці'),
        (8.65, 10.1, 'Пиши слово *«ЗВУК»*|в Директ'), (10.1, END, 'і забирай *безкоштовно*~💌')]
Y = 1040
tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True); ins, fl, prev, k = [], [], '0:v', 0
def add(fn, a, b):
    global prev, k
    ins.extend(['-i', fn]); k += 1; fl.append(f"[{prev}][{k}:v]overlay=0:0:enable='between(t,{a},{b})'[o{k}]"); prev = f'o{k}'
for j, (a, b, lines, y) in enumerate(TOP):
    fn = f'{tmp}/t{j}.png'; ovtext.render(lines, y, fn, shade=95, bsz=48, rsz=40); add(fn, a, b)
for j, (a, b, t) in enumerate(SUBS):
    t, emo = (t.split('~') + [None])[:2]; parts = t.split('|'); fn = f'{tmp}/s{j}.png'
    ovtext.render([(1, p, emo if q == len(parts) - 1 else None) for q, p in enumerate(parts)], Y - (34 if len(parts) > 1 else 0), fn, shade=80, bsz=54)
    add(fn, a, b)
fl.append(f'[{prev}]format=yuv420p[vo]'); fl.append('[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[ao]',
                '-c:v', 'libx264', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok')
