import onnxruntime as ort, numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
s=ort.InferenceSession('../surf/m/onnx/model.onnx')
def seg(path,out):
    im=Image.open(path).convert('RGB'); W,H=im.size
    def run(box):
        c=im.crop(box); x=np.asarray(c.resize((512,512),Image.BILINEAR),np.float32)/255
        x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]; x=x.transpose(2,0,1)[None].astype(np.float32)
        lg=s.run(None,{s.get_inputs()[0].name:x})[0][0]; w,h=box[2]-box[0],box[3]-box[1]
        return np.stack([np.asarray(Image.fromarray(l).resize((w,h),Image.BILINEAR)) for l in lg])
    acc=np.zeros((18,H,W),np.float32); cnt=np.zeros((H,W))
    boxes=[(0,0,W,H),(0,0,W,H//2+H//8),(0,H//2-H//8,W,H)]
    for b in boxes: acc[:,b[1]:b[3],b[0]:b[2]]+=run(b); cnt[b[1]:b[3],b[0]:b[2]]+=1
    lab=(acc/cnt).argmax(0).astype(np.uint8)
    m=lab>0; l,n=ndi.label(m); sz=ndi.sum(m,l,range(1,n+1)); keep=l==(1+np.argmax(sz)); lab[~keep]=0
    np.save(out,lab)
    pal=np.random.default_rng(0).integers(0,255,(18,3)).astype(np.uint8); pal[0]=0
    Image.blend(im,Image.fromarray(pal[lab]),0.55).save(out.replace('.npy','.jpg'))
seg('p1.jpg','lab1.npy'); seg('q.jpg','labq.npy')
