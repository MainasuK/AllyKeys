import os,sys,signal,time,math,subprocess,traceback
os.environ.update(DISPLAY=':0',GDK_BACKEND='x11')
import gi,cairo
gi.require_version("PangoCairo","1.0")
gi.require_version('Gtk','3.0')
gi.require_version('GdkX11','3.0')
from gi.repository import GLibUnix,Gtk,Gdk,GdkX11,Pango,PangoCairo,GLib
from inputmap import *
from layout import layout,focused
from visual import paint
class Overlay:
 def __init__(self):
  self.w=None;self.timer=0;self.app=None
 def create(self):
  self.w=Gtk.Window(type=Gtk.WindowType.POPUP);self.w.set_title('AllyKeys')
  self.w.set_accept_focus(self.manual);self.w.set_focus_on_map(self.manual)
  self.w.set_app_paintable(True);self.w.set_decorated(False)
  screen=self.w.get_screen()
  if screen.get_rgba_visual():self.w.set_visual(screen.get_rgba_visual())
  self.content=('','',[])
  self.w.connect('draw',lambda w,c:paint(c,w.get_allocated_width(),w.get_allocated_height(),self.content,self.manual))
  self.w.realize();window=self.w.get_window();window.set_pass_through(not self.manual)
  Gdk.Display.get_default().sync()
  subprocess.run(['xprop','-id',str(window.get_xid()),'-f','STEAM_OVERLAY','32c','-set','STEAM_OVERLAY','1'],check=True)
  if self.manual:
   self.w.add_events(Gdk.EventMask.BUTTON_RELEASE_MASK|Gdk.EventMask.TOUCH_MASK|Gdk.EventMask.KEY_PRESS_MASK)
   self.w.connect('button-release-event',self.click)
   self.w.connect('touch-event',self.touch)
   self.w.connect('key-press-event',self.key)
   subprocess.run(['xprop','-id',str(window.get_xid()),'-f','STEAM_INPUT_FOCUS','32c','-set','STEAM_INPUT_FOCUS','1'],check=True)
 def click(self,w,e):
  width,height=w.get_allocated_width(),w.get_allocated_height()
  scale=min(width/1600,height/900)
  x=(e.x-width/2)/scale+800;y=(e.y-height/2)/scale+450
  if 1300<=x<=1550 and 808<=y<=886:self.hide()
  return True
 def touch(self,w,e):
  if e.type==Gdk.EventType.TOUCH_END:return self.click(w,e)
  return True
 def key(self,w,e):
  if e.keyval in (Gdk.KEY_Escape,Gdk.KEY_Return,Gdk.KEY_space):self.hide()
  return True
 def show(self,seconds=90,manual=False):
  if self.w is not None and self.manual==manual:return
  self.hide()
  self.manual=manual
  self.create()
  self.app=focused()
  try:self.content=layout(self.app)
  except Exception:
   traceback.print_exc();self.content=('快捷键','暂时无法读取布局',[])
  rect=Gdk.Display.get_default().get_monitor(0).get_geometry()
  self.w.resize(rect.width,rect.height);self.w.move(0,0);self.w.show_all();self.w.queue_draw()
  if not manual:self.timer=GLib.timeout_add(int(seconds*1000),self.expire)
  print('show',flush=True)
 def expire(self):
  self.timer=0;self.hide();return False
 def hide(self):
  if self.timer:GLib.source_remove(self.timer);self.timer=0
  if self.w is not None:
   self.w.destroy();self.w=None
   Gdk.Display.get_default().sync()
   print('closed',flush=True)
 def event(self,*args):
  k,v=args[5].unpack()
  if k=='ui_quick2' and v>0:
   if self.w and self.manual:self.hide()
   else:self.show()
  elif k=='ui_r3' and self.timer:self.hide()
if __name__=='__main__':
 o=Overlay()
 if '--manual' in sys.argv:
  o.show(manual=True);GLib.timeout_add(7500,Gtk.main_quit);Gtk.main();sys.exit()
 if '--test' in sys.argv:
  o.show(2);GLib.timeout_add(2400,Gtk.main_quit);Gtk.main();sys.exit()
 import inputmap
 parent=int(sys.argv[1]) if len(sys.argv)>1 else os.getppid()
 def refresh():
  if not os.path.exists(f"/proc/{parent}"):return stop()
  try:
   s=profile()
   if 'AllyKeysRelease' not in s and 'name: Default\n' in s:
    data=patch(s)
    if data!=s and 'keyboard: KeyF18' not in s:
     inputmap.initial_default=s
     load(data)
     print('AllyKeys profile active',flush=True)
  except Exception as e:print(str(e),flush=True)
  return True
 def stop(*_):
  o.hide();Gtk.main_quit();return False
 pending=0
 def open_preview():
  global pending
  pending=0
  if o.w is None:o.show(manual=True)
  return False
 def preview(*_):
  global pending
  if not pending and o.w is None:pending=GLib.timeout_add(450,open_preview)
  return True
 GLibUnix.signal_add(GLib.PRIORITY_DEFAULT,signal.SIGUSR1,preview)
 GLibUnix.signal_add(GLib.PRIORITY_DEFAULT,signal.SIGTERM,stop)
 GLibUnix.signal_add(GLib.PRIORITY_DEFAULT,signal.SIGINT,stop)
 conn.signal_subscribe(BUS,'org.shadowblip.Input.DBusDevice','InputEvent',None,None,0,o.event)
 refresh();GLib.timeout_add_seconds(6,refresh)
 try:Gtk.main()
 finally:
  try:restore()
  except Exception:traceback.print_exc()
