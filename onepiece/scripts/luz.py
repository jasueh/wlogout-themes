# luz de atardecer: tono calido y filo dorado por dentro de la linea, del lado del sol
import sys; from PIL import Image,ImageFilter; import numpy as np
e,s,n,fu=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); a=np.asarray(Image.open(e)).astype(float); c,al=a[...,:3],a[...,3]/255
v=c.mean(2,keepdims=True); c=c*np.array([1.0,.905,.79])
def sh(z,k): r=np.roll(z,(k//2,-k),(0,1)); r[:,-k:]=0; return r
borde=np.clip(al-sh(al,n+5),0,1); luz=np.clip((v[...,0]-70)/60,0,1)       # solo sobre el color, nunca sobre la tinta
f=borde*luz*fu; f=np.asarray(Image.fromarray((f*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)))/255; f=(f*luz)[...,None]
c=c*(1-f)+np.array([255,226,140])*f; Image.fromarray(np.dstack([c.clip(0,255),a[...,3]]).round().astype('uint8'),'RGBA').save(s)
