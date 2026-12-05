# Слайд «масштаб»: 1× ✓ | 2× ✓ | 0,5× ✗ — три відео на всю висоту
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
U=sys.argv[1]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,PW,DUR=1920,1080,640,6.0
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s); f.set_variation_by_axes([w]); return f
SC=2; L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
GREEN=(46,184,92,255); RED=(232,64,72,255)
def badge(cx,y,text,ok):
    f=F(60*SC,800); tw=d.textlength(text,font=f); ic=74*SC; pad=26*SC; bw=tw+ic+pad*3; bh=104*SC
    x0=cx*SC-bw/2; y0=y*SC
    d.rounded_rectangle((x0,y0,x0+bw,y0+bh),radius=bh/2,fill=(255,255,255,240))
    d.text((x0+pad,y0+(bh-f.size*1.2)/2+4*SC),text,font=f,fill=(45,36,40,255))
    icx=x0+pad*2+tw+ic/2; icy=y0+bh/2; col=GREEN if ok else RED
    d.ellipse((icx-ic/2,icy-ic/2,icx+ic/2,icy+ic/2),fill=col); w=9*SC
    if ok: d.line([(icx-20*SC,icy+2*SC),(icx-6*SC,icy+16*SC),(icx+20*SC,icy-14*SC)],fill='white',width=w,joint='curve')
    else:
        r=15*SC; d.line([(icx-r,icy-r),(icx+r,icy+r)],fill='white',width=w); d.line([(icx-r,icy+r),(icx+r,icy-r)],fill='white',width=w)
for i,(t,ok) in enumerate([('1×',True),('2×',True),('0,5×',False)]): badge(PW*i+PW/2,880,t,ok)
for x in (PW,2*PW): d.rectangle((x*SC-3*SC,0,x*SC+3*SC,H*SC),fill=(255,255,255,255))
a=L.split()[3]; sh=a.filter(ImageFilter.GaussianBlur(10*SC)).point(lambda v:int(v*0.35))
o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L)
o.resize((W,H),Image.LANCZOS).save(f'{D}/_ov.png')
pad=f'tpad=stop_mode=clone:stop_duration={DUR}'
fc=(f"[0:v]fps=30,{pad},scale={PW}:-2:flags=lanczos,crop={PW}:{H}:0:(ih-{H})*0.35,setsar=1[a];"
    f"[1:v]fps=30,{pad},scale={PW}:-2:flags=lanczos,crop={PW}:{H}:0:0,setsar=1[b];"
    f"[2:v]fps=30,{pad},scale={PW}:-2:flags=lanczos,crop={PW}:{H}:0:20,setsar=1[c];"
    f"[a][b][c]hstack=3[s];[s][3:v]overlay=0:0,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{U}/e1b0c409-IMG_3558.mov','-i',f'{U}/7d77bc15-IMG_3578.mov','-i',f'{U}/9cbfd714-ScreenRecording_12-05-2026_12-18-36_1.mov',
  '-loop','1','-i',f'{D}/_ov.png','-filter_complex',fc,'-map','[v]','-t',str(DUR),'-r','30','-c:v','libx264','-crf','17','-preset','medium','-movflags','+faststart',f'{D}/slaid_masshtab.mp4'],check=True)
os.remove(f'{D}/_ov.png'); print('ok')
