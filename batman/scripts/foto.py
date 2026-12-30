import sys
src=open('test.py').read(); exec(src[:src.index('def snap')])
GLib.timeout_add(1300,lambda:(w.get_pixbuf().savev(out,'png',[],[]),Gtk.main_quit())); Gtk.main()
