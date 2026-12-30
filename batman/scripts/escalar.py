# saca otra resolucion de un tema 16:9 de 1440p: python3 escalar.py <tema 1440p> <destino> <alto> [frente a tamano final]
import sys,re,shutil,os
from PIL import Image
src,dst,alto=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=alto/1440
shutil.rmtree(dst,ignore_errors=True); shutil.copytree(src,dst)
for n in ('bg','icons/frente','icons/nubes','icons/rayo'):
    im=Image.open(f'{src}/{n}.png'); t=tuple(round(v*f) for v in im.size)
    if n=='icons/frente' and len(sys.argv)>4: im=Image.open(sys.argv[4]); assert im.size==t,(im.size,t)
    else: im=im.convert('RGBa' if im.mode=='RGBA' else im.mode).resize(t,Image.LANCZOS); im=im.convert('RGBA') if im.mode=='RGBa' else im
    im.save(f'{dst}/{n}.png')
s=open(f'{src}/style.css').read()
def esc(m):
    v=float(m[1])*f
    return (f'{v:.2f}'.rstrip('0').rstrip('.') or '0')+m[2]
i=s.index('/* steps('); j=s.index('*/',i)+2
an=round(3440*f); px=2 if f<1 else round(2*f); pasos=an//px; seg=round(pasos/1720*72,2)
s=s[:i]+f'/* steps({pasos}): las nubes avanzan {px} @@ a 24 cuadros por segundo, para no gastar CPU */'+s[j:]
s=re.sub(r'(-?\d+(?:\.\d+)?)(px|pt)\b',esc,s).replace('@@','px')
if f<1: s=s.replace(f'min-width: {220*f:g}px',f'min-width: {220*f-20:g}px')   # el relleno de GTK no se achica
s,n=re.subn(r'bat-nubes 72s steps\(1720\)',f'bat-nubes {seg:g}s steps({pasos})',s); assert n==1
s=s.replace(f'border: {2*f:g}px solid',f'border: {max(1,round(2*f))}px solid')
open(f'{dst}/style.css','w').write(s)
fl=open(f'{src}/.theme_flags').read(); open(f'{dst}/.theme_flags','w').write(re.sub(r'-([LRTBc]) (\d+)',lambda m:f'-{m[1]} {round(int(m[2])*f)}',fl))
