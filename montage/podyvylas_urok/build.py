# Формат «ти подивилась мій урок → і почала знімати ось так» (за референсом), без звуку — музику додати в Instagram
# python3 build.py <папка з відео> <out.mp4>
import sys, os, subprocess
U, OUT = sys.argv[1:3]
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
T = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_tmp_pu'); os.makedirs(T, exist_ok=True)
V = lambda k: os.path.join(U, next(f for f in os.listdir(U) if f.startswith(k + '-')))
# 1) я опускаю лампи (ще без прокручування) 2) два кадри з телефоном 3) три кадри нігтів
CL = [('046c5cd9', 0.3, 1.1), ('dbdc28bd', 0.3, 0.8), ('2031cbfd', 3.0, 0.8),
      ('64c2b3aa', 0.3, 1.5), ('7f57a314', 0.5, 1.5), ('046c5cd9', 15.75, 1.1)]
D = [c[2] for c in CL]; TOT = sum(D); st = [sum(D[:i]) for i in range(len(D))]
# (початок, кінець, рядки, y) — текст угорі, щоб не закривати обличчя і нігті
TX = [(0, st[3], [(1, 'ти подивилась мій урок', None), (1, 'по *світлу*:', None)], 120),
      (st[3], TOT, [(1, 'і почала знімати *ось так*:', None)], 120)]
ins, fl = [], []
for i, (k, ss, du) in enumerate(CL):
    ins += ['-ss', str(ss), '-t', str(du), '-i', V(k)]
    fl.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,setpts=PTS-STARTPTS[c{i}]")
n = len(CL); fl.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v0]')
for j, (a, b, rows, y) in enumerate(TX):
    fn = f'{T}/t{j}.png'; ovtext.render(rows, y, fn, shade=70, bsz=62); ins += ['-loop', '1', '-t', str(TOT), '-i', fn]
    fl.append(f"[{n + j}:v]format=rgba,fade=in:st={a}:d=0.12:alpha=1,fade=out:st={b - 0.12}:d=0.12:alpha=1[o{j}]")
    fl.append(f"[v{j}][o{j}]overlay=0:0:shortest=1[v{j + 1}]")
ins += ['-f', 'lavfi', '-t', str(TOT), '-i', 'anullsrc=r=44100:cl=stereo']
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[v{len(TX)}]', '-map', f'{n + len(TX)}:a', '-t', str(TOT),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(T): os.remove(os.path.join(T, f))
os.rmdir(T); print('dur', round(TOT, 2), [round(x, 2) for x in st])
