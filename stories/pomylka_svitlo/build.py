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
im=Image.new('RGBA',(W,H),(246,241,241,255))  # рівний світлий фон, як у сторі з розбором сторінок

PW,PH=600,640
def photo(p,X,Y,fy=0.5):
    ph=Image.open(p).convert('RGB'); r=max(PW/ph.width,PH/ph.height); ph=ph.resize((round(ph.width*r),round(ph.height*r)),Image.LANCZOS)
    x=(ph.width-PW)//2; y=int((ph.height-PH)*fy); ph=ph.crop((x,y,x+PW,y+PH)).convert('RGBA')
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).rectangle((X,Y+14,X+PW,Y+PH+14),fill=110); s=s.filter(ImageFilter.GaussianBlur(24))
    k=Image.new('RGBA',(W,H),(0,0,0,255)); k.putalpha(s); im.alpha_composite(k); im.alpha_composite(ph,(X,Y))
PX=(W-PW)//2; Y1,Y2=230,1000
photo(f'{D}/src_pohano.jpg',PX,Y1,0.25); photo(f'{D}/src_dobre.jpg',PX,Y2,0.4)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def emoji(e,x,y,h):
    ei=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(ei).text((10,10),e,font=EM,embedded_color=True); ei=ei.crop(ei.getbbox()); ei=ei.resize((int(ei.width*h*SC/ei.height),h*SC),Image.LANCZOS); L.alpha_composite(ei,(int(x*SC),int(y*SC)))
def cline(y,parts,f,emo=None):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); ew=(f.size*1.1+14*SC) if emo else 0; x=(W*SC-tw-ew)/2
    for t,c in parts: d.text((x,y*SC),t,font=f,fill=c); x+=d.textlength(t,font=f)
    if emo: emoji(emo,x/SC+14,y+4,int(f.size/SC))
cline(Y1-90,[('Якщо в тебе виходить так',DK)],F(50,700),'👇')
cline(Y2-90,[('а ти хочеш ',DK),('так',PINK)],F(50,700),'👇')
cline(1720,[('Наступна сторі ',DK),('саме для тебе',PINK)],F(52,800),'➡️')
im.alpha_composite(L.resize((W,H),Image.LANCZOS)); im.convert('RGB').save(f'{D}/2.jpg',quality=94); print('ok')
# 3 — «репост» креативу з обкладинкою + умови
cv=Image.open(f'{R}/cover/oblozhka_kreatyv_svitlo_3.jpg').convert('RGB')
bg=cv.filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),0.32)
w=600; h=int(cv.height*w/cv.width); card=cv.resize((w,h),Image.LANCZOS); x0=(W-w)//2; y0=400
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),radius=40,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=40,fill=255); bg.paste(card,(x0,y0),m)
im3=put(bg.convert('RGBA'),[(1,'Забирай *безкоштовний урок*','🎁')],230,shade=0,bsz=56)
im3=put(im3,[(0,'Підпишись · зроби репост',None),(0,'і напиши в коментарях «СВІТЛО»','💌')],1500,shade=0,rsz=44)
im3.convert('RGB').save(f'{D}/3.jpg',quality=94); print('ok3')
