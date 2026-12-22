import torch,numpy as np,math,sys
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as ndi
from diffusers import StableDiffusionControlNetInpaintPipeline, ControlNetModel, DPMSolverMultistepScheduler
torch.set_num_threads(4)
W,H=576,1024
A=dict(nose=(170,300),neck=(170,338),rs=(140,345),re=(112,292),rw=(98,236),ls=(200,345),le=(228,292),lw=(242,236),
       rh=(152,470),rk=(140,545),ra=(168,610),lh=(190,470),lk=(205,548),la=(228,606),reye=(163,293),leye=(177,293),rear=(155,298),lear=(185,298))
B=dict(nose=(400,262),neck=(400,300),rs=(370,306),re=(350,255),rw=(346,200),ls=(430,306),le=(462,350),lw=(476,394),
       rh=(382,432),rk=(362,502),ra=(342,572),lh=(420,432),lk=(445,492),la=(452,562),reye=(393,255),leye=(407,255),rear=(385,260),lear=(415,260))
order=['nose','neck','rs','re','rw','ls','le','lw','rh','rk','ra','lh','lk','la','reye','leye','rear','lear']
limb=[[2,3],[2,6],[3,4],[4,5],[6,7],[7,8],[2,9],[9,10],[10,11],[2,12],[12,13],[13,14],[2,1],[1,15],[15,17],[1,16],[16,18]]
cols=[[255,0,0],[255,85,0],[255,170,0],[255,255,0],[170,255,0],[85,255,0],[0,255,0],[0,255,85],[0,255,170],[0,255,255],[0,170,255],[0,85,255],[0,0,255],[85,0,255],[170,0,255],[255,0,255],[255,0,170],[255,0,85]]
pose=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(pose)
for P in (A,B):
    pts=[P[k] for k in order]
    for i,(a,b) in enumerate(limb):
        x1,y1=pts[a-1];x2,y2=pts[b-1]; L=math.hypot(x2-x1,y2-y1); ang=math.atan2(y2-y1,x2-x1); mx,my=(x1+x2)/2,(y1+y2)/2
        poly=[(mx+math.cos(ang)*L/2*c-math.sin(ang)*4*s_, my+math.sin(ang)*L/2*c+math.cos(ang)*4*s_) for c,s_ in [(1,1),(1,-1),(-1,-1),(-1,1)]]
        d.polygon(poly,fill=tuple(int(v*0.6) for v in cols[i]))
    for i,(x,y) in enumerate(pts): d.ellipse([x-4,y-4,x+4,y+4],fill=tuple(cols[i]))
pose.save('pose.png')
# faces
init=Image.fromarray(np.random.default_rng(0).integers(90,140,(H,W,3)).astype(np.uint8)); keep=Image.new('L',(W,H),0)
for src,lb,P,fw in [('p1.jpg','lab1.npy',A,34),('q.jpg','labq.npy',B,34)]:
    im=Image.open(src).convert('RGB'); lab=np.load(lb); f=lab==11; ys,xs=np.where(f)
    s=fw/(xs.max()-xs.min()); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
    nw,nh=round(im.width*s),round(im.height*s); ox=P['nose'][0]-cx*s; oy=P['nose'][1]-cy*s
    fm=Image.fromarray((ndi.binary_erosion(f,iterations=3)*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS)
    init.paste(im.resize((nw,nh),Image.LANCZOS),(round(ox),round(oy)),fm); keep.paste(fm,(round(ox),round(oy)),fm)
    print(src,s,ox,oy)
init.save('jinit.png'); mask=Image.eval(keep.point(lambda v:255 if v>200 else 0),lambda v:255-v); mask.save('jmask.png')
cn=ControlNetModel.from_pretrained('lllyasviel/control_v11p_sd15_openpose',variant='fp16',torch_dtype=torch.float16,cache_dir='../sd/hf')
p=StableDiffusionControlNetInpaintPipeline.from_pretrained('stable-diffusion-v1-5/stable-diffusion-inpainting',controlnet=cn,variant='fp16',torch_dtype=torch.float16,safety_checker=None,cache_dir='../sd/hf').to(torch.float32)
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
pr="two men jumping together into a turquoise natural pool below a tall waterfall, canyoning in Reunion island, both wearing black neoprene wetsuits, red climbing helmets and harnesses, mid-air, water splashes, steep green tropical cliffs, black basalt rocks, sunny day, realistic action photo, 35mm, sharp"
neg='cartoon, painting, drawing, 3d render, blurry, deformed, bad anatomy, extra limbs, extra people, text, watermark, lowres'
for seed in [int(x) for x in sys.argv[1].split(',')]:
    r=p(prompt=pr,negative_prompt=neg,image=init,mask_image=mask,control_image=pose,width=W,height=H,num_inference_steps=24,guidance_scale=7.5,controlnet_conditioning_scale=1.0,generator=torch.Generator().manual_seed(seed)).images[0]
    r.save(f'jump_{seed}.png'); print('seed',seed,flush=True)
