import sys
src=open('test.py').read(); exec(src[:src.index('def snap')])
GLib.timeout_add(1300,lambda:(print('pantalla',PW_,PH_,'ventana',w.get_allocated_width(),w.get_allocated_height(),'botones',{(b.get_allocated_width(),b.get_allocated_height()) for b in bs}),w.get_pixbuf().savev(out,'png',[],[]),Gtk.main_quit())); Gtk.main()
