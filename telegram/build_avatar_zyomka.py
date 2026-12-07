# Аватарка каналу без обличчя: телефон на штативі знімає манікюр під лампами (квадрат, безпечно для кружечка)
import os, numpy as np
from PIL import Image, ImageDraw, ImageEnhance
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
im=Image.open(f'{R}/telegram/src_zyomka.jpg').convert('RGB')   # 1450×2576: лампи, штатив, телефон
# телефон по центру кадру: приблизно x 0.55, y 0.52 від розміру фото
S=1450; cx,cy=im.width//2,1180
im=im.crop((cx-S//2,cy-S//2,cx+S//2,cy+S//2)).resize((1280,1280),Image.LANCZOS)
im=ImageEnhance.Brightness(im).enhance(1.05)
a=np.asarray(im).astype(np.float32); pink=np.array([246,190,214]); a=a*0.9+pink*0.1   # легкий рожевий тон
im=Image.fromarray(a.clip(0,255).astype(np.uint8)); im.save(f'{R}/telegram/avatar_zyomka.jpg',quality=95)
c=im.resize((640,640),Image.LANCZOS); mk=Image.new('L',(640,640),0); ImageDraw.Draw(mk).ellipse((0,0,639,639),fill=255)
pv=Image.new('RGB',(640,640),(255,255,255)); pv.paste(c,(0,0),mk); pv.save(f'{R}/telegram/avatar_zyomka_preview_kolo.png'); print('ok')
