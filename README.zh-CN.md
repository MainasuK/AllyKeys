# AllyKeys

[English](README.md) · 简体中文

AllyKeys 是为 ROG Ally 开发的 SteamOS 游戏模式 Decky 插件。忘了某款游戏的按键？长按右下方 ROG 键，就能查看当前游戏的 Steam Input 布局，松手即关闭。

![键鼠布局示例，含背键组合](docs/preview-zh.png)

*截图由插件使用虚构的 Orbit Demo 布局生成。蓝色小字表示按住对应背键时的操作。*

## 使用方法

| 操作 | 效果 |
| --- | --- |
| 短按右下方 ROG 键 | 打开 Steam 快捷设置 |
| 长按同一按键 | 显示半透明快捷键清单，松开关闭 |
| 在 Decky 中选择「预览当前布局」 | 持续显示，点击「关闭」或再次长按 ROG 键返回 |

预览不会自动暂停游戏。每次打开时，插件都会重新读取当前游戏的布局。语言默认跟随 Steam，也可以手动选择简体中文或英文。其他 Steam 界面语言默认显示英文。

## 安装

下载 [AllyKeys.zip](https://github.com/MainasuK/AllyKeys/releases/latest/download/AllyKeys.zip)，在 Decky 开发者设置中从本地安装。也可以按以下步骤自行打包。

目标机型为 ROG Ally RC71L。长按功能依赖 InputPlumber 的 Default 配置将 QuickAccess2 映射为截图，且驱动在松手时发送 F18。其他设备可能只能通过面板预览。

1. 安装 Decky Loader。悬浮层依赖 Gamescope、X11 显示器 `:0`、xprop、systemd 用户服务、Python 3、PyGObject、GTK 3、PangoCairo 和 pycairo。
2. 在项目目录运行 `bash package.sh`。
3. 在 Decky 设置中开启开发者模式，从本地安装 `AllyKeys.zip`。卸载时在 Decky 中移除插件即可。

插件运行时临时替换默认的长按截图动作，正常退出时恢复映射。插件不会改写 Steam Input 布局。

## 隐私与限制

插件读取本地 Steam 游戏清单、非 Steam 快捷方式、控制器日志及 VDF 文件。对于名为 `run` 的非 Steam 启动器，还可以解析同目录的 `pad.py` 映射常量，不执行脚本。插件不上传遥测数据。实际预览可能显示游戏名和布局文件名。

清单支持基础动作集和部分按住触发的动作层，无法读取游戏内改键或追踪所有动作集切换。运行 `python3 -B -m docs.screenshots` 即可重新生成示例截图，过程中不会读取 Steam 数据。

采用 [MIT 许可证](LICENSE)。本项目独立开发，与华硕或 Valve 无隶属关系。
