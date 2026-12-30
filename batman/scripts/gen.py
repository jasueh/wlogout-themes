import random,subprocess,sys
B,T=sys.argv[1:3]; random.seed(1939)
R=[(4,-22),(8,-38),(13,-20)]
from math import sqrt
def bat():
    def top(x):
        if x<.5: return 2.25
        if x<.75: return 3*x+.75
        if x<1: return 9-8*x
        if x<3: return 6*sqrt(10)/7+1.5-.5*x-6*sqrt(10)/14*sqrt(max(0,4-(x-1)**2))
        return 3*sqrt(max(0,1-(x/7)**2))
    def bot(x):
        if x<4: return x/2-(3*sqrt(33)-7)/112*x*x-3+sqrt(max(0,1-(abs(x-2)-1)**2))
        return -3*sqrt(max(0,1-(x/7)**2))
    xs=sorted({k/50 for k in range(351)}|{.5,.75,1,3,4}|{7-(k/40)**2 for k in range(40)})
    R=[(x,top(x)) for x in xs]+[(x,bot(x)) for x in reversed(xs)]
    P=R+[(-x,y) for x,y in reversed(R)]
    return 'M'+' L'.join(f'{x*14.4:.2f},{-y*14.4:.2f}' for x,y in P)+' Z'
def bat_icon():
    r="M0,-21 L4,-21 L8,-38 L13,-19 C17,-13 25,-14 28,-21 C32,-29 31,-37 27,-45 C62,-43 93,-22 101,16 C91,5 76,5 68,18 C60,7 46,8 40,22 C28,15 11,20 0,46 "
    l="C-11,20 -28,15 -40,22 C-46,8 -60,7 -68,18 C-76,5 -91,5 -101,16 C-93,-22 -62,-43 -27,-45 C-31,-37 -32,-29 -28,-21 C-25,-14 -17,-13 -13,-19 L-8,-38 L-4,-21 Z"
    return r+l
ICON=bat_icon()
BAT=bat(); H=1440
sys.path.insert(0,B); from medidas import *
def sky(base,lo,hi,col,win,spire):
    o=[];x=-20
    while x<W:
        w=random.randint(70,190);h=random.randint(lo,hi);y=base-h
        o.append(f'<rect x="{x}" y="{y}" width="{w+2}" height="{H-y}" fill="{col}"/>')
        k=random.random();c=x+w/2
        if k<spire: o.append(f'<path d="M{x+w*.15},{y} L{c-9},{y-w*.6} L{c},{y-w*1.25} L{c+9},{y-w*.6} L{x+w*.85},{y} Z" fill="{col}"/>')
        elif k<spire+.3: o.append(f'<path d="M{x+w*.2},{y} v-26 h{w*.6} v26 Z M{c-2},{y-26} v-70 h4 v70 Z" fill="{col}"/>')
        if win:
            for wy in range(int(y)+24,H-40,30):
                for wx in range(x+14,x+w-14,20):
                    if random.random()<.10: o.append(f'<rect x="{wx}" y="{wy}" width="7" height="12" fill="#ffcf4a" opacity="{random.uniform(.25,.75):.2f}"/>')
        x+=w
    return ''.join(o)
cl=''.join(f'<ellipse cx="{random.randint(-300,W+300)}" cy="{random.randint(40,760)}" rx="{random.randint(200,520)}" ry="{random.randint(35,100)}" fill="{random.choice(["#2b3446","#1c2433","#38435a"])}" opacity="{random.uniform(.25,.6):.2f}"/>' for _ in range(60))
rain=''.join(f'<path d="M{(a:=random.randint(0,W))},{(b:=random.randint(0,H))} l-9,{random.randint(34,70)}" stroke="#b8c8e6" stroke-width="1.3" opacity="{random.uniform(.05,.2):.2f}"/>' for _ in range(650))
# figura con capa sobre una cornisa
hero='''<g transform="translate(470,905) scale(1.25)" fill="#030406">
<path d="M-17,-172 L-15,-206 L-7,-186 L7,-186 L15,-206 L17,-172 C18,-158 14,-150 9,-146 C34,-140 46,-126 50,-104 C62,-50 78,-14 112,24 C92,14 82,18 74,30 C62,16 48,18 40,32 C30,18 14,18 4,32 C-6,18 -22,18 -30,32 C-40,18 -52,18 -60,30 C-66,16 -76,14 -88,20 C-66,-14 -56,-56 -50,-104 C-46,-126 -34,-140 -9,-146 C-14,-150 -18,-158 -17,-172 Z"/></g>
<path d="M250,925 h440 v26 h-34 v26 h-28 V1440 H312 V977 h-28 v-26 h-34 Z" fill="#030406"/>'''
CY=440
from math import atan2,cos,sin,pi,radians
SY=1022
PITCH,YAW,ROLL,F=radians(38),radians(-30),radians(5),1250
def proj(x,y):
    y,z=y*cos(PITCH),y*sin(PITCH)
    x,z=x*cos(YAW)+z*sin(YAW)*.35,z-x*sin(YAW)
    k=F/(F+z); x,y=x*k,y*k
    return CX+x*cos(ROLL)-y*sin(ROLL),CY+x*sin(ROLL)+y*cos(ROLL)
def path(P): return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in P)+' Z'
OV=[proj(500*cos(2*pi*k/360),300*sin(2*pi*k/360)) for k in range(360)]
pts=[tuple(map(float,q.split(','))) for q in BAT[1:-2].split(' L')]
# subdivide para que las rectas tambien sigan la perspectiva
BP=[proj(x*4.3,y*4.45) for x,y in pts]
OVAL,BATP=path(OV),path(BP)
ang=[(atan2(y-SY,x-SX)%(2*pi),n) for n,(x,y) in enumerate(OV)]
n1,n2=min(ang)[1],max(ang)[1]
def arc(a,b):
    o=[];k=a
    while k!=b: o.append(OV[k]);k=(k+1)%360
    return o+[OV[b]]
A1,A2=arc(n1,n2),arc(n2,n1)
dist=lambda A:sum((x-SX)**2+(y-SY)**2 for x,y in A)/len(A)
BEAM=f'<path d="{path([(SX,SY)]+min(A1,A2,key=dist))}" fill="url(#bm)" filter="url(#b8)"/>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070c"/><stop offset=".55" stop-color="#141b29"/><stop offset="1" stop-color="#2a3142"/></linearGradient>
<linearGradient id="bm" gradientUnits="userSpaceOnUse" x1="{SX}" y1="1010" x2="{CX}" y2="{CY}"><stop offset="0" stop-color="#f3e3a6" stop-opacity=".26"/><stop offset="1" stop-color="#d9bd62" stop-opacity=".07"/></linearGradient>
<radialGradient id="g"><stop offset="0" stop-color="#d8bd66" stop-opacity=".30"/><stop offset="1" stop-color="#ffd23c" stop-opacity="0"/></radialGradient>
<radialGradient id="sg" gradientUnits="userSpaceOnUse" cx="{CX}" cy="{CY}" r="430"><stop offset="0" stop-color="#f3e3a6"/><stop offset="1" stop-color="#d9bd62"/></radialGradient>
<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030406" stop-opacity="0"/><stop offset="1" stop-color="#030406" stop-opacity=".9"/></linearGradient>
<filter id="b40" filterUnits="userSpaceOnUse" x="-800" y="-400" width="5040" height="2000"><feGaussianBlur stdDeviation="42"/></filter><filter id="b8" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b2"><feGaussianBlur stdDeviation="2.2"/></filter><mask id="sm" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><g filter="url(#b5)"><path d="{OVAL}" fill="#fff"/><path d="{BATP}" fill="#000"/></g></mask>
<filter id="b5b" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.007" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="13" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="4"/></filter><filter id="b5" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.007" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="13" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="4"/></filter>
<filter id="cloud" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="900"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0075" numOctaves="5" seed="7"/><feColorMatrix values="0 0 0 0 .10  0 0 0 0 .13  0 0 0 0 .19  2.6 0 0 0 -.95"/></filter>
<filter id="cloudl" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="1000"><feTurbulence type="fractalNoise" baseFrequency="0.0032 0.0075" numOctaves="5" seed="7"/><feColorMatrix values="0 0 0 0 .36  0 0 0 0 .42  0 0 0 0 .54  -2.2 0 0 0 1.15"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#s)"/><g filter="url(#b40)">{cl}</g><rect width="{W}" height="1000" filter="url(#cloudl)" opacity=".5"/>
<ellipse cx="{CX}" cy="{CY}" rx="900" ry="620" fill="url(#g)"/>
{sky(1180,120,420,"#19202e",False,.3)}<path d="{BATP}" fill="#080b12" opacity=".6" filter="url(#b5b)"/><g mask="url(#sm)"><rect width="{W}" height="{H}" fill="url(#sg)" opacity=".62"/><rect width="{W}" height="900" filter="url(#cloud)" opacity=".85"/></g>
<g filter="url(#b40)" opacity=".5"><ellipse cx="{CX-330}" cy="{CY+190}" rx="330" ry="40" fill="#2b3446"/><ellipse cx="{CX+300}" cy="{CY-200}" rx="300" ry="34" fill="#2b3446"/></g>
{sky(1260,110,370,"#0f141e",True,.2)}{BEAM}
<path d="M{SX-50},1040 h100 v400 h-100 Z M{SX-26},1040 l8,-34 h40 l8,34 Z" fill="#080b11"/>
{sky(1400,90,300,"#080b11",True,.15)}{hero}{rain}
<rect y="900" width="{W}" height="540" fill="url(#f)"/></svg>'''
open(f'{B}/svg/bg.svg','w').write(svg); subprocess.run(['rsvg-convert',f'{B}/svg/bg.svg','-o',f'{T}/bg.png'],check=True)
def m(s,x,y,extra=''): return f'<path d="{ICON}" transform="translate({x},{y}) {extra} scale({s})" fill="C" stroke="none"/>'
ic={
'lock':'<path d="M42,56 V40 a22,22 0 0 1 44,0 V56" fill="none" stroke="C" stroke-width="9"/><path fill-rule="evenodd" d="M30,54 h68 a6,6 0 0 1 6,6 v46 a6,6 0 0 1 -6,6 h-68 a6,6 0 0 1 -6,-6 v-46 a6,6 0 0 1 6,-6 Z" fill="none" stroke="C" stroke-width="7"/>'+m(.29,64,84),
'reboot':'<path d="M100,42 A44,44 0 1 0 108,64" fill="none" stroke="C" stroke-width="9"/><path d="M108,18 V50 H76 Z" fill="C"/>'+m(.27,64,66),
'shutdown':'<path d="M40,30 A44,44 0 1 0 88,30" fill="none" stroke="C" stroke-width="9" stroke-linecap="round"/><path d="M64,12 V46" stroke="C" stroke-width="9" stroke-linecap="round"/>'+m(.29,64,72),
'logout':'<path d="M66,18 H24 V110 H66" fill="none" stroke="C" stroke-width="9"/><path d="M48,64 H98" stroke="C" stroke-width="9"/><path d="M84,40 L112,64 L84,88" fill="none" stroke="C" stroke-width="9"/>',
'suspend':'<path d="M76,16 A50,50 0 1 0 112,84 A42,42 0 0 1 76,16 Z" fill="C"/>'+m(.22,96,42),
'hibernate':'<mask id="h"><rect width="128" height="128" fill="#fff"/><path d="M72,30 C74,52 66,72 50,88" fill="none" stroke="#000" stroke-width="4"/><path d="M55,99 l7,3 l-6,3 Z M73,99 l-7,3 l6,3 Z" fill="#000" stroke="#000" stroke-width="1.5"/></mask><path d="M14,10 H114" stroke="C" stroke-width="8" stroke-linecap="round"/><path d="M57,12 V30 M71,12 V30" stroke="C" stroke-width="6"/><path mask="url(#h)" d="M52,26 H76 C94,32 102,56 94,92 L82,82 C81,87 79,90 77,92 C80,97 80,104 77,109 L81,125 L70,114 H58 L47,125 L51,109 C48,104 48,97 51,92 C49,90 47,87 46,82 L34,92 C26,56 34,32 52,26 Z" fill="C"/>'}
for n,b in ic.items():
    for suf,c in(('','#ffd23c'),('-hover','#0a0c11')):
        p=f'{B}/svg/{n}{suf}.svg'; open(p,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128">{b.replace(chr(34)+"C"+chr(34),chr(34)+c+chr(34))}</svg>')
        subprocess.run(['rsvg-convert',p,'-o',f'{T}/icons/{n}{suf}.png'],check=True)
