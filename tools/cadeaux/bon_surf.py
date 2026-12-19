import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; HZ=1120
src=Image.open('src.jpg').convert('RGB'); lab=np.load('lab.npy'); sh,sw=lab.shape
rng=np.random.default_rng(3)
# ---------- background
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def lerp(a,b,t): return a+(b-a)*t[...,None]
t=np.clip(yy/HZ,0,1)
top=np.array([28,70,140.]);mid=np.array([110,165,215.]);hor=np.array([255,196,120.])
sky=np.where((t<0.6)[...,None],lerp(top,mid,np.clip(t/0.6,0,1)),lerp(mid,hor,np.clip((t-0.6)/0.4,0,1)**1.6))
SX=780; g=np.exp(-(((xx-SX)/260)**2+((yy-HZ)/170)**2)); sky+=g[...,None]*np.array([60,40,10.])
sky+=np.exp(-(((xx-SX)/38)**2+((yy-HZ+10)/38)**2))[...,None]*255
# sea
d=np.maximum(yy-HZ,0)+1.5
wx=(xx-540)/d*260; wz=26000/d
p=np.sin(wz*0.045+np.sin(wx*0.017)*2.2)+0.6*np.sin(wz*0.11+wx*0.04+1)+0.35*np.sin(wz*0.23-wx*0.09)
ts=np.clip((yy-HZ)/(H-HZ),0,1)
sea=lerp(np.array([70,120,150.]),np.array([8,48,72.]),ts**0.6)
sea+=lerp(np.array([110,70,20.]),np.array([0,0,0.]),np.clip(ts*3,0,1))*0.6
hl=np.clip(p-0.9,0,1); sea+=hl[...,None]*np.array([70,95,105.])*(0.5+ts[...,None])
sea-=np.clip(-p-1.0,0,1)[...,None]*25
glit=np.exp(-((xx-SX)/(30+d*0.9))**2)*np.clip(p-0.2,0,1)*np.exp(-ts*2.2)
sea+=glit[...,None]*np.array([255,210,140.])
bg=np.where((yy<HZ)[...,None],sky,sea)
bg=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
# ---------- people (recolor in src space)
s=1.9; OX=540-267*s; OY=1600-700*s
f=np.asarray(src,np.float32); L=f@np.array([.299,.587,.114])
out=f.copy(); X=np.arange(sw)[None,:].repeat(sh,0)
from scipy import ndimage as ndi
gb=ndi.gaussian_filter((f[...,1]-f[...,2])*(lab==4),4)/np.maximum(ndi.gaussian_filter((lab==4).astype(float),4),1e-3)
Yi=np.arange(sh)[:,None]
up=(lab==4)&((X<300)|((X<345)&(gb>2.2)))&~((Yi>410)&(X>308))
lb,n=ndi.label(up); sz=ndi.sum(up,lb,range(1,n+1)); up=lb==(1+np.argmax(sz))
up=ndi.binary_closing(up,iterations=2)&(lab==4)
Q=X<305
cl=up|(Q&(lab==6))
Ln=np.clip(L/np.percentile(L[cl],97),0,1.2)
yel=np.array([255,206,0.]); Ln=ndi.gaussian_filter(Ln,1.2); col=np.array([250,204,20.])*(0.62+0.45*Ln[...,None])
out[cl]=col[cl]
hr=Q&(lab==2)&(np.arange(sh)[:,None]<320)
Lh=np.clip(L/max(np.percentile(L[hr],95),1),0,1.3)
blond=np.array([250,222,140.])*(0.45+0.6*Lh[...,None]); out[hr]=blond[hr]
P=Image.fromarray(out.clip(0,255).astype(np.uint8))
m=Image.fromarray(((lab>0)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
nw,nh=int(sw*s),int(sh*s)
Pb=P.resize((nw,nh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
Mb=m.resize((nw,nh),Image.LANCZOS)
labB=np.asarray(Image.fromarray(lab).resize((nw,nh),Image.NEAREST))
# warm backlight -> brighten people a bit (they are silhouettes)
pa=np.asarray(Pb,np.float32); pa=255*((pa/255)**0.8); Pb=Image.fromarray(pa.clip(0,255).astype(np.uint8))
# ---------- long blond hair (Brice) drawn in canvas space
def cv(x,y): return (OX+x*s, OY+y*s)
fys,fxs=np.where(labB==11); sel=fxs<300*s
fx0,fx1=fxs[sel].min()+OX,fxs[sel].max()+OX; fy0,fy1=fys[sel].min()+OY,fys[sel].max()+OY
fw,fh=fx1-fx0,fy1-fy0; cx=(fx0+fx1)/2
S2=3; hair=Image.new('RGBA',(W*S2,H*S2),(0,0,0,0)); hd=ImageDraw.Draw(hair)
pts=[]
for i in range(41):
    a_=math.pi+math.pi*i/40; pts.append((cx+math.cos(a_)*fw*0.68, fy0+fh*0.12+math.sin(a_)*fh*0.42))
bot=fy1+fh*0.35
pts+= [(cx+fw*0.74,fy0+fh*0.5),(cx+fw*0.80,bot)]
for i in range(9): pts.append((cx+fw*0.80-i*fw*0.06, bot+ (8 if i%2 else -4)))
pts+= [(cx+fw*0.30,fy1-fh*0.05),(cx+fw*0.42,fy0+fh*0.45),(cx+fw*0.25,fy0+fh*0.22),(cx,fy0+fh*0.18),(cx-fw*0.25,fy0+fh*0.22),(cx-fw*0.42,fy0+fh*0.45),(cx-fw*0.30,fy1-fh*0.05)]
for i in range(9): pts.append((cx-fw*0.32-i*fw*0.06, bot+ (8 if i%2 else -4)))
pts+= [(cx-fw*0.80,bot),(cx-fw*0.74,fy0+fh*0.5)]
hd.polygon([(x*S2,y*S2) for x,y in pts],fill=(236,200,110,255))
hm=hair.split()[3]
st=Image.new('RGBA',hair.size,(0,0,0,0)); sd=ImageDraw.Draw(st)
for i in range(1400):
    x=rng.uniform(cx-fw*0.85,cx+fw*0.85); side=np.sign(x-cx)
    y0=fy0-fh*0.35+abs(x-cx)/fw*fh*0.3; y1=bot+10
    c=tuple(int(v) for v in np.array([250,222,150])*rng.uniform(0.62,1.12))+(255,)
    sd.line([(x*S2,y0*S2),((x+side*rng.uniform(0,6))*S2,y1*S2)],fill=c,width=int(rng.integers(2,5)))
st.putalpha(Image.fromarray(np.minimum(np.asarray(st.split()[3]),np.asarray(hm))))
hair=Image.alpha_composite(hair,st).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))
# shading: darker near face edges
ha=np.asarray(hair,np.float32)
face=Image.fromarray(((labB==11)*255).astype(np.uint8))
fc=Image.new('L',(W,H),0); fc.paste(face,(int(OX),int(OY)))
fa=np.asarray(fc.filter(ImageFilter.GaussianBlur(1.5)),np.float32)/255
fa[:int(fy0+fh*0.2)]=0
ha[...,3]*=1-fa
dsh=np.asarray(fc.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(5)),np.float32)/255
ha[...,:3]*=1-0.3*dsh[...,None]
hair=Image.fromarray(ha.clip(0,255).astype(np.uint8))
# ---------- boards
def board(cx,cy,ang,col,stripe):
    S=3; L_=520; Wd=104
    lay=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); dr=ImageDraw.Draw(lay)
    a=math.radians(ang); ux,uy=math.cos(a),math.sin(a)*0.38; vx,vy=-math.sin(a),math.cos(a)*0.38
    def pt(u,v): return ((cx+u*ux+v*vx)*S,(cy+u*uy+v*vy)*S)
    def outline(k=1.0,off=0):
        ps=[]
        for i in range(61):
            tt=i/60; u=(tt-0.5)*L_*k; w=Wd/2*k*(math.sin(math.pi*tt)**0.55)*(1-0.35*tt**3)
            ps.append(pt(u,w+off))
        for i in range(60,-1,-1):
            tt=i/60; u=(tt-0.5)*L_*k; w=Wd/2*k*(math.sin(math.pi*tt)**0.55)*(1-0.35*tt**3)
            ps.append(pt(u,-w+off))
        return ps
    dr.polygon([(x,y+16*S) for x,y in outline(1.0)],fill=(0,20,30,120))
    dr.polygon([(x,y+7*S) for x,y in outline(1.0)],fill=tuple(int(c*0.6) for c in col)+(255,))
    dr.polygon(outline(1.0),fill=col+(255,))
    dr.line([pt(-L_*0.47,0),pt(L_*0.47,0)],fill=stripe+(255,),width=9*S)
    return lay.resize((W,H),Image.LANCZOS)
def foam(cx,cy,ang):
    lay=Image.new('L',(W,H),0); dr=ImageDraw.Draw(lay)
    a=math.radians(ang)
    for i in range(260):
        u=rng.uniform(-0.6,0.6)*560; v=rng.normal(0,42)
        x=cx+u*math.cos(a)-v*math.sin(a); y=cy+12+(u*math.sin(a)+v*math.cos(a))*0.38
        r=rng.uniform(3,13); dr.ellipse([x-r*1.6,y-r*0.5,x+r*1.6,y+r*0.5],fill=int(rng.uniform(120,255)))
    return lay.filter(ImageFilter.GaussianBlur(2.5))
canvas=bg.convert('RGBA')
B=[(cv(232,700),70,(255,214,10),(230,40,40)),(cv(372,690),112,(250,250,245),(0,170,190))]
for (x,y),ang,c,st in B:
    fm=foam(x,y+18,ang); canvas.paste((255,255,255,255),(0,0),fm)
    canvas=Image.alpha_composite(canvas,board(x,y+18,ang,c,st))
pl=Image.new('RGBA',(W,H),(0,0,0,0)); pl.paste(Pb.convert('RGBA'),(int(OX),int(OY)),Mb)
canvas=Image.alpha_composite(canvas,pl); canvas=Image.alpha_composite(canvas,hair)
# splash in front of feet
for (x,y),ang,_,_ in B:
    fm=foam(x,y+30,ang).point(lambda v:v*0.55); canvas.paste((255,255,255,255),(0,0),fm)
# ---------- text
dr=ImageDraw.Draw(canvas)
F9=lambda z: ImageFont.truetype('mont900.ttf',z)
def ctext(y,txt,font,fill,shadow=True):
    w=dr.textlength(txt,font=font); x=(W-w)/2
    if shadow:
        sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text((x+4,y+6),txt,font=font,fill=(0,20,50,150))
        canvas.alpha_composite(sl.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(canvas).text((x,y),txt,font=font,fill=fill)
ctext(105,'BON POUR',F9(150),(255,255,255))
ctext(285,'UN COURS DE SURF',F9(88),(255,210,0))
ctext(390,'DE 1H30',F9(88),(255,255,255))
fi=ImageFont.truetype('inter-latin-700-normal.ttf',44); txt='VENDREDI 8 JANVIER · 8H30'
w=dr.textlength(txt,font=fi); x0=(W-w)/2-36
dr=ImageDraw.Draw(canvas); dr.rounded_rectangle([x0,520,W-x0,598],radius=39,fill=(255,255,255))
dr.text(((W-w)/2,532),txt,font=fi,fill=(20,50,90))
# bubble
bx0,by0,bx1,by1=60,612,470,736
bl=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(bl)
mx,my=cv(262,300)
bd.ellipse([bx0,by0,bx1,by1],fill=(255,255,255,255),outline=(20,20,20,255),width=5)
bd.polygon([(370,726),(425,716),(mx-18,my-38)],fill=(255,255,255,255))
bd.line([(368,728),(mx-18,my-38),(428,716)],fill=(20,20,20,255),width=5)
fb=F9(56); tw=bd.textlength('ÇA FARTE !',font=fb); bd.text(((bx0+bx1-tw)/2,by0+30),'ÇA FARTE !',font=fb,fill=(15,15,15,255))
canvas=Image.alpha_composite(canvas,bl)
canvas.convert('RGB').save('bon_surf.jpg',quality=95)
