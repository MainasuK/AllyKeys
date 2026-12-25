def parse(s):
 t=iter(re.findall(r'"(?:\\.|[^"\\])*"|[{}]',s))
 def read():
  a=[]
  for k in t:
   if k=='}':return a
   v=next(t)
   a.append((k[1:-1],read() if v=='{' else v[1:-1]))
  return a
 return read()
def get(a,k):return next(v for n,v in a if n==k)
import re,struct,ast,subprocess
from pathlib import Path
S=Path.home()/'.local/share/Steam'
D=S/'steamapps/common/Steam Controller Configs'
def shortcuts():
 for path in (S/'userdata').glob('*/config/shortcuts.vdf'):
  try:
   with path.open('rb') as f:
    def st():
     b=bytearray()
     while True:
      c=f.read(1)
      if not c:raise EOFError
      if c==b'\0':return b.decode(errors='replace')
      b.extend(c)
    def obj():
     d={}
     while (t:=f.read(1))!=b'\x08':
      if not t:raise EOFError
      k=st().lower()
      d[k]={b'\0':obj,b'\1':st,b'\2':lambda:struct.unpack('<I',f.read(4))[0]}[t]()
     return d
    yield from obj()['shortcuts'].values()
  except Exception:continue
def focused():
 s=subprocess.check_output(['xprop','-display',':0','-root','GAMESCOPE_FOCUSED_APP','GAMESCOPE_FOCUSABLE_APPS'],text=True,timeout=.5)
 ids=[int(v) for v in re.findall(r'\d+',s) if int(v) not in (0,769,443510)]
 return ids[0] if ids else 769
def context(app):
 g=next((g for g in shortcuts() if g['appid']==app),{})
 title=g.get('appname','Steam 游戏模式' if app==769 else f'Steam · {app}')
 acf=S/f'steamapps/appmanifest_{app}.acf'
 if acf.exists():
  m=re.search(r'"name"\s+"([^"]+)"',acf.read_text(errors='replace'))
  if m:title=m[1]
 log=S/'logs/controller_ui.txt'
 with log.open('rb') as f:
  f.seek(max(0,log.stat().st_size-600000));lines=f.read().decode(errors='replace').splitlines()
 file=None
 for line in reversed(lines):
  m=re.search(r'Loaded Config for .*?Path for App ID (\d+), Controller \d+: (.+\.vdf)$',line)
  if m and int(m[1])==app:
   p=Path(m[2])
   if p.is_file() and p.resolve().is_relative_to(S.resolve()):file=p;break
 if not file:
  for k in (str(app),title.lower(),title.lower().replace('.','')):
   if '/' not in k:
    file=next(D.glob('*/config/'+k+'/controller_rog_ally.vdf'),None)
    if file:break
 return title,file,g
names=dict(button_escape='菜单',button_menu='视图',left_bumper='LB',right_bumper='RB',button_back_left_upper='L4',button_back_right_upper='R4',button_back_left='L5',button_back_right='R5',dpad_north='↑',dpad_south='↓',dpad_west='←',dpad_east='→',button_a='A',button_b='B',button_x='X',button_y='Y',button_capture='分享')
sources=dict(joystick='左摇杆',right_joystick='右摇杆',left_trigger='LT',right_trigger='RT')
actions={'controller_action screenshot':'截图','controller_action toggle_hud':'性能监控','controller_action show_keyboard':'屏幕键盘','controller_action quit_application':'长按退出游戏','mouse_button left':'鼠标左键','mouse_button right':'鼠标右键','mouse_button middle':'鼠标中键','mouse_wheel scroll_up':'滚轮向上','mouse_wheel scroll_down':'滚轮向下','controller_action toggle_magnifier':'放大镜','controller_action gr_toggle':'录制开关'}
for a,b in zip('a b x y shoulder_left shoulder_right trigger_left trigger_right joystick_left joystick_right dpad_up dpad_down dpad_left dpad_right start select'.split(),'A B X Y LB RB LT RT L3 R3 ↑ ↓ ← → 菜单 视图'.split()):actions['xinput_button '+a]=b
def bindings(node):
 for k,v in node:
  if k=='binding':yield v.split(',')[0].strip()
  elif isinstance(v,list) and k!='disabled_activators':yield from bindings(v)
def read_layout(file):
 a=parse(file.read_text(errors='replace'))[0][1]
 groups={get(v,'id'):dict(v) for k,v in a if k=='group'}
 presets=[dict(v) for k,v in a if k=='preset']
 rows=[]; seen=set()
 def visit(i,mod=''):
  if i in seen or i>=len(presets) or i<0:return
  seen.add(i)
  for gid,state in presets[i]['group_source_bindings']:
   if not state.endswith(' active'):continue
   src=state.split()[0];g=groups[gid];mode=g['mode']
   if 'trackpad' in src or mode=='disabled':continue
   if mode=='joystick_mouse':rows.append((mod,sources.get(src,src),'移动鼠标'))
   if mode=='joystick_move':rows.append((mod,sources.get(src,src),'模拟摇杆'))
   for btn,data in g.get('inputs',[]):
    if btn in ('button_back_left','button_back_right'):continue
    key=names.get(btn,sources.get(src))
    if not key:continue
    if src in ('joystick','right_joystick'):
     key=({'joystick':'L3','right_joystick':'R3'}[src] if btn=='click' else sources[src]+key)
    vals=[]
    for cmd in bindings(data):
     low=cmd.lower()
     if low.startswith('controller_action hold_layer '):
      visit(int(low.split()[2])-1,key);continue
     if low.startswith('controller_action camera_reset'):continue
     if low in ('controller_action empty_binding','none') or low.startswith('mode_shift'):continue
     value=actions.get(low,cmd.removeprefix('key_press ').removeprefix('controller_action ').removeprefix('xinput_button '))
     if value=='长按退出游戏':
      t=re.search(r"'long_press_time', '(\d+)'",str(data))
      if t:value=f'长按 {int(t[1])/1000:g} 秒退出'
     if value not in vals:vals.append(value)
    if vals:
     if {mod,key}=={'L4','R4'}:rows.append(('L4','R4',' / '.join(vals)))
     else:rows.append((mod,key,' / '.join(vals)))
 visit(0)
 return list(dict.fromkeys(rows))
def galmap(path):
 tree=ast.parse(path.read_text())
 m=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='mapping'))
 return {k:{1:'鼠标左键',3:'鼠标右键',4:'滚轮向上','Control_L':'左 Ctrl','Escape':'Esc'}.get(m[i],str(m[i])) for k,i in zip(['A','B','X','Y','LB','RB','LT','RT'],[304,305,307,308,310,311,2,5]) if i in m}
def layout(app):
 title,file,g=context(app)
 rows=read_layout(file) if file else []
 label='Steam Input  /  自定义布局' if file and file.name.startswith('controller_rog_ally') else 'Steam Input  /  '+(file.stem.replace('controller_switch_pro_','').upper() if file else '未找到当前布局')
 launcher=Path(g.get('exe','').strip('"'))
 pad=launcher.parent/'pad.py'
 if launcher.name=='run' and launcher.is_absolute() and pad.is_file() and not pad.is_symlink():
  try:extra=galmap(pad)
  except (OSError,ValueError,SyntaxError,StopIteration,TypeError):extra={}
  if extra:
   rows=[(m,k,extra.get(v,v) if not m else v) for m,k,v in rows] if rows else [('',k,v) for k,v in extra.items()]
   if not any(k=='右摇杆' for _,k,v in rows):rows.append(('','右摇杆','移动鼠标'))
   label='Galgame  /  手柄脚本'
 if app==769:rows=[('','A','确认'),('','B','返回'),('','十字键','移动焦点'),('','LB / RB','切换标签'),('','左菜单键','Steam 菜单'),('','右菜单键','快捷设置'),('','长按左菜单键','屏幕键盘')];label='SteamOS  /  游戏模式'
 return title,label,rows
if __name__=='__main__':
 import json
 print(json.dumps(layout(focused())))
