import numpy as np,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
W,H=1080,1920; K=W/576
img=Image.open('surf_both.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,50,2))
s,ox,oy=json.load(open('info.json'))['../cany/q.jpg']
im=Image.open('../cany/q.jpg').convert('RGB'); lab=np.load('../cany/labq.npy')
f=ndi.binary_erosion(lab==11,iterations=2); S=s*K; nw,nh=round(im.width*S),round(im.height*S)
fm=Image.fromarray((f*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(3))
img.paste(im.resize((nw,nh),Image.LANCZOS),(round(ox*K),round(oy*K)),fm)
img=img.convert('RGBA'); F='../surf/'
F9=lambda z: ImageFont.truetype(F+'mont900.ttf',z)
g=np.zeros((H,W),np.float32); g[:460]=np.linspace(0.5,0,460)[:,None]
ov=Image.new('RGBA',(W,H),(0,20,40,0)); ov.putalpha(Image.fromarray((g*255).astype(np.uint8))); img=Image.alpha_composite(img,ov)
def ctext(y,txt,font,fill):
    global img
    dr=ImageDraw.Draw(img); w=dr.textlength(txt,font=font); x=(W-w)/2
    sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text((x+3,y+5),txt,font=font,fill=(0,10,30,190))
    img=Image.alpha_composite(img,sl.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).text((x,y),txt,font=font,fill=fill)
ctext(40,'BON POUR',F9(130),(255,255,255))
ctext(195,'UN COURS DE SURF',F9(80),(255,212,0))
ctext(290,'DE 1H30',F9(80),(255,255,255))
dr=ImageDraw.Draw(img); fi=ImageFont.truetype(F+'inter-latin-700-normal.ttf',42); txt='VENDREDI 8 JANVIER · 9H30'
w=dr.textlength(txt,font=fi); x0=(W-w)/2-36
dr.rounded_rectangle([x0,400,W-x0,474],radius=37,fill=(255,255,255,240)); dr.text(((W-w)/2,411),txt,font=fi,fill=(20,45,80))
bl=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(bl)
bx0,by0,bx1,by1=520,505,880,615; tip=(440,640)
bd.ellipse([bx0,by0,bx1,by1],fill=(255,255,255,255),outline=(25,25,25,255),width=4)
bd.polygon([(560,592),(600,606),tip],fill=(255,255,255,255)); bd.line([(558,594),tip,(602,607)],fill=(25,25,25,255),width=4)
fb=F9(52); tw=bd.textlength('ÇA FARTE !',font=fb); bd.text(((bx0+bx1-tw)/2,by0+24),'ÇA FARTE !',font=fb,fill=(15,15,15,255))
img=Image.alpha_composite(img,bl); img.convert('RGB').save('/home/user/Quentin-pro/out/Bon-Cours-Surf-V3-9h30.jpg',quality=94)
