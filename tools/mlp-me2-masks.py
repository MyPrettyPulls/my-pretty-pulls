# My Little Pony Moon Edition 2 card-shine masks (Kinsey's descriptions and photos, Dec 1 2026).
#   ◇ZR (zrp): gold scalloped frame + thin gold lines inside            -> -m
#   ZR:  gold "PONIES" panels / lettering (-m), the scene between the black panels (-m2), the black panels (-m3)
#   SC:  the sparkly crystal background and mane (-m), outlines + gold lettering (-m2)
#   SGR: the gold glitter bands top and bottom + gold frame pieces (-m)
#   LSR: the gold outlines (-m)
#   SSR: holo line work (-m) + the whole card (-m2), same as Moon Edition 1
import numpy as np, glob, os, sys
sys.path.insert(0,os.path.dirname(__file__))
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
def keys(r): return sorted(os.path.basename(p)[:-7] for p in glob.glob(f'{OUT}/mlpme02-{r}-*-l.webp'))
def gold(h,s,v): return (h>28)&(h<62)&(s>.28)&(v>.5)
for k in keys('zrp'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=min(H,W)/733
    bw=int(44*f); band=np.zeros((H,W),bool); band[:bw]=band[-bw:]=True; band[:,:bw]=band[:,-bw:]=True
    g=gold(h,s,v); lines=thin(g,int(3*f)+1)&~band
    lab,cnt=ndimage.label(ndimage.binary_closing(lines,iterations=1)); keep=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        if (lab[sl]==i).sum()>120*f*f and max(sl[0].stop-sl[0].start,sl[1].stop-sl[1].start)>50*f: keep.append(i)
    save(k,(band&(g|(l>.5)))|np.isin(lab,keep))
for k in keys('zr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    dark=l<.16
    colfrac=ndimage.uniform_filter1d(dark.mean(0),9); rowfrac=ndimage.uniform_filter1d(dark.mean(1),9)
    xs=np.where(colfrac<.6)[0]; ys=np.where(rowfrac<.6)[0]
    x0=max(xs[0],int(.08*W)) if len(xs) else int(.15*W); x1=min(xs[-1],int(.92*W)) if len(xs) else int(.85*W)
    y1=ys[-1] if len(ys) else int(.86*H)
    scene=np.zeros((H,W),bool); scene[:y1,x0:x1]=True
    panel=~scene
    g=gold(h,s,v)
    pg=panel&(h>18)&(h<66)&(s>.2)&(l>.18)                     # the gold PONIES letters and text on the black panels
    save(k,pg|(thin(g,int(2*f)+1)&scene&(l>.55)),'m',.8)
    save(k,scene,'m2',2); save(k,panel&dark,'m3',1.5)
for k in keys('sc'):
    a,h,s,v,l=load(k); W=a.shape[1]; f=min(a.shape[:2])/733
    w=int(11*f)|1
    sd=np.sqrt(np.maximum(ndimage.uniform_filter(l*l,w)-ndimage.uniform_filter(l,w)**2,0))
    tex=sd>.07
    tex=ndimage.binary_closing(tex,iterations=int(3*f)+1); tex=ndimage.binary_opening(tex,iterations=int(2*f)+1)
    smooth=~tex
    lab,cnt=ndimage.label(smooth); sz=ndimage.sum(smooth,lab,range(1,cnt+1)); smooth=np.isin(lab,1+np.where(sz>20000*f*f)[0])   # only the big smooth shapes (the pony)
    edge=ndimage.binary_dilation(smooth,iterations=int(3*f)+1)&ndimage.binary_dilation(tex,iterations=int(3*f)+1)
    g=gold(h,s,v)&(sd<.2)
    save(k,tex,'m',2); save(k,edge|thin(g,int(3*f)+1)|(g&(l>.55)),'m2',1)
for k in keys('sgr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    bands=np.zeros((H,W),bool); bands[:int(.055*H)]=True; bands[int(.935*H):]=True
    g=gold(h,s,v)
    save(k,bands|ndimage.binary_opening(g,iterations=1),'m',1)
for k in keys('lsr'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    g=(h>32)&(h<60)&(s>.35)&(v>.6)
    save(k,ndimage.binary_opening(thin(g,int(3*f)+1),iterations=1),'m',.8)
for k in keys('ssr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    darkgray=(l<.45)&(s<.18)
    lab,n=ndimage.label(darkgray); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    border=ndimage.binary_closing(np.isin(lab,list(edge)),iterations=3)
    inner=~ndimage.binary_dilation(border,iterations=int(3*f)+1)
    g=gold(h,s,v); silver=(s<.12)&(l>.45)&(l<.8); loc=ndimage.uniform_filter(l,int(9*f)+1)
    lines=thin((g|(silver&(l<loc-.05)))&inner,int(2*f)+1)|thin(g&inner,int(3*f)+1)
    save(k,ndimage.binary_opening(lines,iterations=1),'m',.8); save(k,inner,'m2',1.5)
print('ok')
