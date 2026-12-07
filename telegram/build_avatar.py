# Аватарка Telegram-каналу: я на пудрово-рожевому фоні (вирізано силует), кругла рамка-безпечна зона
import sys, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
SRC, MODEL, R = sys.argv[1:4]; OUT=f'{R}/telegram'
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=mpt.BaseOptions(model_asset_path=MODEL),output_confidence_masks=True))
im=np.asarray(Image.open(SRC).convert('RGB'))
m=1-seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=im)).confidence_masks[0].numpy_view()[...,0]
m=cv2.GaussianBlur(np.clip((m-0.3)/0.4,0,1).astype(np.float32),(0,0),2)
person=Image.fromarray(im).convert('RGBA'); person.putalpha(Image.fromarray((m*255).astype(np.uint8)))
S=1280
yy,xx=np.mgrid[0:S,0:S].astype(np.float32)
bg=np.array([252,236,242])*(1-yy[...,None]/S)+np.array([244,196,218])*(yy[...,None]/S)
g=np.exp(-(((xx-S*0.5)**2+(yy-S*0.42)**2)/(2*(S*0.32)**2)))[...,None]*0.55; bg=bg*(1-g)+np.array([255,250,252])*g
canvas=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
# обличчя приблизно 0.45·ширини кадру; голова зверху ~ y 470 з 2259 у вихідному фото
W0=person.width; sc=S*1.25/W0; p=person.resize((int(person.width*sc),int(person.height*sc)),Image.LANCZOS)
cx=int(0.5*p.width); top=int(470*sc)
canvas.alpha_composite(p,(S//2-cx, int(S*0.13)-top))
canvas=canvas.convert('RGB'); canvas.save(f'{OUT}/avatar.jpg',quality=95)
# прев'ю як кружечок у Telegram
c=canvas.resize((640,640),Image.LANCZOS); mk=Image.new('L',(640,640),0); ImageDraw.Draw(mk).ellipse((0,0,639,639),fill=255)
pv=Image.new('RGB',(640,640),(255,255,255)); pv.paste(c,(0,0),mk); pv.save(f'{OUT}/avatar_preview_kolo.png')
seg.close(); print('ok')
