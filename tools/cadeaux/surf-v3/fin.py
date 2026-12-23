import torch,numpy as np,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
img=Image.open('surf_8.png').convert('RGB'); info=json.load(open('info.json'))
# hair: inpaint around Quentin head (face kept)
p=StableDiffusionInpaintPipeline.from_pretrained('Uminosachi/realisticVisionV51_v51VAE-inpainting',torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,feature_extractor=None,cache_dir='../sd/hf')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
km=Image.open('mask.png')  # 255 = generated area
box=(100,240,300,440)
m=Image.new('L',img.size,0); ImageDraw.Draw(m).ellipse([160,262,240,385],fill=255)
m=Image.fromarray(np.minimum(np.asarray(m),np.asarray(km.filter(ImageFilter.MinFilter(5))))).filter(ImageFilter.GaussianBlur(2))
c=img.crop(box); mc=m.crop(box)
r=p(prompt='photo of a man with long straight blond hair down to his shoulders, surfer, yellow surf suit, beach, sunlight, realistic',negative_prompt='helmet, cap, hat, short hair, dark hair, cartoon, blurry',image=c.resize((512,512),Image.LANCZOS),mask_image=mc.resize((512,512)),width=512,height=512,num_inference_steps=24,guidance_scale=7,generator=torch.Generator().manual_seed(3)).images[0]
img.paste(r.resize(c.size,Image.LANCZOS),box[:2],mc)
img.save('surf_hair.png')
