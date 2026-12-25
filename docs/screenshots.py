"""Render public examples without reading Steam data or capturing the desktop."""
from pathlib import Path
import cairo
from visual import paint

buttons = {
    'LT':'鼠标右键', 'RT':'鼠标左键', 'LB':'Q', 'RB':'E',
    '视图':'Tab', '菜单':'Esc', '左摇杆↑':'W', '左摇杆←':'A',
    '左摇杆↓':'S', '左摇杆→':'D', '右摇杆':'移动鼠标',
    'L3':'左 Shift', 'R3':'鼠标中键', 'A':'空格', 'B':'左 Ctrl',
    'X':'R', 'Y':'F', '↑':'1', '←':'2', '↓':'3', '→':'4',
}
rows = [('', key, value) for key, value in buttons.items()]
rows += [('L4','R4','截图'), ('L4','RT','鼠标左键'), ('L4','LT','鼠标右键'),
         ('L4','↑','滚轮向上'), ('L4','↓','滚轮向下'), ('R4','X','屏幕键盘'),
         ('R4','Y','性能监控')]
for lang in ('en', 'zh'):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1600, 900)
    paint(cairo.Context(surface),1600,900,('Orbit Demo','Steam Input  /  自定义布局',rows),True,lang)
    surface.write_to_png(str(Path(__file__).with_name(f'preview-{lang}.png')))
