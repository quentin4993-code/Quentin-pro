import torch,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
p=StableDiffusionInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',variant='fp16',torch_dtype=torch.float16,safety_checker=None,cache_dir='../sd/hf').to(torch.float32)
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
img=Image.open('jump_3.png').convert('RGB')
neg='bare skin, belly, navel, cartoon, blurry, deformed, text'
for box,ell,seed in [((52,300,308,556),(138,395,222,452),5),((267,260,523,516),(352,362,438,415),6)]:
    m=Image.new('L',img.size,0); ImageDraw.Draw(m).ellipse(ell,fill=255); m=m.filter(ImageFilter.GaussianBlur(2))
    c=img.crop(box); mc=m.crop(box)
    r=p(prompt='torso of a man wearing a full black neoprene wetsuit, canyoning harness belt, realistic photo',negative_prompt=neg,image=c.resize((512,512),Image.LANCZOS),mask_image=mc.resize((512,512)),width=512,height=512,num_inference_steps=22,guidance_scale=7.5,generator=torch.Generator().manual_seed(seed)).images[0]
    img.paste(r.resize(c.size,Image.LANCZOS),box[:2],mc)
img.save('jump_fix.png')
