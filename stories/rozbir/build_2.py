import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R=sys.argv[1]; D=f'{R}/stories/rozbir'
W,H=1080,1920; SC=2
DK=(40,32,34); PINK=(236,120,170)
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def F(s,wt):
    f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([wt]); return f
bg=Image.new('RGB',(W,H),(246,241,241))
cards=[]
cw=495; gap=26; x0=(W-2*cw-gap)//2; y0=530
for i,fn in enumerate(['src_liva.jpg','src_prava.png']):
    im=Image.open(f'{D}/{fn}').convert('RGB'); h=int(im.height*cw/im.width); im=im.resize((cw,h),Image.LANCZOS)
    cards.append(im)
ch=min(c.height for c in cards)
for i,im in enumerate(cards):
    im=im.crop((0,0,cw,ch)); x=x0+i*(cw+gap)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x,y0+14,x+cw,y0+ch+14),radius=34,fill=90); sh=sh.filter(ImageFilter.GaussianBlur(24))
    bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=34,fill=255); bg.paste(im,(x,y0),m)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def line(parts,y,f,emo=None):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); ew=(f.size+20) if emo else 0; x=(W*SC-tw-ew)/2
    for t,c in parts: d.text((x,y*SC),t,font=f,fill=c); x+=d.textlength(t,font=f)
    if emo:
        e=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(e).text((10,10),emo,font=EM,embedded_color=True); e=e.crop(e.getbbox()); hh=int(f.size*1.0); e=e.resize((int(e.width*hh/e.height),hh),Image.LANCZOS); L.alpha_composite(e,(int(x+12*SC),int(y*SC+4*SC)))
b=F(56,700); r=F(42,400)
line([('Як думаєш, до якого майстра',DK)],200,b)
line([('клієнтка запишеться?',PINK)],276,b,'🤔')
line([('Обирають ту сторінку, де можна побачити',DK)],370,r)
line([('не лише нігті, а ',DK),('дещо більше…',PINK)],426,r)
bg.paste(L.resize((W,H),Image.LANCZOS),(0,0),L.resize((W,H),Image.LANCZOS))
bg.save(f'{D}/2.jpg',quality=94); print(ch)
