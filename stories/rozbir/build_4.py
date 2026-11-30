# 4 сторі: світлий пудрово-рожевий фон у моєму стилі, темний текст + рожеві акценти
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R=sys.argv[1]; D=f'{R}/stories/rozbir'
W,H=1080,1920; SC=2
DK=(40,32,34); PINK=(206,74,138)
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def F(s,wt):
    f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([wt]); return f
from PIL import ImageOps
U='/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'
src=ImageOps.exif_transpose(Image.open(f'{U}/0036fad9-image.jpg')).convert('RGB')
r=max(W/src.width,H/src.height); src=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS)
x=(src.width-W)//2; y=(src.height-H)//2; src=src.crop((x,y,x+W,y+H))
bg=src.filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(250,244,245)),0.5)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def line(parts,y,f,emo=None,x=None):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); ew=(f.size+20) if emo else 0
    xx_=(W*SC-tw-ew)/2 if x is None else x*SC
    for t,c in parts: d.text((xx_,y*SC),t,font=f,fill=c); xx_+=d.textlength(t,font=f)
    if emo:
        e=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(e).text((10,10),emo,font=EM,embedded_color=True); e=e.crop(e.getbbox()); hh=int(f.size*1.0); e=e.resize((int(e.width*hh/e.height),hh),Image.LANCZOS); L.alpha_composite(e,(int(xx_+12*SC),int(y*SC+4*SC)))
b=F(62,700); r=F(46,400); b2=F(58,700)
line([('Що розберу:',DK)],520,b)
items=['шапку профілю й опис','аватарку та актуальні','стрічку: фото, відео, обкладинки','що змінити вже сьогодні']
wmax=max(d.textlength('•  '+t,font=r) for t in items)/SC; x0=(W-wmax)/2
for i,t in enumerate(items): line([('•  ',PINK),(t,DK)],640+i*64,r,x=x0)
line([('Пиши ',DK),('«РОЗБІР»',PINK),(' у дірект',DK)],1010,b2)
line([('Беру лише ',DK),('перших 3',PINK)],1098,r,'💌')
Lr=L.resize((W,H),Image.LANCZOS); bg.paste(Lr,(0,0),Lr)
bg.save(f'{D}/4.jpg',quality=94); print('ok')
