# Обкладинка уроку (горизонтальна 1920×1080) у стилі «курсив»
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..'); W,H,SC=1920,1080,2
def M(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
def P(s): f=ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([500]); return f
DK=(45,36,40,255); PINK=(232,112,168,255); GR=(110,98,104,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1750,120,520,0.4),(1100,1050,560,0.3)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
img=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
LW=780
me=Image.open(f'{D}/src_oblozhka_urok.png').convert('RGB'); sw=int(me.width/1.35); sh=int(sw*H/LW)
x0=int((me.width-sw)*0.47); y0=int((me.height-sh)*0.35); me=me.crop((x0,y0,x0+sw,y0+sh)).resize((LW,H),Image.LANCZOS)
# м'який перехід праворуч
mask=Image.new('L',(LW,H),255); md=ImageDraw.Draw(mask)
for i in range(120): md.line((LW-120+i,0,LW-120+i,H),fill=int(255*(1-i/120)))
img.paste(me,(0,0),mask)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
TX=880
def sp(t,f,y,fill,spc):
    x=TX*SC
    for ch in t: d.text((x,y*SC),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+spc*SC
    return x/SC
d.text((TX*SC,120*SC),'безкоштовний урок',font=M(30,600),fill=GR)
d.text((TX*SC,165*SC),'Схема світла',font=P(132),fill=PINK)
end=sp('ДЛЯ ЗЙОМКИ МАНІКЮРУ',M(52,800),345,DK,8)
d.line((TX*SC,435*SC,(TX+300)*SC,435*SC),fill=PINK,width=3*SC)
d.text((TX*SC,460*SC),'на звичайну камеру телефону —',font=M(32,500),fill=GR); d.text((TX*SC,505*SC),'без професійних додатків',font=M(32,500),fill=GR)
a=L.split()[3]; shd=a.filter(ImageFilter.GaussianBlur(10*SC)).point(lambda v:int(v*0.15))
o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(255,255,255,255)); k.putalpha(shd); o.alpha_composite(k); o.alpha_composite(L)
img.alpha_composite(o.resize((W,H),Image.LANCZOS))
# фото нігтів
cw,ch=300,400
for i,fn in enumerate(['foto_skhemy/04c63646.jpg','foto_skhemy/688ffb57.jpg','foto_skhemy/fbc13aa9.jpg']):
    p=os.path.join(D,fn); im=Image.open(p).convert('RGB'); r=max(cw/im.width,ch/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-cw)//2; y=max(0,min(im.height-ch,int(im.height*0.45-ch/2))); im=im.crop((x,y,x+cw,y+ch)).convert('RGBA')
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=26,fill=255); im.putalpha(m)
    X=TX+i*(cw+26); Y=600
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).rounded_rectangle((X,Y+14,X+cw,Y+ch+14),radius=26,fill=90); s=s.filter(ImageFilter.GaussianBlur(20))
    k=Image.new('RGBA',(W,H),(0,0,0,255)); k.putalpha(s); img.alpha_composite(k); img.alpha_composite(im,(X,Y))
img.convert('RGB').save(f'{D}/oblozhka_urok.jpg',quality=95); print('ok')
