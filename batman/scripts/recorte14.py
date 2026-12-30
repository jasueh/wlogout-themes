# recorta la imagen elegida, la espeja y la separa en dos capas: todo / lo que va delante de la gargola
import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
im=Image.open(sys.argv[1]).convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape
def dil(m,n): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*n+1)))>0
bg=np.array([82,86,84.]); near=Image.fromarray(((np.sqrt(((a-bg)**2).sum(2))<13)*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)); f=near.copy()
for s in ((3,3),(W-4,3),(3,H-4),(W-4,H-4)):
    if f.getpixel(s)==255: ImageDraw.floodfill(f,s,128)
fondo=np.asarray(f)==128; fondo=fondo.copy(); fondo[:450,:250]=True     # saca el pajaro
dentro=~dil(fondo,2); col=a*dentro[...,None]; ok=dentro.copy()
for _ in range(5):
    s=np.zeros_like(col); c=np.zeros((H,W))
    for dy in(-1,0,1):
        for dx in(-1,0,1): s+=np.roll(col*ok[...,None],(dy,dx),(0,1)); c+=np.roll(ok,(dy,dx),(0,1))
    n=(~ok)&(c>0); col[n]=s[n]/c[n][:,None]; ok|=n
d=col-bg; al=np.clip(((a-bg)*d).sum(2)/np.maximum((d*d).sum(2),1),0,1); al[dentro]=1; al[fondo&~dil(~fondo,1)]=0; al[~ok]=0; al[:450,:246]=0
sc=np.where(dentro[...,None],a,col); lum=sc.mean(2,keepdims=True)
r,g,b=[sc[...,i] for i in range(3)]; oro=np.clip((r-b-22)/30,0,1)[...,None]
frio=sc*np.array([.80,.88,1.05]); luz=np.clip((lum-120)/80,0,1); frio=frio*(1-luz)+sc*np.array([.90,.78,.48])*luz   # brillos: del blanco al dorado de la senal
piel=np.zeros((H,W,1)); piel[185:245,355:408]=1; piel=piel*oro; base_=sc.copy()
sc=np.clip(frio*(1-oro)+sc*np.array([.84,.92,1.35])*oro,0,255); sc=sc*(1-piel)+base_*np.array([.80,.76,.72])*piel
ys,xs=np.where(al>.05); print('caja',xs.min(),ys.min(),xs.max(),ys.max())
m=Image.new('L',(W,H)); q=ImageDraw.Draw(m); q.polygon([(530,0),(536,600),(549,700),(568,893),(632,888),(655,1040),(655,1216),(832,1216),(832,0)],fill=255); q.rectangle((0,0,W,518),fill=255)
fr=np.asarray(m)>0; bota=np.zeros((H,W),bool); bota[515:659,436:546]=True; hq=Image.new('L',(W,H)); hd=ImageDraw.Draw(hq); hd.polygon([(491,585),(497,585),(510,627),(512,662),(469,662),(490,615)],fill=255); hd.polygon([(541,616),(526,662),(550,662),(550,616)],fill=255); bota&=~(np.asarray(hq)>0); piern=np.zeros((H,W),bool); piern[515:570,:540]=True
fr=fr|((bota|piern)&(oro[...,0]<.35)&~((np.arange(W)[None,:]>370)&(np.arange(W)[None,:]<418)&(np.arange(H)[:,None]>540)))
fr=np.asarray(Image.fromarray((fr*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)))/255.
for n,k in (('p_todo',1),('p_frente',fr)): Image.fromarray(np.dstack([sc,al*k*255]).round().astype('uint8'),'RGBA').transpose(Image.FLIP_LEFT_RIGHT).save(f'svg/{n}.png')
