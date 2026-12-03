# My Little Pony Fun Moments 1-4 card-shine masks (Kinsey's photos and descriptions, Dec 3 2026).
# Makes cards/<key>-m.webp, -m2, -m3: where a targeted finish shows. Whole-card finishes need no mask.
#   N  (FM1-3, postcard): the map background outside the cream stamp                     -> -m
#   ◇N (FM1-3): same as N                                                               -> -m
#   N / ◇N (FM4, open book): the decorated page around the picture                       -> -m
#   CR FM1-2 (Ponyville): gold foil                                                       -> -m
#   CR FM3 (winter): gold foil (-m), holo outlines (-m2)
#   ◇CR FM3 (stained glass): gold foil                                                    -> -m
#   UGR FM2 (collage): gold outlines (-m), the grey newspaper/torn-paper background (-m2)
#   UGR FM3-4 (film strip / stadium): gold foil + name (-m), holo outlines (-m2)
#   CR FM4 001-012 (comic): gold outlines (-m), white outline around the pony (-m2), red "PONY POWER UP!" title (-m3)
#   CR FM4 013-025 (graffiti): holo outlines                                              -> -m2
#   ◇CR FM4 001-012 (gold): all the gold (-m), the black night background (-m2)
#   ◇CR FM4 013-024 (ornate frame): gold line work (-m), outer border (-m2), name banner (-m3)
# ---- Dec 3 2026, round 2 (Kinsey's photos) ----
#   SSR FM4: everything but the pony (-m2): sparkly holo glitter on the striped background, pony stays matte
#   UGR FM4: gold (-m), the pony (-m2, Maretropolis 001-009), the stadium/border around the pony and film strip (-m3, 010-017)
#   UR FM4 011-026 (beach, Season Ticket): gold foil and gold lettering (-m)
# The pony is cut out with OpenCV GrabCut, seeded with an oval in the middle of the card.
import numpy as np, glob, os, cv2
from PIL import Image, ImageFilter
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
    m=Image.fromarray((np.clip(mask,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)).resize(size,Image.LANCZOS)
    o=Image.new('RGBA',size,(255,255,255,0)); o.putalpha(m); o.save(f'{OUT}/{k}-{name}.webp',lossless=True)
def thin(m,it): return m&~ndimage.binary_dilation(ndimage.binary_opening(m,iterations=it),iterations=1)
def keys(pat): return sorted(os.path.basename(p)[:-7] for p in glob.glob(f'{OUT}/{pat}-l.webp'))
def num(k): return int(k[-3:])
def gold(h,s,v): return (h>28)&(h<62)&(s>.28)&(v>.5)
def goldlines(h,s,v,f): return ndimage.binary_opening(thin(gold(h,s,v),int(3*f)+1),iterations=1)
def lines(l,f):  # drawn outlines: darker than their surroundings
    loc=ndimage.uniform_filter(l,int(9*f)+1)
    m=thin((l<loc-.06)&(l<.62),int(2*f)+1)
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); return np.isin(lab,1+np.where(sz>12*f*f)[0])
def biggest(m):
    lab,n=ndimage.label(m)
    if n==0: return m
    sz=ndimage.sum(m,lab,range(1,n+1)); return lab==1+int(np.argmax(sz))
def ring(H,W,w):
    r=np.zeros((H,W),bool); r[:w]=r[-w:]=True; r[:,:w]=r[:,-w:]=True; return r

# --- N and ◇N ---
for k in keys('fme0[123]-n-*')+keys('fme0[123]-np-*'):     # postcard: background = outside the cream stamp
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/1029
    cream=ndimage.binary_opening((s<.28)&(l>.72),iterations=1)
    lab,n=ndimage.label(cream); sz=ndimage.sum(cream,lab,range(1,n+1))
    big=np.isin(lab,1+np.where(sz>3000*f*f)[0])
    ys,xs=np.nonzero(big); pts=np.stack([xs,ys],1).astype(np.int32)
    stamp=np.zeros((H,W),np.uint8); cv2.fillPoly(stamp,[cv2.convexHull(pts)],1)
    stamp=ndimage.binary_erosion(stamp.astype(bool),iterations=int(3*f))
    save(k,~stamp,blur=1.5)
for k in keys('fme04-n-*')+keys('fme04-np-*'):              # open book: the page frame around the picture
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/1029
    page=biggest((s<.35)&(l>.55))
    page=ndimage.binary_closing(page,iterations=int(3*f))
    page[int(.17*H):int(.90*H),int(.11*W):int(.89*W)]=False    # not the picture itself
    save(k,page,blur=1.5)

# --- portrait cards ---
for k in keys('fme01-cr-*')+keys('fme02-cr-*')+keys('fme03-crp-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,goldlines(h,s,v,f),blur=.8)
for k in keys('fme03-cr-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,goldlines(h,s,v,f),blur=.8); save(k,lines(l,f),'m2',blur=.8)
for k in keys('fme02-ugr-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,goldlines(h,s,v,f),blur=.8)
    grey=(s<.16)&(l>.35)&(l<.86)                                # the halftone newspaper / torn paper
    grey=ndimage.binary_opening(grey,iterations=1); grey=ndimage.binary_closing(grey,iterations=int(2*f))
    lab,n=ndimage.label(grey); sz=ndimage.sum(grey,lab,range(1,n+1)); grey=np.isin(lab,1+np.where(sz>800*f*f)[0])
    save(k,grey,'m2',blur=1.2)
for k in keys('fme03-ugr-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,goldlines(h,s,v,f),blur=.8); save(k,lines(l,f),'m2',blur=.8)
for k in keys('fme04-cr-*'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    if num(k)<=12:                                              # comic
        save(k,goldlines(h,s,v,f),blur=.8)
        white=(s<.12)&(l>.86); white[:int(.12*H)]=False           # white sticker outline, not the top banner
        save(k,thin(white,int(4*f)+1),'m2',blur=.8)
        red=((h<18)|(h>340))&(s>.45)&(v>.4); red[int(.42*H):]=False
        save(k,ndimage.binary_closing(red,iterations=2),'m3',blur=1)
    else:                                                       # graffiti
        save(k,lines(l,f),'m2',blur=.8)
for k in keys('fme04-crp-*'):
    a,h,s,v,l=load(k); H,W=a.shape[:2]; f=W/733
    if num(k)<=12:                                              # gold cards
        g=(h>25)&(h<65)&(s>.25)&(v>.35)
        save(k,g,blur=1); save(k,(l<.2),'m2',blur=1)
    else:                                                       # ornate frame
        save(k,goldlines(h,s,v,f),blur=.8)
        save(k,ring(H,W,int(.04*W)),'m2',blur=1.5)
        b=np.zeros((H,W),bool); b[int(.745*H):int(.805*H),int(.26*W):int(.74*W)]=True
        save(k,b&(l>.45),'m3',blur=1.5)
def pony(a,cx=.5,cy=.45,rx=.28,ry=.3,band=.12):
    img=cv2.resize((a*255).astype('uint8')[...,::-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    hh,ww=img.shape[:2]; m=np.full((hh,ww),cv2.GC_PR_BGD,np.uint8); yy,xx=np.mgrid[0:hh,0:ww]
    m[((xx-cx*ww)/(rx*ww))**2+((yy-cy*hh)/(ry*hh))**2<1]=cv2.GC_PR_FGD
    m[((xx-cx*ww)/(rx*.35*ww))**2+((yy-cy*hh)/(ry*.35*hh))**2<1]=cv2.GC_FGD
    b=int(band*ww); m[:b]=m[-b:]=cv2.GC_BGD; m[:,:b]=m[:,-b:]=cv2.GC_BGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(img,m,None,bg,fg,6,cv2.GC_INIT_WITH_MASK)
    p=biggest((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)); p=ndimage.binary_fill_holes(p)
    return cv2.resize(p.astype('uint8'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_NEAREST)>0
for k in keys('fme04-ssr-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,~ndimage.binary_dilation(pony(a),iterations=int(2*f)),'m2',blur=1.2)
for k in keys('fme04-ugr-*'):
    a,h,s,v,l=load(k); f=a.shape[1]/733; p=pony(a)
    save(k,goldlines(h,s,v,f),blur=.8)
    if num(k)<=9: save(k,p,'m2',blur=1)
    else: save(k,~ndimage.binary_dilation(p,iterations=int(2*f))&(l>.24),'m3',blur=1.2)
for k in keys('fme04-ur-*'):
    if num(k)<=10: continue
    a,h,s,v,l=load(k); f=a.shape[1]/733
    save(k,goldlines(h,s,v,f),blur=.8)
print('ok')
