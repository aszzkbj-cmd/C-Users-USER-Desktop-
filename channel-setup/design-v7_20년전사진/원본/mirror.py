import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import onnxruntime as ort
S=1024; sc=S/390; X0,Y0=195,45
u=Image.open('up4.png').convert('RGB').resize((S,S),Image.LANCZOS)
le,re,mo=[(np.array(p,float)-[X0,Y0])*sc for p in ([375,185],[505,225],[395,365])]
ang=math.degrees(math.atan2(re[1]-le[1],re[0]-le[0]))
c=tuple(((le+re)/2).tolist())
r=u.rotate(ang,center=c,resample=Image.BICUBIC)  # level eyes
# axis x: midpoint of eyes after rotation = c[0]; nose slightly; use c[0]
ax=int(c[0]+5)
arr=np.asarray(r).copy()
left=arr[:, :ax][:, ::-1]
mir=arr.copy(); w=min(left.shape[1],S-ax); mir[:,ax:ax+w]=left[:,:w]
mirI=Image.fromarray(mir).rotate(-ang,center=c,resample=Image.BICUBIC)
k=S/800
poly=[(460,800),(455,600),(500,545),(570,480),(640,440),(700,420),(770,415),(800,430),(800,800)]
mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).polygon([(x*k,y*k) for x,y in poly],fill=255)
mask=mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(25))
filled=Image.composite(mirI,u,mask); filled.save('filled.png')
tpl=np.array([[192.98,239.95],[318.9,240.19],[257.2,371.25]]); pts=np.array([le,re,mo])
M=np.linalg.solve(np.c_[tpl,np.ones(3)],pts); coef=(M[0,0],M[1,0],M[2,0],M[0,1],M[1,1],M[2,1])
face=filled.transform((512,512),Image.AFFINE,coef,resample=Image.BICUBIC)
g=ort.InferenceSession('models/gfpgan.onnx')
x=(np.asarray(face).astype(np.float32)/255-0.5)/0.5
o=g.run(None,{'input':x.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
rf=Image.fromarray((np.clip((o+1)/2,0,1)*255).astype(np.uint8))
Mi=np.linalg.solve(np.c_[pts,np.ones(3)],tpl); coef2=(Mi[0,0],Mi[1,0],Mi[2,0],Mi[0,1],Mi[1,1],Mi[2,1])
back=rf.transform((S,S),Image.AFFINE,coef2,resample=Image.BICUBIC)
m=Image.new('L',(512,512),0); ImageDraw.Draw(m).rectangle((40,40,472,472),fill=255); m=m.filter(ImageFilter.GaussianBlur(28))
mb=m.transform((S,S),Image.AFFINE,coef2,resample=Image.BICUBIC)
out=Image.composite(back,filled,mb).resize((800,800),Image.LANCZOS); out.save('mirror_out.png')
