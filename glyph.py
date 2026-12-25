import cairo,math
from gi.repository import Pango,PangoCairo
def icon(c,key,x,y,size=42,tint=(.96,.976,1)):
 c.save();c.translate(x,y);c.scale(size/48,size/48);c.set_line_width(2.7);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
 def ink(a=1):c.set_source_rgba(*tint,a)
 def path(points,close=True,fill=False):
  c.new_path();c.move_to(*points[0])
  for p in points[1:]:c.line_to(*p)
  if close:c.close_path()
  if fill:c.fill()
  else:c.stroke()
 def circ(r):c.new_path();c.arc(0,0,r,0,math.tau);c.stroke()
 def label(s,n=22,dy=0):
  c.save()
  c.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
  options=cairo.FontOptions();options.set_hint_style(cairo.HINT_STYLE_NONE);options.set_hint_metrics(cairo.HINT_METRICS_OFF);c.set_font_options(options)
  c.set_font_size(96);c.new_path();c.move_to(0,0);c.text_path(s)
  a,b,r,d=c.path_extents();outline=c.copy_path();c.new_path()
  height=n*.73
  sx=min(height/(d-b),(21 if key in ('M1','M2','L4','R4') else 23)/(r-a))
  c.translate(0,dy);c.scale(sx,height/(d-b));c.translate(-(a+r)/2,-(b+d)/2)
  c.append_path(outline);c.fill();c.restore()
 ink()
 if key in ('A','B','X','Y'):circ(19.5);label(key,23)
 elif key in ('LB','RB','LT','RT','L4','R4','M1','M2'):
  c.save()
  if key in ('RB','RT','R4','M2'):c.scale(-1,1)
  if key.endswith('T'):
   c.new_path();c.move_to(-20,-16);c.line_to(20,-16);c.line_to(20,16);c.line_to(-3,16);c.curve_to(-14,16,-20,8,-20,-5);c.close_path();c.stroke()
  elif key.endswith('B'):path([(-20,-4),(-11,-15),(20,-15),(20,15),(-20,15)])
  else:path([(-23,-8),(-20,-13),(13,-13),(23,8),(20,13),(-13,13)])
  c.restore();label(key,14 if key in ('M1','M2','L4','R4') else 16,0)
 elif key in ('↑','↓','←','→','十字键'):
  if key!='十字键':c.rotate('↑→↓←'.index(key)*math.pi/2)
  path([(-7,-21),(7,-21),(7,-7),(21,-7),(21,7),(7,7),(7,21),(-7,21),(-7,7),(-21,7),(-21,-7),(-7,-7)])
  if key!='十字键':path([(-4,-18),(4,-18),(4,-11),(-4,-11)],fill=True)
 elif key.startswith(('左摇杆','右摇杆')) or key in ('L3','R3'):
  side='L' if key.startswith(('左','L')) else 'R'
  if key.endswith('3'):
   path([(-6,-21),(6,-21),(0,-14)],fill=True)
   path([(-14,17),(-14,1),(-20,1),(-20,-9),(20,-9),(20,1),(14,1),(14,17)],False);label(side,18,4)
  else:
   circ(15);label(side,19)
   if key[-1] in '↑→↓←':
    c.rotate('↑→↓←'.index(key[-1])*math.pi/2);path([(-5,-18),(5,-18),(0,-24)],fill=True)
 elif key in ('视图','菜单','左菜单键','右菜单键'):
  c.save()
  if key in ('菜单','左菜单键'):c.scale(-1,1)
  path([(-14,-20),(14,-12),(14,12),(-14,20)])
  c.restore()
  if key=='菜单':
   for dy in [-5,0,5]:path([(-8,dy),(8,dy)],False)
  elif key=='视图':
   path([(-3,-2),(7,-2),(7,7),(-3,7)]);path([(-7,2),(-8,2),(-8,-7),(2,-7),(2,-6)],False)
  elif key=='左菜单键':path([(-6,-6),(7,0),(-6,6)])
  else:path([(-8,1),(-1,-8),(7,-3),(6,4),(-1,8),(-6,6),(2,1),(-2,-3)])
 else:label(key,17)
 c.restore()
