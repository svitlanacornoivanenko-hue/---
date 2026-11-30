import sys
exec(open(sys.argv[1]+'/dd.py').read().split('# 1\n')[0])
from PIL import Image, ImageDraw, ImageFilter
U='/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'
OUT=f'{R}/stories/dvi_skhemy'
def sv(im,n): im.save(f'{OUT}/{n}.jpg',quality=94)
def shade_box(im,y0,y1,fill):
    g=Image.new('L',(W,H),0); ImageDraw.Draw(g).rounded_rectangle((60,y0-60,1020,y1+50),radius=120,fill=fill); g=g.filter(ImageFilter.GaussianBlur(60))
    return Image.composite(Image.new('RGB',(W,H),(22,17,15)),im,g)
def block(im,y,lines,fill):
    if fill: im=shade_box(im,y,y+sum(76 if b else 62 for b,_,_ in lines),fill)
    for b,t,e in lines:
        im,y=tx(im,y,t if b else '','' if b else t,e,cx=540,mw=1000,align='c',shade=0); y-=8
    return im
BOLD=F(58,700); REG=F(47,400)
# 1
OUT=f'{R}/stories/rozbir'
BOLD=F(54,700); REG=F(45,400)
# 1
im=block(fit(f'{U}/a1161bef-image.jpg'),165,[(1,'Дівчат, відкрию вам секрет —',None),(1,'*«сарафанне радіо»*',None),(1,'більше не працює, як раніше',None)],110); im=block(im,1460,[(0,'Сьогодні клієнтки обирають очима:',None),(0,'спочатку сторінка, а потім запис','👀')],120); sv(im,1)
# 3
BOLD=F(54,700); REG=F(44,400)
im=block(fit(f'{U}/dddc4e07-image.jpg'),150,[(1,'Хочеш, щоб твоя сторінка',None),(1,'*приводила клієнток*?',None),(0,'Зроблю безкоштовний розбір сторінок',None),(0,'для перших 3 майстрів — прямо тут','✨')],120); sv(im,3)
# 4 blurred
import numpy as np
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.45)/H)**2)
v=np.clip(58-40*d,30,60); bg=Image.fromarray(np.dstack([v,v,v*1.04]).astype(np.uint8))
BOLD=F(60,700); REG=F(47,400)
im=block(bg,520,[(1,'Що розберу:',None)],0)
y=650
for t in ['•  шапку профілю й опис','•  аватарку та актуальні','•  стрічку: фото, відео, обкладинки','•  що змінити вже сьогодні']:
    im,y=tx(im,y,'',t,None,cx=150,mw=1000,align='l',shade=0); y-=8
im=block(im,1020,[(1,'Пиши *«РОЗБІР»* у дірект',None)],0)
im=block(im,1110,[(0,'Беру лише *перших 3*','💌')],0)
sv(im,4); print('ok')
