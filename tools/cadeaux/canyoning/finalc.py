import numpy as np,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
W,H=1080,1920; K=W/576
img=Image.open('jump_fix.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
for line in open('jump.log'):
    m=re.match(r'^(p1\.jpg|q\.jpg) ([\d.]+) ([\d.-]+) ([\d.-]+)',line)
    if not m: continue
    src,s,ox,oy=m.group(1),*map(float,m.groups()[1:])
    lb={'p1.jpg':'lab1.npy','q.jpg':'labq.npy'}[src]
    im=Image.open(src).convert('RGB'); lab=np.load(lb)
    f=ndi.binary_erosion(lab==11,iterations=3)
    S=s*K; nw,nh=round(im.width*S),round(im.height*S)
    fm=Image.fromarray((f*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2.5))
    img.paste(im.resize((nw,nh),Image.LANCZOS),(round(ox*K),round(oy*K)),fm)
img=img.convert('RGBA'); F='../surf/'
F9=lambda z: ImageFont.truetype(F+'mont900.ttf',z)
# bottom gradient for readability
g=np.zeros((H,W),np.float32); g[1250:]=np.linspace(0,0.55,H-1250)[:,None]
ov=Image.new('RGBA',(W,H),(0,25,35,0)); ov.putalpha(Image.fromarray((g*255).astype(np.uint8))); img=Image.alpha_composite(img,ov)
def ctext(y,txt,font,fill):
    global img
    dr=ImageDraw.Draw(img); w=dr.textlength(txt,font=font); x=(W-w)/2
    sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text((x+3,y+5),txt,font=font,fill=(0,10,20,190))
    img=Image.alpha_composite(img,sl.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).text((x,y),txt,font=font,fill=fill)
ctext(1400,'BON POUR',F9(140),(255,255,255))
ctext(1570,'UNE SORTIE CANYONING',F9(70),(255,212,0))
dr=ImageDraw.Draw(img); fi=ImageFont.truetype(F+'inter-latin-700-normal.ttf',46); txt='À LA RÉUNION'
w=dr.textlength(txt,font=fi); x0=(W-w)/2-40
dr.rounded_rectangle([x0,1690,W-x0,1770],radius=40,fill=(255,255,255,240)); dr.text(((W-w)/2,1702),txt,font=fi,fill=(15,70,80))
img.convert('RGB').save('bon_canyoning.jpg',quality=94)
