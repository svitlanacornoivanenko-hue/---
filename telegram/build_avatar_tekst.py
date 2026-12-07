# Аватарка Telegram-каналу: однотонний фон + назва уроку (усе в межах кружечка)
import os
from PIL import Image, ImageDraw, ImageFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); S=1280
def font(n,s,w): f=ImageFont.truetype(f'{R}/styl/fonts/{n}',s); f.set_variation_by_axes([w]); return f
P=lambda s: font('PlayfairDisplay-Italic%5Bwght%5D.ttf',s,500); M=lambda s,w: font('Montserrat%5Bwght%5D.ttf',s,w)
for name,bgc,c1,c2,c3 in [('avatar_tekst',(247,232,238),(222,96,156),(45,36,40),(120,104,110)),
                          ('avatar_tekst_temnyi',(45,36,40),(246,168,202),(255,255,255),(210,196,202))]:
    im=Image.new('RGB',(S,S),bgc); d=ImageDraw.Draw(im)
    def center(t,f,y,fill,sp=0):
        tw=sum(d.textlength(ch,font=f) for ch in t)+sp*(len(t)-1); x=(S-tw)/2
        for ch in t: d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp
    center('Схема',P(210),290,c1); center('світла',P(210),500,c1)
    center('ДЛЯ ЗЙОМКИ',M(58,800),770,c2,10); center('МАНІКЮРУ',M(58,800),845,c2,10)
    d.line((S/2-110,950,S/2+110,950),fill=c1,width=4)
    im.save(f'{R}/telegram/{name}.jpg',quality=95)
    c=im.resize((640,640),Image.LANCZOS); mk=Image.new('L',(640,640),0); ImageDraw.Draw(mk).ellipse((0,0,639,639),fill=255)
    pv=Image.new('RGB',(640,640),(255,255,255)); pv.paste(c,(0,0),mk); pv.save(f'{R}/telegram/{name}_preview_kolo.png')
print('ok')
