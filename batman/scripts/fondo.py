# genera las capas del fondo: base (cielo+senal), nubes, rayo, frente (ciudad+Batman)
import sys,random,subprocess,re
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
B,T=sys.argv[1:3]; sys.path.insert(0,B)
import os
if os.environ.get("ESTILO")=="sentado": from sentado import heroe
else: from perfil import heroe
s=open(f'{B}/gen.py').read(); exec(s[:s.index("svg=f'''")])
blk=s[s.index("svg=f'''"):]; defs=eval("f'''"+blk[blk.index('<defs>'):blk.index('</defs>')+7]+"'''")
far=sky(1180,120,420,"#19202e",False,.3); mid=sky(1260,110,370,"#0f141e",True,.2); near=sky(1400,90,300,"#080b11",True,.15)
base=f'''<rect width="{W}" height="{H}" fill="url(#s)"/><g filter="url(#b40)">{cl}</g><rect width="{W}" height="1000" filter="url(#cloudl)" opacity=".28"/>
<ellipse cx="{CX}" cy="{CY}" rx="900" ry="620" fill="url(#g)"/><path d="{BATP}" fill="#080b12" opacity=".6" filter="url(#b5b)"/>
<g mask="url(#sm)"><rect width="{W}" height="{H}" fill="url(#sg)" opacity=".68"/><rect width="{W}" height="900" filter="url(#cloud)" opacity=".55"/></g>'''
front=f'''{far}{mid}{BEAM}<path d="M{SX-50},1040 h100 v400 h-100 Z M{SX-26},1040 l8,-34 h40 l8,34 Z" fill="#080b11"/>{near}<g transform="translate({DX},0)">{heroe()}</g><rect y="900" width="{W}" height="540" fill="url(#f)"/>'''
random.seed(66)
def bolt(x,y,x2,y2,d):
    if d<9: return [(x2,y2)]
    mx,my=(x+x2)/2+random.uniform(-d,d)*.55,(y+y2)/2+random.uniform(-d,d)*.12
    return bolt(x,y,mx,my,d/2)+bolt(mx,my,x2,y2,d/2)
P=[(250,0)]+bolt(250,0,190,860,190)
def poly(P): return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in P)
br=''
for f,dx,ln in((.22,170,240),(.42,-150,260),(.6,130,170)):
    a=P[int(len(P)*f)]; br+=poly([a]+bolt(*a,a[0]+dx,a[1]+ln,80))+' '
rayo=f'''<defs><filter id="g1" x="-100%" width="300%"><feGaussianBlur stdDeviation="16"/></filter><filter id="g2" x="-100%" width="300%"><feGaussianBlur stdDeviation="4"/></filter></defs><g fill="none" stroke-linejoin="round"><path d="{poly(P)} {br}" stroke="#8fb0ff" stroke-width="16" opacity=".55" filter="url(#g1)"/><path d="{poly(P)}" stroke="#bcd0ff" stroke-width="9" filter="url(#g2)"/><path d="{br}" stroke="#c9d8ff" stroke-width="2.4" opacity=".8"/><path d="{poly(P)}" stroke="#fff" stroke-width="4.5"/></g>'''
def rs(n,body,w=W,h=H): subprocess.run(['rsvg-convert','-o',f'{B}/svg/{n}.png'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'.encode(),check=True)
def noise(h,w,seed,ax,p):   # ruido espectral: periodico, asi la nube no tiene costura
    r=np.random.default_rng(seed); fy=np.fft.fftfreq(h)[:,None]*h; fx=np.fft.fftfreq(w)[None,:]*w
    f=np.sqrt((fx*ax*h/w)**2+fy**2); f[0,0]=1; a=f**-p; a[f<1.6]=0
    n=np.fft.ifft2(np.fft.fft2(r.normal(size=(h,w)))*a).real; return (n-n.mean())/n.std()
def nubes():
    h,w=900,3440; n=noise(h,w,5,2.6,1.75); sh=np.roll(n,-26,0)-n   # sh: luz desde abajo
    a=np.clip((n-.15)/1.5,0,1)**1.15*.72; y=np.arange(h)[:,None]; a=a*np.clip((h-y)/330,0,1)
    l=np.clip(.45+.55*sh+.1*n,0,1)[...,None]; c=np.array([20,26,38])*(1-l)+np.array([104,116,142])*l
    Image.fromarray(np.dstack([c,a*255]).round().clip(0,255).astype('uint8'),'RGBA').save(f'{T}/icons/nubes.png')
def cielo():                # zonas translucidas: ahi el relampago ilumina desde atras
    im=np.asarray(Image.open(f'{B}/svg/base.png').convert('RGB')).astype(float); n=noise(H,W,9,2.2,1.8)
    q=np.clip(.2+.2*n,.03,.55)[...,None]; bg=np.array([5,7,12.])
    q=np.minimum(q,(im/np.maximum(bg,1)).min(2,keepdims=True)*.9)
    Image.fromarray(np.dstack([np.clip((im-q*bg)/(1-q),0,255),(1-q)*255]).round().astype('uint8'),'RGBA').save(f'{T}/bg.png')
with ThreadPoolExecutor(4) as ex:
    J=[ex.submit(rs,'base',defs+base),ex.submit(rs,'front',defs+front),ex.submit(rs,'rayo',rayo,460,900),ex.submit(nubes)]; [j.result() for j in J]
if os.environ.get('FRENTE4K'): subprocess.run(['rsvg-convert','-w',str(W*3//2),'-h',str(H*3//2),'-o',f'{B}/svg/front4k.png'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs+front}</svg>'.encode(),check=True)
cielo()
for n in('front','rayo'): Image.open(f'{B}/svg/{n}.png').save(f'{T}/icons/{"frente" if n=="front" else n}.png')
# CSS
N,R='0px 0px','460px 900px'
def st(c,r): return f'background-color: {c}; background-size: cover, {r}, 3440px 900px, 3440px 900px, cover;'
d,F1,F2,F3='#05070c','#c4d4ff','#4a5a80','#8ea4d8'
k=[(0,d,N),(38,d,N),(38.15,F3,N),(38.6,d,N),(39,F3,N),(40.2,d,N),(77.99,d,N),(78,F1,R),(78.35,F2,R),(78.55,F1,R),(79.3,F2,R),(79.31,F2,N),(81,d,N),(100,d,N)]
css=f'''window {{
    /* las capas van en icons/ porque el selector de KoolDots solo copia bg.png e icons */
    font-family: "JetBrains Mono", "Cantarell", sans-serif;
    /* capas, de adelante hacia atras: ciudad y Batman, rayo, nubes (dos copias seguidas), cielo con la senal.
       El relampago es el color de fondo: se ve a traves de las zonas translucidas del cielo. */
    background-image: image(url("./icons/frente.png")), image(url("./icons/rayo.png")), image(url("./icons/nubes.png")), image(url("./icons/nubes.png")), image(url("./bg.png"));
    background-repeat: no-repeat;
    background-position: center, {RAYO} 0px, 0px 0px, -3440px 0px, center;
    {st(d,N)}
    /* steps(1720): las nubes avanzan 2 px a 24 cuadros por segundo, para no gastar CPU */
    animation: bat-nubes 72s steps(1720) infinite, bat-tormenta 16s linear infinite;
}}
@keyframes bat-nubes {{
    from {{ background-position: center, {RAYO} 0px, 0px 0px, -3440px 0px, center; }}
    to {{ background-position: center, {RAYO} 0px, 3440px 0px, 0px 0px, center; }}
}}
@keyframes bat-tormenta {{
'''+''.join(f'    {p}% {{ {st(c,r)} }}\n' for p,c,r in k)+'}\n'
q=open(f'{T}/style.css').read(); i=q.index('window {'); j=q.index('button {'); open(f'{T}/style.css','w').write(q[:i]+css+q[j:])
open(f'{T}/.theme_flags','w').write(f'--protocol layer-shell -b 6 -L {ML} -R {ML} -T 1030 -B 170 -c {GAP} -r 0\n')
