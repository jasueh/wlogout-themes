# iconos de los carteles. Cada funcion recibe t (0 = quieto, 1 = final) y dibuja en 220x116
from math import cos,sin,pi
K='#1a0f12'; L=f'stroke="{K}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"'
su=lambda t:t*t*(3-2*t); cl=lambda t,a=0,b=1:max(0,min(1,(t-a)/(b-a)))
def cofre(t):
    u=su(cl(t,0,.75)); reb=sin(pi*cl(t,.75,1))*2; o=1-u
    mon=''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5.500" fill="#ffd34d" {L.replace("3.6","2.4")}/>' for x,y in ((82,46),(98,41),(114,39),(130,42),(140,47),(106,47),(122,48),(90,50)))
    ta=f'<g transform="translate(110,{50-26*o+reb:.2f}) scale(1,{1-.42*o:.3f})"><path d="M-46,0 V-10 Q-46,-34 0,-34 Q46,-34 46,-10 V0 Z" fill="#b5692c" {L}/><path d="M-30,0 V-30 M30,0 V-30" stroke="#ffcf45" stroke-width="7"/><path d="M-46,0 H46" {L}/></g>'
    return f'<path d="M66,50 L{66+2*o},{50-26*o:.1f} H{154-2*o} L154,50 Z" fill="#3a1d14" {L}/><g opacity="{cl(o,0,.25):.2f}">{mon}</g>{ta}<path d="M64,50 H156 V100 H64 Z" fill="#a35a22" {L}/><path d="M80,50 V100 M140,50 V100" stroke="#ffcf45" stroke-width="7"/><path d="M64,74 H156" stroke="#7a3f16" stroke-width="3"/><path d="M100,{46} h20 v14 q-10,12 -20,0 Z" fill="#ffcf45" {L}/><circle cx="110" cy="53" r="2.800" fill="{K}"/>'
def timon(t):
    o=f'<g transform="translate(110,58) rotate({t*45:.2f})">'
    for k in range(8): o+=f'<g transform="rotate({k*45})"><path d="M-3.500,-8 V-42 H3.500 V-8 Z" fill="#b5692c" {L}/><path d="M-4,-41 q-3,-6 0,-11 q4,-4 8,0 q3,5 0,11 Z" fill="#d98a3f" {L}/></g>'
    return o+f'<circle r="32" fill="none" stroke="{K}" stroke-width="15"/><circle r="32" fill="none" stroke="#b5692c" stroke-width="8.500"/><circle r="11" fill="#ffcf45" {L}/><circle r="3.500" fill="{K}"/></g>'
import logo as LG
CR='#fffaf0'; Z=.2; GL=15          # escala del logo en el cartel y grosor para que se lea chico
def pon(x): return f'<g transform="translate({110-273.5*Z:.2f},{58-280*Z:.2f}) scale({Z})">{x}</g>'
def sombrero(t):
    u=cl(t,.06,1); x=u*760; y=-150*sin(pi*min(u*1.15,1)*.75)-u*40; an=-12*cl(t,0,.12)+u*200
    return pon(LG.logo(GL,LG.ojos,False,True,CR)+('' if t>=1 else f'<g transform="translate({x:.1f},{y:.1f}) rotate({an:.1f},274,190)">{LG.sombrero(GL)}</g>'))
def navio(t):
    u=t*t; X=100+u*170; y=2.5*sin(t*4*pi); mar=lambda yy,c,f:f'<path d="M-30,{yy} '+' '.join('q6,-1 11,-6 q3,6 11,6' for _ in range(17))+f' V130 H-30 Z" transform="translate({f:.1f},0)" fill="{c}" stroke="{K}" stroke-width="2.6"/>'
    b=f'<g transform="translate({X:.1f},{84+y:.1f}) rotate({-3+3*sin(t*4*pi+1):.1f})"><path d="M0,-4 V-72" stroke="{K}" stroke-width="5"/><path d="M0,-72 l20,6 l-20,6 Z" fill="{K}"/><path d="M-26,-58 Q-14,-38 -26,-16 H26 Q40,-38 26,-58 Z" fill="#fff6e4" {L}/><g transform="translate(3,-37) scale(.068) translate(-273.5,-280)">{LG.logo(26,LG.ojos,True,False,'#fff')}</g><path d="M-44,-8 H42 L52,-14 Q48,14 28,18 H-30 Q-42,10 -44,-8 Z" fill="#c8242a" {L}/><circle cx="50" cy="-13" r="8" fill="#ffc93a" {L}/><path d="M-42,-1 H46" stroke="#fff6e4" stroke-width="4"/></g>'
    return mar(84,'#3f9bb0',-20*t)+b+mar(98,'#2f7f9b',-44*t)
def siesta(t):          # ciclo: infla y desinfla
    r=4+14*(.5-.5*cos(2*pi*t)); X,Y=112,70
    bur=f'<circle cx="{X+r*.8:.1f}" cy="{Y+r*.45:.1f}" r="{r:.1f}" fill="#bfe9f7" fill-opacity=".9" stroke="{K}" stroke-width="2.6"/><path d="M{X+r*.45:.1f},{Y-r*.05:.1f} q{r*.15:.1f},{-r*.3:.1f} {r*.45:.1f},{-r*.35:.1f}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
    z=''.join(f'<path d="M0,0 H{s} L0,{s} H{s}" transform="translate({x},{y-3*sin(2*pi*t+x):.1f})" fill="none" stroke="{K}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>' for x,y,s in ((174,46,9),(189,22,13)))
    return pon(LG.logo(GL,LG.dormido,True,True,CR))+bur+z
def caracol(t):
    u=su(cl(t,0,.8)); q=1-u; d=26*u; reb=2*sin(pi*cl(t,.8,1))
    cu=f'<g transform="translate({d:.1f},0)"><g transform="translate(66,96) scale({max(q,.02):.3f},{.35+.65*q:.3f}) translate(-66,-96)" opacity="{cl(q,.03,.15):.2f}"><path d="M50,74 L42,38 M66,72 L68,34" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M50,74 L42,38 M66,72 L68,34" stroke="#f2d9a0" stroke-width="4.500" stroke-linecap="round"/><circle cx="41" cy="32" r="11" fill="#fff" {L}/><circle cx="69" cy="28" r="11" fill="#fff" {L}/><circle cx="38" cy="33" r="3.600" fill="{K}"/><circle cx="66" cy="29" r="3.600" fill="{K}"/><path d="M36,86 Q34,68 56,68 Q76,68 84,84 L164,88 Q184,96 190,102 H50 Q36,102 36,86 Z" fill="#f2d9a0" {L}/><path d="M42,88 q8,7 17,1" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/></g></g>'
    return cu+f'<g transform="translate(0,{4*u+reb:.1f})"><path d="M78,98 Q70,40 118,36 Q166,38 160,98 Z" fill="#c4566e" {L}/><path d="M120,80 a7,7 0 1 1 9,-8 a17,17 0 1 1 -25,-8 a24,24 0 0 1 38,8" fill="none" stroke="{K}" stroke-width="3.6" stroke-linecap="round"/><path d="M76,98 H162" {L}/></g>'
IC=[('lock','Lock',cofre),('reboot','Reboot',timon),('shutdown','Shutdown',sombrero),('logout','Logout',navio),('suspend','Suspend',siesta),('hibernate','Hibernate',caracol)]
def papel(w=345,h=240,on=False):
    p,b,c=('#fbe7b4','#c8242a','#7fc6c9') if on else ('#ecd29a','#6b4421','#d9b877'); x=(w-224)/2
    return f'<path d="M2,6 L{w*.17},1 L{w*.4},5 L{w*.72},1 L{w-2},4 L{w-1},{h*.38} L{w-4},{h*.7} L{w-1},{h-4} L{w*.64},{h-1} L{w*.35},{h-5} L3,{h-2} L1,{h*.58} L4,{h*.29} Z" fill="{p}" stroke="{b}" stroke-width="5" stroke-linejoin="round"/><path d="M{w-34},{h-5} L{w-3},{h-34} L{w-4},{h-6} Z" fill="#c79d5c" stroke="#6b4421" stroke-width="2.500"/><rect x="{x}" y="58" width="224" height="120" fill="{c}" stroke="{b}" stroke-width="4"/><text x="{w/2+4}" y="47" font-family="Cantarell" font-weight="800" font-size="42" letter-spacing="8" text-anchor="middle" fill="#4a2a12">WANTED</text>'
def cartel(i,t,on,w=345):
    x=(w-224)/2+2; n,tx,f=IC[i]; return f'{papel(w,240,on)}<clipPath id="k{i}{int(t*100)}{int(on)}"><rect width="220" height="116"/></clipPath><g transform="translate({x},60)"><g clip-path="url(#k{i}{int(t*100)}{int(on)})">{f(t)}</g></g><text x="{w/2}" y="219" font-family="JetBrains Mono" font-weight="700" font-size="28" letter-spacing="1.500" text-anchor="middle" fill="#4a2a12">{tx}</text>'
if __name__=='__main__':
    import subprocess
    T=(0,.25,.5,.75,1); g=''.join(f'<g transform="translate({20+k*365},{20+i*260})">{cartel(i,t,k>0)}</g>' for i in range(6) for k,t in enumerate(T))
    open('svg/i.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1845" height="1580"><rect width="1845" height="1580" fill="#543069"/>{g}</svg>'); subprocess.run(['rsvg-convert','svg/i.svg','-o','carteles.png'],check=True)
