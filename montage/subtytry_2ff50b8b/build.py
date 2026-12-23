# Субтитри до відео з розпаковкою торта (виграш у розіграші клієнтки). Відео без змін — лише субтитри.
# Субтитри під обличчям (y≈1100), щоб не закривати обличчя і торт, який з'являється внизу праворуч.
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
SRC = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae/2ff50b8b-copy_B835F3E5-6568-492E-9E6D-C877941FCBB3.mov'
OUT = os.path.join(H, 'tort_subtytry.mp4'); Y = 1100
SUBS = [  # (початок, кінець, текст; '|' — новий рядок; '~' — емодзі в кінці); таймінги з words.json
    (0.0, 1.86, "Пам'ятаєте, я *викладала*,"), (1.88, 5.4, 'що *виграла торт*|у своєї клієнтки'),
    (5.46, 7.5, 'І сьогодні я його *отримала*~🎂'), (9.06, 10.3, 'Дивіться, яка *краса*,'),
    (10.32, 12.4, 'в такому *надійному*|упакуванні'), (12.82, 16.3, 'Зараз будемо *разом з вами*|розпаковувати'),
    (16.4, 18.2, 'Зроблю *ближче*'), (20.32, 23.2, 'Блін, так *круто* виглядає'),
    (24.86, 26.9, 'Такий *мінімалізм* —|все, як я люблю~🤍'), (29.44, 31.5, 'Дивіться, *класно*!'),
    (31.58, 33.0, 'Зараз будемо *пробувати*~😋'),
]
tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True); ins, fl, prev = [], [], '0:v'
for j, (s, e, t) in enumerate(SUBS):
    t, emo = (t.split('~') + [None])[:2]; parts = t.split('|'); fn = f'{tmp}/s{j}.png'
    ovtext.render([(1, p, emo if q == len(parts) - 1 else None) for q, p in enumerate(parts)], Y - (34 if len(parts) > 1 else 0), fn, shade=105, bsz=54)
    ins += ['-i', fn]; fl.append(f"[{prev}][{j + 1}:v]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'[s{j}]"); prev = f's{j}'
fl.append(f'[{prev}]format=yuv420p[vo]'); fl.append('[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[ao]',
                '-c:v', 'libx264', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok')
