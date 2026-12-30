import subprocess,sys,re,math,os,glob
from concurrent.futures import ThreadPoolExecutor
B,T=sys.argv[1:3]
src=open(f'{B}/gen.py').read(); i=src.index('def bat_icon():'); j=src.index('ICON=')
exec(src[i:j]); ICON=bat_icon()
Y,D='#ffd23c','#0a0c11'
def m(s,x,y): return f'<path d="{ICON}" transform="translate({x},{y}) scale({s})" fill="C"/>'
def ease(t): return 1-(1-t)**3
def back(t): c=1.7; u=t-1; return 1+(c+1)*u**3+c*u**2
def lock(t):
    e=min(1,t/.55)**2; b=2.5*math.sin(min(1,max(0,(t-.55)/.45))*math.pi)   # cierra y rebota
    d=14*(1-e)
    return f'<g transform="translate(0,{b:.2f})"><path d="M42,{60-d:.2f} V{42-d:.2f} a22,22 0 0 1 44,0 V60" fill="none" stroke="C" stroke-width="9"/><rect x="24" y="58" width="80" height="54" rx="6" fill="none" stroke="C" stroke-width="7"/>{m(.29,64,87)}</g>'
def pol(r,a): a=math.radians(a); return 64+r*math.cos(a),64+r*math.sin(a)
_a,_b=pol(44,-48),pol(44,14)
_t=(math.sin(math.radians(48)),math.cos(math.radians(48))); _n=(math.cos(math.radians(48)),-math.sin(math.radians(48)))
_h=[(_a[0]+_n[0]*17,_a[1]+_n[1]*17),(_a[0]-_n[0]*17,_a[1]-_n[1]*17),(_a[0]+_t[0]*27,_a[1]+_t[1]*27)]
ARROW=f'<path d="M{_a[0]:.2f},{_a[1]:.2f} A44,44 0 1 0 {_b[0]:.2f},{_b[1]:.2f}" fill="none" stroke="C" stroke-width="9"/><path d="M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in _h)+' Z" fill="C"/>'
def reboot(t): return f'<g transform="rotate({360*t:.2f} 64 64)">{ARROW}</g>'+m(.27,64,64)
# shutdown: lienzo de 320x180 px para que el murcielago pueda salir del icono
K=84/128; CYP=42+.34*(180-84)
def bez(t,P): u=1-t; return tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a,b,c,d in zip(*P))
def shutdown(t):
    ring='<path d="M40,30 A44,44 0 1 0 88,30" fill="none" stroke="C" stroke-width="9" stroke-linecap="round"/><path d="M64,12 V46" stroke="C" stroke-width="9" stroke-linecap="round"/>'
    if t>=1: g=ring
    else:
        e=max(0,(t-.12)/.88); e=e*e*(3-2*e)*.6+e*.4
        x,y=bez(e,((64,72),(40,118),(150,70),(262,-34)))
        sc=.29+.17*math.sin(min(1,e/.55)*math.pi/2) if e<.55 else .46-.36*((e-.55)/.45)
        fl=0 if t==0 else math.sin(t*math.pi*2*5.5)
        tr=f'translate({x:.2f},{y:.2f}) rotate({-24*e:.1f}) scale({sc*(.80+.20*math.cos(t*math.pi*11)):.4f},{sc*(1+.28*fl):.4f})'
        op=1 if e<.8 else max(0,1-(e-.8)/.2)
        bat=f'<path d="{ICON}" transform="{tr}" '
        halo=f'<mask id="r" maskUnits="userSpaceOnUse" x="-200" y="-200" width="600" height="600"><rect x="-200" y="-200" width="600" height="600" fill="#fff"/>{bat}fill="#000" stroke="#000" stroke-width="{7/sc:.1f}"/></mask>'
        g=f'{halo}<g mask="url(#r)">{ring}</g>{bat}fill="C" opacity="{op:.2f}"/>' if t>0 else ring+bat+'fill="C"/>'
    return f'<g transform="translate({160-42:.2f},{CYP-42:.2f}) scale({K})">{g}</g>'
def logout(t):
    x=94+28*back(t)
    return f'<path d="M62,18 H20 V110 H62" fill="none" stroke="C" stroke-width="9"/><path d="M42,64 H{x-10:.2f}" stroke="C" stroke-width="9"/><path d="M{x-26:.2f},41 L{x-2:.2f},64 L{x-26:.2f},87" fill="none" stroke="C" stroke-width="9"/>'
def suspend(t):
    e=ease(t); dx=78*(1-e)
    c=f'<path transform="translate({dx:.2f},0)" d="M52,112 a16,16 0 0 1 -1,-32 a21,21 0 0 1 39,-9 a17,17 0 0 1 24,14 a13.500,13.500 0 0 1 -3,27 Z" '
    return f'<mask id="k"><rect width="128" height="128" fill="#fff"/>{c}fill="#000" stroke="#000" stroke-width="11"/></mask><g mask="url(#k)"><path d="M66,12 A48,48 0 1 0 104,82 A41,41 0 0 1 66,12 Z" fill="C"/></g>{m(.22,96,34)}{c}fill="C" opacity="{min(1,t*3):.2f}"/>'
CL=[(66,27),(88,28),(95,58),(98,78),(93,94),(86,84),(81,84),(76,90),(66,92)]
OP=[(66,42),(80,58),(93,43),(110,56),(126,46),(124,84),(94,86),(80,90),(66,92)]
def hibernate(t):
    e=ease(min(1,t/.6)); 
    if t>.6: e=1-.16*math.sin((t-.6)/.4*math.pi*2)*(1-(t-.6)/.4)
    P=[(a+(c-a)*e,b+(d-b)*e) for (a,b),(c,d) in zip(CL,OP)]
    def w(f):
        q=[f'{f(x):.2f},{y:.2f}' for x,y in P]; return f'M{q[0]} Q{q[1]} {q[2]} Q{q[3]} {q[4]} Q{q[5]} {q[6]} Q{q[7]} {q[8]} Z'
    return f'''<mask id="h"><rect width="128" height="128" fill="#fff"/><path d="M72,30 C74,52 66,72 50,88" fill="none" stroke="#000" stroke-width="4" opacity="{max(0,1-3*t):.2f}"/><path d="M55,99 l7,3 l-6,3 Z M73,99 l-7,3 l6,3 Z" fill="#000" stroke="#000" stroke-width="1.5"/></mask><path d="M14,10 H114" stroke="C" stroke-width="8" stroke-linecap="round"/><path d="M57,12 V32 M71,12 V32" stroke="C" stroke-width="6"/><g mask="url(#h)" fill="C"><path d="M54,27 H74 Q80,60 77,93 H51 Q48,60 54,27 Z"/><path d="{w(lambda x:x)}"/><path d="{w(lambda x:128-x)}"/><path d="M50,90 C48,97 48,104 51,109 L47,125 L58,114 H70 L81,125 L77,109 C80,104 80,97 78,90 Z"/></g>'''
F=dict(lock=(lock,18,.45,1),reboot=(reboot,90,1.4,'infinite'),logout=(logout,18,.4,1),suspend=(suspend,24,.8,1),hibernate=(hibernate,28,.8,1),shutdown=(shutdown,60,1.3,1))
for f in glob.glob(f'{T}/icons/*'): os.remove(f)
jobs=[]
def out(n,svg,c): jobs.append((n,('<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 320 180">' if n.startswith('shutdown') else '<svg xmlns="http://www.w3.org/2000/svg" width="168" height="168" viewBox="0 0 128 128">')+svg.replace('"C"',f'"{c}"')+'</svg>'))
css=['\n/* Iconos: reposo y animacion al pasar el mouse */']
for n,(f,N,dur,it) in F.items():
    out(n,f(0),Y); out(n+'-hover',f(0 if n=='reboot' else 1),D)
    k=[]
    for q in range(N+1):
        if n=='reboot' and q==N: name=f'{n}-00'
        else: name=f'{n}-{q:02d}'; out(name,f(q/N),D)
        k.append(f'    {100*q/N:.2f}% {{ background-image: image(url("./icons/{name}.png")); }}')
    css+=[f'@keyframes bat-{n} {{',*k,'}',f'#{n} {{ background-image: image(url("./icons/{n}.png")); }}',f'#{n}:hover {{ background-image: image(url("./icons/{n}-hover.png")); animation: bat-{n} {dur}s linear {it} forwards; }}']
css+=['/* lienzo mas grande: el murcielago sale volando del icono */','#shutdown, #shutdown:hover { background-size: 320px 180px; }']
def run(a): subprocess.run(['rsvg-convert','-o',f'{T}/icons/{a[0]}.png'],input=a[1].encode(),check=True)
with ThreadPoolExecutor(8) as ex: list(ex.map(run,jobs))
s=open(f'{T}/style.css').read(); s=s[:re.search(r'\n*#lock \{|\n/\* Iconos',s).start()]+'\n'
s=s.replace('transition: all 0.2s ease-out;','transition: background-color 0.2s ease-out, border-color 0.2s ease-out, color 0.2s ease-out, box-shadow 0.2s ease-out;')
if 'min-width' not in s: s=s.replace('button {\n','button {\n    /* mismo ancho para todos, sin importar el largo del texto */\n    min-width: 220px;\n',1)
open(f'{T}/style.css','w').write(s+'\n'.join(css)+'\n')
