# Batman de perfil, agachado en la cornisa
import base64,os
D=os.path.dirname(os.path.abspath(__file__)); e=lambda n:base64.b64encode(open(f'{D}/svg/{n}.png','rb').read()).decode()
K=.78; OX=150; OY=52
PW=OX+446*K                  # esquina del edificio
AS=OY+489*K                  # altura de la cornisa, justo bajo la suela
GY=AS+275; TW=215
def heroe(*_):
    c=lambda a,b,w,h,f:f'<rect x="{a}" y="{b}" width="{w}" height="{h}" fill="{f}"/>'
    oj=lambda a,b,w,h,f,st='#222c3e':f'<path d="M{a},{b+h} V{b+w*.8} Q{a},{b+w*.3} {a+w/2},{b} Q{a+w},{b+w*.3} {a+w},{b+w*.8} V{b+h} Z" fill="{f}" stroke="{st}" stroke-width="2.500"/><path d="M{a+w/2},{b+4} V{b+h} M{a},{b+h*.55} h{w}" stroke="#141b28" stroke-width="2.500"/>'
    mol=lambda y,W,s,h=12:c(0,y,W+s,h,'url(#pz)')+c(0,y,W+s,2,'#3d4860')+c(0,y+h,W+s-8,7,'#070a11')
    L_='#5c4a20'; N_='#070a10'
    # torre de atras
    w=''.join(f'<path d="M{a},120 v-30 l13,-52 l13,52 v30 Z" fill="#111724"/>' for a in (-10,88,TW-24))
    w+=c(0,118,TW,AS,'url(#ta)')+''.join(c(a,118,12,AS,'#151c2a')+c(a+12,118,5,AS,'#070a11') for a in (96,TW-12))
    w+=''.join(oj(a,y,46,130,L_ if (i,j)==(1,0) else N_) for j,y in enumerate((160,322)) for i,a in enumerate((26,132)))+mol(118,TW,12)+mol(300,TW,8,8)
    # cuerpo del edificio
    w+=c(0,AS,PW,1440-AS,'url(#ta)')+''.join(c(a,AS,14,1440,'#151c2a')+c(a+14,AS,5,1440,'#070a11') for a in (112,232,352,PW-14))
    w+=''.join(oj(a,y,54,h,L_ if (i,j) in ((0,0),(1,1)) else N_) for j,(y,h) in enumerate(((AS+90,180),(800,190),(1090,190))) for i,a in enumerate((34,154,274,394)))
    w+=mol(AS,PW,20,20)+''.join(f'<path d="M{a},{AS+25} h20 v14 q0,14 -10,22 q-10,-8 -10,-22 Z" fill="#131925"/>' for a in range(4,int(PW)-16,34))
    w+=mol(GY+40,PW,8,12)+mol(1040,PW,8,10)
    w+=c(PW-14,AS+27,14,1440,'#222b3c')+c(PW-2,AS+27,2,1440,'#46526b')+mol(GY+40,PW,8,12)+mol(1040,PW,8,10)
    fig=lambda n:f'<image x="{OX}" y="{OY}" width="{832*K}" height="{1216*K}" href="data:image/png;base64,{e(n)}"/>'
    return f'''<defs><clipPath id="iz"><rect x="0" y="{AS}" width="{PW}" height="1440"/></clipPath><linearGradient id="ta" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#090c13"/><stop offset="1" stop-color="#151d2c"/></linearGradient><linearGradient id="pz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#121722"/><stop offset="1" stop-color="#262d3a"/></linearGradient><linearGradient id="me" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#232935"/><stop offset=".5" stop-color="#151b27"/><stop offset="1" stop-color="#090c13"/></linearGradient></defs>
{w}<g clip-path="url(#iz)">{fig('perfil-sombra')}</g>{fig('perfil')}'''
