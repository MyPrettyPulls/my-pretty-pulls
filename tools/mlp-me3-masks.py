# My Little Pony Moon Edition 3 card-shine masks (Kinsey's photos, Dec 1 2026).
#   ◇ZR (zrp): mostly matte "storybook" finish; gold frame + gold lines          -> -m
#   ZR 001-007 (Childhood Memory, gold ornate frame): gold frame + lettering    -> -m
#   ZR 008-014 (crystal ponies in the forest): gold lines/stars (-m), the crystal ponies (-m2)
#   SC:  rose-gold picture frame (-m), the picture inside (-m2)
#   SGR: gold frame / trim (-m)   (same finish as Moon Edition 2)
#   LSR: thin gold outlines (-m)  (same as Moon Edition 2)
#   SSR: the gold outline around the pony + gold signature (-m)
import numpy as np, glob, os
from PIL import Image, ImageFilter
from scipy import ndimage
OUT=os.path.join(os.path.dirname(__file__),'..','cards')
def load(k):
    a=np.asarray(Image.open(f'{OUT}/{k}-l.webp').convert('RGB')).astype(float)/255
    mx=a.max(2); mn=a.min(2); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    r,g,b=a[...,0],a[...,1],a[...,2]
    hue=np.degrees(np.arctan2(np.sqrt(3)*(g-b),2*r-g-b))%360
    return a,hue,sat,mx,.3*r+.59*g+.11*b
def save(k,mask,name='m',blur=1.0):
    size=Image.open(f'{OUT}/{k}-s.webp').size
    m=Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)).resize(size,Image.LANCZOS)
    o=Image.new('RGBA',size,(255,255,255,0)); o.putalpha(m); o.save(f'{OUT}/{k}-{name}.webp',lossless=True)
def thin(m,it): return m&~ndimage.binary_dilation(ndimage.binary_opening(m,iterations=it),iterations=1)
def keys(r): return sorted(os.path.basename(p)[:-7] for p in glob.glob(f'{OUT}/mlpme03-{r}-*-l.webp'))
def gold(h,s,v): return (h>28)&(h<62)&(s>.28)&(v>.5)
def big(m,n):
    lab,cnt=ndimage.label(m)
    if not cnt: return m
    sz=ndimage.sum(m,lab,range(1,cnt+1)); return np.isin(lab,1+np.where(sz>n)[0])
for k in keys('zrp'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=min(H,W)/733
    bw=int(.09*min(H,W)); band=np.zeros((H,W),bool); band[:bw]=band[-bw:]=True; band[:,:bw]=band[:,-bw:]=True
    g=gold(h,s,v)&(s<.75)                                   # the gold frame only, not the autumn leaves
    save(k,big(ndimage.binary_opening(g&band,iterations=1),40*f*f)|(thin(g,int(2*f)+1)&band),'m',.8)
for k in keys('zr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    n=int(k[-3:]); g=gold(h,s,v)
    if n<=7:
        save(k,big(ndimage.binary_opening(g,iterations=1),40*f*f),'m',.8)
    else:
        teal=(h>150)&(h<215)&(s>.15)
        dark=l<.2
        pony=~(teal|dark)
        pony=ndimage.binary_opening(pony,iterations=int(3*f)+1)
        pony=ndimage.binary_fill_holes(ndimage.binary_closing(pony,iterations=int(3*f)+1))
        pony=big(pony,25000*f*f)
        save(k,big(ndimage.binary_opening(g&~pony,iterations=1),30*f*f)|(g&(l>.6)&~pony),'m',.8)
        save(k,pony,'m2',2)
for k in keys('sc'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    bw=int(.065*W); band=np.zeros((H,W),bool); band[:bw]=band[-bw:]=True; band[:,:bw]=band[:,-bw:]=True
    warm=(h>15)&(h<60)&(s>.25)&(l>.25)
    frame=band&ndimage.binary_closing(warm,iterations=2)
    save(k,frame,'m',1); save(k,~ndimage.binary_dilation(frame,iterations=2),'m2',2)
for k in keys('sgr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    bw=int(.07*W); band=np.zeros((H,W),bool); band[:bw]=band[-bw:]=True; band[:,:bw]=band[:,-bw:]=True
    g=gold(h,s,v)&(v>.68)                                   # bright gold only, not the brown leather frames
    save(k,ndimage.binary_opening((g&band)|thin(g,int(3*f)+1),iterations=1),'m',1)   # frame + thin gold lines, not yellow ponies
for k in keys('lsr'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    g=(h>32)&(h<60)&(s>.35)&(v>.6)
    save(k,ndimage.binary_opening(thin(g,int(3*f)+1),iterations=1),'m',.8)
for k in keys('ssr'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    g=(h>34)&(h<62)&(s>.25)&(v>.68)
    g=ndimage.binary_closing(g,iterations=1)
    lab,cnt=ndimage.label(g); keep=[]
    for n,sl in enumerate(ndimage.find_objects(lab),1):
        hh=sl[0].stop-sl[0].start; ww=sl[1].stop-sl[1].start; area=(lab[sl]==n).sum()
        if max(hh,ww)>120*f and area/(hh*ww)<.3: keep.append(n)     # long, thin loops = the outline (not yellow fur)
    m=np.isin(lab,keep); save(k,m&~ndimage.binary_opening(m,iterations=int(5*f)+1),'m',.8)   # drop wide yellow fills
print('ok')
