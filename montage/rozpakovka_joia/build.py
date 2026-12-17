# Розпаковка боксу JOIA: 4 відео → одне, паузи вирізано, субтитри (білий жирний, ключові слова рожеві)
import sys, os, json, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'stories', 'nalashtuvannia')); import ovtext
U = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'
SRC = {1: f'{U}/56500526-copy_15075E36-C6FA-4673-81D9-A3740C64B54A.mov', 2: f'{U}/c7869162-copy_15075E36-C6FA-4673-81D9-A3740C64B54A.mov',
       3: f'{U}/6e3bef17-copy_15075E36-C6FA-4673-81D9-A3740C64B54A.mov', 4: f'{U}/c41089cc-copy_AE5FAA06-1F37-4B33-8A1F-04D7FBE0BC47.mp4'}
DUR = {1: 20.28, 2: 20.08, 3: 19.94, 4: 25.37}
WORDS = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else json.load(open(f'{H}/words.json'))
EXTRA = {1: [(8.2, 9.7)], 2: [(12.9, 14.6)], 4: [(1.6, 3.22)]}  # дії без слів: відкриває бокс, приміряє маску, гірлянда
GAP, PRE, POST = 0.5, 0.08, 0.22
def keeps(c):
    iv = []
    for w, a, b in WORDS[str(c)]:
        if iv and a - iv[-1][1] <= GAP: iv[-1][1] = b
        else: iv.append([a, b])
    iv = [[max(0, a - PRE), min(DUR[c], b + POST)] for a, b in iv] + [list(x) for x in EXTRA.get(c, [])]
    iv.sort(); out = []
    for a, b in iv:
        if out and a <= out[-1][1] + 0.05: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
SUBS = [  # (кліп, початок, кінець у вихідному кліпі, текст; '|' — новий рядок; '~' — емодзі в кінці)
    (1, 0.0, 3.02, 'Всім своїм *амбасадорам*|JOIA дарує ось такий *боксик*'), (1, 3.04, 4.3, 'Я його ще не відкривала'),
    (1, 4.36, 7.2, 'хочу відкрити *разом з вами*|і подивитися, що там'), (1, 10.54, 13.24, 'Тут така *краса* —|зараз усе покажу'),
    (1, 13.24, 18.6, 'Найперше, що мене *зустрічає*,'), (1, 18.76, 20.28, 'це ось така *пляшка*'),
    (2, 0.0, 3.3, 'Пляшечка ще й підписана:|*JOIA Girls*'), (2, 3.46, 4.3, 'Клас!'), (2, 4.76, 7.8, 'Далі — ось такі|*наліпочки*'),
    (2, 8.22, 10.3, 'Блін, вони такі *милі* всі~🥹'), (2, 15.86, 16.4, 'Клас!'),
    (3, 0.74, 4.1, 'Так, це *Super Plant*,|фініш і олійка'), (3, 4.72, 6.9, 'Це дуже *крута олійка*'),
    (3, 7.04, 10.75, 'Купую собі нову, бо вона|розходиться *на раз-два*'), (3, 10.8, 11.8, 'Дуже крута!'),
    (3, 12.44, 14.5, 'А це заберу *собі*,|а то все вам~😄'), (3, 15.04, 16.2, 'мені теж треба якось'),
    (4, 3.22, 4.7, 'Блін, *дивіться*!'), (4, 4.98, 7.62, 'Думала, чи треба мені|*ялинку* наряджати, чи ні'), (4, 7.68, 9.5, 'Звичайно, *треба*!~🎄'),
    (4, 9.58, 12.7, 'Оце така *гірлянда*|в розочки'), (4, 13.86, 16.05, 'Блін, так *класно*!'), (4, 16.24, 16.9, 'Дякую!~💗'),
    (4, 18.98, 20.95, 'Я в *шоці*, якщо чесно'), (4, 21.0, 23.05, 'Мені так приємно|отримувати *подарунки*'), (4, 23.05, 25.37, 'від свого|*улюбленого бренду*~🤍'),
]
Y = 1600
OUT = os.path.join(H, 'rozpakovka_joia.mp4'); tmp = os.path.join(H, '_tmp'); os.makedirs(tmp, exist_ok=True)
# 1) таймлайн
segs, off = [], 0.0
for c in (1, 2, 3, 4):
    for a, b in keeps(c): segs.append((c, a, b, off)); off += b - a
def T(c, t):
    for cc, a, b, o in segs:
        if cc == c and a - 0.001 <= t <= b + 0.001: return o + t - a
    nxt = [o for cc, a, b, o in segs if cc == c and a > t]; return nxt[0] if nxt else None
# 2) монтаж
ins, fl, cat = [], [], ''
for i, c in enumerate((1, 2, 3, 4)): ins += ['-i', SRC[c]]
for k, (c, a, b, o) in enumerate(segs):
    i = c - 1; d = b - a
    fl.append(f'[{i}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v{k}]')
    fl.append(f'[{i}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04[a{k}]')
    cat += f'[v{k}][a{k}]'
fl.append(f'{cat}concat=n={len(segs)}:v=1:a=1[vc][ac0]'); fl.append('[ac0]loudnorm=I=-14:TP=-1.5:LRA=11[ac]')
# 3) субтитри
times = []
for c, a, b, t in SUBS:
    s, e = T(c, a), T(c, b)
    if s is None or e is None or e <= s: continue
    times.append([s, e, t])
for j in range(len(times) - 1):
    if times[j + 1][0] - times[j][1] < 0.6: times[j][1] = times[j + 1][0]
prev = 'vc'; n0 = len(ins) // 2
for j, (s, e, t) in enumerate(times):
    t, emo = (t.split('~') + [None])[:2]; parts = t.split('|'); fn = f'{tmp}/s{j}.png'
    ovtext.render([(1, p, emo if q == len(parts) - 1 else None) for q, p in enumerate(parts)], Y - (34 if len(parts) > 1 else 0), fn, shade=105, bsz=54)
    ins += ['-i', fn]; fl.append(f"[{prev}][{n0 + j}:v]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'[s{j}]"); prev = f's{j}'
fl.append(f'[{prev}]format=yuv420p[vo]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-map', '[ac]',
                '-c:v', 'libx264', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)
for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
os.rmdir(tmp); print('ok', round(off, 2), 'с,', len(segs), 'шматків')
