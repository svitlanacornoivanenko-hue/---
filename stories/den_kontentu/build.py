# Сторітел «День контенту» (3 сторі)
import sys, os
from PIL import Image, ImageOps
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/den_kontentu'; W,H=1080,1920
def fit(p):
    im=Image.open(p).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); x=(im.width-W)//2; y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H)).convert('RGBA')
def put(im,lines,y,shade=110,bsz=52,rsz=44):
    fn=f'{D}/_ov.png'; ovtext.render(lines,y,fn,shade=shade,bsz=bsz,rsz=rsz); im.alpha_composite(Image.open(fn)); os.remove(fn); return im
im=put(fit(f'{D}/src_1.jpg'),[(1,'Чи то подорослішала,',None),(1,'чи то нарешті знайшла',None),(1,'*нормальну шапку*',None),(0,'Але тепер моїй голові тепло','😅')],1330,shade=120)
im.convert('RGB').save(f'{D}/1.jpg',quality=94)
im=put(fit(f'{D}/src_2.jpg'),[(1,'Сьогодні був *день контенту*',None),(0,'Знімала для вас дещо дуже круте,',None),(0,'але поки показати не можу','🤫')],190,shade=140)
im.convert('RGB').save(f'{D}/2.jpg',quality=94)
from PIL import ImageFilter, ImageDraw
cv=Image.open(f'{D}/src_3.jpg').convert('RGB')
bg=fit(f'{D}/src_3.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),0.3)
w=700; h=int(cv.height*w/cv.width); card=cv.resize((w,h),Image.LANCZOS); x0=(W-w)//2; y0=520
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),radius=40,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=40,fill=255); bg.paste(card,(x0,y0),m)
im=put(bg.convert('RGBA'),[(1,'Зате можу показати',None),(1,'*новенький МК*','👇')],230,shade=0,bsz=58)
im.convert('RGB').save(f'{D}/3.jpg',quality=94); print('ok')
