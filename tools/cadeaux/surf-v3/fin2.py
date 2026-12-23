import torch,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as ndi
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
img=Image.open('surf_hair.png').convert('RGB'); km=np.asarray(Image.open('mask.png'))
face=(km<128); face[:,:300]=False  # girl's kept face
fm=ndi.gaussian_filter(face.astype(np.float32),1.5)
a=np.asarray(img,np.float32)/255
lift=np.clip((a**0.6)*1.25,0,1); lift=lift*np.array([1.03,0.98,0.95])
a=a*(1-fm[...,None])+np.clip(lift,0,1)*fm[...,None]
img=Image.fromarray((a*255).astype(np.uint8))
p=StableDiffusionInpaintPipeline.from_pretrained('Uminosachi/realisticVisionV51_v51VAE-inpainting',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,feature_extractor=None,cache_dir='../sd/hf')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
box=(310,272,510,472)
m=Image.new('L',img.size,0); ImageDraw.Draw(m).ellipse([370,315,455,435],fill=255)
m=np.asarray(m).copy(); m[ndi.binary_dilation(face,iterations=1)]=0
M=Image.fromarray(m).filter(ImageFilter.GaussianBlur(2))
c=img.crop(box); mc=M.crop(box)
r=p(prompt='photo of a smiling young woman with long wet brown hair, turquoise wetsuit, beach, morning sunlight, realistic',negative_prompt='cap, hat, swim cap, beads, helmet, cartoon, blurry',image=c.resize((512,512),Image.LANCZOS),mask_image=mc.resize((512,512)),width=512,height=512,num_inference_steps=24,guidance_scale=7,generator=torch.Generator().manual_seed(4)).images[0]
img.paste(r.resize(c.size,Image.LANCZOS),box[:2],mc); img.save('surf_both.png')
