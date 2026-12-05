# Вступний горизонтальний слайд уроку: зліва я говорю на всю висоту, справа з'являються фото результату й підпис
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,FPS=1920,1080,30
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
DK=(45,36,40); PINK=(226,104,160)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(900,1000,520,0.25)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
base=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
VW,VH=650,1080
RX0=VW; RW=W-VW; cx_r=RX0+RW//2
d=ImageDraw.Draw(base)
def ctext(dr,parts,y,f):
    tw=sum(dr.textlength(t,font=f) for t,_ in parts); x=cx_r-tw/2
    for t,c in parts: dr.text((x,y),t,font=f,fill=c); x+=dr.textlength(t,font=f)
ctext(d,[('Схема світла ',DK),('для зйомки манікюру',PINK)],60,F(54,800))
CW,CH,GAP=400,712,44; GY=175; gx=cx_r-(2*CW+GAP)//2
def card(fn):
    im=Image.open(f'{D}/{fn}').convert('RGB'); r=max(CW/im.width,CH/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-CW)//2; y=(im.height-CH)//2; im=im.crop((x,y,x+CW,y+CH)).convert('RGBA')
    m=Image.new('L',(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CH-1),radius=30,fill=255); im.putalpha(m); return im
SH=Image.new('RGBA',(CW+80,CH+80),(0,0,0,0)); m=Image.new('L',(CW+80,CH+80),0); ImageDraw.Draw(m).rounded_rectangle((40,54,40+CW,54+CH),radius=30,fill=80); SH.putalpha(m.filter(ImageFilter.GaussianBlur(20)))
CARDS=[(4.18,card('nigti_1.jpg'),(gx,GY)),(5.42,card('nigti_2.jpg'),(gx+CW+GAP,GY))]
cap=Image.new('RGBA',(W,H),(0,0,0,0)); dc=ImageDraw.Draw(cap)
ctext(dc,[('Без професійних додатків — ',DK),('на звичайну камеру телефону',PINK)],GY+CH+48,F(34,600))
CAP_T=6.64
def ease(x): return 1-(1-x)**3
def fade(img,a):
    if a>=1: return img
    img=img.copy(); img.putalpha(img.getchannel('A').point(lambda v:int(v*a))); return img
vf=f'crop=iw/1.5:ih/1.5:(iw-iw/1.5)*0.45:(ih-ih/1.5)*0.6,scale={VW}:-2:flags=lanczos,crop={VW}:{VH}:0:(ih-{VH})*0.4,fps={FPS}'
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(VW*VH*3)
    if len(buf)<VW*VH*3: break
    t=n/FPS; fr=base.copy(); fr.paste(Image.frombytes('RGB',(VW,VH),buf),(0,0))
    for t0,c,(x,y) in CARDS:
        if t<t0: continue
        e=ease(min(1,(t-t0)/0.4))
        fr.alpha_composite(fade(SH,e),(x-40,y-40+int(30*(1-e))))
        fr.alpha_composite(fade(c,e),(x,y+int(30*(1-e))))
    if t>=CAP_T: fr.alpha_composite(fade(cap,ease(min(1,(t-CAP_T)/0.4))))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
