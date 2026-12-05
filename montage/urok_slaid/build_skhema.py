# Схема світла поверх запису екрана: лампи Tertial під 90°, безтіньова — 45°
import sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1:3]; D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'..','..')
W,H,FPS,SC=1290,2796,30,2
PINK=(246,120,180,255); WH=(255,255,255,255)
def F(s,w): f=ImageFont.truetype(f'{R}/styl/fonts/Montserrat%5Bwght%5D.ttf',s*SC); f.set_variation_by_axes([w]); return f
def P(x,y): return (x*SC,y*SC)
def arrow(d,a,b,col,w=9,dash=None):
    (x1,y1),(x2,y2)=a,b; L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L
    if dash:
        s=0
        while s<L-40:
            e=min(s+dash,L-40); d.line([P(x1+ux*s,y1+uy*s),P(x1+ux*e,y1+uy*e)],fill=col,width=w*SC); s+=dash*1.7
    else: d.line([P(x1,y1),P(x2-ux*30,y2-uy*30)],fill=col,width=w*SC)
    hx,hy=x2,y2; s=46
    pts=[(hx,hy),(hx-ux*s-uy*s*0.55,hy-uy*s+ux*s*0.55),(hx-ux*s+uy*s*0.55,hy-uy*s-ux*s*0.55)]
    d.polygon([P(*p) for p in pts],fill=col)
def label(d,x,y,lines):
    f1=F(46,800); f2=F(34,600); bw=max(d.textlength(t,font=f1 if i==0 else f2) for i,t in enumerate(lines))/SC+56; bh=58+44*(len(lines)-1)+28
    d.rounded_rectangle([P(x-bw/2,y),P(x+bw/2,y+bh)],radius=26*SC,fill=(255,255,255,235))
    yy=y+16
    for i,t in enumerate(lines):
        f=f1 if i==0 else f2; tw=d.textlength(t,font=f)/SC; d.text(P(x-tw/2,yy),t,font=f,fill=PINK if i==0 else (45,36,40,255)); yy+=58 if i==0 else 44
def layer(fn):
    L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L); fn(d)
    a=L.split()[3]; sh=a.filter(ImageFilter.GaussianBlur(8*SC)).point(lambda v:int(v*0.45))
    o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(sh); o.alpha_composite(k); o.alpha_composite(L)
    return o.resize((W,H),Image.LANCZOS)
CY=1180
def tertial(d):
    arrow(d,(270,CY),(410,CY),PINK); arrow(d,(890,CY),(760,CY),PINK)
    # прямий кут біля нігтів
    for x0,sgn in [(410,1),(760,-1)]:
        d.line([P(x0+sgn*8,CY-60),P(x0+sgn*8,CY+60)],fill=WH,width=5*SC)
        q=34; d.line([P(x0,CY-q),P(x0+sgn*q,CY-q),P(x0+sgn*q,CY)],fill=WH,width=5*SC)
    label(d,215,1380,['90°','Tertial']); label(d,1080,1500,['90°','Tertial'])
def panel(d):
    ax,ay=600,930; L=300; a=math.radians(45); sx,sy=ax-L*math.sin(a),ay-L*math.cos(a)
    d.line([P(ax,ay-L),P(ax,ay)],fill=WH,width=5*SC)  # вертикаль
    arrow(d,(sx,sy),(ax,ay),PINK)
    r=140; d.arc([P(ax-r,ay-r),P(ax+r,ay+r)],start=225,end=270,fill=WH,width=6*SC)
    label(d,270,480,['45°','безтіньова лампа'])
L1=layer(tertial); L2=layer(panel)
def fade(img,a):
    if a>=1: return img
    img=img.copy(); img.putalpha(img.getchannel('A').point(lambda v:int(v*a))); return img
T1,T2=1.0,3.0
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',SRC,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    t=n/FPS; fr=Image.frombytes('RGB',(W,H),buf).convert('RGBA')
    if t>=T1: fr.alpha_composite(fade(L1,min(1,(t-T1)/0.4)))
    if t>=T2: fr.alpha_composite(fade(L2,min(1,(t-T2)/0.4)))
    enc.stdin.write(fr.convert('RGB').tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
