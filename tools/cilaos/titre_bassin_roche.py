import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC='/home/user/Quentin-pro/public/videos/r15/i_3314.mov'
SP='/tmp/claude-0/s/149719587753/scratchpad/r15'
W,H,FPS=1920,1080,30; SS,DUR=0.5,3.8; N=int(DUR*FPS)
only=[int(x) for x in sys.argv[1:]]
font=ImageFont.truetype(SP+'/mont900.ttf',165)
txt='BASSIN ROCHE'
# text layer (full res), tracked letters
sp=14; ws=[font.getbbox(c)[2] for c in txt]; tw=sum(ws)+sp*(len(txt)-1)
T=Image.new('L',(tw+40,300),0); d=ImageDraw.Draw(T); x=20
for c,w in zip(txt,ws): d.text((x,20),c,font=font,fill=255); x+=w+sp
bb=T.getbbox(); T=T.crop(bb); tA=np.asarray(T,np.float32)/255; th,tw=tA.shape
sh=np.asarray(T.filter(ImageFilter.GaussianBlur(14)),np.float32)/255
dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(SS),'-t',str(DUR),'-i',SRC,'-vf',f'scale={W}:{H}:flags=lanczos,fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=None
if not only:
  enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p',SP+'/title_seg.mp4'],stdin=subprocess.PIPE)
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3
for i in range(N):
  fr=np.frombuffer(dec.stdout.read(W*H*3),np.uint8).reshape(H,W,3)
  if only and i not in only: continue
  f=fr.astype(np.float32); r,g,b=f[...,0],f[...,1],f[...,2]
  sky=((b-r)>55)&(b>150)&((b-g)>20)
  # column-wise: sky only above first solid non-sky run
  ns=~sky; c=np.cumsum(ns,axis=0)
  run=np.zeros_like(ns); run[8:]=(c[8:]-c[:-8])>=7
  stop=np.where(run.any(0),run.argmax(0)-8,H); stop=np.maximum(stop,0)
  rows=np.arange(H)[:,None]; m=(rows<stop[None,:]).astype(np.float32)*sky
  m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)),np.float32)/255
  t=i/FPS
  off=(1-ease((t-0.25)/1.6))*300
  a=min(1,max(0,(t-0.2)/0.4))*(1-min(1,max(0,(t-(DUR-0.6))/0.5)))
  cx=W//2-tw//2; cy=int(300-th/2+off)
  L=np.zeros((H,W),np.float32); S=np.zeros((H,W),np.float32)
  y0,y1=max(cy,0),min(cy+th,H)
  if y1>y0:
    L[y0:y1,cx:cx+tw]=tA[y0-cy:y1-cy]; 
    yS0,yS1=max(cy+10,0),min(cy+10+th,H)
    if yS1>yS0: S[yS0:yS1,cx+6:cx+6+tw]=sh[yS0-cy-10:yS1-cy-10]
  La=L*m*a*0.96; Sa=S*m*a*0.35
  out=f*(1-Sa[...,None])+ (f*0.3)*Sa[...,None]
  out=out*(1-La[...,None])+255*La[...,None]
  o=out.clip(0,255).astype(np.uint8)
  if only: Image.fromarray(o).save(f'{SP}/t_{i}.jpg',quality=90)
  else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait()
