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
# ME4 SR (Kinsey's Applejack photo): dotted holo over the whole panel inside the wavy border - rays, stars, title -
# but not the pony and not the solid outer border. The pony is cut out with OpenCV GrabCut.
# White / pale ponies against the white starburst that GrabCut can't separate: rough pony outlines by hand (x,y as card fractions)
SR_HAND={'mlpme03-sr-004':[(.03,.18),(.25,.15),(.38,.27),(.5,.33),(.6,.45),(.6,.62),(.45,.7),(.45,.95),(.2,.95),(.1,.75),(.02,.7)],
 'mlpme03-sr-016':[(.1,.27),(.3,.2),(.38,.17),(.5,.3),(.62,.38),(.58,.5),(.6,.62),(.66,.75),(.62,.95),(.25,.95),(.25,.75),(.2,.6),(.12,.45)],
 'mlpme03-sr-036':[(.2,.3),(.3,.23),(.5,.27),(.58,.33),(.65,.45),(.62,.58),(.68,.72),(.6,.75),(.55,.68),(.45,.72),(.25,.78),(.08,.75),(.06,.62),(.2,.55),(.22,.45)],
 'mlpme04-sr-005':[(.4,.25),(.55,.18),(.75,.12),(.95,.18),(.9,.35),(.85,.55),(.85,.75),(.95,.95),(.6,.95),(.55,.8),(.45,.65),(.42,.5),(.48,.42),(.38,.35)]}
def sr4(k,white_sure=True):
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
    sure_bg=frame|white if white_sure else frame                             # a white pony (Sweetie Belle, Babs Seed) needs the starburst left unsure
    fr=cv2.resize(sure_bg.astype('uint8'),(ww,hh),interpolation=cv2.INTER_NEAREST)>0; m[fr]=cv2.GC_BGD; m[:int(.18*hh)]=cv2.GC_BGD
    bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
    cv2.grabCut(img,m,None,bgd,fgd,8,cv2.GC_INIT_WITH_MASK)
    pony=(m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)
    pony=cv2.resize(pony.astype('uint8'),(W,H),interpolation=cv2.INTER_NEAREST)>0
    pony=ndimage.binary_fill_holes(ndimage.binary_opening(pony,iterations=int(3*f)+1))
    lab,cnt=ndimage.label(pony)
    if cnt:                                                                 # the pony (or two characters), not stray background bits
        sz=ndimage.sum(pony,lab,range(1,cnt+1)); pony=np.isin(lab,1+np.where(sz>.2*sz.max())[0])
    if k in SR_HAND:
        hp=np.zeros((H,W),np.uint8); cv2.fillPoly(hp,[np.array([(x*W,y*H) for x,y in SR_HAND[k]],np.int32)],1); pony=pony|(hp>0)
    elif white_sure and pony.mean()<.16: return sr4(k,False)                  # pony lost to the white starburst: try again
    keep=panel&~band(H,W,.06)                                               # never the solid outer border (stars overlapping it confuse the colour match)
    keep[int(.935*H):]=False                                                # nor the card number strip at the bottom
    return keep&~ndimage.binary_dilation(pony,iterations=int(2*f)+1)
for k in keys('sr','03')+keys('sr','04'):                                   # ME3 SR is the same comic design: disco type too (Kinsey, Dec 4 2026)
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
