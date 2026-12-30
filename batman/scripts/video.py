import sys,time,subprocess,threading,queue
import numpy as np
src=open('test.py').read(); src=src[:src.index('def snap')]; t_map=None
exec(src)
from PIL import Image,ImageDraw
SL,FPS,DUR=3,60,17.0
N=dict(zip([b.get_name() for b in bs],bs))
# puntero
q=6; pi=Image.new('RGBA',(34*q,50*q)); d=ImageDraw.Draw(pi); P=[(3,3),(3,38),(11,31),(17,45),(23,42),(17,29),(28,29)]
d.polygon([(x*q,y*q) for x,y in P],fill=(250,250,250,255)); d.line([(x*q,y*q) for x,y in P+P[:2]],fill=(10,10,14,255),width=2*q,joint='curve')
cur=np.asarray(pi.resize((34,50),Image.LANCZOS)).astype(np.float32); ca=cur[...,3:]/255
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','3440x1440','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','16','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
Q=queue.Queue(30)
def esc():
    while (f:=Q.get()) is not None: ff.stdin.write(f)
    ff.stdin.close()
th=threading.Thread(target=esc); th.start()
# (inicio, boton): el puntero llega en ese momento y se queda hasta el proximo
ORD=[(1.6,'lock'),(3.5,'reboot'),(6.6,'shutdown'),(8.9,'logout'),(10.4,'suspend'),(12.9,'hibernate'),(15.2,None)]
def centro(b): a=b.get_allocation(); x,y=b.translate_coordinates(w,0,0); return x+a.width*.62,y+a.height*.60
K=[(0,(1720,820)),(1.0,(1720,820))]
def armar():
    ant=(1720,820)
    for t,n in ORD:
        pt=centro(N[n]) if n else (2400,820)
        if t>1.6: K.append((t-.30,ant))
        K.append((t+.12,pt)); ant=pt
    K.append((99,ant))
def pos(t):
    for (a,p),(b,r) in zip(K,K[1:]):
        if a<=t<=b: u=(t-a)/(b-a); u=u*u*(3-2*u); return p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u
    return K[-1][1]
st={'i':0,'t0':0,'on':None,'tarde':0,'max':0}
def paso():
    t=(time.monotonic()-st['t0'])/SL; i=st['i']
    if t<i/FPS: return True
    st['max']=max(st['max'],t-i/FPS); st['tarde']+=(t-i/FPS)>1/FPS
    x,y=pos(i/FPS); en=None
    for n,b in N.items():
        a=b.get_allocation(); bx,by=b.translate_coordinates(w,0,0)
        if bx<=x<bx+a.width and by<=y<by+a.height: en=n
    if en!=st['on']:
        if st['on']: N[st['on']].unset_state_flags(Gtk.StateFlags.PRELIGHT)
        if en: N[en].set_state_flags(Gtk.StateFlags.PRELIGHT,False)
        st['on']=en
    pb=w.get_pixbuf(); c=pb.get_n_channels(); f=np.frombuffer(pb.get_pixels(),np.uint8); rs=pb.get_rowstride()
    f=np.pad(f,(0,rs*1440-len(f))).reshape(1440,rs)[:,:3440*c].reshape(1440,3440,c)[...,:3].copy()
    X,Y=int(x)-3,int(y)-3; z=f[Y:Y+50,X:X+34]; z[:]=(z*(1-ca)+cur[...,:3]*ca).astype(np.uint8)
    Q.put(f.tobytes()); st['i']+=1
    if st['i']>=DUR*FPS: Q.put(None); Gtk.main_quit(); return False
    return True
def go(): armar(); st['t0']=time.monotonic()-.0; GLib.timeout_add(3,paso)
GLib.timeout_add(1200,go); Gtk.main(); th.join(); ff.wait()
print(st['i'],'cuadros; atrasados',st['tarde'],'peor',round(st['max']*1000),'ms')
