import base64,math,random,subprocess
random.seed(5); W,H=3440,1440; HZ=880; SX=2330
b64=base64.b64encode(open('svg/luffy.png','rb').read()).decode()
INK='#1a0f12'
def cum(x,y,s,c,som):   # cumulo plano de historieta
    B=[(-150,0,70),(-85,-45,80),(0,-80,100),(90,-40,82),(160,0,66)]
    p=''.join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{r*s}"/>' for a,b,r in B)+f'<rect x="{x-215*s}" y="{y-10*s}" width="{435*s}" height="{70*s}" rx="{35*s}"/>'
    q=''.join(f'<circle cx="{x+(a-16)*s}" cy="{y+(b+26)*s}" r="{r*.9*s}"/>' for a,b,r in B)
    i=f'c{int(x)}{int(y)}'
    return f'<clipPath id="{i}">{p}</clipPath><g fill="{c}">{p}</g><g clip-path="url(#{i})" fill="{som}" opacity=".75">{q}<rect x="{x-215*s}" y="{y+16*s}" width="{435*s}" height="{60*s}"/></g>'
def ola(y,amp,lar,c,esp,fase=0,ancho=5):
    n=int(W/lar)+3; x0=-lar+fase; d=f'M{x0},{y}'
    for k in range(n): d+=f' q{lar*.30},{-amp*.1} {lar*.5},{-amp} q{lar*.14},{amp*.95} {lar*.5},{amp}'
    e=f'<path d="{d} V{H+20} H{x0} Z" fill="{c}"/><path d="{d}" fill="none" stroke="{esp}" stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round"/>'
    return e
# leon
CX,CY,R=430,770,300
def petalos():
    o=''
    for k in range(13):
        t=2*math.pi*k/13+.12; x,y=CX-70+285*math.cos(t),CY+322*math.sin(t); ang=math.degrees(t)
        o+=f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="M-110,-88 C10,-110 128,-70 132,0 C128,70 10,110 -110,88 Z" fill="#f08a1d" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><path d="M-60,-6 C0,-14 50,-8 84,0" fill="none" stroke="#b9570f" stroke-width="7" stroke-linecap="round"/></g>'
    return o
leon=f'''<g stroke-linejoin="round" stroke-linecap="round">
<path d="M-20,700 L300,720 L400,1010 C300,1180 170,1330 60,1440 H-20 Z" fill="#a9672f" stroke="{INK}" stroke-width="9"/>
{''.join(f'<path d="M-20,{y} C120,{y+14} 240,{y+18} {x},{y+26}" fill="none" stroke="#6d3c18" stroke-width="6"/>' for y,x in ((800,330),(900,360),(1000,390),(1100,320),(1200,230),(1300,140)))}
{petalos()}
<circle cx="{CX}" cy="{CY}" r="{R}" fill="#ffc93a" stroke="{INK}" stroke-width="11"/>
<clipPath id="ca"><circle cx="{CX}" cy="{CY}" r="{R-5}"/></clipPath><g clip-path="url(#ca)"><circle cx="{CX+70}" cy="{CY-50}" r="{R+15}" fill="none" stroke="#e39a1c" stroke-width="0"/><path d="M{CX-310},{CY-320} V{CY+320} H{CX+320} C{CX+60},{CY+300} {CX-190},{CY+140} {CX-170},{CY-320} Z" fill="#e59a20" opacity=".75"/></g>
<g transform="translate({CX},{CY})">
<ellipse cx="105" cy="-20" rx="34" ry="52" fill="{INK}"/><ellipse cx="117" cy="-40" rx="11" ry="16" fill="#fff"/>
<ellipse cx="246" cy="-22" rx="20" ry="46" fill="{INK}"/><ellipse cx="252" cy="-40" rx="7" ry="13" fill="#fff"/>
<path d="M20,95 C80,215 230,205 284,72 C230,108 90,125 20,95 Z" fill="#fff" stroke="{INK}" stroke-width="10"/>
<path d="M82,113 L92,172 M146,113 L156,186 M206,104 L212,164" stroke="{INK}" stroke-width="6"/>
<path d="M4,80 q10,18 24,20" fill="none" stroke="{INK}" stroke-width="9"/>
<path d="M176,34 q34,-20 62,0 q-10,34 -32,34 q-22,0 -30,-34 Z" fill="#8a3a1a" stroke="{INK}" stroke-width="8"/></g></g>'''
from PIL import Image
bw_,bh_=Image.open('svg/barco.png').size; S=1.06; OX,OY=-215,20; u=1096/bw_
B=lambda n:base64.b64encode(open(f'svg/{n}.png','rb').read()).decode()
leon=f'<image x="{OX}" y="{OY}" width="{1096*S}" height="{bh_*u*S}" href="data:image/png;base64,{B("barco-l")}"/>'
P=lambda x,y:(OX+(1096-x)*S,OY+y*S)      # punto de la imagen original -> pantalla
import os
VAR=os.environ.get('LUFFY','B')
K,sx,sy,gi={'0':(.45,339,364,0),'A':(.43,322,364,0),'B':(.45,292,372,6)}[VAR]      # escala, borde del asiento en la imagen del barco, giro
ex,ey=P(sx,sy); lx,ly=ex-335*K,ey-657*K
luffy=f'<g transform="rotate({gi},{ex:.1f},{ey:.1f})"><image x="{lx}" y="{ly}" width="{832*K}" height="{1216*K}" href="data:image/png;base64,{B("luffy-l")}"/></g>'
ref=''.join(f'<rect x="{SX-w/2+random.randint(-40,40)}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff0b0" opacity="{o}"/>' for y,w,h,o in ((900,520,10,.9),(926,430,10,.8),(956,480,12,.7),(990,330,12,.6),(1030,380,14,.5),(1080,240,14,.4)))
def gav(x,y,s): return f'<path d="M{x-34*s},{y-10*s} q{18*s},{-20*s} {34*s},{6*s} q{16*s},{-26*s} {34*s},{-6*s}" fill="none" stroke="#4a1f3a" stroke-width="{6*s}" stroke-linecap="round" stroke-linejoin="round"/>'
bw=345
from iconos import cartel
bot=''.join(f'<g transform="translate({620+i*(bw+26)},1030)">{cartel(i,0,False)}</g>' for i in range(6))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b2a66"/><stop offset=".35" stop-color="#b8456b"/><stop offset=".7" stop-color="#f58549"/><stop offset="1" stop-color="#ffd166"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#fff3c4" stop-opacity=".85"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient>
<linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7955a"/><stop offset=".25" stop-color="#b14a6d"/><stop offset="1" stop-color="#3b2a66"/></linearGradient></defs>
<rect width="{W}" height="{HZ}" fill="url(#s)"/><circle cx="{SX}" cy="{HZ-60}" r="760" fill="url(#h)"/><circle cx="{SX}" cy="{HZ-60}" r="215" fill="#fff6d6"/>
{cum(1350,330,1.25,'#ffb38a','#d9627a')}{cum(2950,270,1.5,'#ffb38a','#d9627a')}{cum(1830,640,.8,'#ffd0a0','#f08a6a')}{cum(3130,700,.9,'#ffd0a0','#f08a6a')}{cum(980,690,.7,'#ffc09a','#e5786f')}
{gav(1700,300,1)}{gav(1790,350,.75)}{gav(2560,420,.9)}{gav(2470,370,.6)}
<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#m)"/>{ref}
{ola(985,16,190,'#a84a72','#ffb98f',30,4)}{ola(1090,24,260,'#7d3a70','#f59a8a',90,5)}
{leon}{luffy}
{ola(1235,34,340,'#543069','#e58a93',0,6)}{ola(1350,42,420,'#33235a','#b86a92',160,7)}{bot}</svg>'''
open('svg/b.svg','w').write(svg); subprocess.run(['rsvg-convert','svg/b.svg','-o','boceto.png'],check=True)
