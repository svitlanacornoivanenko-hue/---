# Рілс «Знімаю манікюр на телефон — за кадром → результат» з наявних матеріалів.
# Без музики: трендовий звук додати в Instagram (оригінальний звук кліпів — тиша/гул ламп).
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'
CLIPS = [  # (файл, початок, тривалість)
    ('69c25ed7-IMG_3588.mov', 0.3, 2.3),   # за кадром: телефон у тримачі між лампами
    ('dbdc28bd-IMG_3562.mov', 0.4, 1.8),   # за кадром: інший ракурс, рука в кадрі
    ('212453cb-IMG_3587.mov', 0.4, 1.2), ('5b3379f3-IMG_3578.mov', 0.6, 1.2), ('64c2b3aa-IMG_3593.mov', 0.3, 1.2),
    ('f3b4c8bf-IMG_3593.mov', 1.0, 1.2), ('e1b0c409-IMG_3558.mov', 0.6, 1.2), ('32600325-IMG_3574.mov', 0.6, 1.2),
    ('dab5cb41-IMG_3573.mov', 0.4, 2.8),   # фінальний кадр — під заклик
]
TXT = [  # (початок, кінець, рядки, y)
    (0.0, 4.1, [(1, 'Знімаю манікюр *на телефон*', '📱'), (0, 'ось як це виглядає *за кадром*', None)], 300),
    (4.1, 6.0, [(1, 'А ось *результат*', '👇')], 1450),
    (10.4, 99, [(1, 'Хочеш знімати *так само*?', '🤍'), (0, 'Пиши *«СВІТЛО»* — урок безкоштовно', None)], 1400),
]
OUT = os.path.join(H, 'za_kadrom.mp4'); tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True)
ins, fl, cat, tot = [], [], '', 0.0
for k, (f, a, d) in enumerate(CLIPS):
    ins += ['-ss', str(a), '-t', str(d), '-i', f'{U}/{f}']
    fl.append(f'[{k}:v]setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v{k}]'); cat += f'[v{k}]'; tot += d
fl.append(f'{cat}concat=n={len(CLIPS)}:v=1:a=0[vc]'); prev = 'vc'; n0 = len(CLIPS)
for j, (s, e, lines, y) in enumerate(TXT):
    fn = f'{tmp}/t{j}.png'; ovtext.render(lines, y, fn, shade=110, bsz=56, rsz=44)
    ins += ['-i', fn]; fl.append(f"[{prev}][{n0 + j}:v]overlay=0:0:enable='between(t,{s},{min(e, tot)})'[t{j}]"); prev = f't{j}'
fl.append(f'[{prev}]format=yuv420p[vo]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-an',
                '-c:v', 'libx264', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-preset', 'medium', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok', round(tot, 2))
