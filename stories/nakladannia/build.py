# Підводка до рілс «Як додати себе у своє відео» (3 сторі)
import sys, os
from PIL import Image, ImageOps, ImageFilter, ImageDraw
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/nakladannia'; W,H=1080,1920
def fit(p,fx=0.5):
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); x=int((im.width-W)*fx); y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H))
def put(im,lines,y,shade=110,bsz=56,rsz=46):
    fn=f'{D}/_ov.png'; ovtext.render(lines,y,fn,shade=shade,bsz=bsz,rsz=rsz); im=im.convert('RGBA'); im.alpha_composite(Image.open(fn)); os.remove(fn); return im
def card_story(src,w,y0,dark=0.3):
    cv=Image.open(src).convert('RGB')
    bg=fit(src).filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),dark)
    h=int(cv.height*w/cv.width); card=cv.resize((w,h),Image.LANCZOS); x0=(W-w)//2
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),radius=40,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
    bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=40,fill=255); bg.paste(card,(x0,y0),m); return bg
# 1 — два скріни результату + запитання (місце під опитування внизу)
bg=fit(f'{D}/src_rezultat.png').filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),0.3)
cw=470; gap=30; x0=(W-2*cw-gap)//2; y0=500
cards=[Image.open(f'{D}/{n}').convert('RGB') for n in ('src_rezultat.png','src_rezultat2.jpg')]
cards=[c.resize((cw,int(c.height*cw/c.width)),Image.LANCZOS) for c in cards]; ch=min(c.height for c in cards)
for i,c in enumerate(cards):
    c=c.crop((0,(c.height-ch)//2,cw,(c.height-ch)//2+ch)); x=x0+i*(cw+gap)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x,y0+14,x+cw,y0+ch+14),radius=34,fill=140); sh=sh.filter(ImageFilter.GaussianBlur(26))
    bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=34,fill=255); bg.paste(c,(x,y0),m)
im=put(bg,[(1,'Як думаєте, скільки часу',None),(1,'я витратила на *монтаж*',None),(1,'свого силуету на інше відео?','🤔')],190,shade=0,bsz=54)
im.convert('RGB').save(f'{D}/1.jpg',quality=94)
# 2 — фото в дзеркалі
im=fit(f'{D}/src_2.jpg')
im=put(im,[(1,'А що, якщо я скажу,',None),(1,'що це можна зробити',None),(1,'*за хвилину, а то й менше*?',None)],120,shade=130,bsz=52)
im=put(im,[(0,'Хочеш, і тебе навчу?','🤍')],1620,shade=140,rsz=50)
im.convert('RGB').save(f'{D}/2.jpg',quality=94)
# 3 — обкладинка рілс
im=card_story(f'{R}/cover/oblozhka_nakladannia.jpg',640,620)
im=put(im,[(1,'Обов’язково зберігай і пробуй',None),(0,'Саме зараз такі відео в тренді —',None),(0,'тож *будь у тренді*','😉'),(0,'Покроково показала в рілс','👇')],190,shade=0,bsz=54)
im.convert('RGB').save(f'{D}/3.jpg',quality=94); print('ok')
