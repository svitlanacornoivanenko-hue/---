# Обкладинка закріпленого поста Telegram (1920×1080): вітання + що в каналі
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); W,H,SC=1920,1080,2
def M(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
def P(s): f=ImageFont.truetype(f'{R}/styl/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([500]); return f
DK=(45,36,40,255); PINK=(232,112,168,255); GR=(110,98,104,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1750,120,520,0.4),(1100,1050,560,0.3)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
img=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
LW=780; me=Image.open(f'{R}/montage/urok_slaid/src_oblozhka_urok.png').convert('RGB')
sw=int(me.width/1.35); sh=int(sw*H/LW); x0=int((me.width-sw)*0.47); y0=int((me.height-sh)*0.42)
me=me.crop((x0,y0,x0+sw,y0+sh)).resize((LW,H),Image.LANCZOS)
mask=Image.new('L',(LW,H),255); md=ImageDraw.Draw(mask)
for i in range(120): md.line((LW-120+i,0,LW-120+i,H),fill=int(255*(1-i/120)))
img.paste(me,(0,0),mask)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L); TX=880
def sp(t,f,y,fill,spc):
    x=TX*SC
    for ch in t: d.text((x,y*SC),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+spc*SC
d.text((TX*SC,130*SC),'Ласкаво просимо',font=P(116),fill=PINK)
sp('ДО МОГО КАНАЛУ',M(50,800),290,DK,8)
d.line((TX*SC,375*SC,(TX+300)*SC,375*SC),fill=PINK,width=3*SC)
items=[('📸','зйомка манікюру на телефон'),('💡','схеми світла'),('🎬','монтаж у CapCut'),('🎁','безкоштовний урок у закріпі')]
EM=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
y=420
for e,t in items:
    ei=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(ei).text((10,10),e,font=EM,embedded_color=True); ei=ei.crop(ei.getbbox()); h=44*SC; ei=ei.resize((int(ei.width*h/ei.height),h),Image.LANCZOS)
    L.alpha_composite(ei,(TX*SC,(y+4)*SC)); d.text(((TX+68)*SC,y*SC),t,font=M(38,500),fill=DK); y+=86
d.rounded_rectangle((TX*SC,800*SC,(TX+560)*SC,(800+110)*SC),radius=55*SC,fill=PINK)
d.text(((TX+48)*SC,(800+30)*SC),'Світлана · VISUAL LAB',font=M(38,700),fill=(255,255,255,255))
img.alpha_composite(L.resize((W,H),Image.LANCZOS))
img.convert('RGB').save(f'{R}/telegram/zakrip_vitannia.jpg',quality=95); print('ok')
