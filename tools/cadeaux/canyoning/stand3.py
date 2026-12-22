import torch,numpy as np,math,sys,json
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as ndi
from diffusers import StableDiffusionControlNetInpaintPipeline, ControlNetModel, DPMSolverMultistepScheduler
torch.set_num_threads(4)
W,H=576,1024
def head(nx,ny): return dict(nose=(nx,ny),reye=(nx-9,ny-9),leye=(nx+9,ny-9),rear=(nx-20,ny-4),lear=(nx+20,ny-4))
A=dict(neck=(190,358),rs=(122,380),re=(98,482),rw=(132,412),ls=(258,380),le=(270,488),lw=(262,588),
       rh=(160,612),rk=(156,805),ra=(150,1000),lh=(224,612),lk=(232,805),la=(238,1000),**head(190,300))
B=dict(neck=(388,348),rs=(322,370),re=(300,472),rw=(316,566),ls=(454,370),le=(486,466),lw=(462,548),
       rh=(354,604),rk=(348,795),ra=(342,995),lh=(422,604),lk=(430,795),la=(436,995),**head(388,290))
order=['nose','neck','rs','re','rw','ls','le','lw','rh','rk','ra','lh','lk','la','reye','leye','rear','lear']
limb=[[2,3],[2,6],[3,4],[4,5],[6,7],[7,8],[2,9],[9,10],[10,11],[2,12],[12,13],[13,14],[2,1],[1,15],[15,17],[1,16],[16,18]]
cols=[[255,0,0],[255,85,0],[255,170,0],[255,255,0],[170,255,0],[85,255,0],[0,255,0],[0,255,85],[0,255,170],[0,255,255],[0,170,255],[0,85,255],[0,0,255],[85,0,255],[170,0,255],[255,0,255],[255,0,170],[255,0,85]]
pose=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(pose)
for P in (A,B):
    pts=[P[k] for k in order]
    for i,(a,b) in enumerate(limb):
        x1,y1=pts[a-1];x2,y2=pts[b-1]; L=math.hypot(x2-x1,y2-y1); ang=math.atan2(y2-y1,x2-x1); mx,my=(x1+x2)/2,(y1+y2)/2
        poly=[(mx+math.cos(ang)*L/2*c-math.sin(ang)*5*s_, my+math.sin(ang)*L/2*c+math.cos(ang)*5*s_) for c,s_ in [(1,1),(1,-1),(-1,-1),(-1,1)]]
        d.polygon(poly,fill=tuple(int(v*0.6) for v in cols[i]))
    for i,(x,y) in enumerate(pts): d.ellipse([x-5,y-5,x+5,y+5],fill=tuple(cols[i]))
pose.save('spose.png')
init=Image.fromarray(np.random.default_rng(0).integers(90,140,(H,W,3)).astype(np.uint8)); keep=Image.new('L',(W,H),0); info={}
for src,lb,P,fw in [('p1.jpg','lab1.npy',A,58),('q.jpg','labq.npy',B,58)]:
    im=Image.open(src).convert('RGB'); lab=np.load(lb); f=lab==11
    if src=='p1.jpg':
        e=Image.new('L',im.size,0); ImageDraw.Draw(e).ellipse([66,58,123,122],fill=255); f=np.asarray(e)>0
    ys,xs=np.where(f)
    s=fw/(xs.max()-xs.min()); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2+ (ys.max()-ys.min())*0.05
    nw,nh=round(im.width*s),round(im.height*s); ox=P['nose'][0]-cx*s; oy=P['nose'][1]-cy*s
    fm=Image.fromarray((ndi.binary_erosion(f,iterations=1)*255).astype(np.uint8)).resize((nw,nh),Image.LANCZOS)
    init.paste(im.resize((nw,nh),Image.LANCZOS),(round(ox),round(oy)),fm); keep.paste(fm,(round(ox),round(oy)),fm); info[src]=(s,ox,oy)
json.dump(info,open('sinfo3.json','w'))
init.save('sinit3.png'); mask=Image.eval(keep.point(lambda v:255 if v>200 else 0),lambda v:255-v); mask.save('smask3.png')
RV='Uminosachi/realisticVisionV51_v51VAE-inpainting'
cn=ControlNetModel.from_pretrained('lllyasviel/control_v11p_sd15_openpose',variant='fp16',torch_dtype=torch.float32,cache_dir='../sd/hf')
p=StableDiffusionControlNetInpaintPipeline.from_pretrained(RV,controlnet=cn,torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False,feature_extractor=None,cache_dir='../sd/hf')
p.scheduler=DPMSolverMultistepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
pr="RAW photo of two men canyoning in Reunion island, standing side by side on wet black basalt rocks next to a waterfall and a turquoise natural pool, both wearing black neoprene wetsuits, red climbing helmets, canyoning harness with carabiners and a rope, smiling, soft natural light, tropical green cliffs, DSLR, 50mm, sharp focus, high detail, realistic skin texture"
neg='goggles, diving mask, glasses, sunglasses, face mask, cartoon, painting, drawing, 3d render, cgi, anime, blurry, deformed, bad anatomy, extra limbs, extra fingers, extra people, text, watermark, lowres, oversaturated'
for seed in [int(x) for x in sys.argv[1].split(',')]:
    r=p(prompt=pr,negative_prompt=neg,image=init,mask_image=mask,control_image=pose,width=W,height=H,num_inference_steps=26,guidance_scale=6.5,controlnet_conditioning_scale=0.9,generator=torch.Generator().manual_seed(seed)).images[0]
    km=keep.point(lambda v:255 if v>200 else 0).filter(ImageFilter.GaussianBlur(1.5)); r=r.copy(); r.paste(init,(0,0),km)
    r.save(f'stand3_{seed}.png'); print('seed',seed,flush=True)
