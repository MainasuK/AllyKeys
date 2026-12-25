import math,cairo,gi
gi.require_version('Pango','1.0')
gi.require_version('PangoCairo','1.0')
from gi.repository import Pango,PangoCairo
from glyph import icon
from language import translate,current
def paint(c,w,h,content,manual=False,lang=None):
 lang=lang or current()
 title,label,rows=content
 scale=min(w/1600,h/900)
 c.translate((w-1600*scale)/2,(h-900*scale)/2);c.scale(scale,scale)
 white='F4F7FF';muted='A8B5CB';red='FF5363'
 def color(v):c.set_source_rgb(*(x/255 for x in bytes.fromhex(v)))
 def box(x,y,width,height,fill,r=12):
  color(fill);c.new_sub_path()
  for a,(u,v) in enumerate([(x+width-r,y+r),(x+width-r,y+height-r),(x+r,y+height-r),(x+r,y+r)]):c.arc(u,v,r,(a-1)*math.pi/2,a*math.pi/2)
  c.close_path();c.fill()
 def text(s,x,y,size,col=white,bold=False,limit=1200,right=False,raw=False):
  if not raw:s=translate(s,lang)
  l=PangoCairo.create_layout(c);f=Pango.FontDescription('Noto Sans CJK SC')
  f.set_absolute_size(size*1024);f.set_weight(700 if bold else 500)
  l.set_font_description(f);l.set_text(str(s),-1);l.set_ellipsize(Pango.EllipsizeMode.END);l.set_width(int(limit*1024))
  while l.is_ellipsized() and size>17:
   size-=1;f.set_absolute_size(size*1024);l.set_font_description(f)
  tw,th=l.get_pixel_size();color(col);c.move_to(x-tw if right else x,y-th/2);PangoCairo.show_layout(c,l)
 c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
 bg=cairo.LinearGradient(0,0,1550,890)
 bg.add_color_stop_rgb(0,.015,.026,.085);bg.add_color_stop_rgb(.5,.025,.064,.145);bg.add_color_stop_rgb(1,.032,.021,.11)
 c.set_operator(cairo.OPERATOR_CLEAR);c.paint();c.set_operator(cairo.OPERATOR_OVER);c.set_source(bg);c.paint_with_alpha(.74);c.set_operator(cairo.OPERATOR_OVER)
 for i in range(20):
  c.new_path();c.move_to(-80,830+i*5);c.curve_to(340,830,158+i*16,140,680+i*17,-120)
  c.set_source_rgba(.16,.72,.93,.013);c.set_line_width(17);c.stroke()
  c.move_to(520,940);c.curve_to(820+i*10,460,1140,840-i*12,1740,20+i*18)
  c.set_source_rgba(.23,.48,.93,.016);c.set_line_width(19);c.stroke()
 c.set_source_rgba(.49,.69,.92,.2);c.set_line_width(1.6);c.move_to(804,115);c.line_to(804,770);c.stroke()
 text(title,65,53,35,white,True,930,raw=title!='Steam 游戏模式');text(label,1530,54,22,muted,False,480,True)
 normal={k:v for m,k,v in rows if not m}
 mods={(m,k):v for m,k,v in rows if m}
 def device():
  c.save();c.translate(69,291);c.scale(1.07,1.07)
  c.set_line_width(1.9);c.set_source_rgba(.74,.84,1,.76)
  c.move_to(52,11);c.line_to(597,11);c.curve_to(635,12,641,42,646,90);c.line_to(652,178);c.curve_to(652,204,638,255,630,266);c.curve_to(626,273,618,275,599,273)
  c.line_to(53,273);c.curve_to(32,275,25,274,20,263);c.curve_to(13,244,0,202,0,175);c.line_to(7,83);c.curve_to(10,33,21,12,52,11);c.close_path();c.stroke()
  for x in (32,540):
   c.move_to(x,13);c.curve_to(x+5,0,x+8,0,x+20,0);c.line_to(x+67,0);c.line_to(x+77,11);c.stroke()
  for x,y,r in [(52,67,26),(568,137,26)]:
   for rad in [r,r-5]:c.new_path();c.arc(x,y,rad,0,math.tau);c.stroke()
  for x,y,k in [(594,40,'Y'),(570,64,'X'),(618,64,'B'),(594,88,'A'),(117,60,'视图'),(117,90,'左菜单键'),(535,60,'菜单'),(535,90,'右菜单键')]:icon(c,k,x,y,25,(.72,.82,.96))
  icon(c,'十字键',83,128,52,(.72,.82,.96))
  c.set_source_rgba(.68,.82,1,.4);c.set_line_width(1.2)
  for off in [0,10]:
   c.rectangle(137+off,23+off,378-2*off,238-2*off);c.stroke()
  for x in [74,542]:
   for i in range(8):
    c.move_to(x,185+i*5);c.line_to(x+33,200+i*5);c.stroke()
  c.restore()
 device()
 shortcuts={}
 for (m,k),v in mods.items():
  if k in ('R4','L4') or '长按' in v:
   shortcuts.setdefault(m,(k,v))
 def val(v):
  return {'LEFT_SHIFT':'左 Shift','SPACE':'空格','ESCAPE':'Esc','TAB':'Tab','a':'A','模拟摇杆':'摇杆输入'}.get(v,v)
 def row(k,x,y,main=None,sub=None,lim=270):
  icon(c,k,x,y,43)
  if main is None:main=normal.get(k,'未分配')
  if sub is None:
   sub='   '.join(m+'  '+v for (m,b),v in mods.items() if b==k and shortcuts.get(m)!=(b,v))
  text(val(main),x+43,y-(11 if sub else 0),23,white if main!='未分配' else muted,False,lim)
  if sub:
   if sub[:2] in ('L4','R4'):
    icon(c,sub[:2],x+59,y+18,33,(.56,.83,1))
    text(sub[2:].strip(),x+84,y+17,19,'98C9F1',False,lim-41)
   else:text(sub,x+43,y+17,19,'98C9F1',False,lim)
 for x,prefix in [(103,'L'),(465,'R')]:
  row(prefix+'T',x,145);row(prefix+'B',x,220,normal.get(prefix+'B',normal.get('LB / RB','未分配')))
 row('视图',103,635);row('菜单',465,635)
 row('左菜单键',103,706,'Steam 菜单','长按  屏幕键盘')
 row('右菜单键',465,706,'快捷设置','长按  快捷键预览')
 for m,x in [('L4',103),('R4',465)]:
  if m not in shortcuts:
   row(m,x,781,'组合键' if any(a==m for a,b in mods) else normal.get(m,'未分配'),'')
   continue
  key,action=shortcuts[m]
  icon(c,m,x,781,43,(.56,.83,1))
  text('+',x+30,781,22,'98C9F1',True)
  icon(c,key,x+79,781,43,(.56,.83,1))
  text(action,x+117,781,22,white,False,201)
 for x,side,click in [(868,'左摇杆','L3'),(1224,'右摇杆','R3')]:
  text(side,x-18,134,26 if lang=="en" else 29,white,True,160)
  row(click,x,199,lim=246)
  if ('L4',side) in mods:
   icon(c,'L4',x+146,135,34,(.56,.83,1));text(mods['L4',side],x+169,135,18,'98C9F1',False,117)
  for i,d in enumerate('↑←↓→'):
   v=normal.get(side+d,normal.get(side,'未分配'))
   if v in ('模拟摇杆','移动鼠标'):v=('鼠标' if v=='移动鼠标' else '摇杆')+'向'+'上左下右'[i]
   row(side+d,x,261+i*61,v,'',246)
 for x,heading,keys in [(868,'十字键','↑←↓→'),(1224,'ABXY','ABXY')]:
  text(heading,x-18,508,29,white,True)
  for i,k in enumerate(keys):row(k,x,572+i*64,normal.get(k,normal.get('十字键','未分配') if k in '↑←↓→' else '未分配'),lim=263)
 text('游戏内自定义功能以游戏设置为准',71,850,19,muted)
 if not manual:text('松开右侧 ROG 键关闭',1532,849,22,white,True,540,True)

 else:
  box(1300,811,248,68,'D63851',14);text('关闭',1389 if lang=='en' else 1398,845,26,white,True)
