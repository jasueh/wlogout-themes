# composicion segun la proporcion. Alto de diseno: siempre 1440
import os
FORMATO=os.environ.get('FORMATO','21x9')
W,CX,SX,DX,RAYO,ML,GAP={
 #        ancho  senal reflector heroe rayo  margen separacion
 '21x9': (3440,  1720, 2790,     0,    '78%', 620,  26),
 '16x9': (2560,  1430, 2330,     -70,  '92%', 430,  20)}[FORMATO]
