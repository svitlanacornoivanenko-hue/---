# Сторі: пропозиція дійсна 24 години
import sys, os
from PIL import Image, ImageOps
R=sys.argv[1]; sys.path.insert(0,f'{R}/stories/nalashtuvannia'); import ovtext
U='/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae'; D=f'{R}/stories/rozbir'
W,H=1080,1920
im=Image.open(f'{D}/src_5.png').convert('RGB')
r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
ov=f'{D}/_ov.png'
ovtext.render([(1,'Пропозиція дійсна',None),(1,'лише *24 години*',None),(0,'поки не зникне це сторі','⏳')],1250,ov,shade=150,bsz=60,rsz=47)
im.alpha_composite(Image.open(ov)); os.remove(ov)
im.convert('RGB').save(f'{D}/5_24_hodyny.jpg',quality=94); print('ok')
