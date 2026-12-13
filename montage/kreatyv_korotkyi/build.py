# Короткий креатив для таргету (2 кадри): питання на кадрі з лампами → заклик «СВІТЛО» на кадрі з нігтями. Без звуку.
# python3 build.py <папка з відео> <out.mp4>
import sys, os, subprocess
U, OUT = sys.argv[1:3]
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
T = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_tmp_kk'); os.makedirs(T, exist_ok=True)
V = lambda k: os.path.join(U, next(f for f in os.listdir(U) if f.startswith(k + '-')))
CL = [('dbdc28bd', 0.0, 3.0), ('f3b4c8bf', 0.8, 2.5)]   # телефон між лампами → нюдові нігті
# текст у безпечній зоні реклами Reels/Stories: не вище ~14% (270 px) і не нижче ~65% кадру
D = [c[2] for c in CL]; TOT = sum(D); st = [sum(D[:i]) for i in range(len(D))]
TX = [(0, st[1], [(1, 'Хочеш навчитися правильно', None), (1, 'ставити *світло*', None), (1, 'і отримувати *круті кадри*?', None)], 300),
      (st[1], TOT, [(1, 'Пиши *«СВІТЛО»* в Директ', None), (1, 'і забирай', None), (1, '*безкоштовний урок*', '💌')], 300)]
ins, fl = [], []
for i, (k, ss, du) in enumerate(CL):
    ins += ['-ss', str(ss), '-t', str(du), '-i', V(k)]
    fl.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,setpts=PTS-STARTPTS[c{i}]")
n = len(CL); fl.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v0]')
for j, (a, b, rows, y) in enumerate(TX):
    fn = f'{T}/t{j}.png'; ovtext.render(rows, y, fn, shade=95, bsz=60, rsz=50); ins += ['-loop', '1', '-t', str(TOT), '-i', fn]
    fl.append(f"[{n + j}:v]format=rgba,fade=in:st={a}:d=0.15:alpha=1,fade=out:st={b - 0.15}:d=0.15:alpha=1[o{j}]")
    fl.append(f"[v{j}][o{j}]overlay=0:0:shortest=1[v{j + 1}]")
ins += ['-f', 'lavfi', '-t', str(TOT), '-i', 'anullsrc=r=44100:cl=stereo']
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[v{len(TX)}]', '-map', f'{n + len(TX)}:a', '-t', str(TOT),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(T): os.remove(os.path.join(T, f))
os.rmdir(T); print('dur', round(TOT, 2))
