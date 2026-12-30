import sys,re,gi
gi.require_version('Gtk','3.0')
from gi.repository import Gtk,Gdk,GLib
T,out=sys.argv[1:3]
Gtk.Settings.get_default().set_property('gtk-enable-animations',True)
p=Gtk.CssProvider(); p.connect('parsing-error',lambda *a:print('CSS ERROR',a[2].message)); p.load_from_path(T+'/style.css')
Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),p,800)
import os
PW_,PH_=map(int,os.environ.get('PANTALLA','3440x1440').split('x')); fl=dict(re.findall(r'-([LRTBc]) (\d+)',open(T+'/.theme_flags').read())); fl={k:int(v) for k,v in fl.items()}
w=Gtk.OffscreenWindow(); w.set_size_request(PW_,PH_)
g=Gtk.Grid(column_spacing=fl['c'],margin_start=fl['L'],margin_end=fl['R'],margin_top=fl['T'],margin_bottom=fl['B']); w.add(g)
s=open(T+'/layout').read(); bs=[]
for i,(l,t) in enumerate(zip(re.findall(r'"label" : "(\w+)"',s),re.findall(r'"text" : "(\w+)"',s))):
    b=Gtk.Button(label=t); b.set_name(l); b.set_hexpand(True); b.set_vexpand(True); g.attach(b,i,0,1,1); bs.append(b)
w.show_all()
def snap(n): w.get_pixbuf().new_subpixbuf(600,1010,2240,280).savev(f'{out}-{n}.png','png',[],[])
def go():
    print('anchos',[b.get_allocated_width() for b in bs])
    if len(sys.argv)>3: Gtk.main_quit(); return
    snap(0)
    for b in bs: b.set_state_flags(Gtk.StateFlags.PRELIGHT,False)
    for n,ms in enumerate((130,300,480,800,1700),1): GLib.timeout_add(ms,snap,n)
    GLib.timeout_add(1900,Gtk.main_quit)
GLib.timeout_add(900,go); Gtk.main()
