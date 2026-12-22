import torch,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
p=StableDiffusionInpaintPipeline.from_pretrained('Uminosachi/realisticVisionV51_v51VAE-inpainting',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,feature_extractor=None,cache_dir='../sd/hf')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
img=Image.open('heads_41.png').convert('RGB'); box=(215,480,471,736)
m=Image.new('L',img.size,0); ImageDraw.Draw(m).ellipse([305,602,345,640],fill=255); m=m.filter(ImageFilter.GaussianBlur(3))
c=img.crop(box); mc=m.crop(box)
r=p(prompt='man neck with grey stubble beard and black neoprene wetsuit collar, realistic photo',negative_prompt='white fur, cotton, cartoon, blurry',image=c.resize((512,512),Image.LANCZOS),mask_image=mc.resize((512,512)),width=512,height=512,num_inference_steps=24,guidance_scale=7,generator=torch.Generator().manual_seed(5)).images[0]
img.paste(r.resize(c.size,Image.LANCZOS),box[:2],mc); img.save('heads_final.png')
