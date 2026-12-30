# arma el tema One Piece: python3 tema.py <carpeta destino>
import sys,os,subprocess,math,shutil,base64
from concurrent.futures import ThreadPoolExecutor
T=sys.argv[1]; shutil.rmtree(T,ignore_errors=True); os.makedirs(T+'/icons')
src=open('boceto.py').read(); exec(src[:src.index("svg=f'''")]); svgdefs=src[src.index('<defs>'):src.index('</defs>')+7]
from iconos import IC,papel
J=[]
def rs(n,w,h,body,esc=1): J.append((n,w,h,body,esc))
def correr(j):
    n,w,h,b,e=j; subprocess.run(['rsvg-convert','-w',str(round(w*e)),'-h',str(round(h*e)),'-o',f'{T}/{n}.png'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'.encode(),check=True)
SEG=6; PASOS=576; DUR=SEG*PASOS//24           # 6 tramos de 24 s, a 24 cuadros por segundo
# --- cielo, sol y mar de fondo. Los reflejos son agujeros: por ahi se ve el color de fondo, que titila
hoy=''.join(f'<rect x="{SX-w/2+dx}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#000" fill-opacity="{o}"/>' for dx,y,w,h,o in ((-14,897,520,9,.95),(22,915,400,9,.9),(-30,934,470,11,.85),(16,955,330,11,.8)))
rs('bg',W,H,svgdefs+f'''<mask id="q" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>{hoy}</mask><g mask="url(#q)"><rect width="{W}" height="{HZ}" fill="url(#s)"/><circle cx="{SX}" cy="{HZ-60}" r="760" fill="url(#h)"/><circle cx="{SX}" cy="{HZ-60}" r="215" fill="#fff6d6"/><rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#m)"/></g>''')
NW=SEG*PASOS
rs('icons/nubes',NW,780,cum(1350,330,1.25,'#ffb38a','#d9627a')+cum(2950,275,1.5,'#ffb38a','#d9627a')+cum(1830,640,.8,'#ffd0a0','#f08a6a')+cum(3130,700,.9,'#ffd0a0','#f08a6a')+cum(980,690,.7,'#ffc09a','#e5786f')+cum(330,250,1.0,'#ffb38a','#d9627a')+cum(2350,480,.55,'#ffd0a0','#f08a6a'))
rs('icons/gaviotas',300,150,gav(230,50,1)+gav(130,95,.75)+gav(45,55,.6))
# --- olas: (nombre, y, alto, largo de ola, olas por tramo, colores, trazo, hasta donde pinta)
OL=[('ola1',985,16,144,2,'#a84a72','#ffb98f',4,1110),('ola2',1090,24,288,2,'#7d3a70','#f59a8a',5,1262),('ola3',1235,34,384,3,'#543069','#e58a93',6,1400),('ola4',1350,42,432,4,'#33235a','#b86a92',7,1440)]
def ola_(y,amp,lar,c,esp,tr,w,h):
    d=f'M{-lar},{y}'+''.join(f' q{lar*.30},{-amp*.1} {lar*.5},{-amp} q{lar*.14},{amp*.95} {lar*.5},{amp}' for _ in range(int(w/lar)+3))
    return f'<path d="{d} V{h+20} H{-lar} Z" fill="{c}"/><path d="{d}" fill="none" stroke="{esp}" stroke-width="{tr}" stroke-linecap="round" stroke-linejoin="round"/>'
for n,y,amp,lar,k,c,e,tr,fin in OL: rs(f'icons/{n}',W+lar*k,fin-y+amp+10,ola_(amp+10,amp,lar,c,e,tr,W+lar*k,fin-y+amp+10))
# --- barco con Luffy, recortado a lo que se ve
BW,BH=900,1330; rs('icons/barco',BW,BH,leon+luffy)
# --- carteles
F={'lock':(14,.5,1),'reboot':(12,.34,0),'shutdown':(30,1.15,1),'logout':(32,1.4,1),'suspend':(36,2.4,0),'hibernate':(18,.75,1)}
import re
for on in (0,1): rs(f'icons/papel{on}',345,240,papel(345,240,bool(on)))
for n,_,f in IC:
    N=F[n][0]
    for k in range(N+1): rs(f'icons/{n}-{k:02d}',220,116,f(k/N),1.5)
def una(n): return f'image(url("./icons/{n}.png"))'
# --- CSS
capas=['ola4','ola3','barco','ola2','ola1','gaviotas','nubes','nubes']; O={o[0]:o for o in OL}
def pos(seg,u):          # u: 0..1 dentro del tramo
    p=[]; g=(seg+u)/SEG
    for i,n in enumerate(capas):
        if n in O: _,y,amp,lar,k,*_r=O[n]; p.append(f'{-lar*k*u:g}px {y-amp-10}px')
        elif n=='barco': p.append(f'0px {9*math.sin(2*math.pi*4*u):.1f}px')
        elif n=='gaviotas': v=((seg%3)+u)/3; p.append(f'{-300+3900*v:.0f}px {230+26*math.sin(2*math.pi*3*v):.0f}px')
        else: p.append(f'{(NW if i==7 else 0)-NW*g:g}px 0px')
    return ', '.join(p+['center'])
kf=[]
for s in range(SEG):
    for k in range(33): kf.append((min((s+k/32)/SEG*100+(1e-4 if k==0 and s else 0),100),pos(s,k/32)))
css=f'''/* One Piece: el Thousand Sunny al atardecer. Fondo y carteles animados. */
window {{
    font-family: "JetBrains Mono", "Cantarell", sans-serif;
    /* de adelante hacia atras: olas, barco, olas, gaviotas, nubes (dos copias seguidas), cielo.
       Los reflejos del sol son zonas translucidas de bg.png: titilan con el color de fondo. */
    background-image: {', '.join(una(n) for n in capas)}, image(url("./bg.png"));
    background-repeat: no-repeat;
    background-size: {', '.join(['auto']*len(capas))}, cover;
    background-position: {pos(0,0)};
    background-color: #fff0b0;
    /* steps({SEG*PASOS}): todo avanza a 24 cuadros por segundo, para no gastar CPU */
    animation: op-mar {DUR}s steps({SEG*PASOS}) infinite, op-reflejo 3s steps(36) infinite;
}}
@keyframes op-mar {{
'''+''.join(f'    {p:.4f}% {{ background-position: {x}; }}\n' for p,x in kf)+'''}
@keyframes op-reflejo {
    0% { background-color: #fff3bf; }
    30% { background-color: #ffbf73; }
    50% { background-color: #fff0b0; }
    75% { background-color: #ffa95f; }
    100% { background-color: #fff3bf; }
}
button {
    min-width: 200px;
    background-color: transparent;
    background-repeat: no-repeat;
    background-position: center 60px, center;
    background-size: 220px 116px, 100% 100%;
    border: none;
    border-radius: 0;
    box-shadow: none;
    text-shadow: none;
    color: #4a2a12;
    font-size: 20pt;
    font-weight: 700;
    letter-spacing: 1px;
    padding-top: 172px;
    padding-bottom: 6px;
    outline-style: none;
    transition: none;
}
button:hover { color: #a3141c; }
'''
for n,_,f in IC:
    N,d,una_vez=F[n]
    css+=f'#{n} {{ background-image: {una(n+"-00")}, {una("papel0")}; }}\n#{n}:focus {{ background-image: {una(n+"-00")}, {una("papel0")}; }}\n@keyframes op-{n} {{\n'+''.join(f'    {100*k/N:.3f}% {{ background-image: {una(f"{n}-{k:02d}")}, {una("papel1")}; }}\n' for k in range(N+1))+f'}}\n#{n}:hover {{ background-image: {una(n+(f"-{N:02d}" if una_vez else "-00"))}, {una("papel1")}; animation: op-{n} {d}s steps({N}) {"1 forwards" if una_vez else "infinite"}; }}\n'
open(T+'/style.css','w').write(css)
open(T+'/.theme_flags','w').write('--protocol layer-shell -b 6 -L 620 -R 620 -T 1030 -B 170 -c 26 -r 0\n')
shutil.copy(os.path.expanduser('~/.config/wlogout/themes/default/layout'),T+'/layout')
with ThreadPoolExecutor(12) as ex: list(ex.map(correr,J))
