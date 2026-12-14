# Субтитри до відео «Якщо ти теж хочеш такий розбір…» (білий шрифт, ключові слова рожеві, на светрі під обличчям)
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'stories', 'nalashtuvannia')); import ovtext
SRC, OUT = sys.argv[1:3]
Y = 1330
SUBS = [(0.0, 1.55, 'Якщо ти теж хочеш|такий *розбір*,'), (1.55, 3.5, 'відповідай мені|на цю *сторіс*'),
        (3.5, 4.7, 'Це дуже крута можливість'), (4.7, 6.45, 'побачити свою сторінку|*збоку*')]
tmp = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_subs'); os.makedirs(tmp, exist_ok=True)
ins, fl, prev = [], [], '0:v'
for i, (a, b, t) in enumerate(SUBS):
    parts = t.split('|'); fn = f'{tmp}/s{i}.png'
    ovtext.render([(1, p, None) for p in parts], Y - (30 if len(parts) > 1 else 0), fn, shade=60, bsz=56)
    ins += ['-i', fn]; fl.append(f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a},{b})'[v{i}]"); prev = f'v{i}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, *ins, '-filter_complex', ';'.join(fl) + f';[{prev}]format=yuv420p[vo]', '-map', '[vo]', '-map', '0:a',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok')
