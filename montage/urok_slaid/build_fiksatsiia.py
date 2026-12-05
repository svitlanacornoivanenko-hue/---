# Запис екрана: стоп-кадри з кружками — фіксація AE/AF, «Замок AE/AF», сонечко експозиції
import sys, subprocess, math
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = sys.argv[1:3]; W,H,FPS,SC=1290,2796,30,2
PINK=(255,255,255,255)
# (час стоп-кадру, тривалість, [(cx,cy,rx,ry,затримка)])
# тривалості підібрані під озвучку (~13 с): фраза 1–2 на першому стоп-кадрі, фраза 3 — на сонечку, фраза 4 — рух сонечка + утримання
FREEZES=[(2.45,4.5,[(618,990,330,330,0.0),(648,416,205,62,1.2)]),
         (3.10,2.6,[(780,989,62,62,0.0)])]
END_HOLD=1.5
def ring(cx,cy,rx,ry,k):
    L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0)); d=ImageDraw.Draw(L)
    e=1-(1-k)**3; s=1.25-0.25*e; a=int(255*min(1,k*2))
    d.ellipse([(cx-rx*s-14)*SC,(cy-ry*s-14)*SC,(cx+rx*s+14)*SC,(cy+ry*s+14)*SC],outline=PINK[:3]+(a,),width=9*SC)
    return L
def overlay(base,shapes,tt):
    L=Image.new('RGBA',(W*SC,H*SC),(0,0,0,0))
    for cx,cy,rx,ry,dl in shapes:
        if tt>=dl: L.alpha_composite(ring(cx,cy,rx,ry,min(1,(tt-dl)/0.35)))
    al=L.split()[3]; g=al.filter(ImageFilter.GaussianBlur(7*SC)).point(lambda v:int(v*0.6))
    o=Image.new('RGBA',L.size,(0,0,0,0)); k=Image.new('RGBA',L.size,(0,0,0,255)); k.putalpha(g); o.alpha_composite(k); o.alpha_composite(L)
    im=base.convert('RGBA'); im.alpha_composite(o.resize((W,H),Image.LANCZOS)); return im.convert('RGB')
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-vf',f'fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=0; fi=0; out=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    t=n/FPS; im=Image.frombytes('RGB',(W,H),buf)
    if fi<len(FREEZES) and t>=FREEZES[fi][0]:
        _,dur,shapes=FREEZES[fi]
        for j in range(int(dur*FPS)): enc.stdin.write(overlay(im,shapes,j/FPS).tobytes()); out+=1
        fi+=1
    enc.stdin.write(im.tobytes()); n+=1; out+=1
for j in range(int(END_HOLD*FPS)): enc.stdin.write(im.tobytes()); out+=1
enc.stdin.close(); enc.wait(); print('frames',out,'sec',out/FPS)
