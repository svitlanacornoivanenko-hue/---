# Сторітел-підводка до креативу «Безкоштовний урок по світлу» (3 сторі)
import sys, os
from PIL import Image, ImageOps, ImageFilter, ImageDraw
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/urok_svitlo'; W,H=1080,1920
def fit(p,fy=0.5):
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS); x=(im.width-W)//2; y=int((im.height-H)*fy)
    return im.crop((x,y,x+W,y+H)).convert('RGBA')
def put(im,lines,y,shade=110,bsz=56,rsz=46):
    fn=f'{D}/_ov.png'; ovtext.render(lines,y,fn,shade=shade,bsz=bsz,rsz=rsz); im.alpha_composite(Image.open(fn)); os.remove(fn); return im
# 1 — болюча точка
im=fit(f'{R}/montage/urok_slaid/foto_skhemy/0e8a1249.jpg' if os.path.exists(f'{R}/montage/urok_slaid/foto_skhemy/0e8a1249.jpg') else f'{R}/montage/urok_slaid/foto_skhemy/fbc13aa9.jpg')
im=put(im,[(1,'Манікюр у житті',None),(1,'*гарніший*, ніж на фото?',None)],190,shade=100)
im=put(im,[(0,'Тіні між пальцями, тьмяний колір',None),(0,'і жодного бліку — знайомо?','🙈')],1500,shade=110)
im.convert('RGB').save(f'{D}/1.jpg',quality=94)
# 2 — рішення: світло
im=fit(f'{R}/telegram/src_zyomka.jpg',0.35)
im=put(im,[(1,'Справа не в телефоні,',None),(1,'а у *світлі*','💡')],170,shade=120)
im=put(im,[(0,'2–3 лампи, правильно поставлені,',None),(0,'і навіть звичайна камера',None),(0,'дає дорогий кадр',None)],1480,shade=130)
im.convert('RGB').save(f'{D}/2.jpg',quality=94)
# 3 — обкладинка креативу + заклик
cv=Image.open(f'{R}/cover/oblozhka_kreatyv_svitlo.jpg').convert('RGB')
bg=cv.filter(ImageFilter.GaussianBlur(45)); bg=Image.blend(bg,Image.new('RGB',(W,H),(28,22,24)),0.3)
w=640; h=int(cv.height*w/cv.width); card=cv.resize((w,h),Image.LANCZOS); x0=(W-w)//2; y0=520
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x0+w,y0+h+16),radius=40,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
bg=Image.composite(Image.new('RGB',(W,H),(0,0,0)),bg,sh)
m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=40,fill=255); bg.paste(card,(x0,y0),m)
im=put(bg.convert('RGBA'),[(1,'Записала *безкоштовний урок*',None),(1,'по світлу для зйомки',None),(0,'Пиши «СВІТЛО» в дірект — надішлю','💌')],180,shade=0,bsz=52,rsz=44)
im.convert('RGB').save(f'{D}/3.jpg',quality=94); print('ok')
