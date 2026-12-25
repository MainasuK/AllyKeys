import gi,re
from gi.repository import Gio,GLib
BUS='org.shadowblip.InputPlumber'
IF='org.shadowblip.Input.CompositeDevice'
PATH='/org/shadowblip/InputPlumber/CompositeDevice0'
conn=Gio.bus_get_sync(Gio.BusType.SYSTEM,None)
def call(method,args=None):
 return conn.call_sync(BUS,PATH,IF,method,args,None,0,2000,None).unpack()
def profile():return call('GetProfileYaml')[0]
def load(data):return call('LoadProfileFromYaml',GLib.Variant('(s)',(data,)))
def basepatch(s):
 return re.sub(r'(button: QuickAccess2\s+target_events:\s*- )gamepad:\s+button: Screenshot',r'\1dbus: ui_quick2',s,count=1)
release="""- name: AllyKeysRelease
  source_event:
    keyboard: KeyF18
  target_events:
  - dbus: ui_r3
"""
def patch(s):
 data=basepatch(s)
 if data==s:return s
 return data.rstrip()+'\n'+release
def restore():
 s=profile()
 if release.strip() not in s:return
 data=s.replace(release.strip(),'').rstrip()+'\n'
 data=data.replace('button: QuickAccess2\n  target_events:\n  - dbus: ui_quick2','button: QuickAccess2\n  target_events:\n  - gamepad:\n      button: Screenshot')
 if 'name: Default\n' in data and data==initial_default:
  call('LoadProfilePath',GLib.Variant('(s)',('/usr/share/inputplumber/profiles/default.yaml',)))
 else:load(data)
initial_default=''
