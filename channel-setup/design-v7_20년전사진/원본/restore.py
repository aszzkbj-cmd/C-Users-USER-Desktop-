import numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
src=Image.open('selfie.png').convert('RGB')
X0,Y0,S=195,45,390
crop=np.asarray(src.crop((X0,Y0,X0+S,Y0+S))).astype(np.float32)/255
es=ort.InferenceSession('models/esrgan.onnx')
up=es.run(None,{'input':crop.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
up=np.clip(up,0,1); Image.fromarray((up*255).astype(np.uint8)).save('up4.png')
sc=up.shape[0]/S
# landmarks in full selfie coords
pts=np.array([[375,185],[505,225],[395,365]],float)
pts=(pts-[X0,Y0])*sc
tpl=np.array([[192.98,239.95],[318.9,240.19],[257.2,371.25]])
# affine mapping template->up (for sampling)
A=np.c_[tpl,np.ones(3)]; M=np.linalg.solve(A,pts)  # 3x2
upI=Image.fromarray((up*255).astype(np.uint8))
coef=(M[0,0],M[1,0],M[2,0],M[0,1],M[1,1],M[2,1])
face=upI.transform((512,512),Image.AFFINE,coef,resample=Image.BICUBIC)
face.save('aligned.png')
g=ort.InferenceSession('models/gfpgan.onnx')
x=(np.asarray(face).astype(np.float32)/255-0.5)/0.5
o=g.run(None,{'input':x.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
o=np.clip((o+1)/2,0,1); rf=Image.fromarray((o*255).astype(np.uint8)); rf.save('restored.png')
# inverse: up->template
A2=np.c_[pts,np.ones(3)]; Mi=np.linalg.solve(A2,tpl)
coef2=(Mi[0,0],Mi[1,0],Mi[2,0],Mi[0,1],Mi[1,1],Mi[2,1])
W=upI.size
back=rf.transform(W,Image.AFFINE,coef2,resample=Image.BICUBIC)
m=Image.new('L',(512,512),0); from PIL import ImageDraw
ImageDraw.Draw(m).rectangle((40,40,472,472),fill=255); m=m.filter(ImageFilter.GaussianBlur(28))
mb=m.transform(W,Image.AFFINE,coef2,resample=Image.BICUBIC)
out=Image.composite(back,upI,mb); out.save('final_up.png')
out.resize((800,800),Image.LANCZOS).save('final800.png')
