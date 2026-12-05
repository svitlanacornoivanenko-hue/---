# Слайд: зліва я говорю, справа 2 стовпчики фото — лише 2 лампи Tertial | Tertial + безтіньова
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..'); FD=f'{D}/foto_skhemy'
W,H,FPS=1920,1080,30
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
DK=(45,36,40); PINK=(226,104,160); GR=(110,98,104)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(900,1000,520,0.25)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
base=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
VW,VH=650,1080
BW,GX=540,40; TG=16; CW=(BW-TG)//2; CH=400; GY=TG; X1=VW+(W-VW-2*BW-GX)//2; X2=X1+BW+GX; Y0=160
COLS=[(X1,'Лише 2 лампи Tertial',[('fbc13aa9',0.5),('63dd84ce',0.5),('51a438ce',0.44,1.5,0.44),('VID:zebra_2lampy.mov:200:250:4.45',0)],1.0,'глибша картинка',8.3),
      (X2,'Tertial + безтіньова',[('f6f5bdfa',0.45),('688ffb57',0.55),('04c63646',0.45),('VID:zebra_bezt.mov:200:320:3.05',0)],2.6,'світліша картинка',7.1)]
d=ImageDraw.Draw(base)
VIDS={}
def vid_frames(spec):
    _,fn,cx,cy,end=spec.split(':'); w=680; h=int(w*CH/CW)
    raw=subprocess.run(['ffmpeg','-v','error','-t',end,'-i',f'{FD}/{fn}','-vf',f'fps={FPS},crop={w}:{h}:{cx}:{cy},scale={CW}:{CH}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    m=Image.new('L',(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CH-1),radius=24,fill=255)
    out=[]
    for k in range(len(raw)//(CW*CH*3)):
        im=Image.frombytes('RGB',(CW,CH),raw[k*CW*CH*3:(k+1)*CW*CH*3]).convert('RGBA'); im.putalpha(m); out.append(im)
    return out
def card(fn,fy,zoom=1.0,fx=0.5):
    if fn.startswith('VID:'):
        VIDS[fn]=vid_frames(fn); return fn
    im=Image.open(f'{FD}/{fn}.jpg'); r=max(CW/im.width,CH/im.height)*zoom; im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    y=int((im.height-CH)*fy*1.0) if im.height>CH else 0; y=max(0,min(im.height-CH,int(im.height*fy-CH/2)))
    x=max(0,min(im.width-CW,int(im.width*fx-CW/2))); im=im.crop((x,y,x+CW,y+CH)).convert('RGBA')
    m=Image.new('L',(CW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CH-1),radius=24,fill=255); im.putalpha(m); return im
SH=Image.new('RGBA',(CW+60,CH+60),(0,0,0,0)); m=Image.new('L',(CW+60,CH+60),0); ImageDraw.Draw(m).rounded_rectangle((30,40,30+CW,40+CH),radius=24,fill=70); SH.putalpha(m.filter(ImageFilter.GaussianBlur(16)))
items=[]; tags=[]
for x,title,photos,t0,tag,tt in COLS:
    f=F(36,800); tw=d.textlength(title,font=f); d.text((x+(BW-tw)/2,70),title,font=f,fill=PINK if 'безтіньова' in title else DK)
    d.line((x+BW/2-60,128,x+BW/2+60,128),fill=PINK,width=3)
    for i,ph in enumerate(photos): items.append((t0+0.3*i,card(*ph),(x+(i%2)*(CW+TG),Y0+(i//2)*(CH+GY))))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L); f2=F(28,600); tw=dl.textlength(tag,font=f2)
    ty=Y0+2*(CH+GY)+12; dl.rounded_rectangle((x+(BW-tw)/2-22,ty,x+(BW+tw)/2+22,ty+48),radius=24,fill=(255,255,255,235)); dl.text((x+(BW-tw)/2,ty+6),tag,font=f2,fill=GR)
    tags.append((tt,L))
def ease(x): return 1-(1-x)**3
def fade(img,a):
    if a>=1: return img
    img=img.copy(); img.putalpha(img.getchannel('A').point(lambda v:int(v*a))); return img
vf=f'crop=iw/1.5:ih/1.5:(iw-iw/1.5)*0.45:(ih-ih/1.5)*0.55,scale={VW}:{VH}:flags=lanczos,fps={FPS}'
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(VW*VH*3)
    if len(buf)<VW*VH*3: break
    t=n/FPS; fr=base.copy(); fr.paste(Image.frombytes('RGB',(VW,VH),buf),(0,0))
    for t0,c,(x,y) in items:
        if t<t0: continue
        e=ease(min(1,(t-t0)/0.4)); dy=int(24*(1-e))
        if isinstance(c,str): fl=VIDS[c]; c=fl[int((t-t0)*FPS)%len(fl)]
        fr.alpha_composite(fade(SH,e),(x-30,y-30+dy)); fr.alpha_composite(fade(c,e),(x,y+dy))
    for tt,L in tags:
        if t>=tt: fr.alpha_composite(fade(L,ease(min(1,(t-tt)/0.4))))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
