# Горизонтальний слайд: зліва схема кутів ламп (запис екрана), справа бліки на нігтях
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H=1920,1080
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
DK=(45,36,40); PINK=(226,104,160)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.array([250,245,245])*(1-xx[...,None]/W)+np.array([246,232,237])*(xx[...,None]/W)
for cx,cy,rad,a in [(1700,150,500,0.35),(250,1000,520,0.3)]:
    m=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*(rad/2)**2)))[...,None]*a; bg=bg*(1-m)+np.array([246,180,210])*m
BG=Image.fromarray(bg.clip(0,255).astype(np.uint8))
CH=880; LW=int(CH*1290/1750)//2*2; RW=int(CH*1080/1920)//2*2; GAP=90; Y=150
LX=(W-LW-RW-GAP)//2; RX=LX+LW+GAP
d=ImageDraw.Draw(BG)
def ct(x,w,parts,y,f):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); xx_=x+(w-tw)/2
    for t,c in parts: d.text((xx_,y),t,font=f,fill=c); xx_+=d.textlength(t,font=f)
ct(LX,LW,[('Як ставити ',DK),('лампи',PINK)],55,F(44,800))
ct(RX,RW,[('Які ',DK),('бліки',PINK),(' дають',DK)],55,F(44,800))
for x,w in [(LX,LW),(RX,RW)]:
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x,Y+16,x+w,Y+CH+16),radius=36,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(24))
    BG=Image.composite(Image.new('RGB',(W,H),(0,0,0)),BG,sh)
BG.save(f'{D}/_bg.png')
m=Image.new('L',(LW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,LW-1,CH-1),radius=36,fill=255); m.save(f'{D}/_ml.png')
m=Image.new('L',(RW,CH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,RW-1,CH-1),radius=36,fill=255); m.save(f'{D}/_mr.png')
fc=(f"[1:v]crop=1290:1750:0:200,scale={LW}:{CH}:flags=lanczos,fps=30,format=rgba[l0];[3:v]format=gray[ml];[l0][ml]alphamerge[l];"
    f"[2:v]tpad=stop_mode=clone:stop_duration=10,scale={RW}:{CH}:flags=lanczos,fps=30,format=rgba[r0];[4:v]format=gray[mr];[r0][mr]alphamerge[r];"
    f"[0:v][l]overlay={LX}:{Y}[a];[a][r]overlay={RX}:{Y},format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-loop','1','-i',f'{D}/_bg.png','-i',f'{D}/skhema_svitla_ekran.mp4','-i',f'{D}/bliky.mp4',
  '-loop','1','-i',f'{D}/_ml.png','-loop','1','-i',f'{D}/_mr.png','-filter_complex',fc,'-map','[v]','-map','1:a?','-c:v','libx264','-crf','17','-preset','medium',
  '-c:a','aac','-b:a','192k','-t','13.73','-movflags','+faststart',f'{D}/slaid_skhema_bliky.mp4'],check=True)
for f in ('_bg.png','_ml.png','_mr.png'): os.remove(f'{D}/{f}')
print('ok')
