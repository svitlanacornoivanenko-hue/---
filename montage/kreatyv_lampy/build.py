# Креатив для таргету: заклик «СВІТЛО» на початку → лампи зі стрілками (1.6x) → результат + заклик
# Вхід: відео ламп зі стрілками без написів (NOTEXT=1 montage/lampy_strilky/build.py) і оригінал (для звуку)
import sys, os, subprocess
ARR, SRC, OUT = sys.argv[1:4]
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(R, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
T = os.path.join(os.path.dirname(os.path.abspath(OUT)), '_tmp_kr'); os.makedirs(T, exist_ok=True)
SP = 1.6; A = (12.467, 14.4); C = (14.4, 16.866)
dA = A[1] - A[0]; dB = A[0] / SP; dC = C[1] - C[0]; TOT = dA + dB + dC
TX = [  # (початок, кінець, рядки)
 (0.0, 3.0, [(1, 'Напиши *«СВІТЛО»* в Директ', None), (0, 'і забирай безкоштовний урок по світлу', '💌')]),
 (3.0, dA + dB, [(1, 'Всього кілька рухів *лампою*', None), (0, 'і роботи виглядають *дорого*', None)]),
 (dA + dB, TOT, [(1, 'Пиши *«СВІТЛО»* в Директ', None), (0, 'урок безкоштовний', '🤍')]),
]
ins = ['-i', ARR, '-i', SRC]; fl = [
 f"[0:v]trim={A[0]}:{A[1]},setpts=PTS-STARTPTS[a]",
 f"[0:v]trim=0:{A[0]},setpts=(PTS-STARTPTS)/{SP}[b]",
 f"[0:v]trim={C[0]}:{C[1]},setpts=PTS-STARTPTS[c]",
 "[a][b][c]concat=n=3:v=1:a=0,fps=30[v0]"]
for i, (a, b, lines) in enumerate(TX):
    fn = f'{T}/t{i}.png'; ovtext.render(lines, 95, fn, shade=55 if i == 2 else 85, bsz=60, rsz=46); ins += ['-loop', '1', '-t', str(TOT), '-i', fn]
    fa = 0 if a == 0 else 0.2
    fl.append(f"[{i+2}:v]format=rgba,fade=in:st={a}:d={fa or 0.01}:alpha=1,fade=out:st={b-0.2}:d=0.2:alpha=1[o{i}]")
    fl.append(f"[v{i}][o{i}]overlay=0:0:shortest=1[v{i+1}]")
fl.append(f"[1:a]atrim=0:{TOT},asetpts=PTS-STARTPTS,afade=out:st={TOT-0.6}:d=0.6[au]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', f'[v{len(TX)}]', '-map', '[au]', '-t', str(TOT),
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(T): os.remove(os.path.join(T, f))
os.rmdir(T); print('dur', round(TOT, 2))
