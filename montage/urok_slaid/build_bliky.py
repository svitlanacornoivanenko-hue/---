# Обводимо бліки від ламп на нігтях (з відстеженням руху руки)
import sys, subprocess, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','styl','fonts','Montserrat%5Bwght%5D.ttf')
SRC, OUT = sys.argv[1:3]; W,H,FPS,SC=1080,1920,25,2
vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
raw=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); N=len(fr)
# (центр x,y, rx, ry, нахил°) на кадрі REF; регіон для трекінгу
REF=8
# всі нігті: блік біля кутикули + лівий і правий бічні бліки на всю довжину нігтя
R1=(40,700,320,1120); R2=(360,700,640,1130); R3=(590,430,830,850); R4=(860,150,1070,500)
SH=[((135,772),72,36,-16,R1),((455,760),76,36,-12,R2),((683,490),70,38,-15,R3),((938,228),55,32,-18,R4),
 ((143,948),20,165,-22,R1),((255,915),20,165,-17,R1),
 ((460,952),20,180,-24,R2),((570,925),20,185,-15,R2),
 ((678,675),18,168,-20,R3),((785,645),18,170,-11,R3),
 ((946,355),16,138,-23,R4),((1013,325),16,142,-15,R4)]
gray=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY) for f in fr]
regions=sorted(set(s[4] for s in SH))
disp={rg:[np.zeros(2)] for rg in regions}
for rg in regions:
    x0,y0,x1,y1=rg; acc=np.zeros(2)
    for i in range(1,N):
        m=np.zeros_like(gray[i-1]); m[y0:y1,x0:x1]=255
        # зсуваємо маску разом із накопиченим зсувом
        M=np.float32([[1,0,acc[0]],[0,1,acc[1]]]); m=cv2.warpAffine(m,M,(W,H))
        p=cv2.goodFeaturesToTrack(gray[i-1],200,0.01,8,mask=m)
        if p is None: disp[rg].append(acc.copy()); continue
        q,st,_=cv2.calcOpticalFlowPyrLK(gray[i-1],gray[i],p,None,winSize=(31,31),maxLevel=3)
        d=(q-p)[st[:,0]==1].reshape(-1,2)
        if len(d): acc=acc+np.median(d,axis=0)
        disp[rg].append(acc.copy())
PINK=(255,255,255,255)
def ell_pts(cx,cy,rx,ry,ang):
    a=math.radians(ang); return [((cx+rx*math.cos(t)*math.cos(a)-ry*math.sin(t)*math.sin(a))*SC,(cy+rx*math.cos(t)*math.sin(a)+ry*math.sin(t)*math.cos(a))*SC) for t in np.linspace(0,2*math.pi,90)]
T0=0.4
# підписи на безіменному пальці: (точка на бліку, точка підпису, текст, вирівнювання)
LAB=[((668,462),(520,330),'безтіньова лампа','r'),((672,640),(520,600),'Tertial','r'),((796,690),(890,760),'Tertial','l')]
TL=1.4
fnt=ImageFont.truetype(FONT,30*SC); fnt.set_variation_by_axes([500])
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; im=Image.fromarray(fr[i]).convert('RGBA')
    if t>=T0:
        a=min(1,(t-T0)/0.4); k=min(1,(t-T0)/0.6)
        L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
        for j,((cx,cy),rx,ry,ang,rg) in enumerate(SH):
            if t<T0+0.06*j: continue
            dd=disp[rg][i]-disp[rg][REF]; s=1.25-0.25*min(1,(t-T0-0.06*j)/0.3)
            pts=ell_pts(cx+dd[0],cy+dd[1],rx*s+10,ry*s+10,ang); d.line(pts+[pts[0]],fill=PINK,width=6*SC,joint='curve')
        if t>=TL:
            dd=disp[R3][i]-disp[R3][REF]
            for (px,py),(lx,ly),txt,al_ in LAB:
                ax,ay=px+dd[0],py+dd[1]; bx,by=lx+dd[0],ly+dd[1]
                d.line([(ax*SC,ay*SC),(bx*SC,by*SC)],fill=PINK,width=2*SC); d.ellipse([(ax-5)*SC,(ay-5)*SC,(ax+5)*SC,(ay+5)*SC],fill=PINK)
                tw=d.textlength(txt,font=fnt)/SC; tx=bx-tw-8 if al_=='r' else bx+8
                d.text((tx*SC,(by-20)*SC),txt,font=fnt,fill=PINK)
        al=L.split()[3]; g=al.filter(ImageFilter.GaussianBlur(6*SC)).point(lambda v:int(v*0.5))
        o=Image.new('RGBA',L.size,(0,0,0,0)); kk=Image.new('RGBA',L.size,(0,0,0,255)); kk.putalpha(g); o.alpha_composite(kk); o.alpha_composite(L)
        o=o.resize((W,H),Image.LANCZOS)
        if a<1: o.putalpha(o.getchannel('A').point(lambda v:int(v*a)))
        im.alpha_composite(o)
    enc.stdin.write(im.convert('RGB').tobytes())
enc.stdin.close(); enc.wait(); print('frames',N)
