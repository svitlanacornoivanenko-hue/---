# Горизонтальний слайд до уроку: зліва я говорю, справа по черзі з'являються фото обладнання
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,FPS=1920,1080,30
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
DK=(45,36,40); PINK=(226,104,160)
# фон: світлий пудровий градієнт
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(900,1000,520,0.25)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
BG=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
# відео-картка зліва
VH=1000; VW=int(1080*VH/1920); VX,VY=60,40
vmask=Image.new('L',(VW,VH),0); ImageDraw.Draw(vmask).rounded_rectangle((0,0,VW-1,VH-1),radius=36,fill=255)
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((VX,VY+14,VX+VW,VY+VH+14),radius=36,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(24))
base=Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),BG,sh)
# заголовок
d=ImageDraw.Draw(base); x0=VX+VW+70
d.text((x0,60),'Що знадобиться',font=F(56,800),fill=DK); tw=d.textlength('Що знадобиться ',font=F(56,800))
d.text((x0+tw,60),'для зйомки',font=F(56,800),fill=PINK)
# картки
ITEMS=[(1.82,'a649b3f6.jpg','2 лампи Tertial'),(3.06,'26d4217d.jpg','Безтіньова лампа'),(6.82,'c6075951.jpg','Штатив підлоговий'),
       (7.66,'8c5bbb64.jpg','Штатив настільний'),(8.86,'f15a8a68.jpg','Фон на стіл'),(12.0,'5fc4e75b.jpg','Білий або теплий нейтральний')]
GX=x0; GY=170; CW,CH,GAP=380,410,24
def card(fn,label):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); m=Image.new('L',(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CH-1),radius=28,fill=255)
    w=Image.new('RGBA',(CW,CH),(255,255,255,255)); im=Image.open(f'{D}/{fn}').convert('RGB')
    box=(CW-40,CH-120); im.thumbnail(box,Image.LANCZOS); w.paste(im,((CW-im.width)//2,20+(box[1]-im.height)//2))
    dd=ImageDraw.Draw(w); f=F(28,700); words=label.split(); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if dd.textlength(t,font=f)>CW-40 and cur: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur); y=CH-90+(1 if len(lines)>1 else 18)
    for ln in lines: dd.text(((CW-dd.textlength(ln,font=f))/2,y),ln,font=f,fill=DK); y+=36
    c.paste(w,(0,0),m); return c
CARDS=[(t,card(fn,lb),(GX+(i%3)*(CW+GAP),GY+(i//3)*(CH+GAP))) for i,(t,fn,lb) in enumerate(ITEMS)]
def shadow_for(cw,ch):
    s=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); m=Image.new('L',(cw+80,ch+80),0); ImageDraw.Draw(m).rounded_rectangle((40,52,40+cw,52+ch),radius=28,fill=70)
    s.putalpha(m.filter(ImageFilter.GaussianBlur(18))); return s
SH=shadow_for(CW,CH)
def ease(x): return 1-(1-x)**3
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',f'crop=iw/1.3:ih/1.3:(iw-iw/1.3)*0.42:(ih-ih/1.3)*0.3,scale={VW}:{VH}:flags=lanczos,fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(VW*VH*3)
    if len(buf)<VW*VH*3: break
    t=n/FPS; fr=base.copy()
    fr.paste(Image.frombytes('RGB',(VW,VH),buf),(VX,VY),vmask)
    for t0,c,(x,y) in CARDS:
        if t<t0: continue
        k=min(1,(t-t0)/0.35); e=ease(k); s=0.85+0.15*e
        cw,ch=int(CW*s),int(CH*s); cc=c.resize((cw,ch),Image.LANCZOS) if s<1 else c
        a=int(255*e)
        if a<255: cc=cc.copy(); cc.putalpha(cc.getchannel('A').point(lambda v:v*a//255))
        cx,cy=x+(CW-cw)//2,y+(CH-ch)//2+int(20*(1-e))
        if k>=1: fr.alpha_composite(SH,(x-40,y-40))
        fr.alpha_composite(cc,(cx,cy))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
