# My Little Pony Moon Edition 1 card-shine masks (Kinsey's descriptions, Dec 1 2026).
# Makes cards/<key>-m.webp: where the targeted finish shows.
#   SC  (Secret Rare): the gold picture-frame border + the thin gold lines around the characters (the arch frame)
#   SGR (Super Golden Rare): the drawn outlines (silver holographic lines)
#   LSR (Limited Super Rare): the gold outlines (around the pony, ornaments, name banner, stars)
import numpy as np, glob, os
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage
OUT=os.path.join(os.path.dirname(__file__),'..','cards')
def load(k):
    a=np.asarray(Image.open(f'{OUT}/{k}-l.webp').convert('RGB')).astype(float)/255
    mx=a.max(2); mn=a.min(2); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    r,g,b=a[...,0],a[...,1],a[...,2]
    hue=np.degrees(np.arctan2(np.sqrt(3)*(g-b),2*r-g-b))%360
    lum=.3*r+.59*g+.11*b
    return a,hue,sat,mx,lum
def save(k,mask,name='m',blur=1.0):
    size=Image.open(f'{OUT}/{k}-s.webp').size
    m=Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)).resize(size,Image.LANCZOS)
    o=Image.new('RGBA',size,(255,255,255,0)); o.putalpha(m); o.save(f'{OUT}/{k}-{name}.webp',lossless=True)
def thin(m,it):  # keep line-like parts, drop big filled areas (a yellow pony's coat, a gold sky)
    return m&~ndimage.binary_dilation(ndimage.binary_opening(m,iterations=it),iterations=1)
def keys(r): return sorted(os.path.basename(p)[:-7] for p in glob.glob(f'{OUT}/mlpme01-{r}-*-l.webp'))
for k in keys('sc'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733 if H>W else W/1029
    bw=int(round(48*f))
    frame=np.zeros((H,W),bool); frame[:bw]=frame[-bw:]=True; frame[:,:bw]=frame[:,-bw:]=True
    gold=(h>30)&(h<62)&(s>.30)&(v>.55)
    lines=thin(gold,int(3*f)+1)&~frame
    # keep long gold lines (the arch frame), drop the speckles from yellow manes and flowers
    lines=ndimage.binary_closing(lines,iterations=1)
    lab,cnt=ndimage.label(lines); keep=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        ar=(lab[sl]==i).sum(); bh=sl[0].stop-sl[0].start; bwid=sl[1].stop-sl[1].start
        if ar>150*f*f and max(bh,bwid)>60*f: keep.append(i)
    lines=np.isin(lab,keep)
    m=frame|lines
    save(k,m)
for k in keys('sgr'):
    a,h,s,v,l=load(k); W=a.shape[1]; f=W/733
    loc=ndimage.uniform_filter(l,int(9*f)+1)
    line=(l<loc-.06)&(l<.62)
    line=thin(line,int(2*f)+1)
    lab,n=ndimage.label(line); sz=ndimage.sum(line,lab,range(1,n+1)); line=np.isin(lab,1+np.where(sz>12*f*f)[0])
    save(k,line,blur=.8)
for k in keys('lsr'):
    a,h,s,v,l=load(k); W=a.shape[1]; f=W/733
    gold=(h>32)&(h<60)&(s>.35)&(v>.6)
    m=thin(gold,int(3*f)+1)
    m=ndimage.binary_opening(m,iterations=1)
    save(k,m,blur=.8)
print('ok')

# ---- Dec 1 2026, round 2 ----
#   SPR (prints "SR"): the small sparkle stars (holographic)  -> -m
#   SSR: the line work (gold/silver ornaments and outlines)   -> -m ; everything inside the solid outer border -> -m2
for k in keys('sr'):
    a,h,s,v,l=load(k); W=a.shape[1]; f=W/733
    loc=ndimage.uniform_filter(l,int(31*f)+1)
    ray=(h>38)&(h<64)&(v>.72)&(s>.12)&(s<.8)&(l>loc+.08)      # the thin golden rays of the sparkles
    ray=thin(ray,int(2*f)+1)
    lab,n=ndimage.label(ndimage.binary_dilation(ray,iterations=int(3*f)+1)); keep=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        comp=lab[sl]==i; bh=sl[0].stop-sl[0].start; bwid=sl[1].stop-sl[1].start
        rays=(ray[sl]&comp).sum()
        core=(comp&(v[sl]>.93)&(s[sl]<.4)).sum()                     # a sparkle has a bright white centre
        if not(rays>8*f*f and core>=3*f*f and 10*f<max(bh,bwid)<160*f and min(bh,bwid)>.45*max(bh,bwid) and comp.mean()<.6): continue
        # a sparkle's rays point out from its white centre in every direction (an outline only runs one way)
        cy,cx=np.argwhere(comp&(v[sl]>.93)&(s[sl]<.4)).mean(0)
        yy,xx=np.nonzero(ray[sl]&comp); ang=np.arctan2(yy-cy,xx-cx); far=np.hypot(yy-cy,xx-cx)>3*f
        sec=np.unique(((ang[far]+np.pi)/(np.pi/4)).astype(int)%8)
        if len(sec)>=6: keep.append(i)
    m=np.isin(lab,keep)&ndimage.binary_dilation(ray,iterations=int(2*f)+1)
    save(k,m,blur=1)
for k in keys('ssr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    darkgray=(l<.45)&(s<.18)
    lab,n=ndimage.label(darkgray); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    border=np.isin(lab,list(edge)); border=ndimage.binary_closing(border,iterations=3)
    inner=~ndimage.binary_dilation(border,iterations=int(3*f)+1)
    gold=(h>30)&(h<62)&(s>.28)&(v>.5)
    silver=(s<.12)&(l>.45)&(l<.8)
    loc=ndimage.uniform_filter(l,int(9*f)+1)
    lines=((gold|(silver&(l<loc-.05)))&inner)
    lines=thin(lines,int(2*f)+1)|thin(gold&inner,int(3*f)+1)
    lines=ndimage.binary_opening(lines,iterations=1)
    save(k,lines,'m',.8); save(k,inner,'m2',1.5)
print('ok2')
