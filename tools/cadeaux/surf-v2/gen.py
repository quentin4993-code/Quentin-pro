import torch,numpy as np,sys,time
from PIL import Image,ImageFilter
from diffusers import StableDiffusionInpaintPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
src=Image.open('../surf/src.jpg').convert('RGB'); lab=np.load('../surf/lab.npy')
W,H=576,1024; s=1.1; OX=int(288-267*s); OY=int(900-700*s)
pm=Image.fromarray(((lab>0)*255).astype(np.uint8))
can=Image.new('RGB',(W,H),(90,140,170)); m=Image.new('L',(W,H),0)
can.paste(src.resize((int(590*s),int(787*s)),Image.LANCZOS),(OX,OY),pm.resize((int(590*s),int(787*s)),Image.LANCZOS))
m.paste(pm.resize((int(590*s),int(787*s)),Image.LANCZOS),(OX,OY))
keep=m.point(lambda v:255 if v>128 else 0).filter(ImageFilter.MinFilter(3))
mask=Image.eval(keep,lambda v:255-v)
can.save('init.png'); mask.save('mask.png')
p=StableDiffusionInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',variant='fp16',torch_dtype=torch.float16,safety_checker=None,cache_dir='hf').to(torch.float32)
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
pr=sys.argv[1]; neg='cartoon, painting, drawing, blurry, deformed, extra people, text, watermark, lowres'
for seed in [int(x) for x in sys.argv[2].split(',')]:
    t=time.time()
    im=p(prompt=pr,negative_prompt=neg,image=can,mask_image=mask,width=W,height=H,num_inference_steps=22,guidance_scale=7.5,generator=torch.Generator().manual_seed(seed)).images[0]
    im.save(f'out_{sys.argv[3]}_{seed}.png'); print(seed,time.time()-t,flush=True)
