import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
im=Image.open(sys.argv[1]); print('tamano',im.size,im.mode); im=im.convert('RGB'); W,H=im.size; f_=W/1096
a=np.asarray(im).astype(float)
def dil(m,n): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*n+1)))>0
f=Image.fromarray(((a.min(2)>247)*255).astype('uint8')).copy()
for x,y in ((4,4),(1000,40),(4,1400),(300,1200),(865,480),(880,582),(935,582),(470,900),(560,330)):
    s=(int(x*f_),int(y*f_)); v=f.getpixel(s)
    if v==255: ImageDraw.floodfill(f,s,128)
    print((x,y),v,a[s[1],s[0]])
fondo=np.asarray(f)==128; dentro=~dil(fondo,2); t=~dentro; col=a.copy(); al=np.where(t,np.clip(1.1*(253-a.mean(2))/240,0,1),1.); al[fondo]=0; col[t]=(10,8,10)
o=Image.fromarray(np.dstack([col,al*255]).round().clip(0,255).astype('uint8'),'RGBA').transpose(Image.FLIP_LEFT_RIGHT); o.save('svg/barco.png'); print(o.size)
