# Підводка до креативу: «найбільша помилка — світло» + «якщо в тебе так / а хочеш так»
import sys, os, numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageFont
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/pomylka_svitlo'; W,H,SC=1080,1920,2
def fit(p,fy=0.5):
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); x=(im.width-W)//2; y=int((im.height-H)*fy)
    return im.crop((x,y,x+W,y+H)).convert('RGBA')
def put(im,lines,y,shade=110,bsz=58,rsz=46):
    fn=f'{D}/_ov.png'; ovtext.render(lines,y,fn,shade=shade,bsz=bsz,rsz=rsz); im.alpha_composite(Image.open(fn)); os.remove(fn); return im
# 1
im=fit(f'{D}/src_ya.jpg',0.5)
im=put(im,[(1,'Найбільша помилка,',None),(1,'яку допускають майстри,',None),(1,'коли знімають свої роботи —',None)],170,shade=100,bsz=52)
im=put(im,[(1,'неправильно',None),(1,'виставлене світло','💡')],1450,shade=175,bsz=68)
im.convert('RGB').save(f'{D}/1.jpg',quality=94)
# 2
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
DK=(45,36,40,255); PINK=(226,104,160,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-yy[...,None]/H)+np.array([246,228,235])*(yy[...,None]/H)
for cx,cy,rad,a in [(950,250,520,0.35),(100,1700,560,0.3)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
im=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
PW,PH=470,620
def photo(p,X,Y,fy=0.5):
    ph=Image.open(p).convert('RGB'); r=max(PW/ph.width,PH/ph.height); ph=ph.resize((round(ph.width*r),round(ph.height*r)),Image.LANCZOS)
    x=(ph.width-PW)//2; y=int((ph.height-PH)*fy); ph=ph.crop((x,y,x+PW,y+PH)).convert('RGBA')
    m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW-1,PH-1),radius=34,fill=255); ph.putalpha(m)
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).rounded_rectangle((X,Y+16,X+PW,Y+PH+16),radius=34,fill=110); s=s.filter(ImageFilter.GaussianBlur(24))
    k=Image.new('RGBA',(W,H),(0,0,0,255)); k.putalpha(s); im.alpha_composite(k); im.alpha_composite(ph,(X,Y))
PX=W-PW-70; Y1,Y2=230,960
photo(f'{D}/src_pohano.jpg',PX,Y1,0.4); photo(f'{D}/src_dobre.jpg',PX,Y2,0.42)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def emoji(e,x,y,h):
    ei=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(ei).text((10,10),e,font=EM,embedded_color=True); ei=ei.crop(ei.getbbox()); ei=ei.resize((int(ei.width*h*SC/ei.height),h*SC),Image.LANCZOS); L.alpha_composite(ei,(int(x*SC),int(y*SC)))
def block(y,l1,l2,col):
    d.text((70*SC,y*SC),l1,font=F(50,500),fill=DK); d.text((70*SC,(y+66)*SC),l2,font=F(58,800),fill=col); emoji('➡️',70,y+150,70)
block(Y1+PH//2-130,'Якщо в тебе','виходить так',DK)
block(Y2+PH//2-130,'а ти хочеш','так',PINK)
t1='Наступна сторі'; t2='саме для тебе'
f=F(60,800); d.text(((W*SC-d.textlength(t1,font=f))/2,1660*SC),t1,font=f,fill=DK)
w2=d.textlength(t2,font=f)+80*SC; x2=(W*SC-w2)/2; d.text((x2,1740*SC),t2,font=f,fill=PINK); emoji('👇',(x2+d.textlength(t2,font=f))/SC+14,1745,62)
im.alpha_composite(L.resize((W,H),Image.LANCZOS)); im.convert('RGB').save(f'{D}/2.jpg',quality=94); print('ok')
