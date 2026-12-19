import onnxruntime as ort, numpy as np
from PIL import Image
im=Image.open('src.jpg').convert('RGB'); W,H=im.size
s=ort.InferenceSession('m/onnx/model.onnx')
def run(box):
    c=im.crop(box); x=np.asarray(c.resize((512,512),Image.BILINEAR),np.float32)/255
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]; x=x.transpose(2,0,1)[None].astype(np.float32)
    lg=s.run(None,{s.get_inputs()[0].name:x})[0][0]  # 18x128x128
    w,h=box[2]-box[0],box[3]-box[1]
    up=np.stack([np.asarray(Image.fromarray(l).resize((w,h),Image.BILINEAR)) for l in lg])
    return up
full=np.zeros((18,H,W),np.float32); cnt=np.zeros((H,W),np.float32)
for box in [(0,0,W,H),(0,150,380,787),(240,150,W,787),(150,180,450,500)]:
    u=run(box); full[:,box[1]:box[3],box[0]:box[2]]+=u; cnt[box[1]:box[3],box[0]:box[2]]+=1
lab=(full/cnt).argmax(0).astype(np.uint8); np.save('lab.npy',lab)
pal=np.array([[0,0,0],[255,0,0],[255,200,0],[0,255,255],[0,200,0],[100,0,100],[0,0,255],[200,100,0],[50,50,50],[255,0,255],[150,0,255],[255,180,150],[100,255,100],[100,100,255],[255,100,100],[255,255,0],[128,128,0],[0,128,128]],np.uint8)
Image.blend(im,Image.fromarray(pal[lab]),0.6).save('seg.jpg')
