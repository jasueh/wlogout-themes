# Jolly Roger calcado de la referencia (547x560). g = grosor de linea
K='#1a0f12'
def hueso(x1,y1,x2,y2,g,c):
    import math
    dx,dy=x2-x1,y2-y1; n=math.hypot(dx,dy); ux,uy=dx/n,dy/n; f=''
    for x,y in ((x1,y1),(x2,y2)):
        for s in (-1,1): f+=f'<circle cx="{x-uy*26.500*s:.1f}" cy="{y+ux*26.500*s:.1f}" r="31"/>'
    f+=f'<path d="M{x1},{y1} L{x2},{y2}" stroke-width="@"/>'
    return f'<g fill="{K}" stroke="{K}" stroke-width="{g}">{f.replace("@",str(50+g))}</g><g fill="{c}" stroke="{c}" stroke-width="0">{"<path"+f.split("<path")[1].replace("@",str(50-g))}</g><g fill="{c}">{f.split("<path")[0].replace(chr(34)+"31"+chr(34),chr(34)+str(31-g/2)+chr(34))}</g>'
def sombrero(g):
    s=f'stroke="{K}" stroke-width="{g}" stroke-linejoin="round" stroke-linecap="round"'
    return f'<path d="M129,207 A145.400,145.400 0 0 1 419,207 Z" fill="#ffcc00" {s}/><path d="M129,207 Q131,184 139,163 H409 Q417,184 419,207 Z" fill="#cf0a1e" {s}/><path d="M207,117 L181,147 M224,125 L205,152 M241,136 L229,151 M330,130 L347,152 M356,122 L378,150" fill="none" {s}/><rect x="49" y="207" width="450" height="29" rx="14.500" fill="#ffcc00" {s}/>'
def ojos(g): return f'<circle cx="220" cy="284" r="39.500" fill="{K}"/><circle cx="336" cy="284" r="39.500" fill="{K}"/>'
def dormido(g): return f'<path d="M184,280 Q220,318 256,280 M300,280 Q336,318 372,280" fill="none" stroke="{K}" stroke-width="{g*1.25}" stroke-linecap="round"/>'
def cabeza(g,oj,dientes=True,c='#fff'):
    s=f'stroke="{K}" stroke-width="{g}" stroke-linejoin="round" stroke-linecap="round"'
    d=f'<path d="M187,378 Q228,402 274,402 Q320,402 362,378 M182,424 Q226,440 274,440 Q322,440 367,424 M236,358 L226,434 M274,364 V440 M313,358 L323,434" fill="none" {s}/>' if dientes else ''
    return f'<path d="M196,342 C180,370 180,410 183,436 C188,480 206,510 274,510 C342,510 360,480 365,436 C368,410 368,370 352,342 Z" fill="{c}" {s}/>{d}<circle cx="274" cy="217" r="147" fill="{c}" {s}/>{oj(g)}<ellipse cx="274" cy="337" rx="16" ry="10.500" fill="{K}"/>'
def huesos(g,c='#fff'): return hueso(53.500,99.500,445,457,g,c)+hueso(494.500,99.500,104,457,g,c)
def logo(g=6,oj=ojos,hat=True,dientes=True,c='#fff'): return huesos(g,c)+cabeza(g,oj,dientes,c)+(sombrero(g) if hat else '')
if __name__=='__main__':
    import subprocess
    open('svg/l.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="547" height="560"><rect width="547" height="560" fill="#f4f4f4"/>{logo()}</svg>'); subprocess.run('rsvg-convert svg/l.svg -o l.png; magick svg/ref.jpg -resize 547x560! r_.png; magick r_.png l.png -compose blend -define compose:args=50 -composite m_.png; magick r_.png l.png m_.png +append logo-cmp.png',shell=True,check=True)
