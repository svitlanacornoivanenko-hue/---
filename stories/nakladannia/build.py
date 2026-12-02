# Підводка до рілс «Як додати себе у своє відео» (3 сторі)
import sys, os
from PIL import Image, ImageOps, ImageFilter, ImageDraw
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/nakladannia'; W,H=1080,1920
def fit(p,fx=0.5):
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); x=int((im.width-W)*fx); y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H)).convert('RGBA')
def put(im,lines,y,shade=110,bsz=58,rsz=46):
    fn=f'{D}/_ov.png'; ovtext.render(lines,y,fn,shade=shade,bsz=bsz,rsz=rsz); im.alpha_composite(Image.open(fn)); os.remove(fn); return im
# 1 — кадр з відео з прикладом у кутку
im=fit(f'{R}/cover/src_nakladannia.png')
im=put(im,[(1,'Бачила відео, де майстер',None),(1,'*говорить у кутку*,',None),(1,'а на фоні — процес?',None),(0,'Виглядає як справжній блог','👀')],1470)
im.convert('RGB').save(f'{D}/1.jpg',quality=94)
# 2 — нігті
im=fit(f'{R}/stories/rozbir/src_5.png')
im=put(im,[(1,'Так клієнтка бачить',None),(1,'і твою роботу, *і тебе*',None),(0,'А майстру з обличчям',None),(0,'довіряють набагато більше','🤍')],1240,shade=150)
im.convert('RGB').save(f'{D}/2.jpg',quality=94)
# 3 — обкладинка рілс на розмитому фоні
cv=Image.open(f'{R}/cover/oblozhka_nakladannia.jpg').convert('RGB')
bg=cv.filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),0.3)
w=700; h=int(cv.height*w/cv.width); card=cv.resize((w,h),Image.LANCZOS); x0=(W-w)//2; y0=520
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),radius=40,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=40,fill=255); bg.paste(card,(x0,y0),m)
im=put(bg.convert('RGBA'),[(1,'Як зробити так само',None),(1,'за *1 хвилину* в CapCut —',None),(0,'показала в новому рілс','👇')],190,shade=0,bsz=56)
im.convert('RGB').save(f'{D}/3.jpg',quality=94); print('ok')
