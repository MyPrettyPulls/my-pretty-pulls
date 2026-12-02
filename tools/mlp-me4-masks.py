# My Little Pony Moon Edition 4 card-shine masks (Kinsey's photos, Dec 1 2026), plus the new Moon Edition 3 SR.
#   SR ME3: silver dotted holo on the white starburst + gold title (-m); ME4: dotted holo on the whole panel except the pony (-m)
#   ◇ZR (zrp): gold outlines over everything (-m)
#   ZR:  gold lines (-m); the holo goes over the whole card
#   SC:  gold foil details (-m); shattered holo over the whole card
#   SGR: heavy gold foil (-m), silver sparkle on the pale background (-m2)
#   LSR: gold outline around the pony (-m), rainbow sparkle on the dark space background (-m2)
#   SSR: gold foil outlines (-m), holo on the small outlined treats/stars/gems (-m2)
#   R:   sparkly glitter on the outer frame around the ID card (-m)
import numpy as np, glob, os, cv2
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
def keys(r,ed='04'): return sorted(os.path.basename(p)[:-7] for p in glob.glob(f'{OUT}/mlpme{ed}-{r}-*-l.webp'))
def gold(h,s,v): return (h>28)&(h<62)&(s>.28)&(v>.5)
def big(m,n):
    lab,cnt=ndimage.label(m)
    if not cnt: return m
    sz=ndimage.sum(m,lab,range(1,cnt+1)); return np.isin(lab,1+np.where(sz>n)[0])
def band(H,W,frac):
    b=np.zeros((H,W),bool); w=int(frac*min(H,W)); b[:w]=b[-w:]=True; b[:,:w]=b[:,-w:]=True; return b
# SR comic cards: the halftone-dotted light areas (starburst, title letters, stars); flat white pony fills stay matte
for k in keys('sr','03'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    white=(l>.9)&(s<.08)
    white=big(ndimage.binary_opening(white,iterations=int(4*f)+1),6000*f*f)     # the big white starburst (thin white outlines drop out)
    title=gold(h,s,v)&(l>.5); title[int(.3*a.shape[0]):]=False                  # gold title letters at the top
    title=big(ndimage.binary_opening(title,iterations=1),40*f*f)
    save(k,white|title,'m',1.2)
# ME4 SR (Kinsey's Applejack photo): dotted holo over the whole panel inside the wavy border - rays, stars, title -
# but not the pony and not the solid outer border. The pony is cut out with OpenCV GrabCut.
def sr4(k):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    c=np.median(np.concatenate([a[int(.01*H):int(.025*H),int(.3*W):int(.7*W)].reshape(-1,3),a[-int(.025*H):-int(.01*H),int(.3*W):int(.7*W)].reshape(-1,3)]),0)
    near=np.abs(a-c).sum(2)<.18
    lab,n=ndimage.label(near); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    frame=ndimage.binary_closing(np.isin(lab,list(edge)),iterations=2)&band(H,W,.075)
    panel=~ndimage.binary_dilation(frame,iterations=int(2*f)+1)
    sc=.5; img=cv2.resize((a*255).astype('uint8')[...,::-1],None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
    hh,ww=img.shape[:2]; m=np.full((hh,ww),cv2.GC_PR_BGD,np.uint8)
    yy,xx=np.mgrid[0:hh,0:ww]; ell=((xx-.5*ww)/(.33*ww))**2+((yy-.6*hh)/(.33*hh))**2<1
    m[ell]=cv2.GC_PR_FGD                                                    # likely pony: an oval in the middle
    w=int(5*f)|1; sd=np.sqrt(np.maximum(ndimage.uniform_filter(l*l,w)-ndimage.uniform_filter(l,w)**2,0))
    dots=ndimage.uniform_filter((sd>.06).astype(float),int(21*f)|1)>.55          # dense halftone dots = background
    white=big(ndimage.binary_opening((l>.92)&(s<.07),iterations=int(4*f)+1),5000*f*f)   # the white starburst
    sure_bg=frame|white
    fr=cv2.resize(sure_bg.astype('uint8'),(ww,hh),interpolation=cv2.INTER_NEAREST)>0; m[fr]=cv2.GC_BGD; m[:int(.18*hh)]=cv2.GC_BGD
    bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
    cv2.grabCut(img,m,None,bgd,fgd,8,cv2.GC_INIT_WITH_MASK)
    pony=(m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)
    pony=cv2.resize(pony.astype('uint8'),(W,H),interpolation=cv2.INTER_NEAREST)>0
    pony=ndimage.binary_fill_holes(ndimage.binary_opening(pony,iterations=int(3*f)+1))
    lab,cnt=ndimage.label(pony)
    if cnt: pony=lab==1+np.argmax(ndimage.sum(pony,lab,range(1,cnt+1)))     # only the pony itself, not stray background bits
    keep=panel&~band(H,W,.06)                                               # never the solid outer border (stars overlapping it confuse the colour match)
    keep[int(.935*H):]=False                                                # nor the card number strip at the bottom
    return keep&~ndimage.binary_dilation(pony,iterations=int(2*f)+1)
for k in keys('sr','04'):
    save(k,sr4(k),'m',1.2)
for k in keys('zrp'):
    a,h,s,v,l=load(k); f=min(a.shape[:2])/733
    g=gold(h,s,v)
    save(k,big(ndimage.binary_opening(thin(g,int(3*f)+1)|(g&(l>.6)),iterations=1),20*f*f),'m',.8)
for k in keys('zr'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    g=gold(h,s,v)&(s<.8)
    save(k,big(ndimage.binary_opening(thin(g,int(2*f)+1),iterations=1),40*f*f),'m',.8)
for k in keys('sc'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,big(ndimage.binary_opening(gold(h,s,v),iterations=1),20*f*f),'m',.8)
for k in keys('sgr'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    g=ndimage.binary_opening(gold(h,s,v),iterations=1)
    pale=(s<.1)&(l>.7)&~ndimage.binary_dilation(g,iterations=2)
    save(k,g,'m',1); save(k,ndimage.binary_opening(pale,iterations=2),'m2',2)
for k in keys('lsr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    g=(h>38)&(h<72)&(s>.15)&(s<.6)&(v>.78)                   # pale-yellow outline (prints as gold foil)
    out=g&~ndimage.binary_opening(g,iterations=int(5*f)+1)
    lab,cnt=ndimage.label(ndimage.binary_closing(out,iterations=int(2*f)+1)); keep=[]
    for n,sl in enumerate(ndimage.find_objects(lab),1):
        hh=sl[0].stop-sl[0].start; ww=sl[1].stop-sl[1].start
        if max(hh,ww)>150*f and (lab[sl]==n).sum()/(hh*ww)<.25: keep.append(n)
    loop=np.isin(lab,keep)
    save(k,loop,'m',.8)
    save(k,ndimage.binary_opening((l<.42)&(s>.25),iterations=1),'m2',1.5)   # the dark purple space (pony fills are lighter)
for k in keys('ssr'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    g=(h>36)&(h<70)&(s>.25)&(s<.85)&(v>.72)
    line=g&~ndimage.binary_opening(g,iterations=int(5*f)+1)              # outlines, not big yellow fills
    line=big(line,60*f*f)
    closed=ndimage.binary_closing(line,iterations=int(2*f)+1)
    holes=ndimage.binary_fill_holes(closed)&~closed
    lab,cnt=ndimage.label(holes); sz=ndimage.sum(holes,lab,range(1,cnt+1))
    elems=np.isin(lab,1+np.where((sz>250*f*f)&(sz<22000*f*f))[0])       # small outlined things: donuts, apples, gems, stars (the pony is bigger)
    save(k,line,'m',.8); save(k,ndimage.binary_dilation(elems,iterations=1),'m2',1.2)
for k in keys('r'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]
    # the outer frame: pixels in the edge band that share the frame colour (sampled near the corners)
    b=band(H,W,.075)
    c=np.median(np.concatenate([a[int(.03*H):int(.06*H),int(.2*W):int(.3*W)].reshape(-1,3),a[-int(.06*H):-int(.03*H),int(.2*W):int(.3*W)].reshape(-1,3)]),0)
    near=np.abs(a-c).sum(2)<.35
    frame=ndimage.binary_opening(ndimage.binary_closing(near&b,iterations=2),iterations=2)
    save(k,frame,'m',1.5)
print('ok')
