import torch,numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
p=StableDiffusionInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',variant='fp16',torch_dtype=torch.float16,safety_checker=None,cache_dir='hf').to(torch.float32)
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
neg='cartoon, painting, blurry, deformed, text, watermark, lowres, extra limbs'
def inpaint(img,box,mask_full,prompt,seed=5,strength=1.0,sz=512):
    c=img.crop(box); m=mask_full.crop(box); w,h=c.size
    r=p(prompt=prompt,negative_prompt=neg,image=c.resize((sz,sz),Image.LANCZOS),mask_image=m.resize((sz,sz)),width=sz,height=sz,num_inference_steps=22,guidance_scale=7.5,strength=strength,generator=torch.Generator().manual_seed(seed)).images[0]
    r=r.resize((w,h),Image.LANCZOS); fm=m.filter(ImageFilter.GaussianBlur(3))
    img.paste(r,box[:2],fm); return img
img=Image.open('out_a_1.png').convert('RGB')
pm=Image.open('mask.png')  # 255 = background
# 1 board piece near raised hand (background only)
m=Image.new('L',img.size,0); d=ImageDraw.Draw(m); d.polygon([(70,340),(160,370),(175,450),(120,440),(75,400)],fill=255)
m=Image.fromarray(np.minimum(np.asarray(m),np.asarray(pm.filter(ImageFilter.MinFilter(3)))))
img=inpaint(img,(0,250,256,506),m,'ocean waves at sunset, golden light reflections on water, realistic photo',seed=7)
# 2 bare foot -> shoe
m=Image.new('L',img.size,0); d=ImageDraw.Draw(m); d.ellipse([250,850,305,905],fill=255)
img=inpaint(img,(150,740,406,996),m,'a sneaker standing on a white surfboard, water splashes, sunset, realistic photo',seed=3)
img.save('fixed.png')
