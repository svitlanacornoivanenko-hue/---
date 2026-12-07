# Обкладинка креативу (варіант 2): я в жакеті + текст унизу у стилі «курсив»
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); W,H=1080,1920
def font(n,s,w): f=ImageFont.truetype(f'{R}/styl/fonts/{n}',s); f.set_variation_by_axes([w]); return f
P=lambda s: font('PlayfairDisplay-Italic%5Bwght%5D.ttf',s,500); M=lambda s,w: font('Montserrat%5Bwght%5D.ttf',s,w)
c=Image.open(f'{R}/montage/urok_slaid/src_oblozhka_urok.png').convert('RGB')
r=max(W/c.width,H/c.height); c=c.resize((round(c.width*r),round(c.height*r)),Image.LANCZOS); x=(c.width-W)//2; y=int((c.height-H)*0.6); c=c.crop((x,y,x+W,y+H))
g=Image.new('L',(1,H)); [g.putpixel((0,yy),int(240*min(1,max(0,(yy-980)/520))**0.9)) for yy in range(H)]
c=Image.composite(Image.new('RGB',(W,H),(20,14,16)),c,g.resize((W,H)))
PINK=(246,150,195); WHITE=(255,255,255)
L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
def center(t,f,y,fill,sp=0):
    tw=sum(d.textlength(ch,font=f) for ch in t)+sp*(len(t)-1); xx=(W-tw)/2
    for ch in t: d.text((xx,y),ch,font=f,fill=fill); xx+=d.textlength(ch,font=f)+sp
center('Безкоштовний урок',P(98),1330,PINK)
center('СХЕМА СВІТЛА',M(66,800),1475,WHITE,12)
d.line(((W-440)/2,1570,(W+440)/2,1570),fill=(255,255,255,200),width=2)
center('для зйомки манікюру на клієнтах',M(32,500),1586,WHITE,2)
sh=L.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.7))
c=Image.composite(Image.new('RGB',(W,H),(0,0,0)),c,sh); c.paste(L,(0,0),L)
c.save(f'{R}/cover/oblozhka_kreatyv_svitlo_2.jpg',quality=95); print('ok')
