import os,re
from pathlib import Path
def current():
 try:return 'en' if (Path(os.environ.get('XDG_RUNTIME_DIR',f'/run/user/{os.getuid()}'))/'allykeys-language').read_text().strip()=='en' else 'zh'
 except OSError:return 'zh'
EN={
 'Steam 游戏模式':'Steam Gaming Mode','游戏模式':'Gaming Mode','自定义布局':'Custom layout','手柄脚本':'Controller script','未找到当前布局':'Layout unavailable',
 '快捷键':'Shortcuts','暂时无法读取布局':'Layout unavailable','组合键':'Modifier','未分配':'Unbound','左摇杆':'Left stick','右摇杆':'Right stick','十字键':'D-pad',
 '视图':'View','菜单':'Menu','鼠标左键':'Left click','鼠标右键':'Right click','鼠标中键':'Middle click','滚轮向上':'Scroll up','滚轮向下':'Scroll down','移动鼠标':'Move cursor',
 '截图':'Screenshot','性能监控':'Performance HUD','屏幕键盘':'Keyboard','长按退出游戏':'Hold to quit','放大镜':'Magnifier','录制开关':'Toggle recording',
 '左 Ctrl':'Left Ctrl','左 Shift':'Left Shift','空格':'Space','摇杆输入':'Stick input','Steam 菜单':'Steam menu','快捷设置':'Quick access',
 '长按  屏幕键盘':'Hold for keyboard','长按  快捷键预览':'Hold for shortcuts','确认':'Confirm','返回':'Back','移动焦点':'Navigate','切换标签':'Switch tabs',
 '游戏内自定义功能以游戏设置为准':'In-game bindings may differ.','松开右侧 ROG 键关闭':'Release the ROG button to close','关闭':'Close'}
for d,word in zip('上左下右',['up','left','down','right']):
 EN['鼠标向'+d]='Cursor '+word
 EN['摇杆向'+d]='Stick '+word
def translate(s,lang):
 if lang!='en':return s
 if s in EN:return EN[s]
 if ' / ' in s:return ' / '.join(translate(v.strip(),lang) for v in s.split(' / '))
 match=re.fullmatch(r'长按 ([0-9.]+) 秒退出',s)
 if match:return 'Hold '+match[1]+'s to quit'
 return s
