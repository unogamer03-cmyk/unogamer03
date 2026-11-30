from PIL import Image, ImageFilter
import numpy as np, sys
src=Image.open('assets/logo-original.jpg').convert('RGB')
S=4
big=src.resize((src.width*S,src.height*S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
a=np.array(big).astype(float)
minc=a.min(2)
# alpha ramp: opaque <=190, transparent >=238 ; sharpen edges
al=np.clip((238-minc)/(238-190),0,1)
al=al*al*(3-2*al)
# unmix colors from white where partially transparent
L=a.copy()
m=al>0.02
for k in range(3):
    ch=a[...,k]
    L[...,k]=np.where(m,(ch-(1-al)*255)/np.maximum(al,1e-3),0)
L=np.clip(L,0,255)
# for partially transparent pixels color estimate is noisy: blend toward nearest-ish by using opaque color fallback via dilation
from scipy.ndimage import distance_transform_edt
op=al>0.97
_,(iy,ix)=distance_transform_edt(~op,return_indices=True)
L=np.where(op[...,None],L,L[iy,ix])
al=np.clip((al-0.15)/0.85,0,1)
rgba=np.dstack([L,al*255]).astype(np.uint8)
img=Image.fromarray(rgba,'RGBA')
# remove tiny noise: alpha below 0.06 -> 0
arr=np.array(img); arr[...,3]=np.where(arr[...,3]<16,0,arr[...,3]); img=Image.fromarray(arr)
bbox=img.getbbox(); print('full bbox',bbox)
full=img.crop(bbox); full.save('assets/logo-primary.png')
# split symbol / wordmark by finding empty row band
alpha=np.array(full)[...,3]
rows=(alpha>40).sum(1)
H=full.height
gaps=[y for y in range(int(H*0.55),int(H*0.85)) if rows[y]==0]
print('gap rows',gaps[:3],gaps[-3:])
g=gaps[len(gaps)//2]
sym=full.crop((0,0,full.width,g)); sym=sym.crop(sym.getbbox()); sym.save('assets/symbol.png')
wm=full.crop((0,g,full.width,H)); wm=wm.crop(wm.getbbox()); wm.save('assets/wordmark.png')
def mono(im,col,name):
    ar=np.array(im).copy(); ar[...,0]=col[0];ar[...,1]=col[1];ar[...,2]=col[2]; Image.fromarray(ar).save(name)
for im,base in [(full,'logo'),(sym,'symbol'),(wm,'wordmark')]:
    mono(im,(255,255,255),f'assets/{base}-white.png')
    mono(im,(11,8,18),f'assets/{base}-black.png')
print(full.size,sym.size,wm.size)
