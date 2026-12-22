import numpy as np,json,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
W,H=1080,1920; K=W/576
base=Image.open(sys.argv[1]).convert('RGB')
img=base.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,50,2))
info=json.load(open('sinfo3.json'))
arr=np.asarray(img,np.float32)
for src,lb in [('p1.jpg','lab1.npy'),('q.jpg','labq.npy')]:
    s_,ox,oy=info[src]; im=Image.open(src).convert('RGB'); lab=np.load(lb); f=lab==11
    if src=='p1.jpg':
        e=Image.new('L',im.size,0); ImageDraw.Draw(e).ellipse([66,58,123,122],fill=255); f=np.asarray(e)>0
    f=ndi.binary_erosion(f,iterations=2)
    S=s_*K; nw,nh=round(im.width*S),round(im.height*S); X,Y=round(ox*K),round(oy*K)
    face=np.asarray(im.resize((nw,nh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80 if src=='p1.jpg' else 30,2)),np.float32)
    fm=np.asarray(Image.fromarray((f*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(3)),np.float32)/255
    big=np.zeros_like(arr); M=np.zeros((H,W),np.float32)
    x0,y0=max(X,0),max(Y,0); x1,y1=min(X+nw,W),min(Y+nh,H)
    big[y0:y1,x0:x1]=face[y0-Y:y1-Y,x0-X:x1-X]; M[y0:y1,x0:x1]=fm[y0-Y:y1-Y,x0-X:x1-X]
    sel=M>0.5
    # lighting match: neck/skin of generated image just below the face
    ring=ndi.binary_dilation(sel,iterations=25)&~ndi.binary_dilation(sel,iterations=6)
    tgt=arr[sel]; srcp=big[sel]
    # match brightness/colour gently to generated face region
    for c in range(3):
        mu_s,sd_s=srcp[:,c].mean(),srcp[:,c].std()+1e-3; mu_t=tgt[:,c].mean()
        big[...,c]=(big[...,c]-mu_s)+ (mu_s*0.3+mu_t*0.7)
    arr=arr*(1-M[...,None])+big*M[...,None]
img=Image.fromarray(arr.clip(0,255).astype(np.uint8)); img.save('stand3_faces.png')
img=img.convert('RGBA'); F='../surf/'
F9=lambda z: ImageFont.truetype(F+'mont900.ttf',z)
g=np.zeros((H,W),np.float32); g[:430]=np.linspace(0.55,0,430)[:,None]
ov=Image.new('RGBA',(W,H),(0,20,25,0)); ov.putalpha(Image.fromarray((g*255).astype(np.uint8))); img=Image.alpha_composite(img,ov)
def ctext(y,txt,font,fill):
    global img
    dr=ImageDraw.Draw(img); w=dr.textlength(txt,font=font); x=(W-w)/2
    sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text((x+3,y+5),txt,font=font,fill=(0,10,20,190))
    img=Image.alpha_composite(img,sl.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).text((x,y),txt,font=font,fill=fill)
ctext(60,'BON POUR',F9(130),(255,255,255))
ctext(215,'UNE SORTIE CANYONING',F9(70),(255,212,0))
dr=ImageDraw.Draw(img); fi=ImageFont.truetype(F+'inter-latin-700-normal.ttf',42); txt='À LA RÉUNION'
w=dr.textlength(txt,font=fi); x0=(W-w)/2-38
dr.rounded_rectangle([x0,320,W-x0,394],radius=37,fill=(255,255,255,240)); dr.text(((W-w)/2,331),txt,font=fi,fill=(15,70,80))
img.convert('RGB').save('bon_canyoning_v3.jpg',quality=94)
