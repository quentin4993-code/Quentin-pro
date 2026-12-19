import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
a=Image.open('brice_11.png'); b=Image.open('brice_12.png')
# hair from seed 12 (head zone) onto seed 11
m=Image.new('L',a.size,0); ImageDraw.Draw(m).ellipse([240,395,335,530],fill=255); m=m.filter(ImageFilter.GaussianBlur(6))
a.paste(b,(0,0),m)
W,H=1080,1920
img=a.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
from scipy import ndimage as ndi
src=Image.open('../surf/src.jpg').convert('RGB'); lab=np.load('../surf/lab.npy'); sh,sw=lab.shape
sf=np.asarray(src,np.float32); X=np.arange(sw)[None,:].repeat(sh,0); Yi=np.arange(sh)[:,None]
gb=ndi.gaussian_filter((sf[...,1]-sf[...,2])*(lab==4),4)/np.maximum(ndi.gaussian_filter((lab==4).astype(float),4),1e-3)
up=(lab==4)&((X<300)|((X<345)&(gb>2.2)))&~((Yi>410)&(X>308))
lb,n=ndi.label(up); sz=ndi.sum(up,lb,range(1,n+1)); up=lb==(1+np.argmax(sz)); up=ndi.binary_closing(up,iterations=2)&(lab==4)
qcl=up|((X<305)&(lab==6))
girl=(lab>0)&~qcl&~((X<300)&np.isin(lab,[2,11,9,10]))&~((X<300)&np.isin(lab,[14,15]))
girl=girl&~((X<300)&(Yi<330))
qface=(X<300)&(lab==11)
qhands=(X<300)&np.isin(lab,[14,15])&(Yi>380)
S=1.1*1.875; ox=int(288-267*1.1)*1.875; oy=int(900-700*1.1)*1.875
big=src.resize((round(sw*S),round(sh*S)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
def mk(a,er=0,bl=1.5):
    m=Image.fromarray((a*255).astype(np.uint8)).resize(big.size,Image.LANCZOS)
    if er: m=m.filter(ImageFilter.MinFilter(er))
    return m.filter(ImageFilter.GaussianBlur(bl))
for msk,er,bl in [(girl,3,1.2),(qface,5,2.5),(qhands,3,1.2)]:
    img.paste(big,(round(ox),round(oy)),mk(msk,er,bl))
img=img.convert('RGBA')
F='../surf/'
F9=lambda z: ImageFont.truetype(F+'mont900.ttf',z)
def ctext(y,txt,font,fill):
    global img
    dr=ImageDraw.Draw(img); w=dr.textlength(txt,font=font); x=(W-w)/2
    sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text((x+3,y+5),txt,font=font,fill=(0,15,40,170))
    img=Image.alpha_composite(img,sl.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).text((x,y),txt,font=font,fill=fill)
ctext(70,'BON POUR',F9(140),(255,255,255))
ctext(235,'UN COURS DE SURF',F9(86),(255,212,0))
ctext(335,'DE 1H30',F9(86),(255,255,255))
dr=ImageDraw.Draw(img); fi=ImageFont.truetype(F+'inter-latin-700-normal.ttf',42); txt='VENDREDI 8 JANVIER · 8H30'
w=dr.textlength(txt,font=fi); x0=(W-w)/2-34
dr.rounded_rectangle([x0,460,W-x0,534],radius=37,fill=(255,255,255,235)); dr.text(((W-w)/2,471),txt,font=fi,fill=(20,45,80))
# bubble
bl=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(bl)
bx0,by0,bx1,by1=225,578,585,690
hx,hy=530,800
bd.ellipse([bx0,by0,bx1,by1],fill=(255,255,255,255),outline=(25,25,25,255),width=4)
bd.polygon([(455,682),(505,672),(hx,hy)],fill=(255,255,255,255))
bd.line([(452,684),(hx,hy),(508,673)],fill=(25,25,25,255),width=4)
fb=F9(52); tw=bd.textlength('ÇA FARTE !',font=fb); bd.text(((bx0+bx1-tw)/2,by0+26),'ÇA FARTE !',font=fb,fill=(15,15,15,255))
img=Image.alpha_composite(img,bl)
img.convert('RGB').save('final.jpg',quality=94)
