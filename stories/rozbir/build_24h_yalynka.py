# Сторі «24 години» на фото з ялинкою (фото злегка розмите)
import sys, os
from PIL import Image, ImageOps, ImageFilter
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
D=f'{R}/stories/rozbir'; W,H=1080,1920
im=ImageOps.exif_transpose(Image.open(f'{D}/src_yalynka.jpg')).convert('RGB')
r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
x=int((im.width-W)*0.35); im=im.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(7)).convert('RGBA')
ov=f'{D}/_ov.png'
ovtext.render([(1,'Пропозиція дійсна',None),(1,'лише *24 години*',None),(0,'поки не зникне це сторі','⏳')],760,ov,shade=90,bsz=62,rsz=48)
im.alpha_composite(Image.open(ov)); os.remove(ov)
im.convert('RGB').save(f'{D}/5_24_hodyny_yalynka.jpg',quality=94); print('ok')
