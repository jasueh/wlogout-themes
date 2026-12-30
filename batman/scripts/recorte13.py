# recorta el Batman de perfil: saca fondo y pilar, ajusta tonos, agrega filo de luz y sombra
import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
im=Image.open(sys.argv[1]).convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape
Y,X=np.mgrid[0:H,0:W]
def dil(m,n): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*n+1)))>0
c0=np.concatenate([a[:12].reshape(-1,3),a[-3:].reshape(-1,3),a[:,-12:].reshape(-1,3),a[:,:12].reshape(-1,3)])
co=np.concatenate([np.c_[Y[s].ravel(),X[s].ravel()] for s in (np.s_[:12],np.s_[-3:],np.s_[:,-12:],np.s_[:,:12])])
M=np.c_[np.ones(len(co)),co/1000]; k=np.linalg.lstsq(M,c0,rcond=None)[0]; bg=np.dstack([np.ones((H,W)),Y/1000,X/1000])@k
near=Image.fromarray(((np.sqrt(((a-bg)**2).sum(2))<16)*255).astype('uint8')); f=near.copy()
for s in ((3,3),(W-4,3),(3,H-4),(W-4,H-4),(350,1150),(450,470)):
    if f.getpixel(s)==255: ImageDraw.floodfill(f,s,128)
fondo=(np.asarray(f)==128)|((X>519)&(X<537)&(Y>540)&(Y<562)&(a.mean(2)>115))
dentro=~dil(fondo,2); col=a*dentro[...,None]; ok=dentro.copy()
for _ in range(5):
    s=np.zeros_like(col); c=np.zeros((H,W))
    for dy in(-1,0,1):
        for dx in(-1,0,1): s+=np.roll(col*ok[...,None],(dy,dx),(0,1)); c+=np.roll(ok,(dy,dx),(0,1))
    n=(~ok)&(c>0); col[n]=s[n]/c[n][:,None]; ok|=n
d=col-bg; al=np.clip(((a-bg)*d).sum(2)/np.maximum((d*d).sum(2),1),0,1); al[dentro]=1; al[fondo&~dil(~fondo,1)]=0; al[~ok]=0
lb=bg.mean(2); tinta=~dentro&ok; al=np.where(tinta,np.clip(1.2*(lb-a.mean(2))/(lb-10),0,1),al); col[tinta]=(8,10,14)   # el contorno del dibujo es tinta negra
q=4; m=Image.new('L',(W*q,H*q)); P=[(308,490),(430,490),(431,484),(475,484),(475,560),(450,1200),(385,1200),(391,1088),(392.500,1087),(398,850),(404,620),(404.500,549),(390,538),(372,531),(335,523.500),(304.500,520.500)]
ImageDraw.Draw(m).polygon([(x*q,y*q) for x,y in P],fill=255); al*=1-np.asarray(m.resize((W,H),Image.BOX))/255.
# sin forro: fuera el dorado que cuelga y el de atras de la bota
am_=np.clip((a[...,0]-a[...,2]-22)/90,0,1); ey=[];ex=[]
for y in range(525,1000):
    t=np.where(am_[y,262:335]>.6)[0]
    if len(t): ey.append(y); ex.append(262+t[0])
borde=np.interp(np.arange(H),ey,np.convolve(np.pad(ex,7,'edge'),np.ones(15)/15,'valid')); print('borde capa',ex[0],ex[-1])
al=np.where((Y>519)&(Y<1200)&(X<480),al*np.clip(borde[:,None]-X+.3,0,1),al)
zb=(Y>436)&(Y<=520)&(X>300)&(X<440); al=np.where(zb,al*(1-am_),al); al[(Y>457)&(Y<=520)&(X>421)&(X<480)]=0
al[(Y>490)&(Y<=520)&(X>306)&(X<480)]=0; col=np.where((zb&(am_>.02))[...,None],np.array([10.,12,16]),col); dentro=dentro&~(zb&(am_>.02))
sc=np.where(dentro[...,None],a,col); r,g,b=[sc[...,i] for i in range(3)]; oro=np.clip((r-b-40)/50,0,1)[...,None]
fr=sc*np.array([.74,.79,1.02]); go=sc*np.array([.72,.73,1.35]); baja=np.clip((Y-440)/500,0,1)[...,None]; fr=fr*(1-baja*(1-np.array([.80,.66,.86]))); techo=np.where(Y>500,.50+.34*np.clip((Y-505)/170,0,1)-.22*np.clip((Y-800)/290,0,1),.72)[...,None]; techo=np.where((Y<400)[...,None],1,techo); out=fr*(1-oro)+go*techo*oro
piel=((X>650)&(X<705)&(Y>115)&(Y<190)&(r-b>14)&(r>80))[...,None]; out=np.where(piel,sc*np.array([.80,.76,.72]),out)
def corr(z,dx,dy): return np.roll(z,(dy,dx),(0,1))
filo=np.clip(al-corr(al,-3,3),0,1)*np.clip((640-Y)/160,0,1)        # borde que mira a la senal (arriba a la derecha)
filo=np.asarray(Image.fromarray((filo*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)))/255.
out=out*(1-.75*filo[...,None])+np.array([226,190,112])*.75*filo[...,None]
xs=np.where(al.max(0)>.05)[0]; ys=np.where(al.max(1)>.05)[0]; print('caja',xs[0],ys[0],xs[-1],ys[-1])
Image.fromarray(np.dstack([np.clip(out,0,255),al*255]).round().astype('uint8'),'RGBA').save('svg/perfil.png')
so=corr(al,-22,16); so[:, -22:]=0; so=Image.fromarray((so*190).astype('uint8')).filter(ImageFilter.GaussianBlur(9))
z=Image.new('RGBA',(W,H),(2,3,6,0)); z.putalpha(so); z.save('svg/perfil-sombra.png')
