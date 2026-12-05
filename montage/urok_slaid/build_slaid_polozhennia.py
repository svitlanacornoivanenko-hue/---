# Слайд: зліва відео (зміна положення руки), справа фото зі схемою ламп
import sys, os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC=sys.argv[1]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,PW,SC=1920,1080,960,2
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
PINK=(236,96,160,255); WH=(255,255,255,255); DK=(45,36,40,255)
ph=Image.open(f'{D}/src_lampy_ruka.jpg').convert('RGBA')
L=Image.new('RGBA',(PW*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
P=lambda x,y:(x*SC,y*SC)
def arrow(a,b,dash=False):
    (x1,y1),(x2,y2)=a,b; Ln=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/Ln,(y2-y1)/Ln
    if dash:
        s=0
        while s<Ln-36: e=min(s+26,Ln-36); d.line([P(x1+ux*s,y1+uy*s),P(x1+ux*e,y1+uy*e)],fill=PINK,width=8*SC); s+=44
    else: d.line([P(x1,y1),P(x2-ux*28,y2-uy*28)],fill=PINK,width=8*SC)
    s=40; pts=[(x2,y2),(x2-ux*s-uy*s*0.55,y2-uy*s+ux*s*0.55),(x2-ux*s+uy*s*0.55,y2-uy*s-ux*s*0.55)]; d.polygon([P(*p) for p in pts],fill=PINK)
def label(x,y,big,small):
    f1=F(40,800); f2=F(28,600); bw=max(d.textlength(big,font=f1),d.textlength(small,font=f2))/SC+50; bh=106
    d.rounded_rectangle([P(x-bw/2,y),P(x+bw/2,y+bh)],radius=24*SC,fill=(255,255,255,238))
    d.text(P(x-d.textlength(big,font=f1)/SC/2,y+12),big,font=f1,fill=PINK); d.text(P(x-d.textlength(small,font=f2)/SC/2,y+62),small,font=f2,fill=DK)
arrow((330,330),(590,525)); arrow((805,612),(712,580))
arrow((470,950),(680,740),dash=True)
r=70; d.arc([P(680-r,740-r),P(680+r,740+r)],start=90,end=135,fill=WH,width=5*SC); d.line([P(680,740),P(680,740+120)],fill=WH,width=4*SC)
label(215,470,'90°','Tertial · до нігтя'); label(800,800,'90°','Tertial · до нігтя'); label(310,955,'45°','безтіньова · світить у кутикулу')
a=L.split()[3]; sh=a.filter(ImageFilter.GaussianBlur(8*SC)).point(lambda v:int(v*0.45))
o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L)
ph.alpha_composite(o.resize((PW,H),Image.LANCZOS)); ph.convert('RGB').save(f'{D}/_right.png')
fc=(f"[0:v]fps=30,scale={PW}:-2:flags=lanczos,crop={PW}:{H}:0:(ih-{H})*0.38,setsar=1[l];[1:v]fps=30,setsar=1[r];[l][r]hstack=2,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-framerate','30','-loop','1','-i',f'{D}/_right.png','-filter_complex',fc,'-map','[v]','-map','0:a','-shortest',
  '-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{D}/slaid_polozhennia_lamp.mp4'],check=True)
os.remove(f'{D}/_right.png'); print('ok')
