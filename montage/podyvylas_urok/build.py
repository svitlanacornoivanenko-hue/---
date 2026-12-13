# Формат «ти подивилась мій урок → і почала знімати ось так» (за референсом), без звуку — музику додати в Instagram
# python3 build.py <папка з відео> <out.mp4>
import sys, os, subprocess
U, OUT = sys.argv[1:3]
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
T = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_tmp_pu'); os.makedirs(T, exist_ok=True)
V = lambda k: os.path.join(U, next(f for f in os.listdir(U) if f.startswith(k + '-')))
CL = [('046c5cd9', 0.2, 1.6), ('dbdc28bd', 0.3, 1.6),                     # процес: я з лампами, телефон на тримачі
      ('212453cb', 0.4, 0.9), ('046c5cd9', 14.45, 0.95), ('f3b4c8bf', 1.0, 0.9),   # результати
      ('5b3379f3', 1.0, 0.85), ('046c5cd9', 15.8, 1.0), ('dab5cb41', 1.0, 0.85), ('f413f977', 0.5, 0.95)]
D = [c[2] for c in CL]; TOT = sum(D); st = [sum(D[:i]) for i in range(len(D))]
TX = [(0, st[2], [(1, 'ти подивилась мій урок', None), (1, 'по *світлу*:', None)]),
      (st[2], TOT, [(1, 'і почала знімати *ось так*:', None)])]
ins, fl = [], []
for i, (k, ss, du) in enumerate(CL):
    ins += ['-ss', str(ss), '-t', str(du), '-i', V(k)]
    fl.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,setpts=PTS-STARTPTS[c{i}]")
n = len(CL); fl.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v0]')
for j, (a, b, rows) in enumerate(TX):
    fn = f'{T}/t{j}.png'; ovtext.render(rows, 120, fn, shade=70, bsz=60); ins += ['-loop', '1', '-t', str(TOT), '-i', fn]
    fl.append(f"[{n + j}:v]format=rgba,fade=in:st={a}:d=0.12:alpha=1,fade=out:st={b - 0.12}:d=0.12:alpha=1[o{j}]")
    fl.append(f"[v{j}][o{j}]overlay=0:0:shortest=1[v{j + 1}]")
ins += ['-f', 'lavfi', '-t', str(TOT), '-i', 'anullsrc=r=44100:cl=stereo']
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[v{len(TX)}]', '-map', f'{n + len(TX)}:a', '-t', str(TOT),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(T): os.remove(os.path.join(T, f))
os.rmdir(T); print('dur', round(TOT, 2), [round(x, 2) for x in st])
