import numpy as np, torch, math
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
src=np.asarray(Image.open('../surf/src.jpg').convert('RGB'),np.float32); lab=np.load('../surf/lab.npy'); sh,sw=lab.shape
X=np.arange(sw)[None,:].repeat(sh,0); Yi=np.arange(sh)[:,None]
gb=ndi.gaussian_filter((src[...,1]-src[...,2])*(lab==4),4)/np.maximum(ndi.gaussian_filter((lab==4).astype(float),4),1e-3)
up=(lab==4)&((X<300)|((X<345)&(gb>2.2)))&~((Yi>410)&(X>308))
lb,n=ndi.label(up); sz=ndi.sum(up,lb,range(1,n+1)); up=lb==(1+np.argmax(sz)); up=ndi.binary_closing(up,iterations=2)&(lab==4)
cl=up|((X<305)&(lab==6))
s=1.1; OX=int(288-267*s); OY=int(900-700*s); W,H=576,1024
def place(a):
    m=Image.fromarray((a*255).astype(np.uint8)).resize((int(sw*s),int(sh*s)),Image.LANCZOS)
    c=Image.new('L',(W,H),0); c.paste(m,(OX,OY)); return np.asarray(c,np.float32)/255
person=place(lab>0); face=place((lab==11)&(X<300)); hands=place(((lab==14)|(lab==15))&(X<300)&(Yi>380))
Mc=place(cl); Mc=ndi.grey_dilation(Mc,size=(5,5))*np.clip(person*1.3,0,1)*(1-hands)*(1-face)
im=np.asarray(Image.open('fixed.png').convert('RGB'),np.float32)/255
V=im.max(-1); Vs=ndi.gaussian_filter(V,1.0)*0.6+V*0.4
Vn=np.clip(Vs/np.percentile(Vs[Mc>0.5],99.5),0,1)
col=(0.10+0.80*Vn)[...,None]*np.array([1.0,0.80,0.10])
out=im*(1-Mc[...,None])+col*Mc[...,None]
img=Image.fromarray((out.clip(0,1)*255).astype(np.uint8))
# rough hair
fx0,fx1,fy0,fy1=261,313,427,485; fw,fh=fx1-fx0,fy1-fy0; cx=(fx0+fx1)/2
S=4; hl=Image.new('L',(W*S,H*S),0); hd=ImageDraw.Draw(hl)
pts=[]
for i in range(41):
    a=math.pi+math.pi*i/40; pts.append((cx+math.cos(a)*fw*0.66, fy0+fh*0.1+math.sin(a)*fh*0.45))
bot=fy1+fh*0.55
pts+=[(cx+fw*0.72,fy0+fh*0.5),(cx+fw*0.78,bot),(cx+fw*0.45,bot+3),(cx+fw*0.42,fy0+fh*0.35),(cx,fy0+fh*0.12),(cx-fw*0.42,fy0+fh*0.35),(cx-fw*0.45,bot+3),(cx-fw*0.78,bot),(cx-fw*0.72,fy0+fh*0.5)]
hd.polygon([(x*S,y*S) for x,y in pts],fill=255)
hm=np.asarray(hl.resize((W,H),Image.LANCZOS),np.float32)/255*(1-face)
rng=np.random.default_rng(1); tex=ndi.gaussian_filter(rng.normal(0,1,(H,W)),(3,0.6))
hc=np.clip(0.62+0.12*tex[...,None],0,1)*np.array([0.95,0.80,0.45])
arr=np.asarray(img,np.float32)/255; arr=arr*(1-hm[...,None])+hc*hm[...,None]
img=Image.fromarray((arr.clip(0,1)*255).astype(np.uint8)); img.save('brice_init.png')
mask=np.clip(np.maximum(Mc,ndi.grey_dilation(hm,size=(7,7))*(1-face)),0,1)
mask=Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
mask.save('brice_mask.png')
p=StableDiffusionInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',variant='fp16',torch_dtype=torch.float16,safety_checker=None,cache_dir='hf').to(torch.float32)
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
box=(20,340,372,964); c=img.crop(box); m=mask.crop(box)
for seed,st in [(11,0.6),(12,0.75)]:
    r=p(prompt='a man with long straight blond hair down to his shoulders, wearing a bright yellow tracksuit jacket and yellow pants, standing on a surfboard, sunset backlight, realistic photo, 35mm',
        negative_prompt='cartoon, painting, blurry, deformed, text, watermark, lowres, extra limbs, bald',
        image=c.resize((512,896),Image.LANCZOS),mask_image=m.resize((512,896)),width=512,height=896,num_inference_steps=24,guidance_scale=7.5,strength=st,generator=torch.Generator().manual_seed(seed)).images[0]
    r=r.resize(c.size,Image.LANCZOS); o=img.copy(); o.paste(r,box[:2],m.filter(ImageFilter.GaussianBlur(2))); o.save(f'brice_{seed}.png')
