# Обкладинка креативу «Безкоштовний урок по світлу» — стиль «курсив», текст унизу
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=sys.argv[1]; W,H=1080,1920
def font(name,s,w): f=ImageFont.truetype(f'{R}/styl/fonts/{name}',s); f.set_variation_by_axes([w]); return f
P=lambda s: font('PlayfairDisplay-Italic%5Bwght%5D.ttf',s,500); M=lambda s,w: font('Montserrat%5Bwght%5D.ttf',s,w)
c=Image.open(f'{R}/cover/src_kreatyv_svitlo_3.png').convert('RGB')
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(225*max(0,(y-1050)/870)**0.8)) for y in range(H)]
c=Image.composite(Image.new('RGB',(W,H),(14,15,18)),c,g.resize((W,H)))
PINK=(244,140,190); WHITE=(255,255,255)
L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
def center(t,f,y,fill,sp=0):
    tw=sum(d.textlength(ch,font=f) for ch in t)+sp*(len(t)-1); x=(W-tw)/2
    for ch in t: d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp
center('Безкоштовний урок',P(100),1360,PINK)
center('СХЕМА СВІТЛА',M(62,800),1505,WHITE,12)
d.line(((W-440)/2,1597,(W+440)/2,1597),fill=(255,255,255,200),width=2)
center('для зйомки манікюру на клієнтах',M(32,500),1612,WHITE,2)
sh=L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.7))
c=Image.composite(Image.new('RGB',(W,H),(0,0,0)),c,sh); c.paste(L,(0,0),L)
c.save(f'{R}/cover/oblozhka_kreatyv_svitlo_3.jpg',quality=95); print('ok')
