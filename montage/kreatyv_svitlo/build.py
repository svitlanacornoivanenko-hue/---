# Креатив для таргету «Урок по світлу»: гачок → B-roll з підписами → заклик
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ovtext
U, OUT = sys.argv[1:3]
T = os.path.join(os.path.dirname(OUT), '_tmp'); os.makedirs(T, exist_ok=True)
V = lambda n: f'{U}/{n}.mov'
HOOK='bae2a7b7-copy_DC6BC611-5FF0-4579-A581-AB8F22BB52F9'; CTA='eba869b7-copy_8E95604F-173F-43A5-9108-B8C53DB52582'
# (файл, старт, тривалість, голос?, [(t0,t1,lines,y)])
SEG=[
 (HOOK,0.0,6.9,True,[(0,1.85,[(1,'Забирай *безкоштовний урок*','🎁')],1330),
                     (1.85,4.4,[(0,'по світлу для зйомки манікюру',None),(0,'на клієнтах',None)],1330),
                     (4.4,6.9,[(0,'якщо хочеш, щоб твої роботи',None),(0,'виглядали *дорого*',None)],1330)]),
 ('dbdc28bd-IMG_3562',0.0,3.4,False,[(0,3.4,[(1,'Покажу, як поставити *світло*',None)],1380)]),
 ('69c25ed7-IMG_3588',0.6,3.3,False,[(0,3.3,[(1,'Які лампи взяти',None),(0,'і як направити їх відносно руки',None)],1380)]),
 ('5b3379f3-IMG_3578',0.0,3.0,False,[(0,3.0,[(1,'На звичайну камеру *телефону*',None)],1380)]),
 ('f3b4c8bf-IMG_3593',1.0,3.2,False,[(0,3.2,[(1,'Без професійних додатків','✨')],1380)]),
 (CTA,0.0,2.46,True,[(0,2.46,[(1,'Пиши *«СВІТЛО»* в дірект',None),(0,'і забирай урок','💌')],1330)]),
]
parts=[]
for i,(n,ss,du,voice,subs) in enumerate(SEG):
    ins=['-ss',str(ss),'-t',str(du),'-i',V(n)]; filt=["[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1[b0]"]
    for j,(a,b,lines,y) in enumerate(subs):
        fn=f'{T}/o{i}_{j}.png'; ovtext.render(lines,y,fn,shade=90 if voice else 110,bsz=52,rsz=42); ins+=['-i',fn]
        filt.append(f"[b{j}][{j+1}:v]overlay=0:0:enable='between(t,{a},{b})'[b{j+1}]")
    last=f'b{len(subs)}'
    if voice: amap=['-map','0:a']; aopt=[]
    else: ins+=['-f','lavfi','-t',str(du),'-i','anullsrc=r=44100:cl=stereo']; amap=['-map',f'{len(subs)+1}:a']
    out=f'{T}/p{i}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(filt)+f';[{last}]format=yuv420p[v]','-map','[v]',*amap,
                    '-t',str(du),'-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-ar','44100','-ac','2','-b:a','192k',out],check=True)
lst=f'{T}/list.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',OUT],check=True)
for f in os.listdir(T): os.remove(os.path.join(T,f))
os.rmdir(T); print('ok')
