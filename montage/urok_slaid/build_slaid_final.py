# Фінальний слайд уроку: зліва я, справа «Збережи урок» зі значком збереження, далі обкладинка курсу VISUAL LAB
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,FPS,SC=1920,1080,30,2
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
DK=(45,36,40,255); PINK=(226,104,160,255); GR=(110,98,104,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(900,1000,520,0.25)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
base=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
VW,VH=650,1080; CX=VW+(W-VW)//2
def ctext(d,y,parts,f):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); x=CX*SC-tw/2
    for t,c in parts: d.text((x,y*SC),t,font=f,fill=c); x+=d.textlength(t,font=f)
def finish(L):
    a=L.split()[3]; sh=a.filter(ImageFilter.GaussianBlur(14*SC)).point(lambda v:int(v*0.25))
    o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L); return o.resize((W,H),Image.LANCZOS)
# блок 1: збережи
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
r=150; cy=360; d.ellipse(((CX-r)*SC,(cy-r)*SC,(CX+r)*SC,(cy+r)*SC),fill=PINK)
bw,bh=120,160; x0,y0=CX-bw/2,cy-bh/2-6
d.line([(x0*SC,(y0+bh)*SC),(x0*SC,y0*SC),((x0+bw)*SC,y0*SC),((x0+bw)*SC,(y0+bh)*SC),(CX*SC,(y0+bh-46)*SC),(x0*SC,(y0+bh)*SC)],fill=(255,255,255,255),width=14*SC,joint='curve')
ctext(d,580,[('Збережи ',DK),('урок',PINK)],F(76,800))
ctext(d,690,[('щоб повернутися до нього',GR)],F(38,500)); ctext(d,742,[('перед зйомкою',GR)],F(38,500))
B1=finish(L)
# блок 2: курс
cov=Image.open(f'{R}/karusel_visual_lab/01.jpg').convert('RGBA'); ch=700; cw=int(cov.width*ch/cov.height); cov=cov.resize((cw,ch),Image.LANCZOS)
m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=34,fill=255); cov.putalpha(m)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
ctext(d,60,[('Чекаю тебе на курсі',DK)],F(46,800))
CXC=VW+60+cw//2; TX=VW+60+cw+60; cy0=190
def tl(y,t,f,c): d.text((TX*SC,y*SC),t,font=f,fill=c)
def dot(y): d.ellipse(((TX)*SC,(y+14)*SC,(TX+16)*SC,(y+30)*SC),fill=PINK)
y=250
dot(y); d.text(((TX+32)*SC,y*SC),'Офлайн-курс',font=F(38,800),fill=DK); d.text(((TX+32)*SC,(y+50)*SC),'у Кропивницькому',font=F(32,500),fill=GR)
y=410
dot(y); d.text(((TX+32)*SC,y*SC),'Онлайн-курс',font=F(38,800),fill=DK); d.text(((TX+32)*SC,(y+50)*SC),'відкрито попередній запис',font=F(32,500),fill=GR)
y=590
d.rounded_rectangle((TX*SC,y*SC,(TX+470)*SC,(y+120)*SC),radius=30*SC,fill=PINK)
d.text(((TX+32)*SC,(y+18)*SC),'Старт курсу',font=F(28,600),fill=(255,255,255,255)); d.text(((TX+32)*SC,(y+56)*SC),'лютий 2027',font=F(40,800),fill=(255,255,255,255))
B2=finish(L); sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((CXC-cw//2,cy0+18,CXC+cw//2,cy0+ch+18),radius=34,fill=110)
SHD=Image.new('RGBA',(W,H),(0,0,0,255)); SHD.putalpha(sh.filter(ImageFilter.GaussianBlur(26)))
B2c=Image.new('RGBA',(W,H),(0,0,0,0)); B2c.alpha_composite(SHD); B2c.alpha_composite(cov,(CXC-cw//2,cy0)); B2c.alpha_composite(B2)
T_SAVE=0.6; T_SWAP=4.0
def ease(x): return 1-(1-x)**3
def fade(img,a):
    if a>=1: return img
    img=img.copy(); img.putalpha(img.getchannel('A').point(lambda v:int(v*a))); return img
vf=f'crop=iw/1.6:ih/1.6:(iw-iw/1.6)*0.47:(ih-ih/1.6)*0.55,scale={VW}:{VH}:flags=lanczos,fps={FPS}'
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(VW*VH*3)
    if len(buf)<VW*VH*3: break
    t=n/FPS; fr=base.copy(); fr.paste(Image.frombytes('RGB',(VW,VH),buf),(0,0))
    if T_SAVE<=t<T_SWAP+0.4:
        a=ease(min(1,(t-T_SAVE)/0.45)); a*= 1 if t<T_SWAP else max(0,1-(t-T_SWAP)/0.4)
        s=0.85+0.15*ease(min(1,(t-T_SAVE)/0.45)); 
        fr.alpha_composite(fade(B1,a),(0,int(20*(1-a))))
    if t>=T_SWAP+0.2:
        a=ease(min(1,(t-T_SWAP-0.2)/0.5)); fr.alpha_composite(fade(B2c,a),(0,int(30*(1-a))))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
