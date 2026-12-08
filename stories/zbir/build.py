# Сторі: збір на ендопротезування (текст + місце під стікер-посилання на банку)
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); W,H,SC=1080,1920,2
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
DK=(45,36,40,255); PINK=(214,88,148,255); GR=(105,94,100,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,246])*(1-yy[...,None]/H)+np.array([244,228,235])*(yy[...,None]/H)
img=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def emoji(e,x,y,h):
    ei=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(ei).text((10,10),e,font=EM,embedded_color=True); ei=ei.crop(ei.getbbox()); ei=ei.resize((int(ei.width*h*SC/ei.height),h*SC),Image.LANCZOS); L.alpha_composite(ei,(int(x*SC),int(y*SC)))
def line(y,parts,f,emo=None):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); eh=int(f.size/SC); ew=(eh+16)*SC if emo else 0; x=(W*SC-tw-ew)/2
    for t,c in parts: d.text((x,y*SC),t,font=f,fill=c); x+=d.textlength(t,font=f)
    if emo: emoji(emo,x/SC+16,y+4,eh)
line(300,[('Прошу вашої',DK)],F(70,800)); line(395,[('допомоги',PINK)],F(70,800),'🙏')
line(560,[('Відкрито збір',DK)],F(48,600)); line(625,[('на ендопротезування',DK)],F(48,600))
line(690,[('для ',DK),('Чорноіваненко Лариси',PINK)],F(48,700))
# місце під стікер-посилання
# порожнє місце 860–1060 під стікер-посилання на банку
line(1180,[('Кожна гривня і кожен репост',DK)],F(44,500)); line(1240,[('мають значення',DK)],F(44,500),'🤍')
d.rounded_rectangle((210*SC,1420*SC,870*SC,1540*SC),radius=60*SC,fill=PINK)
f=F(50,800); t='Максимальний репост'; d.text(((W*SC-d.textlength(t,font=f))/2,1450*SC),t,font=f,fill=(255,255,255,255))
img.alpha_composite(L.resize((W,H),Image.LANCZOS)); img.convert('RGB').save(f'{R}/stories/zbir/zbir.jpg',quality=94); print('ok')
