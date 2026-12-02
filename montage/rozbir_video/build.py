# Субтитри до відео про розбір сторінок (звичайний білий шрифт), без заставки CapCut в кінці
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ovtext
SRC, OUT = sys.argv[1:3]
END = 18.95; Y = 1330
SUBS = [(0.0,2.3,'Дівчат, якщо ви хочете,'),(2.3,5.05,'щоб ваш Instagram працював на вас|і приводив вам клієнтів'),
(5.05,7.95,'для цього мало, щоб ваша сторінка|просто існувала —'),(7.95,9.9,'потрібно щось робити'),
(9.9,12.25,'Тому сьогодні я хочу зробити'),(12.25,13.45,'безкоштовний розбір сторінок'),
(13.45,16.2,'лише першим трьом майстрам,|які мені напишуть'),(16.2,END,'Розбір буде прямо тут,|у форматі сторіс')]
tmp = os.path.join(os.path.dirname(OUT), '_subs'); os.makedirs(tmp, exist_ok=True)
inputs = []; filt = []; prev = '0:v'
for i,(a,b,t) in enumerate(SUBS):
    parts = t.split('|'); fn = f'{tmp}/s{i}.png'
    ovtext.render([(0,p,None) for p in parts], Y-(25 if len(parts)>1 else 0), fn, shade=70, rsz=40)
    inputs += ['-i', fn]
    filt.append(f"[{prev}][{i+1}:v]overlay=0:0:enable='between(t,{a},{b})'[v{i}]"); prev = f'v{i}'
cmd = ['ffmpeg','-v','error','-y','-i',SRC]+inputs+['-filter_complex',';'.join(filt)+f';[{prev}]format=yuv420p[vo]','-map','[vo]','-map','0:a',
       '-t',str(END),'-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT]
subprocess.run(cmd, check=True)
for fn in os.listdir(tmp): os.remove(os.path.join(tmp, fn))
os.rmdir(tmp); print('ok')
