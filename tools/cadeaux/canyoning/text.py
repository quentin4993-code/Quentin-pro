import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920
img=Image.open('heads_final.png').convert('RGB')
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
