import torch,numpy as np,json
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as ndi
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
p=StableDiffusionInpaintPipeline.from_pretrained('Uminosachi/realisticVisionV51_v51VAE-inpainting',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,feature_extractor=None,cache_dir='../sd/hf')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
src=Image.open('stand3_faces.png').convert('RGB'); out=Image.open('stand3_heads.png').convert('RGB')
K=1080/576; s,ox,oy=json.load(open('sinfo3.json'))['p1.jpg']
fe=[(ox+66*s)*K,(oy+58*s)*K,(ox+123*s)*K,(oy+122*s)*K]
box=(215,380,515,680)
c=src.crop(box); a=np.asarray(c,np.float32)
red=(a[...,0]>120)&(a[...,0]-a[...,1]>60)&(a[...,0]-a[...,2]>50)
lb,n=ndi.label(red); sz=ndi.sum(red,lb,range(1,n+1)); red=lb==(1+np.argmax(sz))
m=ndi.binary_dilation(ndi.binary_closing(red,iterations=4),iterations=10)
fm=Image.new('L',c.size,0); ImageDraw.Draw(fm).ellipse([fe[0]-box[0]+4,fe[1]-box[1]+6,fe[2]-box[0]-4,fe[3]-box[1]],fill=255)
m&=~(np.asarray(fm)>0)
M=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))
for seed in (41,42):
    r=p(prompt='close-up photo of a middle aged man wearing a plain glossy red climbing helmet, waterfall background, natural light, realistic, sharp',negative_prompt='goggles, sunglasses, glasses, straps on face, visor, cap, beanie, swim cap, cartoon, blurry, deformed',
        image=c.resize((512,512),Image.LANCZOS),mask_image=M.resize((512,512)),width=512,height=512,num_inference_steps=26,guidance_scale=7,strength=0.9,generator=torch.Generator().manual_seed(seed)).images[0]
    o=out.copy(); o.paste(r.resize(c.size,Image.LANCZOS),box[:2],M); o.save(f'heads_{seed}.png'); print(seed,flush=True)
