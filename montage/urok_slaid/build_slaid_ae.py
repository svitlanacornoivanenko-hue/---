# Горизонтальний слайд: зліва відео фіксації, справа пояснення «Замок AE/AF» і «Сонечко»
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,FPS=1920,1080,30
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
DK=(45,36,40); PINK=(226,104,160); GR=(95,84,90)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(900,1000,520,0.25)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
base=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
VW,VH=650,1080; X0=VW+90; TW=W-X0-90
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        s=(cur+' '+w).strip()
        if d.textlength(s,font=f)>mw and cur: out.append(cur); cur=w
        else: cur=s
    return out+[cur]
def block(y,badge,badge_style,title,lines_txt):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    fb=F(34,800)
    if badge_style=='yellow':
        bw=d.textlength(badge,font=fb)+48; d.rounded_rectangle((X0,y,X0+bw,y+60),radius=14,fill=(255,204,0)); d.text((X0+24,y+10),badge,font=fb,fill=(30,30,30))
    else:
        e=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(e).text((10,10),badge,font=EM,embedded_color=True); e=e.crop(e.getbbox()).resize((60,60),Image.LANCZOS); L.alpha_composite(e,(X0,y)); bw=60
    d.text((X0+bw+22,y+8),title,font=F(40,800),fill=DK)
    yy=y+92; f=F(32,400)
    for para in lines_txt:
        for ln in wrap(d,para,f,TW):
            d.text((X0,yy),ln,font=f,fill=GR); yy+=46
        yy+=10
    return L
d=ImageDraw.Draw(base)
d.text((X0,80),'Що означає ',font=F(52,800),fill=DK); d.text((X0+d.textlength('Що означає ',font=F(52,800)),80),'на екрані',font=F(52,800),fill=PINK)
B1=block(220,'ЗАМОК AE/AF','yellow','— фіксація',
  ['AE — автоекспозиція (яскравість), AF — автофокус (різкість).',
   'Телефон «запам’ятовує» ці налаштування на нігті й не змінює їх, коли рука рухається — кадр не стрибає.'])
B2=block(560,'☀️','emoji','Сонечко — експозиція',
  ['Регулює яскравість вручну: вгору — світліше, вниз — темніше.',
   'Тягни трохи вниз, щоб блік на покритті не був пересвічений.'])
TIMES=[(0.3,B1),(6.56,B2)]
def ease(x): return 1-(1-x)**3
vf=f'crop=716:1190:50:150,scale={VW}:{VH}:flags=lanczos,fps={FPS}'
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(VW*VH*3)
    if len(buf)<VW*VH*3: break
    t=n/FPS; fr=base.copy(); fr.paste(Image.frombytes('RGB',(VW,VH),buf),(0,0))
    for t0,b in TIMES:
        if t<t0: continue
        e=ease(min(1,(t-t0)/0.45)); bb=b if e>=1 else b.copy()
        if e<1: bb.putalpha(b.getchannel('A').point(lambda v:int(v*e)))
        fr.alpha_composite(bb,(0,int(24*(1-e))))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
