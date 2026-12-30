import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; g=ImageDraw.Draw(im)
g.polygon([(511,331),(513,339),(530,342),(553,335),(572,323),(572,312),(564,298),(545,299),(530,308),(516,322)],fill=(254,208,194))   # sin la herida
a=np.asarray(im).astype(float); bg=np.array([199.5,196,191.5])
def dil(m,n): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*n+1)))>0
near=np.sqrt(((a-bg)**2).sum(2))<13; f=Image.fromarray((near*255).astype('uint8')).copy()
for s in ((3,3),(W-4,3),(3,H-4),(480,1100),(500,760),(520,500),(530,520),(545,500),(440,480),(480,420)):
    if f.getpixel(s)==255: ImageDraw.floodfill(f,s,128); print('semilla',s)
fondo=np.asarray(f)==128; dentro=~dil(fondo,2); col=a.copy(); lb=bg.mean()
tinta=~dentro; al=np.where(tinta,np.clip(1.15*(lb-a.mean(2))/(lb-12),0,1),1.); col[tinta]=(12,10,12)
q=4; m=Image.new('L',(W*q,H*q)); P=[(832,636),(724,636),(716,648),(703,656.5),(615,658),(590,661),(570,670),(553,680),(530,691),(527,701),(513,712),(510,713),(510,870),(514,874),(528,886.5),(534,884.5),(545,887),(549.5,896),(546,912),(534,925),(511,948),(508,951),(508,1216),(832,1216)]
ImageDraw.Draw(m).polygon([(x*q,y*q) for x,y in P],fill=255); al*=1-np.asarray(m.resize((W,H),Image.BOX))/255.
o=Image.fromarray(np.dstack([col,al*255]).round().clip(0,255).astype('uint8'),'RGBA').transpose(Image.FLIP_LEFT_RIGHT); o.save('svg/luffy.png'); print(o.getbbox())
