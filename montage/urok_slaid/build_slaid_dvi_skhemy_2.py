# Слайд: схема 1 — лише 2 лампи Tertial | схема 2 — 2 лампи Tertial + безтіньова
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
U=sys.argv[1]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,PW,DUR,SC=1920,1080,960,3.2,2
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
DK=(45,36,40,255); PINK=(226,104,160,255)
L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
def card(cx,y,top,parts):
    f1=F(30,700); f2=F(38,800)
    w2=sum(d.textlength(t,font=f2) for t,_ in parts); w1=d.textlength(top,font=f1); bw=max(w1,w2)+70*SC; bh=150*SC
    x0=cx*SC-bw/2; y0=y*SC
    d.rounded_rectangle((x0,y0,x0+bw,y0+bh),radius=34*SC,fill=(255,255,255,238))
    d.text((cx*SC-w1/2,y0+22*SC),top,font=f1,fill=PINK)
    x=cx*SC-w2/2
    for t,c in parts: d.text((x,y0+66*SC),t,font=f2,fill=c); x+=d.textlength(t,font=f2)
card(PW/2,40,'СХЕМА 1',[('Лише 2 лампи Tertial',DK)])
card(PW+PW/2,40,'СХЕМА 2',[('2 лампи Tertial ',DK),('+ безтіньова лампа',PINK)])
d.rectangle((PW*SC-3*SC,0,PW*SC+3*SC,H*SC),fill=(255,255,255,255))
a=L.split()[3]; sh=a.filter(ImageFilter.GaussianBlur(10*SC)).point(lambda v:int(v*0.3))
o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L)
o.resize((W,H),Image.LANCZOS).save(f'{D}/_ov.png')
pad=f'tpad=stop_mode=clone:stop_duration={DUR}'
fc=(f"[0:v]fps=30,{pad},scale=1056:-2:flags=lanczos,crop={PW}:{H}:30:280,setsar=1[a];"
    f"[1:v]fps=30,{pad},scale=1056:-2:flags=lanczos,crop={PW}:{H}:30:170,setsar=1[b];"
    f"[a][b]hstack=2[s];[s][2:v]overlay=0:0,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{U}/f413f977-IMG_3593.mov','-i',f'{U}/212453cb-IMG_3587.mov','-loop','1','-i',f'{D}/_ov.png',
  '-filter_complex',fc,'-map','[v]','-t',str(DUR),'-r','30','-c:v','libx264','-crf','17','-preset','medium','-movflags','+faststart',f'{D}/slaid_dvi_skhemy_2.mp4'],check=True)
os.remove(f'{D}/_ov.png'); print('ok')
