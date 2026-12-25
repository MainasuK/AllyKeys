# AllyKeys

English · [简体中文](README.zh-CN.md)

Hold the right ROG button to see your current Steam Input bindings on the ROG Ally. Release it to return to the game. AllyKeys is an independent Decky Loader plugin for SteamOS Gaming Mode.

![A sample keyboard and mouse layout with back-button shortcuts](docs/preview-en.png)

*Orbit Demo is a fictional layout rendered by the plugin. Blue labels show what changes while you hold a back button.*

## Using AllyKeys

| Gesture | Result |
| --- | --- |
| Tap the right ROG button | Open Steam Quick Access |
| Hold the same button | Show a translucent guide until release |
| Choose **Preview current layout** in Decky | Keep the guide open until you tap **Close** or hold the ROG button again |

The game keeps running. Each preview reads the focused game's layout again. In Decky, choose English, Simplified Chinese, or **Use Steam language**. Other Steam languages fall back to English.

## Install

Download [AllyKeys.zip](https://github.com/MainasuK/AllyKeys/releases/latest/download/AllyKeys.zip) and install it from Decky’s developer settings. To build the same package locally, follow the steps below.

Target hardware is the ROG Ally RC71L. The shortcut requires an InputPlumber Default profile mapping QuickAccess2 to Screenshot and a driver that sends F18 on release. Other devices may only support the panel preview.

1. Install Decky Loader. The overlay uses Gamescope, X11 display `:0`, xprop, systemd user services, Python 3, PyGObject, GTK 3, PangoCairo and pycairo.
2. Run `bash package.sh` in the project directory.
3. In Decky settings, enable developer mode and install the local `AllyKeys.zip`. Remove AllyKeys through Decky to uninstall.

While active, the plugin temporarily replaces the default long-press screenshot action. Normal shutdown restores the mapping. Steam Input profiles are left unchanged.

## Privacy and limitations

AllyKeys reads local Steam manifests, shortcuts, controller logs and VDF files. For non-Steam launchers named `run`, it can parse a neighboring `pad.py` mapping without executing it. No telemetry is sent. Real previews may show game names and layout filenames.

The guide covers the base action set and supported hold layers. It cannot see in-game remaps or track all action-set changes. To regenerate the example without accessing Steam data, run `python3 -B -m docs.screenshots`.

[MIT License](LICENSE) · Independent project unaffiliated with ASUS or Valve.
